"""GlotChat ad #4 (about 33 s, 9:16 for YouTube Shorts / Reels / TikTok): the new GlotChat 1.5 —
6 chat apps in one window, every chat translated, NEW check-before-you-send, free 7-day trial.

    python _tools/ad/v15_build.py en zh --fmt story          voice + timeline + video
    python _tools/ad/v15_build.py en --fmt story --preview   still frames only

Uses the engine of promo_build.py (voice, music, mix, render). Template: _tools/ad/v15.html
Output: D:/glotchat-marketing/ads-v15/glotchat-v15-<lang>-story.mp4 (+ cover, voice-over, script)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promo_build as pb  # noqa: E402

pb.OUT = r"D:\glotchat-marketing\ads-v15"
pb.WORK = os.path.join(pb.OUT, "_work")
pb.PAGE = "v15"
pb.PREFIX = "glotchat-v15"
pb.DRUMS_AT = 5.0
pb.CAPS = {"apps", "check", "stats"}

pb.SECTIONS = [
    {"id": "hook", "dur": 5.0, "ev": {"t": [0.15, 0.35, 0.55, 0.75, 0.95, 1.15], "no": 3.0}},
    {"id": "brand", "dur": 4.2, "ev": {}},
    {"id": "apps", "dur": 8.2, "ev": {"sw": [0.5, 3.1, 5.6]}},
    {"id": "check", "dur": 9.0, "ev": {"type": 0.4, "typeEnd": 2.3, "tr": 2.6, "back": 3.7, "chk": [4.8, 5.15], "send": 6.6}},
    {"id": "stats", "dur": 3.9, "ev": {}},
    {"id": "end", "dur": 5.0, "ev": {}},
]

pb.SCRIPT = {
    "en": {
        "hook": [{"t": "Customers message you on six different apps…", "at": 0.25}, {"t": "in languages you can't read?", "at": 3.0}],
        "brand": [{"t": "Meet the new GlotChat.", "at": 0.3}, {"t": "All your chat apps, in one window."}],
        "apps": [{"t": "WhatsApp, Telegram, Messenger, Instagram, Discord and BAND.", "at": 0.3},
                 {"t": "Every message is translated instantly.", "at": 4.6}],
        "check": [{"t": "New: before you send, GlotChat translates your reply back,", "at": 0.3},
                  {"t": "so you know exactly what they will read.", "at": 3.9},
                  {"t": "Prices and numbers are checked too.", "at": 6.3}],
        "stats": [{"t": ("Forty-nine languages. Private, on your PC.", "49 languages. Private, on your PC."), "at": 0.2}],
        "end": [{"t": "Download GlotChat,", "at": 0.3}, {"t": ("and try it free for seven days.", "and try it free for 7 days.")}],
    },
    "zh": {
        "hook": [{"t": "客户在六个应用上找你，", "at": 0.25}, {"t": "可你看不懂他们的语言？", "at": 3.0}],
        "brand": [{"t": "全新 GlotChat。", "at": 0.3}, {"t": "所有聊天应用，一个窗口。"}],
        "apps": [{"t": "WhatsApp、Telegram、Messenger、Instagram、Discord 和 BAND。", "at": 0.3},
                 {"t": "每条消息，即时翻译。", "at": 4.6}],
        "check": [{"t": "新功能：发送前，先帮你翻译回来，", "at": 0.3},
                  {"t": "让你知道客户读到什么。", "at": 3.9},
                  {"t": "价格和数字，自动核对。", "at": 6.3}],
        "stats": [{"t": ("四十九种语言，私密，就在你的电脑上。", "49 种语言，私密，就在你的电脑上。"), "at": 0.2}],
        "end": [{"t": "下载 GlotChat，", "at": 0.3}, {"t": ("免费试用七天。", "免费试用 7 天。")}],
    },
}


# the website's own app icons (same look as glotchat.com)
def site_icons():
    src = open(os.path.join(pb.SITE, "src", "build.py"), encoding="utf-8").read()
    i = src.index("ICONS = {"); block = src[i:src.index("\n}", i)] + "\n"
    out = {}
    for k in ("wa", "tg", "ms", "ig", "dc"):
        m = re.search(r'\n    "' + k + r"\": '(.*?)',?\n", block)
        out[k] = m.group(1).replace('class="ai" ', "")
    out["bd"] = '<img src="../../assets/img/app-band.png" alt="">'
    return out


IC = site_icons()
APPS = [  # key, name, colour (CSS background)
    ["wa", "WhatsApp", "#25d366"], ["tg", "Telegram", "#229ed9"], ["ms", "Messenger", "linear-gradient(135deg,#0099ff,#a033ff 60%,#ff5280)"],
    ["ig", "Instagram", "linear-gradient(135deg,#feda75,#fa7e1e 25%,#d62976 55%,#962fbf 80%,#4f5bd5)"], ["dc", "Discord", "#5865f2"], ["bd", "BAND", "#ffffff"],
]
HOOK_MSG = [  # who, language (en, zh), message, unread
    ["Ahmed", "Arabic", "阿拉伯语", "مرحبا، هل المنتج متوفر؟", 3],
    ["Olga", "Russian", "俄语", "Привет! Есть доставка?", 5],
    ["Lucía", "Spanish", "西班牙语", "¿Hacen envíos a México?", 2],
    ["Ana", "Portuguese", "葡萄牙语", "Olá, tem em azul?", 4],
    ["Emre", "Turkish", "土耳其语", "Merhaba, stokta var mı?", 7],
    ["Min-jun", "Korean", "韩语", "안녕하세요, 가격이 얼마예요?", 2],
]
CHATS = {  # app index, who, account, colour, original, code, translation, your reply, what the customer gets, reply code
    "en": [[0, "Ahmed", "Shop UAE", "#f59e0b", "مرحبا، هل يمكنك الشحن إلى دبي؟", "AR→EN", "Hi, can you ship to Dubai?", "Yes! It ships tomorrow 🚚", "نعم! سيتم الشحن غدًا 🚚", "EN→AR"],
           [1, "Olga", "Sales EU", "#ec4899", "Здравствуйте! Сколько стоит доставка?", "RU→EN", "Hello! How much is shipping?", "Shipping is free 🎁", "Доставка бесплатная 🎁", "EN→RU"],
           [3, "Ana", "Store BR", "#8b5cf6", "Olá! Vocês têm em azul?", "PT→EN", "Hi! Do you have it in blue?", "Yes, blue is in stock 💙", "Sim, temos em azul 💙", "EN→PT"]],
    "zh": [[0, "Ahmed", "迪拜店铺", "#f59e0b", "مرحبا، هل يمكنك الشحن إلى دبي؟", "AR→ZH", "你好，可以发货到迪拜吗？", "可以！明天发货 🚚", "نعم! سيتم الشحن غدًا 🚚", "ZH→AR"],
           [1, "Olga", "欧洲销售", "#ec4899", "Здравствуйте! Сколько стоит доставка?", "RU→ZH", "你好！运费是多少？", "运费全免 🎁", "Доставка бесплатная 🎁", "ZH→RU"],
           [3, "Ana", "巴西门店", "#8b5cf6", "Olá! Vocês têm em azul?", "PT→ZH", "你好！有蓝色的吗？", "有的，蓝色有现货 💙", "Sim, temos em azul 💙", "ZH→PT"]],
}
OUT_AR = "السعر 120 دولارًا، ويتم الشحن يوم الجمعة 🚚"


def text(lang):
    en = lang == "en"
    return {
        "apps": [[k, n, c, IC[k]] for k, n, c in APPS],
        "hook": {"title": 'Customers on<br><span class="grad">6 different apps</span>?' if en else '客户分散在<br><span class="grad">6 个应用</span>里？',
                 "no": "…in languages you can't read 😵" if en else "……可你看不懂他们的语言 😵",
                 "msgs": [[w, l1 if en else l2, m, u] for w, l1, l2, m, u in HOOK_MSG]},
        "brand": {"new": "NEW" if en else "全新", "line": "All your chat apps. One window." if en else "所有聊天应用，一个窗口。"},
        "apps2": {"title": '6 apps · <span class="grad">1 window</span>' if en else '6 个应用 · <span class="grad">1 个窗口</span>',
                  "chats": CHATS[lang], "status": "online" if en else "在线", "placeholder": "Type in English…" if en else "用中文输入…"},
        "check": {"title": '<span class="new">NEW</span> Check <span class="grad">before you send</span>' if en else '<span class="new">新功能</span> 发送前<span class="grad">先核对</span>',
                  "who": "Ahmed", "acc": "Shop UAE" if en else "迪拜店铺", "pair": "English ⇄ العربية" if en else "中文 ⇄ العربية",
                  "reply": "The price is $120, it ships on Friday 🚚" if en else "价格是 120 美元，周五发货 🚚",
                  "trL": "Arabic translation" if en else "阿拉伯语译文", "out": OUT_AR,
                  "backL": "They will read:" if en else "客户会读到：",
                  "back": "“The price is $120, and it ships on Friday.”" if en else "“价格是 120 美元，周五发货。”",
                  "chks": ["$120 ✓", "Friday ✓"] if en else ["120 美元 ✓", "周五 ✓"], "ok": "Meaning checked" if en else "意思已核对",
                  "sent": "Sent in Arabic" if en else "已用阿拉伯语发送"},
        "stats": {"label": "languages" if en else "种语言",
                  "chips": ["💬 6 apps", "🔒 Private", "⚡ Offline", "💻 On your PC"] if en else ["💬 6 个应用", "🔒 私密", "⚡ 离线", "💻 在你的电脑上"]},
        "end": {"h": "Free for 7 days" if en else "免费试用 7 天",
                "pts": ["No payment · no card", "Windows 10 & 11"] if en else ["无需付款 · 无需银行卡", "支持 Windows 10 和 11"],
                "cta": "Download free" if en else "免费下载",
                "legal": ("GlotChat is not affiliated with WhatsApp, Meta, Telegram, Discord or NAVER BAND." if en
                          else "GlotChat 与 WhatsApp、Meta、Telegram、Discord 或 NAVER BAND 无关联。")},
    }


pb.TEXT = {"en": text("en"), "zh": text("zh")}


def v15_sfx(data):
    s = {x["id"]: x for x in data["sections"]}; ev = []
    ev += [("pop", s["hook"]["start"] + b) for b in s["hook"]["ev"]["t"]]
    ev += [("woosh", s["brand"]["start"] + 0.05), ("chime", s["brand"]["start"] + 0.45)]
    a = s["apps"]
    for w in a["ev"]["sw"]:
        ev += [("tick", a["start"] + w), ("pop", a["start"] + w + 0.35)]
    c = s["check"]; e = c["ev"]
    ev += [("woosh", c["start"] + e["tr"]), ("pop", c["start"] + e["back"])] + [("tick", c["start"] + x) for x in e["chk"]]
    ev += [("woosh", c["start"] + e["send"])]
    ev += [("tick", s["stats"]["start"] + 1.0 + i * 0.22) for i in range(4)]
    ev += [("chime", s["end"]["start"] + 0.1)]
    return ev


pb.SFX_EVENTS = v15_sfx

if __name__ == "__main__":
    pb.main()
