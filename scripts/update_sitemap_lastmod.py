"""Set every <lastmod> in public/sitemap.xml to the REAL date its page file last changed.

Google ignores lastmod once it sees a site bump every URL to "today" without real
content changes. This script reads the last commit date in which each page's visible
text really changed, so lastmod only moves on real content updates.

Usage:  python scripts/update_sitemap_lastmod.py      (run after committing page edits)
"""
import difflib
import html
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITEMAP = ROOT / "public" / "sitemap.xml"
LANGS = "ar|de|es|fr|hi|id|it|ja|ko|pt|ru|tr|vi|my"
LEGAL = {"contact-us", "terms-of-service", "privacy-policy", "about-us", "dmca-policy", "editorial-policy"}


def url_to_file(url: str) -> Path | None:
    path = re.sub(r"^https://www\.yt4mp3\.com", "", url)
    pages = ROOT / "public" / "pages"
    if path == "/":
        return pages / "en" / "index.html"
    if path == "/blog":
        return pages / "en" / "blog.html"
    m = re.fullmatch(r"/blog/([a-z0-9-]+)", path)
    if m:
        return pages / "en" / "blog" / f"{m.group(1)}.html"
    m = re.fullmatch(r"/([a-z0-9-]+)", path)
    if m:
        name = m.group(1)
        return pages / ("legal" if name in LEGAL else "en") / f"{name}.html"
    m = re.fullmatch(rf"/({LANGS})/", path)
    if m:
        return pages / m.group(1) / "index.html"
    m = re.fullmatch(rf"/({LANGS})/blog/", path)
    if m:
        return pages / m.group(1) / "blog.html"
    m = re.fullmatch(rf"/({LANGS})/blog/([a-z0-9-]+)", path)
    if m:
        return pages / m.group(1) / "blog" / f"{m.group(2)}.html"
    m = re.fullmatch(rf"/({LANGS})/([a-z0-9-]+)", path)
    if m:
        return pages / m.group(1) / f"{m.group(2)}.html"
    return None


THRESHOLD = 0.97  # visible-text similarity below this = a real content update


def _visible_text(src: str) -> list[str]:
    src = re.sub(r"(?s)<script.*?</script>|<style.*?</style>|<head.*?</head>", "", src)
    return html.unescape(re.sub(r"<[^>]+>", " ", src)).split()


def git_date(f: Path) -> str | None:
    """Date of the last commit that meaningfully changed the page's VISIBLE text.

    Commits that only touched schema, CSS, scripts, links or a few words are ignored,
    so lastmod reflects real content updates (Google's guidance for lastmod).
    """
    rel = str(f.relative_to(ROOT)).replace("\\", "/")
    log = subprocess.run(["git", "log", "--format=%H %cs", "--", rel], cwd=ROOT,
                         capture_output=True, text=True, encoding="utf-8").stdout.splitlines()
    commits = [line.split() for line in log if line.strip()][::-1]  # oldest first
    if not commits:
        return None
    last_real, prev = commits[0][1], None
    for sha, day in commits:
        cur = _visible_text(subprocess.run(["git", "show", f"{sha}:{rel}"], cwd=ROOT,
                                           capture_output=True, text=True, encoding="utf-8").stdout)
        if prev is not None and difflib.SequenceMatcher(None, prev, cur, autojunk=False).ratio() < THRESHOLD:
            last_real = day
        prev = cur
    return last_real


def main() -> None:
    xml = SITEMAP.read_text(encoding="utf-8")
    missing, changed = [], 0

    def repl(block: re.Match) -> str:
        nonlocal changed
        b = block.group(0)
        loc = re.search(r"<loc>([^<]+)</loc>", b).group(1).strip()
        f = url_to_file(loc)
        if not f or not f.exists():
            missing.append(loc)
            return b
        d = git_date(f)
        if not d:
            return b
        nb = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{d}</lastmod>", b)
        changed += nb != b
        return nb

    xml = re.sub(r"(?s)<url>.*?</url>", repl, xml)
    SITEMAP.write_text(xml, encoding="utf-8", newline="\n")
    print(f"lastmod updated for {changed} URLs")
    if missing:
        print("WARNING - sitemap URLs with no page file:", *missing, sep="\n  ")


if __name__ == "__main__":
    main()
