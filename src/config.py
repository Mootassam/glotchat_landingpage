"""Site-wide settings for the GlotChat website. Edit here, then run:  python src/build.py"""

SITE = "https://www.glotchat.com"
BRAND = "GlotChat"

# ---------------------------------------------------------------- contact
# Telegram is the main channel. The others are optional: fill one in and its button
# appears everywhere automatically (leave "" to hide it).
TELEGRAM_USER = "GlotChat"
# Official GlotChat profiles (same name + logo everywhere). Google uses them to recognise "GlotChat"
# as one brand instead of correcting the search to similar names. Add each one when it exists.
SAME_AS: list[str] = []
WHATSAPP_NUMBER = ""      # international format without + or spaces, e.g. "971501234567"
WECHAT_ID = ""            # shown on the Chinese pages (Telegram is blocked in mainland China)
EMAIL = ""                # e.g. "support@glotchat.com" (shown in the footer + legal pages; Paddle needs one)
# Your full legal name, exactly as on your ID. Shown in the Terms, Privacy and Refund pages as the seller.
LEGAL_NAME = ""

# ---------------------------------------------------------------- search engine ownership checks
# Paste the code each webmaster tool gives you (only the content="..." part), then rebuild.
BAIDU_SITE_VERIFICATION = ""   # ziyuan.baidu.com → 用户中心 → 站点管理 → 添加网站 → HTML 标签验证
BING_SITE_VERIFICATION = ""    # bing.com/webmasters (Bing also powers cn.bing.com, used by many sellers in China)
YANDEX_VERIFICATION = "b3472f46b43ab025"   # webmaster.yandex.com → Access rights → Meta tag

# ---------------------------------------------------------------- Microsoft Clarity (free heatmaps + session recordings)
# Project ID from clarity.microsoft.com → GlotChat project → Settings → Setup. Leave "" to disable.
CLARITY_ID = "z9p6jpbig0"

# ---------------------------------------------------------------- plans (USDT per year)
# The USDT price is also published as USD in the structured data (USDT is pegged to the dollar).
# "month" = the monthly price (31 days). Keep both in step with the license admin → Settings → Prices.
PLANS = [
    # chars = AI translation (Claude, ChatGPT, Qwen) per month; extras = the AI on the customer's PC; 2026-12-08: new prices, unlimited accounts, DeepL = own key on every plan
    {"id": "Starter", "price": 150, "month": 15, "accounts": None, "pcs": 1, "chars": 2_000_000, "extras": False},
    {"id": "Pro", "price": 290, "month": 29, "accounts": None, "pcs": 1, "chars": 5_000_000, "extras": True, "popular": True},
    {"id": "Business", "price": 590, "month": 59, "accounts": None, "pcs": 3, "chars": 12_000_000, "extras": True,
     "more": {"max": 50, "month": 15, "year": 150, "chars": 2_000_000}},   # None = unlimited
]
CNY_RATE = 7.2                 # Chinese pages show "≈ ¥" under the USDT price (USDT is what is paid)
TRIAL_CHARS = 50_000            # the free trial: these characters, unlimited accounts, no end date (GlotChat 1.7.0+)
CHARS_PER_MSG = 100             # "≈ N messages" (a long chat message)
# True once online payments are switched on in the license admin (NOWPayments): "How buying works" then shows
# "Buy in GlotChat → pay in crypto → unlocks by itself" instead of the Telegram steps. Rebuild after changing it.
PAY_IN_APP = False

# ---------------------------------------------------------------- download (Cloudflare R2 bucket glotchat-download)
# The installer stays on a version Windows Smart App Control already trusts (a new unsigned installer is
# blocked until Microsoft learns it); newer versions reach customers as automatic updates a minute after start.
# Upload each new installer under a VERSIONED name (Cloudflare caches .exe files at its edge, so a reused
# name keeps serving the old file), then update url/file/version/size/sha256 here and rebuild.
# Also upload it as GlotChat-Setup.exe for links shared earlier, and purge that URL in Cloudflare.
DOWNLOAD = {
    # 2026-12-31: 1.7.18 (Microsoft submission 5307f8d4 completed, user OK). New customers update to the newest version from inside the app.
    "url": "https://download.glotchat.com/GlotChat-Setup-1.7.18.exe",
    "file": "GlotChat-Setup-1.7.18.exe",
    "version": "1.7.18",
    "date": "2026-12-28",
    "size_mb": 145,          # as Windows shows it (152,404,104 bytes)
    "sha256": "6e1e6f0f31e2c4a6b6a8002437b966c9c2b19b388950362ac2bc91b9659f6f4e",
    # the previous installer: GlotChat-Setup-1.7.15.exe (0928c7bbc6e0a5ee33c88e9a419dbf55e50e3372f6428c31d366bcd704ff2b62, 145 MB, 2026-12-21);
    # before it 1.7.9 (f2acae307a7001467b414c02ff09ea803f9292d564c4a363d9c533dc19751dc2) and 1.7.1
}
PAY_NETWORKS = "TRC20 · BEP20 · ERC20"

# ---------------------------------------------------------------- product facts (keep them true)
FACTS = {
    "accounts_tested": 27,      # accounts tested running at the same time
    "languages": 49,            # translation languages (offline packs)
    "voice_languages": 100,     # spoken languages recognised in voice notes (about)
    "os": "Windows 10, Windows 11",
    "ram_per_account": "300–450 MB",
}

# The 49 translation languages, as the app lists them (desktop/translator.py NAMES)
TRANSLATION_LANGUAGES = [
    "English", "العربية", "Français", "Español", "Deutsch", "Italiano", "Português", "Português (Brasil)",
    "Русский", "Türkçe", "Nederlands", "Polski", "हिन्दी", "中文 (简体)", "中文 (繁體)", "日本語", "한국어",
    "فارسی", "اردو", "עברית", "Bahasa Indonesia", "Bahasa Melayu", "ไทย", "Tiếng Việt", "Українська",
    "Ελληνικά", "Svenska", "Dansk", "Norsk", "Suomi", "Čeština", "Slovenčina", "Magyar", "Română",
    "Български", "বাংলা", "Català", "Esperanto", "Eesti", "Gaeilge", "Galego", "Lietuvių", "Latviešu",
    "Slovenščina", "Shqip", "Azərbaycan", "Euskara", "Tagalog", "Кыргызча",
]

# ---------------------------------------------------------------- languages of the website
# code -> settings. English lives at "/", the others at "/<code>/".
LANGS = {
    "en": {"name": "English", "hreflang": "en", "html": "en", "og": "en_US", "dir": "ltr"},
    "zh": {"name": "简体中文", "short": "简体", "hreflang": "zh-Hans", "html": "zh-Hans", "og": "zh_CN", "dir": "ltr"},
    # Traditional Chinese (Taiwan / Hong Kong): generated from zh.yaml by src/make_zh_hant.py; uses the zh demo videos
    "zh-hant": {"name": "繁體中文", "short": "繁體", "hreflang": "zh-Hant", "html": "zh-Hant", "og": "zh_TW", "dir": "ltr", "media": "zh"},
    "ar": {"name": "العربية", "hreflang": "ar", "html": "ar", "og": "ar_AR", "dir": "rtl"},
    "tr": {"name": "Türkçe", "hreflang": "tr", "html": "tr", "og": "tr_TR", "dir": "ltr"},
    "es": {"name": "Español", "hreflang": "es", "html": "es", "og": "es_ES", "dir": "ltr"},
    "pt": {"name": "Português", "hreflang": "pt", "html": "pt", "og": "pt_BR", "dir": "ltr"},
    "ru": {"name": "Русский", "hreflang": "ru", "html": "ru", "og": "ru_RU", "dir": "ltr"},
}
DEFAULT_LANG = "en"
