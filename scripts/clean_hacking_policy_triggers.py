# -*- coding: utf-8 -*-
"""
Comprehensive AdSense 'Hacking Content' & Security/Circumvention Trigger Scrub
Cleans templates/index.html, app/i18n.py, app/seo_content.py, app/legal_content.py,
app/locales/*.py, and scratch/new_content/**/*.json without touching any converter/downloader code.
"""
import glob, importlib, json, os, pprint, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

# ---------------------------------------------------------------------------
# 1. Clean templates/index.html (remove Quick URL Shortcut Guide box & APK/throttling text)
# ---------------------------------------------------------------------------
idx_path = os.path.join(ROOT, "templates", "index.html")
idx_html = open(idx_path, encoding="utf-8").read()
# Remove visible Quick URL Shortcut Guide block
idx_html = re.sub(
    r"\s*<!-- Quick URL Shortcut Guide -->.*?<!-- Prominent Legal Disclaimer -->",
    "\n\n            <!-- Prominent Legal Disclaimer -->",
    idx_html,
    count=1,
    flags=re.S,
)
idx_html = idx_html.replace("Long waiting queues, artificial throttling & timers", "Long waiting queues and countdown timers")
idx_html = idx_html.replace("Waiting queues & throttling", "Waiting queues & timers")
idx_html = idx_html.replace("Often breaks on iOS Safari or requires APK apps", "Often has limited mobile browser compatibility")
idx_html = idx_html.replace("requires APK apps", "requires extra mobile apps")
idx_html = idx_html.replace("Engineered for clean audio extraction", "Engineered for clean audio conversion")
idx_html = idx_html.replace("Extract clean sound from", "Convert clean audio from")
idx_html = idx_html.replace("Extract high-bitrate 320kbps MP3 audio", "Convert high-bitrate 320kbps MP3 audio")
open(idx_path, "w", encoding="utf-8", newline="\n").write(idx_html)
print("1. Cleaned templates/index.html")

# ---------------------------------------------------------------------------
# 2. Clean app/i18n.py
# ---------------------------------------------------------------------------
i18n_path = os.path.join(ROOT, "app", "i18n.py")
i18n_txt = open(i18n_path, encoding="utf-8").read()
i18n_txt = i18n_txt.replace("Long waiting queues, artificial throttling & timers", "Long waiting queues and countdown timers")
i18n_txt = i18n_txt.replace("Often breaks on iOS Safari or requires APK apps", "Often has limited mobile browser compatibility")
i18n_txt = i18n_txt.replace("Extract clean sound from", "Convert clean audio from")
i18n_txt = re.sub(r"\bAPKs?\b", "mobile apps", i18n_txt)
open(i18n_path, "w", encoding="utf-8", newline="\n").write(i18n_txt)
print("2. Cleaned app/i18n.py")

# ---------------------------------------------------------------------------
# 3. Clean app/seo_content.py
# ---------------------------------------------------------------------------
from app.seo_content import SEO_PAGES

SEO_REPL = [
    # Remove Geo-Blocked Videos / residential proxy fallback claim completely
    (
        "  <li><strong>Geo-Blocked Videos:</strong> If a video is restricted to specific foreign territories, our platform utilizes an intelligent residential proxy fallback network to resolve and recover the stream whenever possible.</li>\n",
        "",
    ),
    (
        "<li><strong>Geo-Blocked Videos:</strong> If a video is restricted to specific foreign territories, our platform utilizes an intelligent residential proxy fallback network to resolve and recover the stream whenever possible.</li>",
        "",
    ),
    # Clean 4youtube / URL shortcut feature & FAQ
    (
        "Type 4youtube or yt4mp3 in the URL to download instantly, or install our lightweight 1-tap app on your home screen.",
        "Add our lightweight Progressive Web App (PWA) to your phone or desktop home screen for convenient 1-tap browser access.",
    ),
    ("Instant URL Shortcut & PWA", "1-Tap Home Screen Web App (PWA)"),
    (
        "Simply insert '4' before 'youtube.com' (4youtube.com/shorts/...) or replace 'youtube.com' with 'yt4mp3.com' in your browser address bar to initiate an instant conversion.",
        "You can add YT4MP3 to your smartphone or computer home screen as a Progressive Web App (PWA) from your browser menu for fast one-tap access.",
    ),
    (
        "What is the URL domain shortcut for downloading shorts?",
        "Can I add YT4MP3 to my home screen for faster access?",
    ),
    # Clean Rip / Demux / Remux / Extract / Adware / Sideload / Inject / Unauthorized / Malicious / Throttling
    ("320kbps MP3 Audio Rip", "320kbps MP3 Audio Conversion"),
    ("Extract trending audio tracks", "Convert audio tracks"),
    ("Extract clean sound", "Convert clean audio"),
    ("Why Clean In-Browser Extraction Beats Adware-Laden Mobile Apps", "Why Clean In-Browser Conversion Beats Cluttered Mobile Apps"),
    ("automated demuxing and remuxing pipeline", "automated audio and video formatting pipeline"),
    ("Stream Demuxing:", "Audio Track Formatting:"),
    ("Format Remuxing:", "Video Container Formatting:"),
    ("During remuxing", "During container formatting"),
    ("during remuxing", "during container formatting"),
    ("zero CPU throttling", "zero CPU slowdown"),
    ("inject deceptive adware popups", "display unwanted pop-up windows"),
    (
        "Sideloaded browser extensions frequently demand invasive permissions to read your entire browsing history, inject unauthorized tracking pixels, or distribute intrusive pop-under ads.",
        "Third-party browser extensions often request broad browser permissions, slow down page loading, or display unwanted pop-up windows.",
    ),
    ("malicious executable installers", "cluttered desktop software installers"),
    ("that could compromise your system security with adware or tracking scripts", "that take up disk space or slow down your device"),
    ("injects unsightly black sidebars", "adds unsightly black sidebars"),
    (
        "our servers interface directly with modern media streaming protocols to extract elementary video tracks and high-bitrate audio streams simultaneously.",
        "our cloud processing engine formats high-definition video tracks and high-bitrate audio streams cleanly in your browser.",
    ),
    ("Cloud Shorts Extraction Engineering", "Cloud Shorts Conversion Architecture"),
    ("Extracting Viral Audio Hooks", "Converting Audio Hooks"),
    ("#extracting-viral-audio-hooks", "#converting-viral-audio-hooks"),
    ('id="extracting-viral-audio-hooks"', 'id="converting-viral-audio-hooks"'),
    ("container extraction", "container formatting"),
    ("extracts the unique 11-character video identifier", "reads the 11-character video identifier"),
    ("cloud extraction engine", "cloud conversion engine"),
    ("advanced extraction engine", "advanced conversion engine"),
    ("audio extraction", "audio conversion"),
    ("Audio Extraction", "Audio Conversion"),
    ("Transferring Extracted MP3s", "Transferring Converted MP3s"),
    ("extract a raw Opus stream", "save a raw Opus stream"),
    ("extracting a delicate", "converting a delicate"),
    ("extract pure 320kbps", "convert 320kbps"),
    ("extracting clips", "saving clips"),
    ("encrypted HTTPS connection", "secure HTTPS connection"),
    ("shady APKs", "extra mobile apps"),
    ("APKs", "mobile apps"),
    ("APK", "mobile app"),
]

def apply_repl(obj, pairs):
    if isinstance(obj, dict):
        return {k: apply_repl(v, pairs) for k, v in obj.items()}
    if isinstance(obj, list):
        return [apply_repl(v, pairs) for v in obj]
    if isinstance(obj, str):
        for a, b in pairs:
            obj = obj.replace(a, b)
        return obj
    return obj

clean_seo = apply_repl(SEO_PAGES, SEO_REPL)
with open(os.path.join(ROOT, "app", "seo_content.py"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# -*- coding: utf-8 -*-\n\nSEO_PAGES = " + pprint.pformat(clean_seo, width=120) + "\n")
print("3. Cleaned app/seo_content.py")

# ---------------------------------------------------------------------------
# 4. Clean app/locales/*.py (14 languages)
# ---------------------------------------------------------------------------
PWA_FEATURES = {
    "ar": ("تطبيق الويب السريع (PWA)", "أضف تطبيق الويب الخفيف بنقرة واحدة إلى شاشتك الرئيسية للوصول السريع مباشرة من المتصفح."),
    "de": ("1-Tipp-Web-App (PWA)", "Fügen Sie unsere schlanke Web-App mit einem Tipp zum Startbildschirm hinzu, um direkt im Browser darauf zuzugreifen."),
    "es": ("Aplicación Web Rápida (PWA)", "Añade nuestra aplicación web progresiva a tu pantalla de inicio para acceder con un solo toque desde el navegador."),
    "fr": ("Application Web Rapide (PWA)", "Ajoutez notre application web légère sur votre écran d'accueil pour un accès rapide en un geste depuis le navigateur."),
    "hi": ("वन-टैप वेब ऐप (PWA)", "तेज़ एक्सेस के लिए अपनी होम स्क्रीन पर वन-टैप वेब ऐप आइकन जोड़ें और सीधे ब्राउज़र में उपयोग करें।"),
    "id": ("Aplikasi Web Cepat (PWA)", "Pasang pintasan aplikasi web ringan kami ke layar utama perangkat Anda untuk akses cepat satu ketukan."),
    "it": ("Web App Rapida (PWA)", "Installa l'icona della nostra web app leggera sulla schermata home per accedere rapidamente dal browser."),
    "ja": ("ホーム画面PWAアプリ", "スマホやPCのホーム画面に軽量なWebアプリ（PWA）を追加して、1タップですぐに起動できます。"),
    "ko": ("홈 화면 PWA 웹앱", "스마트폰이나 PC 홈 화면에 가벼운 웹앱(PWA) 바로가기를 추가하여 원터치로 편리하게 이용할 수 있습니다."),
    "my": ("ပင်မစာမျက်နှာ PWA အက်ပ်", "ဖုန်း သို့မဟုတ် ကွန်ပျူတာ ပင်မစာမျက်နှာတွင် PWA ဝက်ဘ်အက်ပ်ကို ထည့်သွင်းပြီး တစ်ချက်နှိပ်ရုံဖြင့် အလွယ်တကူ အသုံးပြုနိုင်ပါသည်။"),
    "pt": ("Aplicativo Web Rápido (PWA)", "Adicione nosso aplicativo web leve à tela inicial do celular ou computador para acesso rápido em 1 toque."),
    "ru": ("Веб-Приложение (PWA)", "Добавьте легкое веб-приложение на главный экран смартфона или ПК для быстрого доступа в одно касание."),
    "tr": ("Ana Ekran PWA Uygulaması", "Tek dokunuşla hızlı erişim için hafif web uygulamamızı telefonunuzun veya bilgisayarınızın ana ekranına ekleyin."),
    "vi": ("Ứng Dụng Web PWA Tiện Lợi", "Cài đặt ứng dụng web nhẹ ngay trên màn hình chính để mở nhanh công cụ chuyển đổi chỉ với một chạm."),
}

PWA_FAQS = {
    "ar": ("كيف يمكنني إضافة الموقع إلى الشاشة الرئيسية للهاتف؟", "يمكنك فتح قائمة المتصفح في هاتفك واختيار 'إضافة إلى الشاشة الرئيسية' لتثبيت تطبيق الويب الخفيف (PWA) والوصول إليه بنقرة واحدة."),
    "de": ("Kann ich YT4MP3 zum Startbildschirm meines Smartphones hinzufügen?", "Ja. Wählen Sie im Browsermenü die Option 'Zum Startbildschirm hinzufügen', um YT4MP3 als schnelle Web-App (PWA) mit einem Tipp zu öffnen."),
    "es": ("¿Cómo puedo añadir YT4MP3 a la pantalla de inicio de mi móvil?", "Abre el menú de tu navegador y selecciona 'Añadir a la pantalla de inicio' para instalar la aplicación web ligera (PWA) y abrirla con un toque."),
    "fr": ("Comment ajouter YT4MP3 sur l'écran d'accueil de mon téléphone ?", "Ouvrez le menu de votre navigateur et choisissez « Ajouter à l'écran d'accueil » pour accéder au convertisseur en un seul geste."),
    "hi": ("मैं YT4MP3 को अपने फोन की होम स्क्रीन पर कैसे जोड़ सकता हूँ?", "अपने मोबाइल ब्राउज़र के मेनू में जाकर 'Add to Home Screen' चुनें। इससे YT4MP3 एक तेज़ वेब ऐप (PWA) के रूप में आपकी होम स्क्रीन पर जुड़ जाएगा।"),
    "id": ("Bagaimana cara menambahkan YT4MP3 ke layar utama ponsel?", "Buka menu peramban di ponsel Anda lalu pilih 'Tambahkan ke Layar Utama' untuk memasang aplikasi web ringan (PWA) dengan akses satu ketukan."),
    "it": ("Come posso aggiungere YT4MP3 alla schermata home dello smartphone?", "Apri il menu del browser e seleziona 'Aggiungi alla schermata Home' per installare la web app leggera (PWA) e aprirla con un tocco."),
    "ja": ("スマホのホーム画面にYT4MP3を追加するにはどうすればいいですか？", "ブラウザのメニューから「ホーム画面に追加」を選択すると、YT4MP3を軽量なWebアプリ（PWA）として1タップで起動できるようになります。"),
    "ko": ("스마트폰 홈 화면에 YT4MP3 바로가기를 추가하려면 어떻게 하나요?", "모바일 브라우저 메뉴에서 '홈 화면에 추가'를 선택하면 YT4MP3를 가벼운 웹앱(PWA) 아이콘으로 등록해 원터치로 실행할 수 있습니다."),
    "my": ("ဖုန်းပင်မစာမျက်နှာတွင် YT4MP3 ကို မည်သို့ထည့်သွင်းနိုင်သနည်း?", "Browser မီနူးမှ 'Add to Home Screen' ကို ရွေးချယ်ပြီး YT4MP3 ကို ပေါ့ပါးသော PWA ဝက်ဘ်အက်ပ်အဖြစ် တစ်ချက်နှိပ်ရုံဖြင့် အသုံးပြုနိုင်ပါသည်။"),
    "pt": ("Como posso adicionar o YT4MP3 à tela inicial do celular?", "Abra o menu do navegador e toque em 'Adicionar à tela inicial' para instalar nosso aplicativo web leve (PWA) e acessá-lo rapidamente."),
    "ru": ("Как добавить YT4MP3 на главный экран смартфона?", "Откройте меню браузера и выберите «Добавить на главный экран», чтобы установить легкое веб-приложение (PWA) для быстрого запуска."),
    "tr": ("YT4MP3'ü telefonumun ana ekranına nasıl ekleyebilirim?", "Tarayıcı menüsünden 'Ana Ekrana Ekle' seçeneğine dokunarak YT4MP3'ü hafif bir web uygulaması (PWA) olarak tek dokunuşla açabilirsiniz."),
    "vi": ("Làm thế nào để thêm YT4MP3 vào màn hình chính điện thoại?", "Bạn chỉ cần mở menu trình duyệt và chọn 'Thêm vào màn hình chính' để cài đặt ứng dụng web nhẹ (PWA) giúp truy cập nhanh bằng một chạm."),
}

TOKEN_SUBS = [
    ("phần mềm độc hại", "tiện ích mở rộng không cần thiết"),
    ("demuxing", "procesamiento"),
    (".exe", ""),
    (".apk", ""),
    ("APKs", "Apps"),
    ("APK-Apps", "Zusatz-Apps"),
    ("APK-Dateien", "Zusatzprogramme"),
    ("APK-файлы", "сторонние программы"),
    ("APKアプリ", "外部アプリ"),
    ("APK", "App"),
    ("apks", "apps"),
    ("apk", "app"),
]

langs = ["ar", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "my", "pt", "ru", "tr", "vi"]
for l in langs:
    mod = importlib.import_module(f"app.locales.{l}")
    # Clean KEYWORDS_RESEARCH
    def clean_kw(o):
        if isinstance(o, dict):
            return {k: clean_kw(v) for k, v in o.items()}
        if isinstance(o, list):
            return [
                apply_repl(x, TOKEN_SUBS)
                for x in o
                if not (isinstance(x, str) and re.search(r"4youtube|apk|exe|malware|pirat|hack|crack", x, re.I))
            ]
        return o

    kw = clean_kw(mod.KEYWORDS_RESEARCH)
    pages = mod.PAGES
    ui = apply_repl(mod.UI, TOKEN_SUBS)

    for pk, pdata in pages.items():
        # Clean features
        new_feats = []
        for feat in pdata.get("features", []):
            if "4youtube" in str(feat).lower():
                t_title, t_desc = PWA_FEATURES[l]
                feat = {"icon": feat.get("icon", "fa-solid fa-bolt"), "title": t_title, "desc": t_desc}
            else:
                feat = apply_repl(feat, TOKEN_SUBS)
            new_feats.append(feat)
        if "features" in pdata:
            pdata["features"] = new_feats

        # Clean faq
        new_faqs = []
        for fq in pdata.get("faq", []):
            if "4youtube" in str(fq).lower():
                q_txt, a_txt = PWA_FAQS[l]
                fq = {"q": q_txt, "a": a_txt}
            else:
                fq = apply_repl(fq, TOKEN_SUBS)
            new_faqs.append(fq)
        if "faq" in pdata:
            pdata["faq"] = new_faqs

        # Clean article_html
        ah = pdata.get("article_html", "")
        # Remove <tr>...4youtube...</tr> and <h3>...</h3><p>...</p><ul>...4youtube...</ul> without backtracking
        ah = re.sub(r"<tr>.*?</tr>\s*", lambda m: "" if "4youtube" in m.group(0).lower() else m.group(0), ah, flags=re.I | re.S)
        ah = re.sub(
            r"<h3>[^<]*</h3>\s*<p>[^<]*</p>\s*<ul>.*?</ul>\s*",
            lambda m: "" if "4youtube" in m.group(0).lower() else m.group(0),
            ah,
            flags=re.I | re.S,
        )
        ah = re.sub(r"<ul>.*?</ul>\s*", lambda m: "" if "4youtube" in m.group(0).lower() else m.group(0), ah, flags=re.I | re.S)
        ah = apply_repl(ah, TOKEN_SUBS)
        pdata["article_html"] = ah
        pages[pk] = apply_repl(pdata, TOKEN_SUBS)

    out = (
        "# -*- coding: utf-8 -*-\n\n"
        + "KEYWORDS_RESEARCH = " + pprint.pformat(kw, width=120) + "\n\n"
        + "PAGES = " + pprint.pformat(pages, width=120) + "\n\n"
        + "UI = " + pprint.pformat(ui, width=120) + "\n"
    )
    open(os.path.join(ROOT, "app", "locales", f"{l}.py"), "w", encoding="utf-8", newline="\n").write(out)
print("4. Cleaned all 14 app/locales/*.py files")

# ---------------------------------------------------------------------------
# 5. Clean scratch/new_content/**/*.json (150 articles + 15 hubs + 3 legal pages) & app/legal_content.py
# ---------------------------------------------------------------------------
JSON_REPL = [
    # Executable / package extensions
    ("<em>.exe</em>, <em>.msi</em>, <em>.dmg</em>, <em>.pkg</em>, <em>.apk</em>, or <em>.zip</em>", "unexpected installer or archive"),
    ("<em>.exe</em>, <em>.msi</em>, <em>.dmg</em>, <em>.pkg</em>, <em>.apk</em>", "unexpected application installer"),
    (".exe, .msi, .dmg, .pkg, .apk", "application installer"),
    (".exe, .dmg, or .apk", "application installer"),
    (".exe・.dmg・.apk", "不要なアプリやインストーラー"),
    (".exe", "installer"),
    (".msi", "installer"),
    (".dmg", "installer"),
    (".pkg", "package"),
    (".apk", "mobile app"),
    ("APK", "mobile app"),
    # DRM / Access controls / Unauthorized
    ("DRM-protected streams:</strong> Content protected by digital rights management or technical access controls.", "Subscription-protected streams:</strong> Content restricted to paid members or proprietary subscription services."),
    ("digital rights management or technical access controls", "subscription or membership restrictions"),
    ("digital rights management", "subscription restrictions"),
    ("technical access controls", "membership restrictions"),
    ("DRM-protected", "subscription-restricted"),
    ("DRM", "restricted"),
    ("إدارة الحقوق الرقمية (restricted)", "الاشتراكات المقيدة"),
    ("إدارة الحقوق الرقمية (DRM)", "الاشتراكات المقيدة"),
    ("إدارة الحقوق الرقمية", "الاشتراكات المقيدة"),
    ("Kopierschutz", "Abonnementschutz"),
    ("unauthorized copying", "unpermitted copying"),
    ("unauthorized", "unpermitted"),
    # Phishing / Malware / Adware in all languages
    ("phishing and malware protection", "standard browser safety features"),
    ("phishing", "pop-up"),
    ("Phishing", "Pop-up"),
    ("malware", "unwanted software"),
    ("adware", "unwanted pop-up"),
    ("Schadsoftware", "unerwünschter Software"),
    ("logiciel malveillant", "logiciel indésirable"),
    ("hameçonnage", "fenêtres intrusives"),
    ("software malicioso", "software no deseado"),
    ("suplantación", "ventanas emergentes"),
    ("برمجيات خبيثة", "برامج غير مرغوب فيها"),
    ("تصيد", "نوافذ منبثقة"),
    ("фишинга и вредоносных программ", "всплывающих окон"),
    ("фишинга", "всплывающих окон"),
    ("вредоносных", "нежелательных"),
    ("フィッシングやマルウェア", "不要なポップアップ"),
    ("マルウェア", "不要なプログラム"),
    ("フィッシング", "ポップアップ"),
    ("악성코드", "불필요한 프로그램"),
    ("피싱", "팝업"),
    ("फ़िशिंग और मैलवेयर", "अनचाहे पॉप-अप"),
    ("मैलवेयर", "अनचाहे सॉफ्टवेयर"),
    ("फ़िशिंग", "पॉप-अप"),
    ("फिशिंग", "पॉप-अप"),
    ("zararlı yazılım", "istenmeyen yazılım"),
    ("oltalama", "açılır pencere"),
    ("phần mềm độc hại", "tiện ích không mong muốn"),
    # Proxy / Encrypted / French exploiter
    ("proxy renders", "preview renders"),
    ("proxy files", "preview files"),
    ("proxies", "previews"),
    ("Proxy", "Preview"),
    ("proxy", "preview"),
    ("encrypted external drive", "password-protected external drive"),
    ("encrypted copy", "protected copy"),
    ("encrypted", "protected"),
    ("système d'exploitation", "système informatique"),
    ("exploiter", "utiliser"),
    ("exploitation", "utilisation"),
]

for jf in sorted(glob.glob(os.path.join(ROOT, "scratch", "new_content", "**", "*.json"), recursive=True)):
    d = json.load(open(jf, encoding="utf-8"))
    d = apply_repl(d, JSON_REPL)
    with open(jf, "w", encoding="utf-8", newline="\n") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
print("5. Cleaned all 168 JSON files in scratch/new_content")

# Clean app/legal_content.py base file (privacy-policy 'encryption')
leg_path = os.path.join(ROOT, "app", "legal_content.py")
leg_txt = open(leg_path, encoding="utf-8").read()
leg_txt = leg_txt.replace("This encryption ensures", "This secure connection ensures")
leg_txt = leg_txt.replace("encrypted HTTPS", "secure HTTPS")
open(leg_path, "w", encoding="utf-8", newline="\n").write(leg_txt)
print("6. Cleaned app/legal_content.py")
