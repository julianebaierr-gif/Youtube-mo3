"""Draw the explanatory header images for the blog guides (1536 x 864 JPEG).

Every number drawn here is either simple arithmetic (bitrate x time,
pixel counts) or a fact stated in the matching guide. Run from yt4mp3/:
    python scripts/make_blog_images.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1536, 864
OUT = os.path.join("static", "blog")
FONT_DIR = "C:/Windows/Fonts"
BG = (248, 250, 252)
INK = (15, 23, 42)
MUTED = (100, 116, 139)
LINE = (226, 232, 240)
ROSE = (225, 29, 72)
BLUE = (37, 99, 235)
GREEN = (5, 150, 105)
AMBER = (217, 119, 6)


def font(size, bold=False):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def canvas(title, subtitle):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((80, 60), title, font=font(58, True), fill=INK)
    d.text((80, 140), subtitle, font=font(30), fill=MUTED)
    d.text((W - 80, H - 50), "yt4mp3.com", font=font(24, True), fill=MUTED, anchor="rs")
    return im, d


def box(d, xy, fill=(255, 255, 255), outline=LINE, r=18, width=2):
    d.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def save(im, name):
    path = os.path.join(OUT, name)
    im.save(path, "JPEG", quality=86, optimize=True, progressive=True)
    print("wrote", path, os.path.getsize(path) // 1024, "KB")


def mp3_bitrate():
    im, d = canvas("How big is one hour of MP3 audio?",
                   "File size = bitrate x time. The same for every MP3 file, from any source.")
    rows = [(320, ROSE), (256, ROSE), (192, BLUE), (128, BLUE), (64, MUTED)]
    x0, y0, bar_max = 330, 250, 900
    for i, (kbps, col) in enumerate(rows):
        mb = kbps * 3600 / 8 / 1000
        y = y0 + i * 105
        d.text((x0 - 30, y + 30), f"{kbps} kbps", font=font(36, True), fill=INK, anchor="rm")
        w = int(bar_max * kbps / 320)
        d.rounded_rectangle((x0, y, x0 + w, y + 62), radius=12, fill=col)
        d.text((x0 + w + 24, y + 30), f"{mb:.0f} MB", font=font(36, True), fill=INK, anchor="lm")
    d.text((80, H - 60), "320 / 256 kbps: music     128 kbps: lectures, podcasts     64 kbps: voice only",
           font=font(26), fill=MUTED, anchor="ls")
    save(im, "mp3-bitrate-explained-128-192-256-320-kbps.jpg")


def resolution():
    im, d = canvas("Video resolutions drawn to scale",
                   "Each frame is shown at its real size relative to 4K. More pixels means bigger files.")
    scale = 0.255
    ox, oy = 80, 215
    items = [("4K  3840 x 2160  (8.3 million pixels)", 3840, 2160, (203, 213, 225)),
             ("1440p  2560 x 1440  (3.7 million)", 2560, 1440, (191, 219, 254)),
             ("1080p  1920 x 1080  (2.1 million)", 1920, 1080, (147, 197, 253)),
             ("720p  1280 x 720  (0.9 million)", 1280, 720, (96, 165, 250)),
             ("480p  854 x 480  (0.4 million)", 854, 480, (37, 99, 235))]
    for label, w, h, col in items:
        rw, rh = int(w * scale), int(h * scale)
        d.rectangle((ox, oy + 600 - rh, ox + rw, oy + 600), fill=col, outline=(255, 255, 255), width=3)
    # labels on the right
    lx, ly = ox + int(3840 * scale) + 50, oy + 40
    for i, (label, w, h, col) in enumerate(items):
        d.rounded_rectangle((lx, ly + i * 92, lx + 34, ly + i * 92 + 34), radius=6, fill=col)
        name, rest = label.split("  ", 1)
        d.text((lx + 50, ly + i * 92 - 4), name, font=font(32, True), fill=INK)
        d.text((lx + 50, ly + i * 92 + 36), rest, font=font(22), fill=MUTED)
    save(im, "video-resolution-guide-360p-to-4k-file-size-and-quality.jpg")


def formats():
    im, d = canvas("MP4, WebM, MKV, M4A and MP3 at a glance",
                   "A container holds the streams. The codec inside decides where the file plays.")
    cols = [("Format", 80), ("What is inside", 330), ("Plays well on", 880)]
    y = 230
    for name, x in cols:
        d.text((x, y), name, font=font(28, True), fill=MUTED)
    rows = [("MP4", "H.264 video + AAC audio", "Phones, computers, TVs, video editors", BLUE),
            ("WebM", "VP9 or AV1 video + Opus audio", "Browsers, Android; fewer TVs and editors", AMBER),
            ("MKV", "Almost any video and audio codec", "VLC and many PCs; not iPhone Photos", AMBER),
            ("M4A", "AAC audio only", "iPhone, Android, most music players", GREEN),
            ("MP3", "MP3 audio only", "Almost every audio device and car stereo", GREEN)]
    for i, (fmt, inside, plays, col) in enumerate(rows):
        yy = 290 + i * 104
        box(d, (70, yy, W - 70, yy + 88))
        d.rounded_rectangle((90, yy + 18, 230, yy + 70), radius=10, fill=col)
        d.text((160, yy + 44), fmt, font=font(30, True), fill=(255, 255, 255), anchor="mm")
        d.text((330, yy + 44), inside, font=font(28), fill=INK, anchor="lm")
        d.text((880, yy + 44), plays, font=font(28), fill=INK, anchor="lm")
    save(im, "mp4-vs-webm-mkv-m4a-mp3-format-guide.jpg")


def copyright_flow():
    im, d = canvas("Can I save this YouTube video?",
                   "A quick check before you download anything. When in doubt, stream it instead.")
    qs = [("Is it your own upload?", "Yes: save it"),
          ("Does its Creative Commons licence allow copying?", "Yes: save it and credit the creator"),
          ("Is it in the public domain?", "Yes: save it"),
          ("Did YouTube or the rights holder give you permission?", "Yes: save it within that permission")]
    for i, (q, a) in enumerate(qs):
        y = 230 + i * 120
        box(d, (80, y, 960, y + 92))
        d.text((110, y + 46), q, font=font(29, True), fill=INK, anchor="lm")
        d.line((960, y + 46, 1010, y + 46), fill=GREEN, width=5)
        box(d, (1010, y + 8, W - 80, y + 84), fill=(236, 253, 245), outline=(167, 243, 208))
        d.text((1030, y + 46), a, font=font(24, True), fill=GREEN, anchor="lm")
        if i < len(qs) - 1:
            d.text((140, y + 106), "No", font=font(22, True), fill=MUTED, anchor="lm")
            d.line((120, y + 92, 120, y + 120), fill=MUTED, width=4)
    y = 230 + 4 * 120
    box(d, (80, y, 960, y + 80), fill=(255, 241, 242), outline=(254, 205, 211))
    d.text((110, y + 40), "None of these: do not download it, watch it on YouTube", font=font(29, True),
           fill=ROSE, anchor="lm")
    d.line((120, y - 28, 120, y), fill=MUTED, width=4)
    save(im, "youtube-copyright-fair-use-creative-commons-guide.jpg")


def attribution():
    im, d = canvas("Crediting Creative Commons music: the TASL rule",
                   "Title, Author, Source, Licence. Keep this note with every track you reuse.")
    parts = [("T", "Title", '"Morning Walk"', ROSE), ("A", "Author", "by Example Artist", BLUE),
             ("S", "Source", "youtube.com/watch?v=...", AMBER), ("L", "Licence", "CC BY 4.0", GREEN)]
    for i, (letter, name, ex, col) in enumerate(parts):
        x = 80 + i * 352
        box(d, (x, 240, x + 330, 520))
        d.ellipse((x + 30, 270, x + 120, 360), fill=col)
        d.text((x + 75, 315), letter, font=font(52, True), fill=(255, 255, 255), anchor="mm")
        d.text((x + 30, 390), name, font=font(36, True), fill=INK)
        d.text((x + 30, 450), ex, font=font(24), fill=MUTED)
    box(d, (80, 580, W - 80, 720), fill=(255, 255, 255))
    d.text((110, 612), "Example credit line", font=font(24, True), fill=MUTED)
    d.text((110, 660), '"Morning Walk" by Example Artist (youtube.com/watch?v=...), licensed under CC BY 4.0',
           font=font(30), fill=INK)
    save(im, "find-creative-commons-and-royalty-free-music-on-youtube.jpg")


def backup():
    im, d = canvas("The 3-2-1 rule for an offline archive",
                   "3 copies of every file, on 2 different kinds of storage, 1 of them kept somewhere else.")
    cards = [("3", "copies", "The original plus two backups", ROSE),
             ("2", "kinds of storage", "e.g. laptop + external drive", BLUE),
             ("1", "copy elsewhere", "Private cloud or a drive off-site", GREEN)]
    for i, (num, label, desc, col) in enumerate(cards):
        x = 80 + i * 470
        box(d, (x, 240, x + 440, 560))
        d.text((x + 40, 250), num, font=font(150, True), fill=col)
        d.text((x + 40, 440), label, font=font(36, True), fill=INK)
        d.text((x + 40, 495), desc, font=font(23), fill=MUTED)
    box(d, (80, 600, W - 80, 760), fill=(255, 255, 255))
    d.text((110, 625), "Example folder layout", font=font(24, True), fill=MUTED)
    d.text((110, 670), "Lectures / 2026-10-02 Intro to Statistics.mp4      Podcasts / 2026-11 Episode 12.mp3",
           font=font(28), fill=INK)
    d.text((110, 712), "sources.txt  (link, date saved, licence or permission)", font=font(28), fill=INK)
    save(im, "archive-your-own-youtube-uploads-and-lectures-offline.jpg")


# ---------------------------------------------------------------- screenshots
# Real screenshots of the converter (taken with a Creative Commons film,
# Big Buck Bunny by the Blender Foundation). Pass the folder that holds
# desk_mp3.jpg, desk_mp4.jpg, mob_mp3.jpg and mob_shorts.jpg:
#     python scripts/make_blog_images.py --shots <folder>

def shadowed_paste(im, shot, xy, radius=22):
    from PIL import ImageFilter
    x, y = xy
    w, h = shot.size
    shadow = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((30, 36, w + 30, h + 36), radius=radius, fill=(15, 23, 42, 60))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    im.paste(shadow, (x - 30, y - 30), shadow)
    mask = Image.new("L", shot.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), radius=radius, fill=255)
    im.paste(shot, (x, y), mask)
    ImageDraw.Draw(im).rounded_rectangle((x, y, x + w, y + h), radius=radius, outline=LINE, width=2)


def desktop_shot(src, name, title, subtitle):
    im, d = canvas(title, subtitle)
    shot = Image.open(src).convert("RGB").crop((0, 0, 1206, 700))
    shot = shot.resize((int(1206 * 0.86), int(700 * 0.86)), Image.LANCZOS)
    shadowed_paste(im, shot, ((W - shot.width) // 2, 215))
    save(im, name)


def phone_shot(src, name, title, subtitle, bullets):
    im, d = canvas(title, subtitle)
    shot = Image.open(src).convert("RGB").crop((0, 0, 469, 940))
    shot = shot.resize((int(469 * 0.66), int(940 * 0.66)), Image.LANCZOS)
    shadowed_paste(im, shot, (110, 215), radius=30)
    x = 110 + shot.width + 110
    for i, (head, body) in enumerate(bullets):
        y = 250 + i * 140
        d.ellipse((x, y + 6, x + 22, y + 28), fill=ROSE)
        d.text((x + 44, y), head, font=font(34, True), fill=INK)
        d.text((x + 44, y + 50), body, font=font(26), fill=MUTED)
    save(im, name)


def screenshots(folder):
    j = lambda n: os.path.join(folder, n)
    desktop_shot(j("desk_mp3.jpg"), "youtube-to-mp3-converter-free-guide.jpg",
                 "Converting YouTube audio to MP3",
                 "Real screenshot: a Creative Commons film ready to save as 320, 256 or 128 kbps MP3.")
    desktop_shot(j("desk_mp4.jpg"), "youtube-to-mp4-converter-free-guide.jpg",
                 "Saving a YouTube video as MP4",
                 "Real screenshot: the menu lists only the resolutions the video was uploaded in.")
    phone_shot(j("mob_mp3.jpg"), "youtube-to-mp3-on-iphone-and-android-guide.jpg",
               "YouTube to MP3 on a phone",
               "Real screenshot on a 375-pixel-wide phone screen. No app needed.",
               [("1. Copy the link", "Share > Copy link in the YouTube app"),
                ("2. Paste and convert", "In Safari or Chrome, on this site"),
                ("3. Pick the MP3 quality", "320, 256 or 128 kbps"),
                ("4. Find the file", "iPhone: Files > Downloads. Android: Downloads")])
    phone_shot(j("mob_shorts.jpg"), "save-youtube-shorts-offline-formats-and-best-practices.jpg",
               "Saving a YouTube Short",
               "Real screenshot of the Shorts downloader on a phone.",
               [("Vertical MP4", "Keeps the 9:16 shape, up to 1080p"),
                ("Or just the sound", "MP3 at 320, 256 or 128 kbps"),
                ("Nothing added", "No logo or watermark from us"),
                ("Ask first", "Save your own Shorts or ones you may keep")])


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    mp3_bitrate()
    resolution()
    formats()
    copyright_flow()
    attribution()
    backup()
    import sys
    if "--shots" in sys.argv:
        screenshots(sys.argv[sys.argv.index("--shots") + 1])
