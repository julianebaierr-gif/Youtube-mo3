"""Check the built site (public/pages) against INTERNAL-LINKING.md. Exits 1 on any rule violation.

Usage:  python scripts/check_internal_links.py
"""
import collections
import glob
import html
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public", "pages")
B = "https://www.yt4mp3.com"
LANGS = "ar|de|es|fr|hi|id|it|ja|ko|pt|ru|tr|vi|my"
TOOLS = ("youtube-to-mp3", "youtube-to-mp4", "youtube-shorts-downloader")
WEAK = re.compile(r"(?i)^(click here|here|read more|more|link|learn more|\[empty\])$")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def file_to_url(f):
    rel = os.path.relpath(f, ROOT).replace("\\", "/")[:-5]
    if rel.startswith("legal/"):
        return f"{B}/{rel[6:]}"
    lang, rest = rel.split("/", 1)
    if lang == "en":
        return f"{B}/" if rest == "index" else f"{B}/{rest}"
    return f"{B}/{lang}/" if rest == "index" else f"{B}/{lang}/{rest}"


def lang_of(u):
    m = re.match(rf"{re.escape(B)}/({LANGS})/", u)
    return m.group(1) if m else "en"


def main():
    pages = {file_to_url(f): open(f, encoding="utf-8").read()
             for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)}
    urls = set(pages)
    errors, links = [], []
    for u, h in pages.items():
        body = re.sub(r"(?is)<(script|style|template)[^>]*>.*?</\1>", lambda m: " " * len(m.group(0)), h)
        m1, m2 = body.find("<main"), body.rfind("</main>")
        for m in re.finditer(r"(?is)<a\b([^>]*)>(.*?)</a>", body):
            hm = re.search(r'href="([^"]*)"', m.group(1))
            if not hm:
                continue
            href = html.unescape(hm.group(1)).split("#")[0]
            if href.startswith("/") and not href.startswith("//"):
                href = B + href
            if not href.startswith(B) or "/api/" in href or re.search(r"\.(xml|txt|png|ico|svg|json)$", href):
                continue
            region = "header" if m1 != -1 and m.start() < m1 else ("footer" if m2 != -1 and m.start() > m2 else "main")
            anchor = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))).strip() or "[empty]"
            if "?" in href:
                errors.append(f"R7 link with parameters: {u} -> {href}")
            if "nofollow" in (re.search(r'rel="([^"]*)"', m.group(1)) or [None, ""])[1]:
                errors.append(f"R7 nofollow internal link: {u} -> {href}")
            links.append((u, href, anchor, region))

    out = collections.defaultdict(list)
    inl = collections.defaultdict(set)
    for s, d, a, r in links:
        out[s].append((d, a, r))
        if d != s:
            inl[d].add(s)

    for s, d, a, r in links:
        if d not in urls:
            errors.append(f"R7 link to non-canonical/missing URL: {s} -> {d} ('{a}')")
        if r == "main" and WEAK.match(a):
            errors.append(f"R6 weak anchor '{a}': {s} -> {d}")

    # R5: no self-links inside article content (the mode tabs at the top are navigation)
    for u, h in pages.items():
        art = re.search(r'(?s)<article class="seo-article">(.*?)</article>', h) or re.search(r'(?s)<section id="editorial-guide".*?</section>', h)
        if art:
            for href in re.findall(r'href="([^"#]+)"', art.group(0)):
                full = B + href if href.startswith("/") else href
                if full == u:
                    errors.append(f"R5 self-link in content: {u}")

    # R2: footer has one link per tool page and each trust page once
    for u in urls:
        foot = [d for d, _, r in out[u] if r == "footer"]
        c = collections.Counter(foot)
        for d, n in c.items():
            if n > 1:
                errors.append(f"R2 footer links {d} {n} times: {u}")
        for p in ("about-us", "contact-us", "privacy-policy", "terms-of-service", "dmca-policy", "editorial-policy"):
            if f"{B}/{p}" not in c:
                errors.append(f"R2 footer misses /{p}: {u}")

    # R2/R6: the same anchor text must not point to two different pages
    by_anchor = collections.defaultdict(set)
    for s, d, a, r in links:
        if r != "header" and not a.startswith("🇺"):
            by_anchor[(lang_of(s), a.lower())].add(d)
    for (lg, a), ds in by_anchor.items():
        if len(ds) > 1 and a not in ("[empty]",):
            errors.append(f"R6 anchor '{a}' ({lg}) points to {len(ds)} pages: {sorted(x[len(B):] for x in ds)}")

    # R3: tool hub never lists the current page; tool pages link their own language only
    for u in urls:
        if "/blog" in u or any(p in u for p in ("about-us", "contact-us", "privacy", "terms", "dmca", "editorial")):
            continue
        for d, a, r in out[u]:
            if r == "main" and d in urls and "/blog" not in d and lang_of(d) != lang_of(u) \
                    and not any(p in d for p in ("about-us", "contact-us", "privacy", "terms", "dmca", "editorial")):
                errors.append(f"R3 cross-language content link: {u} -> {d}")

    # R4: every guide has >=1 inlink from a tool page and >=2 from other guides
    from app.link_map import TOOL_GUIDES, RELATED_GUIDES
    guides = [u for u in urls if "/blog/" in u]
    for g in guides:
        main_in = {s for s, d, a, r in links if d == g and r == "main" and s != g}
        from_tools = [s for s in main_in if "/blog" not in s]
        from_guides = [s for s in main_in if "/blog/" in s]
        if not from_tools:
            errors.append(f"R4 guide without tool-page link: {g}")
        if len(from_guides) < 2:
            errors.append(f"R4 guide with <2 guide links: {g} ({len(from_guides)})")
    for slug_list in list(TOOL_GUIDES.values()) + list(RELATED_GUIDES.values()):
        for slug in slug_list:
            if f"{B}/blog/{slug}" not in urls:
                errors.append(f"link_map points to missing guide: {slug}")

    # R8: under 100 links per page, depth <= 2, no orphans
    for u in urls:
        if len(out[u]) >= 100:
            errors.append(f"R8 {len(out[u])} links on {u}")
    depth, queue = {f"{B}/": 0}, [f"{B}/"]
    while queue:
        c = queue.pop(0)
        for d, _, _ in out[c]:
            if d in urls and d not in depth:
                depth[d] = depth[c] + 1
                queue.append(d)
    for u in urls:
        if u not in depth:
            errors.append(f"orphan / unreachable: {u}")
        elif depth[u] > 2:
            errors.append(f"depth {depth[u]}: {u}")
        if not inl[u]:
            errors.append(f"no inlinks: {u}")

    print(f"pages {len(urls)} | internal links {len(links)} | avg/page {len(links) / len(urls):.0f} | "
          f"max/page {max(len(v) for v in out.values())} | max depth {max(depth.values())}")
    for e in sorted(set(errors)):
        print("FAIL", e)
    print("OK: all internal linking rules pass" if not errors else f"{len(set(errors))} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
