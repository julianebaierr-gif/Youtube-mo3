# -*- coding: utf-8 -*-
"""
Search-snippet fixes (Dec 2026 audit).

Google cuts meta descriptions at roughly 155-160 Latin characters (fewer for
wide scripts such as Korean or Burmese). The descriptions below replace the
older, longer ones; every other field of a page keeps its original value.
"""

META_DESC_OVERRIDES = {
    "en": {
        "youtube-to-mp3": "Convert YouTube videos and Shorts to MP3 audio up to 320kbps with YT4MP3. Free online converter, no app or sign-up, works on phone and PC.",
        "youtube-to-mp4": "Convert YouTube videos to MP4 in 720p, 1080p or 4K when the source offers it. Free YT4MP3 video downloader with synced audio, no app needed.",
        "youtube-shorts-downloader": "Save YouTube Shorts as 1080p MP4 video or MP3 audio with YT4MP3. Free online Shorts downloader for iPhone, Android and PC, no app or sign-up.",
    },
    "es": {
        "home": "Convierte videos públicos de YouTube a MP3 (hasta 320 kbps) y MP4 (hasta 1080p/4K) gratis. Sin programas ni registro, para Android, iPhone y PC.",
        "youtube-to-mp3": "Convierte videos públicos de YouTube a MP3 de hasta 320 kbps según la fuente. Herramienta online gratis, sin programas, para móvil y PC.",
        "youtube-to-mp4": "Convierte videos públicos de YouTube a MP4 en 720p, 1080p o 4K si la fuente lo ofrece. Gratis, online y sin logotipos añadidos.",
        "youtube-shorts-downloader": "Descarga YouTube Shorts en MP4 1080p o audio MP3 de 320 kbps gratis, sin logotipos añadidos. Descargador online para iPhone, Android y PC.",
    },
    "id": {
        "home": "Konverter YouTube ke MP3 (hingga 320 kbps) dan MP4 (hingga 1080p/4K bila tersedia) online gratis. Cepat, tanpa aplikasi, untuk Android dan iPhone.",
        "youtube-to-mp3": "Ubah video YouTube menjadi MP3 hingga 320 kbps (sesuai sumber) gratis tanpa aplikasi. Audio jernih, hemat kuota, simpan di HP atau laptop.",
        "youtube-to-mp4": "Simpan video YouTube ke MP4 hingga 1080p Full HD dan 4K (bila tersedia) gratis. File bersih tanpa logo tambahan, siap diedit di CapCut.",
        "youtube-shorts-downloader": "Simpan YouTube Shorts ke MP4 hingga 1080p dan MP3 hingga 320 kbps (bila tersedia) gratis. Tanpa logo tambahan, untuk iPhone, Android, dan PC.",
    },
    "fr": {
        "home": "Convertissez des vidéos YouTube publiques en MP3 jusqu'à 320 kbps et MP4 jusqu'à 1080p/4K gratuitement. Sans logiciel ni inscription, mobile et PC.",
        "youtube-to-mp4": "Convertissez des vidéos YouTube publiques en MP4 1080p ou 4K lorsque la source le propose, gratuitement. Fichier propre sans logo ajouté.",
        "youtube-shorts-downloader": "Convertissez des YouTube Shorts en MP4 jusqu'à 1080p et en MP3 jusqu'à 320 kbps gratuitement. Fichier propre sans logo ajouté, mobile et PC.",
    },
    "de": {
        "home": "YouTube-Videos kostenlos in MP3 (bis 320 kbit/s) und MP4 (1080p/4K, sofern verfügbar) umwandeln. Ohne Software, sicher, für Android, iPhone und PC.",
        "youtube-to-mp4": "YouTube-Videos kostenlos als MP4 in 1080p oder 4K speichern, sofern die Quelle es bietet. Saubere Dateien ohne eigene Logos, für PC und Handy.",
        "youtube-shorts-downloader": "YouTube Shorts kostenlos als MP4 bis 1080p oder MP3 mit 320 kbit/s speichern. Saubere Datei ohne zusätzliche Logos, für iPhone, Android und PC.",
    },
    "tr": {
        "home": "YouTube videolarını ücretsiz olarak MP3 (320 kbps) ve MP4 (kaynak sunduğunda 1080p/4K) formatına dönüştürün. Programsız, Android ve iPhone uyumlu.",
        "youtube-to-mp3": "YouTube videolarını kaynağa bağlı olarak 320 kbps'ye kadar MP3'e ücretsiz dönüştürün. Hızlı, temiz ses, programsız, telefon ve araba USB için.",
        "youtube-to-mp4": "YouTube videolarını kaynak sunduğunda 1080p veya 4K MP4 olarak ücretsiz indirin. Logo eklenmeyen temiz dosya, hızlı ve kurguya hazır.",
        "youtube-shorts-downloader": "YouTube Shorts videolarını 1080p MP4 veya 320 kbps MP3 olarak ücretsiz kaydedin. Logo eklenmez; iPhone, Android ve PC uyumlu hızlı araç.",
    },
    "it": {
        "home": "Converti video YouTube in MP3 (fino a 320 kbps) e MP4 (fino a 1080p/4K se disponibile) gratis, senza programmi. Per iPhone, Android e PC.",
        "youtube-to-mp4": "Salva video YouTube in MP4 fino a 1080p o 4K quando la sorgente lo offre, gratis. File puliti senza loghi aggiunti, con audio sincronizzato.",
        "youtube-shorts-downloader": "Salva YouTube Shorts in MP4 fino a 1080p e audio MP3 fino a 320 kbps, gratis. File pulito senza loghi aggiunti, per iPhone, Android e PC.",
    },
    "ru": {
        "youtube-to-mp4": "Сохраняйте открытые видео с YouTube в MP4 до 1080p и 4K, если они есть в источнике. Бесплатно, без добавленных логотипов, со звуком.",
        "youtube-shorts-downloader": "Сохраняйте YouTube Shorts в MP4 до 1080p и MP3 до 320 кбит/с бесплатно. Чистый файл без добавленных логотипов, для телефона и ПК.",
    },
    "vi": {
        "home": "Chuyển video YouTube sang MP3 (tới 320kbps) và MP4 (tới 1080p/4K khi nguồn hỗ trợ) miễn phí, không cần cài ứng dụng, hỗ trợ iPhone và Android.",
        "youtube-to-mp3": "Chuyển âm thanh YouTube sang MP3 tới 320 kbps (khi nguồn hỗ trợ) miễn phí. Âm thanh rõ, không cần cài app, nghe ngoại tuyến trên điện thoại.",
        "youtube-to-mp4": "Chuyển video YouTube sang MP4 1080p hoặc 4K (khi nguồn hỗ trợ) miễn phí. Tệp sạch không chèn logo, âm thanh đồng bộ, xem trên máy tính và TV.",
    },
    "ko": {
        "youtube-to-mp4": "원본이 지원하면 YouTube 영상을 1080p Full HD 및 4K MP4로 무료 변환하세요. 로고를 추가하지 않으며 음성과 영상이 정확히 맞습니다.",
    },
    "ar": {
        "home": "حوّل فيديوهات يوتيوب إلى MP3 حتى 320 كيلوبت وMP4 حتى 1080p/4K عند توفرها في المصدر، مجاناً وبدون برامج. سريع وآمن ومتوافق مع الآيفون والأندرويد.",
        "youtube-to-mp4": "نزّل مقاطع يوتيوب بصيغة MP4 بدقة 1080p أو 4K عند توفرها في المصدر مجاناً. ملف نظيف بدون شعارات مضافة، مع صوت متزامن وجاهز للمونتاج.",
        "youtube-shorts-downloader": "حمّل مقاطع يوتيوب شورتس بصيغة MP4 حتى 1080p أو صوت MP3 حتى 320kbps مجاناً. ملف نظيف بدون شعارات مضافة، للآيفون والأندرويد والكمبيوتر.",
    },
    "hi": {
        "home": "यूट्यूब वीडियो को MP3 (320 kbps तक) और MP4 (स्रोत में हो तो 1080p/4K तक) में मुफ़्त बदलें। बिना ऐप या पंजीकरण, मोबाइल और PC पर।",
        "youtube-to-mp4": "स्रोत में उपलब्ध होने पर यूट्यूब वीडियो को MP4 1080p या 4K में मुफ़्त सेव करें। बिना अतिरिक्त लोगो, साफ़ फ़ाइल और पूरा ऑडियो सिंक।",
        "youtube-shorts-downloader": "यूट्यूब शॉर्ट्स को 1080p MP4 या 320kbps MP3 में मुफ़्त सेव करें। साफ़ फ़ाइल, कोई अतिरिक्त लोगो नहीं, आईफोन, एंड्रॉयड और पीसी के लिए।",
    },
    "my": {
        "home": "YouTube ဗီဒီယိုများကို MP3 (320kbps အထိ) နှင့် MP4 (1080p အထိ) အဖြစ် အခမဲ့ ပြောင်းလဲသိမ်းဆည်းပါ။ ဆော့ဝဲလ်မလိုပါ။",
        "youtube-to-mp3": "YouTube ဗီဒီယိုများကို 320kbps အထိ MP3 အသံဖိုင်အဖြစ် အခမဲ့ ပြောင်းလဲသိမ်းဆည်းပါ။ ဆော့ဝဲလ်မလိုပါ။",
        "youtube-to-mp4": "YouTube ဗီဒီယိုများကို 1080p Full HD နှင့် 4K MP4 အထိ အခမဲ့ ပြောင်းလဲသိမ်းဆည်းပါ။ ဆော့ဝဲလ်မလိုပါ။",
        "youtube-shorts-downloader": "YouTube Shorts ဗီဒီယိုတိုများကို 1080p MP4 သို့မဟုတ် MP3 အဖြစ် အခမဲ့ ပြောင်းလဲသိမ်းဆည်းပါ။",
    },
}


# Titles over 60 characters get cut in search results.
TITLE_OVERRIDES = {
    "it": {
        "youtube-to-mp3": "Convertitore YouTube in MP3 (320 kbps) Gratis | YT4MP3",
        "youtube-to-mp4": "Convertitore YouTube in MP4 (1080p e 4K) Gratis | YT4MP3",
    },
    "vi": {
        "youtube-to-mp4": "Chuyển YouTube sang MP4 (1080p & 4K) Miễn Phí | YT4MP3",
    },
}


def apply_meta_desc_overrides(lang: str, page_key: str, page: dict) -> dict:
    """Return the page dict with a shorter title/meta description when one is defined."""
    desc = META_DESC_OVERRIDES.get(lang, {}).get(page_key)
    title = TITLE_OVERRIDES.get(lang, {}).get(page_key)
    if not desc and not title:
        return page
    patched = dict(page)
    if desc:
        patched["meta_desc"] = desc
    if title:
        patched["title"] = title
    return patched
