# -*- coding: utf-8 -*-
"""
Internal linking map (see INTERNAL-LINKING.md).

TOOL_GUIDES:    which English guides each English tool page links to ("Related guides").
RELATED_GUIDES: which guides each guide links to at the end ("Related guides").
GUIDE_TOOL:     the tool page each guide belongs to (cluster owner).
Every guide gets at least one link from a tool page and at least two from other guides.
"""

MP3_GUIDE = "youtube-to-mp3-converter-free-guide"
MP4_GUIDE = "youtube-to-mp4-converter-free-guide"
PHONE = "youtube-to-mp3-on-iphone-and-android-guide"
BITRATE = "mp3-bitrate-explained-128-192-256-320-kbps"
FORMATS = "mp4-vs-webm-mkv-m4a-mp3-format-guide"
COPYRIGHT = "youtube-copyright-fair-use-creative-commons-guide"
CC_MUSIC = "find-creative-commons-and-royalty-free-music-on-youtube"
SHORTS = "save-youtube-shorts-offline-formats-and-best-practices"
RESOLUTION = "video-resolution-guide-360p-to-4k-file-size-and-quality"
ARCHIVE = "archive-your-own-youtube-uploads-and-lectures-offline"

TOOL_GUIDES = {
    "home": [MP3_GUIDE, MP4_GUIDE, FORMATS, COPYRIGHT],
    "youtube-to-mp3": [MP3_GUIDE, BITRATE, PHONE, CC_MUSIC],
    "youtube-to-mp4": [MP4_GUIDE, RESOLUTION, FORMATS, ARCHIVE],
    "youtube-shorts-downloader": [SHORTS, RESOLUTION, PHONE, COPYRIGHT],
}

RELATED_GUIDES = {
    MP3_GUIDE: [BITRATE, PHONE, CC_MUSIC],
    MP4_GUIDE: [RESOLUTION, FORMATS, ARCHIVE],
    BITRATE: [MP3_GUIDE, FORMATS, PHONE],
    FORMATS: [BITRATE, RESOLUTION, MP4_GUIDE],
    RESOLUTION: [MP4_GUIDE, SHORTS, FORMATS],
    PHONE: [MP3_GUIDE, SHORTS, BITRATE],
    SHORTS: [RESOLUTION, PHONE, COPYRIGHT],
    COPYRIGHT: [CC_MUSIC, ARCHIVE, SHORTS],
    CC_MUSIC: [COPYRIGHT, MP3_GUIDE, ARCHIVE],
    ARCHIVE: [COPYRIGHT, MP4_GUIDE, CC_MUSIC],
}

GUIDE_TOOL = {
    MP3_GUIDE: "youtube-to-mp3", BITRATE: "youtube-to-mp3", PHONE: "youtube-to-mp3", CC_MUSIC: "youtube-to-mp3",
    MP4_GUIDE: "youtube-to-mp4", RESOLUTION: "youtube-to-mp4", FORMATS: "youtube-to-mp4", ARCHIVE: "youtube-to-mp4",
    SHORTS: "youtube-shorts-downloader", COPYRIGHT: "",
}


def _articles():
    from app.articles_data import BLOG_ARTICLES
    return {a["slug"]: a for a in BLOG_ARTICLES}


def guides_for_tool(page_key: str, lang: str):
    """English guides for an English tool page; nothing for other languages (guides are English-only)."""
    if lang != "en":
        return []
    arts = _articles()
    return [{"url": f"/blog/{s}", "title": arts[s]["title"], "excerpt": arts[s].get("excerpt", "")}
            for s in TOOL_GUIDES.get(page_key, []) if s in arts]


def related_for_guide(slug: str):
    arts = _articles()
    return [{"url": f"/blog/{s}", "title": arts[s]["title"], "excerpt": arts[s].get("excerpt", "")}
            for s in RELATED_GUIDES.get(slug, []) if s in arts]
