"""Build the article, features and FAQ of the 4 converter pages for one locale
from a plain text dictionary (scripts/locale_text/<lang>.py).

Every page uses the same honest structure as the English pages: only facts we
checked (Dec 2026 test files), simple arithmetic for sizes, no claims about
other sites. Run from yt4mp3/:
    python scripts/locale_pages.py es fr de ...   (or "all")
"""
import importlib.util
import os
import pprint
import sys

sys.path.insert(0, ".")
HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = "es pt fr de it ru tr id vi hi ar ja ko my".split()
PAGE_KEYS = ["home", "youtube-to-mp3", "youtube-to-mp4", "youtube-shorts-downloader"]
BLOG = "https://www.yt4mp3.com/blog/"

FEATURE_ICONS = {
    "home": ["fa-solid fa-bolt", "fa-solid fa-music", "fa-solid fa-film", "fa-solid fa-shield-halved",
             "fa-solid fa-mobile-screen", "fa-solid fa-gauge-high"],
    "youtube-to-mp3": ["fa-solid fa-music", "fa-solid fa-tags", "fa-solid fa-bolt", "fa-solid fa-image",
                       "fa-solid fa-car", "fa-solid fa-shield-halved"],
    "youtube-to-mp4": ["fa-solid fa-video", "fa-solid fa-gauge-high", "fa-solid fa-volume-high", "fa-solid fa-tv",
                       "fa-solid fa-forward-fast", "fa-solid fa-shield-halved"],
    "youtube-shorts-downloader": ["fa-solid fa-wand-magic-sparkles", "fa-solid fa-mobile-screen", "fa-solid fa-music",
                                  "fa-solid fa-shield-halved", "fa-solid fa-apple-whole", "fa-solid fa-bolt"],
}


def load_text(lang):
    spec = importlib.util.spec_from_file_location(f"lt_{lang}", os.path.join(HERE, "locale_text", f"{lang}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Builder:
    def __init__(self, lang, T):
        self.lang, self.T = lang, T

    def url(self, page):
        return f"https://www.yt4mp3.com/{self.lang}/" + ("" if page == "home" else page)

    def links(self, s):
        T = self.T
        rep = {
            "{mp3}": f'<a href="{self.url("youtube-to-mp3")}">{T["L_mp3"]}</a>',
            "{mp4}": f'<a href="{self.url("youtube-to-mp4")}">{T["L_mp4"]}</a>',
            "{shorts}": f'<a href="{self.url("youtube-shorts-downloader")}">{T["L_shorts"]}</a>',
            "{privacy}": f'<a href="/privacy-policy">{T["L_privacy"]}</a>',
            "{b_bitrate}": f'<a href="{BLOG}mp3-bitrate-explained-128-192-256-320-kbps">{T["B_bitrate"]}</a>',
            "{b_res}": f'<a href="{BLOG}video-resolution-guide-360p-to-4k-file-size-and-quality">{T["B_res"]}</a>',
            "{b_copy}": f'<a href="{BLOG}youtube-copyright-fair-use-creative-commons-guide">{T["B_copy"]}</a>',
            "{b_shorts}": f'<a href="{BLOG}save-youtube-shorts-offline-formats-and-best-practices">{T["B_shorts"]}</a>',
        }
        for k, v in rep.items():
            s = s.replace(k, v)
        assert "{" not in s, s
        return s

    # -- small HTML helpers
    def p(self, key):
        return f"<p>{self.links(self.T[key])}</p>\n"

    def h2(self, anchor, key):
        return f'\n<h2 id="{anchor}">{self.T[key]}</h2>\n'

    def ul(self, keys, ordered=False):
        tag = "ol" if ordered else "ul"
        cls = "list-decimal" if ordered else "list-disc"
        out = f'<{tag} class="space-y-2.5 my-4 pl-6 {cls} text-gray-700">\n'
        for k in keys:
            out += f'  <li><strong>{self.T[k + "_t"]}:</strong> {self.links(self.T[k])}</li>\n'
        return out + f"</{tag}>\n"

    def table(self, head_keys, rows):
        out = '<div style="overflow-x: auto; margin: 24px 0;">\n<table>\n<thead>\n<tr>'
        out += "".join(f"<th>{self.T[k]}</th>" for k in head_keys) + "</tr>\n</thead>\n<tbody>\n"
        for row in rows:
            cells = [self.T.get(c[1:], c) if isinstance(c, str) and c.startswith("@") else c for c in row]
            out += "<tr><td><strong>" + str(cells[0]) + "</strong></td>" + "".join(f"<td>{c}</td>" for c in cells[1:]) + "</tr>\n"
        return out + "</tbody>\n</table>\n</div>\n"

    def toc(self, color, items):
        out = ('<div class="toc-box mb-8 p-6 bg-gray-50 border border-gray-200 rounded-2xl">\n'
               f'<p class="text-xs font-bold uppercase tracking-wider text-gray-500 mb-3"><i class="fa-solid fa-list-ul mr-2 text-{color}-600"></i>{self.T["toc"]}</p>\n'
               '<ul class="space-y-1.5 text-xs sm:text-sm text-gray-700">\n')
        for i, (a, k) in enumerate(items, 1):
            out += f'  <li><a href="#{a}" class="hover:text-{color}-600 transition-colors">{i}. {self.T[k]}</a></li>\n'
        return out + "</ul>\n</div>\n"

    def trouble(self, anchor, keys):
        return self.h2(anchor, "H_trouble") + self.p("tr_intro") + self.ul(keys)

    def copyright(self, anchor):
        return self.h2(anchor, "H_copy") + self.p("cp_tos") + self.p("cp_safe")

    # -- pages
    def home(self):
        T = self
        toc = [("media-format-comparison", "hm_h_fmt"), ("cross-platform-conversion-process", "hm_h_steps"),
               ("bitrate-and-resolution-specs", "hm_h_spec"), ("troubleshooting-common-issues", "H_trouble"),
               ("safe-browsing-fair-use", "hm_h_priv")]
        out = self.toc("rose", toc)
        out += T.h2("media-format-comparison", "hm_h_fmt") + T.p("hm_fmt1")
        out += T.table(["th_fmt", "th_cont", "th_size5", "th_good"], [
            ["MP3, 320 kbps", "@c_audio", "≈ 12 MB", "@g_320"],
            ["MP3, 256 kbps", "@c_audio", "≈ 9.6 MB", "@g_256"],
            ["MP3, 128 kbps", "@c_audio", "≈ 4.8 MB", "@g_128"],
            ["MP4, 720p", "@c_h264", "≈ 40–100 MB", "@g_720"],
            ["MP4, 1080p", "@c_h264", "≈ 75–225 MB", "@g_1080"],
            ["MP4, 4K", "@c_video", "≈ 450–900 MB", "@g_4k"],
        ])
        out += T.p("hm_fmt2")
        out += T.h2("cross-platform-conversion-process", "hm_h_steps") + T.p("hm_steps") + T.ul(["hm_desk", "hm_and", "hm_ios"]) + T.p("hm_server")
        out += T.h2("bitrate-and-resolution-specs", "hm_h_spec") + T.p("hm_spec") + T.ul(["hm_b320", "hm_b256", "hm_b128"])
        out += T.p("hm_nodetail") + T.ul(["hm_r720", "hm_r1080", "hm_r4k"])
        out += T.trouble("troubleshooting-common-issues", ["tr_public", "tr_link", "tr_big", "tr_nodl"]) + T.p("tr_report")
        out += T.h2("safe-browsing-fair-use", "hm_h_priv") + T.p("hm_priv1") + T.p("hm_priv2")
        return out

    def mp3(self):
        T = self
        toc = [("audio-codec-dynamics", "m3_h_how"), ("bitrate-frequency-matrix", "m3_h_rates"),
               ("step-by-step-mp3-guide", "m3_h_steps"), ("automated-id3-metadata", "m3_h_tags"),
               ("what-we-tested-mp3", "m3_h_test"), ("hardware-player-transfer", "m3_h_car"),
               ("troubleshooting-audio-issues", "H_trouble"), ("legal-fair-use-audio", "H_copy")]
        out = self.toc("rose", toc)
        out += T.h2("audio-codec-dynamics", "m3_h_how") + T.p("m3_how1") + T.p("m3_how2")
        out += T.h2("bitrate-frequency-matrix", "m3_h_rates") + T.p("m3_rates")
        out += T.table(["th_rate", "th_min", "th_song", "th_hour", "th_use"], [
            ["320 kbps", "2.4 MB", "9.6 MB", "144 MB", "@u320"],
            ["256 kbps", "1.9 MB", "7.7 MB", "115 MB", "@u256"],
            ["192 kbps", "1.4 MB", "5.8 MB", "86 MB", "@u192"],
            ["128 kbps", "0.96 MB", "3.8 MB", "58 MB", "@u128"],
            ["64 kbps", "0.48 MB", "1.9 MB", "29 MB", "@u64"],
        ])
        out += T.p("m3_offer")
        out += T.h2("step-by-step-mp3-guide", "m3_h_steps") + T.p("st_intro")
        out += T.ul(["st_copy", "st_paste", "m3_choose", "st_conv", "st_dl"], ordered=True) + T.p("st_ios")
        out += T.h2("automated-id3-metadata", "m3_h_tags") + T.p("m3_tags1") + T.p("m3_tags2")
        out += T.h2("what-we-tested-mp3", "m3_h_test") + T.p("m3_test") + T.ul(["k_tags", "k_art", "k_enc", "k_vol", "k_speed"])
        out += T.h2("hardware-player-transfer", "m3_h_car") + T.p("m3_car")
        out += T.trouble("troubleshooting-audio-issues", ["tr_live", "tr_private", "tr_age", "tr_link", "tr_retry"])
        out += T.copyright("legal-fair-use-audio")
        return out

    def mp4(self):
        T = self
        toc = [("video-resolution-codec-matrix", "m4_h_res"), ("step-by-step-mp4-guide", "m4_h_steps"),
               ("what-we-tested-mp4", "m4_h_test"), ("preserving-60fps-fluidity", "m4_h_fps"),
               ("mp4-container-universality", "m4_h_why"), ("troubleshooting-video-downloads", "H_trouble"),
               ("copyright-fair-use-video", "H_copy")]
        out = self.toc("blue", toc)
        out += T.h2("video-resolution-codec-matrix", "m4_h_res") + T.p("m4_res")
        out += T.table(["th_res", "th_px", "th_size10", "th_good"], [
            ["4K (2160p)", "3840 x 2160", "≈ 0.9–1.8 GB", "@v4k"],
            ["1440p", "2560 x 1440", "≈ 500–900 MB", "@v1440"],
            ["1080p", "1920 x 1080", "≈ 150–450 MB", "@v1080"],
            ["720p", "1280 x 720", "≈ 80–200 MB", "@v720"],
            ["480p", "854 x 480", "≈ 40–100 MB", "@v480"],
        ])
        out += T.p("m4_res2")
        out += T.h2("step-by-step-mp4-guide", "m4_h_steps") + T.p("st_intro")
        out += T.ul(["st_copy", "st_paste", "m4_choose", "st_conv", "st_dl"], ordered=True) + T.p("st_ios")
        out += T.h2("what-we-tested-mp4", "m4_h_test") + T.p("m4_test")
        out += T.ul(["v_video", "v_audio", "v_moov", "v_size", "v_speed"]) + T.p("m4_caveat")
        out += T.h2("preserving-60fps-fluidity", "m4_h_fps") + T.p("m4_fps")
        out += T.h2("mp4-container-universality", "m4_h_why") + T.p("m4_why")
        out += T.trouble("troubleshooting-video-downloads", ["tr_nosound", "tr_lower", "tr_big", "tr_oldtv"])
        out += T.copyright("copyright-fair-use-video")
        return out

    def shorts(self):
        T = self
        toc = [("rise-of-short-form-video", "sh_h_what"), ("vertical-video-standards", "sh_h_vert"),
               ("shorts-vs-widescreen-matrix", "sh_h_cmp"), ("step-by-step-shorts-guide", "sh_h_steps"),
               ("converting-viral-audio-hooks", "sh_h_audio"), ("cross-platform-shorts-saving", "sh_h_where"),
               ("diagnosing-shorts-issues", "H_trouble"), ("intellectual-property-shorts", "H_copy")]
        out = self.toc("amber", toc)
        out += T.h2("rise-of-short-form-video", "sh_h_what") + T.p("sh_what1") + T.p("sh_what2")
        out += T.h2("vertical-video-standards", "sh_h_vert") + T.p("sh_vert")
        out += T.h2("shorts-vs-widescreen-matrix", "sh_h_cmp") + T.p("sh_cmp")
        out += T.table(["th_prop", "th_short", "th_regular"], [
            ["@pr_shape", "9:16", "16:9"],
            ["@pr_fhd", "1080 x 1920", "1920 x 1080"],
            ["@pr_len", "@pr_len_s", "@pr_len_r"],
            ["@pr_size", "≈ 5–35 MB", "@pr_size_r"],
            ["@pr_fps", "30 / 60 fps", "24 / 25 / 30 / 60 fps"],
            ["@pr_audio", "MP3 320 / 256 / 128 kbps", "MP3 320 / 256 / 128 kbps"],
        ])
        out += T.p("sh_cmp2")
        out += T.h2("step-by-step-shorts-guide", "sh_h_steps")
        out += T.ul(["sh_s1", "sh_s2", "sh_s3", "sh_s4", "sh_s5"], ordered=True) + T.p("sh_nologo")
        out += T.h2("converting-viral-audio-hooks", "sh_h_audio") + T.p("sh_audio1") + T.p("sh_audio2")
        out += T.h2("cross-platform-shorts-saving", "sh_h_where") + T.ul(["sh_w_ios", "sh_w_and", "sh_w_pc"])
        out += T.trouble("diagnosing-shorts-issues", ["tr_shortlink", "tr_private", "tr_nodl", "tr_retry"])
        out += T.copyright("intellectual-property-shorts")
        return out


def build(lang):
    text = load_text(lang)
    T = text.T
    b = Builder(lang, T)
    arts = {"home": b.home(), "youtube-to-mp3": b.mp3(), "youtube-to-mp4": b.mp4(), "youtube-shorts-downloader": b.shorts()}
    mod = importlib.import_module(f"app.locales.{lang}")
    for k in PAGE_KEYS:
        page = mod.PAGES[k]
        page["article_html"] = arts[k]
        feats = text.FEATURES[k]
        assert len(feats) == 6, (lang, k)
        page["features"] = [{"desc": d, "icon": FEATURE_ICONS[k][i], "title": t} for i, (t, d) in enumerate(feats)]
        page["faq"] = [{"q": q, "a": a} for q, a in text.FAQ[k]]
        for fld, val in getattr(text, "FIELDS", {}).get(k, {}).items():
            page[fld] = val
        assert "—" not in page["article_html"]
    out = "# -*- coding: utf-8 -*-\n\n" + "\n\n".join(
        f"{n} = " + pprint.pformat(getattr(mod, n), width=120) for n in ["KEYWORDS_RESEARCH", "PAGES", "UI"]) + "\n"
    open(f"app/locales/{lang}.py", "w", encoding="utf-8", newline="\n").write(out)
    print("built", lang)


if __name__ == "__main__":
    langs = LANGS if sys.argv[1:] == ["all"] else sys.argv[1:]
    for lg in langs:
        build(lg)
