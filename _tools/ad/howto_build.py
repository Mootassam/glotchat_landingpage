"""GlotChat ad #6 (9:16 Reels / Shorts / TikTok, 60 s): HOW TO use multiple WhatsApp accounts on the same PC.
Made from REAL GlotChat screenshots (_tools/ad/howto-cap/<lang>-*.png, captured from the app: account lists of WhatsApp,
Telegram, BAND, Instagram, the Add account window, account settings, real proxy checks) + chats drawn with GlotChat's
own styles (translation both ways, voice -> text, photo -> text). English and Chinese (the app's own Chinese interface).

    python _tools/ad/howto_build.py en zh --fmt story
    python _tools/ad/howto_build.py en --fmt story --preview

Uses the engine of promo_build.py. Template: _tools/ad/howto.html
Output: D:/glotchat-marketing/howto-multi/glotchat-howto-<lang>-story.mp4 (+ cover, voice-over, script)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promo_build as pb  # noqa: E402
import v15_build as v15  # noqa: E402  (app icons)

pb.OUT = r"D:\glotchat-marketing\howto-multi"
pb.WORK = os.path.join(pb.OUT, "_work")
pb.PAGE = "howto"
pb.PREFIX = "glotchat-howto"
pb.DRUMS_AT = 4.0
pb.COVER = "add"
pb.CAPS = {"add", "apps", "translate", "proxy", "voice", "photo"}

# 60.0 s. "ev" = moments inside a scene (seconds from its start), used by howto.html
pb.SECTIONS = [
    {"id": "hook", "dur": 4.0, "ev": {}},
    {"id": "add", "dur": 8.6, "ev": {"modal": 1.6, "back": 4.6, "rows": 4.8, "rowGap": 0.38, "ok": 7.2}},
    {"id": "apps", "dur": 8.4, "ev": {"sw": [2.9, 5.7]}},
    {"id": "translate", "dur": 11.0, "ev": {"chat": 2.8, "in1": 3.2, "tr1": 3.9, "type": 5.0, "typeEnd": 6.6, "panel": 6.9, "sent": 9.0}},
    {"id": "proxy", "dur": 9.0, "ev": {"b": 4.5, "ring": 1.3}},
    {"id": "voice", "dur": 6.5, "ev": {"in": 0.3, "click": 1.5, "done": 2.6}},
    {"id": "photo", "dur": 6.5, "ev": {"in": 0.3, "click": 1.5, "done": 2.6}},
    {"id": "end", "dur": 6.0, "ev": {}},
]

pb.SCRIPT = {
    "en": {
        "hook": [{"t": "How to use multiple WhatsApp accounts on the same PC.", "at": 0.3}],
        "add": [{"t": "Open GlotChat and click Add account.", "at": 0.3},
                {"t": "Scan the QR code. Repeat for every number.", "at": 3.0},
                {"t": "Each account stays logged in, on its own.", "at": 5.7}],
        "apps": [{"t": "Telegram, BAND and Instagram work the same way.", "at": 0.3},
                 {"t": "All your accounts, in one window.", "at": 5.0}],
        "translate": [{"t": "Set your language, and your customer's language.", "at": 0.3},
                      {"t": "Their messages arrive translated.", "at": 3.4},
                      {"t": "You reply in English. They read Spanish.", "at": 6.3}],
        "proxy": [{"t": "Need a different IP? Give each account its own proxy.", "at": 0.3},
                  {"t": "Click Check to see the IP it uses.", "at": 4.7}],
        "voice": [{"t": "Voice message? Click Transcribe, and read it, translated.", "at": 0.4}],
        "photo": [{"t": "Text in a photo? Click Read text. It's translated too.", "at": 0.4}],
        "end": [{"t": ("GlotChat. Visit glotchat dot com, and download it today.", "GlotChat. Visit glotchat.com and download it today."), "at": 0.4}],
    },
    "zh": {
        "hook": [{"t": "如何在同一台电脑上，使用多个 WhatsApp 账号？", "at": 0.3}],
        "add": [{"t": "打开 GlotChat，点击添加账号。", "at": 0.3},
                {"t": "扫码登录，每个号码都一样。", "at": 3.0},
                {"t": "每个账号独立登录，互不影响。", "at": 5.7}],
        "apps": [{"t": "Telegram、BAND 和 Instagram 也一样。", "at": 0.3},
                 {"t": "所有账号，一个窗口。", "at": 5.0}],
        "translate": [{"t": "设置你的语言，和客户的语言。", "at": 0.3},
                      {"t": "客户的消息，自动翻译。", "at": 3.4},
                      {"t": "你用中文回复，客户读到西班牙语。", "at": 6.3}],
        "proxy": [{"t": "需要不同的 IP？给每个账号设置代理。", "at": 0.3},
                  {"t": "点击检测，就能看到它使用的 IP。", "at": 4.7}],
        "voice": [{"t": "语音消息？点击转文字，直接看翻译。", "at": 0.4}],
        "photo": [{"t": "图片里的文字？点击识别文字，一样翻译。", "at": 0.4}],
        "end": [{"t": ("GlotChat。访问 glotchat 点 com，立即下载。", "GlotChat。访问 glotchat.com，立即下载。"), "at": 0.4}],
    },
}

IC = v15.IC
COL = {"wa": "#25d366", "tg": "#229ed9", "ig": "linear-gradient(135deg,#feda75,#fa7e1e 25%,#d62976 55%,#962fbf 80%,#4f5bd5)", "bd": "#00c73c"}


def text(lang):
    en = lang == "en"
    return {
        "icons": IC, "acc": "#10b981",
        "steps": {
            "add": {"n": "STEP 1" if en else "第 1 步", "t": 'Add your <span class="grad">WhatsApp accounts</span>' if en else '添加你的 <span class="grad">WhatsApp 账号</span>'},
            "apps": {"n": "STEP 2" if en else "第 2 步", "t": 'Telegram, BAND &amp; <span class="grad">Instagram too</span>' if en else '<span class="grad">Telegram、BAND、Instagram</span>'},
            "translate": {"n": "STEP 3" if en else "第 3 步", "t": 'Translated <span class="grad">both ways</span>' if en else '<span class="grad">双向</span>自动翻译'},
            "proxy": {"n": "STEP 4" if en else "第 4 步", "t": 'A different <span class="grad">IP per account</span>' if en else '每个账号，<span class="grad">不同 IP</span>'},
            "voice": {"n": "STEP 5" if en else "第 5 步", "t": 'Voice messages <span class="grad">→ text</span>' if en else '语音消息 <span class="grad">→ 文字</span>'},
            "photo": {"n": "STEP 6" if en else "第 6 步", "t": 'Text in photos <span class="grad">→ translated</span>' if en else '图片文字 <span class="grad">→ 翻译</span>'},
        },
        "hook": {"title": 'How to use <span class="grad">multiple WhatsApp</span> accounts on the same PC' if en
                 else '一台电脑，<br>如何登录<span class="grad">多个 WhatsApp</span>？',
                 "chips": [["tg", "Telegram", COL["tg"]], ["bd", "BAND", COL["bd"]], ["ig", "Instagram", COL["ig"]], ["wa", "WhatsApp", COL["wa"]]]},
        "add": {"ok": "✓ Each account: its own login" if en else "✓ 每个账号：独立登录"},
        "apps": {"chips": [["tg", "Telegram", COL["tg"]], ["bd", "BAND", COL["bd"]], ["ig", "Instagram", COL["ig"]]]},
        "translate": {
            "in1": "Hola, ¿tienen esta camisa en talla L?", "code1": "ES→EN" if en else "ES→ZH",
            "tr1": "Hi, do you have this shirt in size L?" if en else "你好，这件衬衫有 L 码吗？",
            "mine": "Yes! Size L is in stock, and shipping is free." if en else "有的！L 码有现货，而且包邮。",
            "out": "¡Sí! La talla L está disponible y el envío es gratis.",
            "backT": "Yes! Size L is available and shipping is free." if en else "有的！L 码有货，而且免运费。",
            "code2": "EN" if en else "ZH",
            # GlotChat's own words (inject/polychat.js + i18n.js)
            "sendIn": "Send in <b>Spanish</b>" if en else "以<b>西班牙语</b>发送",
            "change": "Change language" if en else "更改语言", "back": "↩ They will read:" if en else "↩ 对方将读到：",
            "wrote": "You wrote:" if en else "你写的是：", "edit": "Edit" if en else "编辑", "orig": "Send original" if en else "发送原文",
            "send": "Send ➤" if en else "发送 ➤", "ph": "Type a message" if en else "输入消息",
        },
        "proxy": {"ipLab": "IP:", "ips": ["140.238.32.108", "46.101.21.9"]},
        "voice": {"av": "M", "btn": "🎤 Transcribe" if en else "🎤 转文字", "l1": "ES",
                  "text": "¿Me puedes enviar el catálogo con los precios?", "code": "ES→EN" if en else "ES→ZH",
                  "tr": "Can you send me the catalog with the prices?" if en else "你能把带价格的目录发给我吗？"},
        "photo": ({"btn": "🔤 Read text", "l1": "ZH", "paper": ["价格表", "T恤 ¥35", "衬衫 ¥58", "外套 ¥120"],
                   "text": "价格表 T恤 ¥35 衬衫 ¥58 外套 ¥120", "code": "ZH→EN", "tr": "Price list: T-shirt ¥35, shirt ¥58, jacket ¥120"}
                  if en else
                  {"btn": "🔤 识别文字", "l1": "ES", "paper": ["Lista de precios", "Camiseta 12 €", "Camisa 18 €", "Chaqueta 39 €"],
                   "text": "Lista de precios Camiseta 12 € Camisa 18 € Chaqueta 39 €", "code": "ES→ZH", "tr": "价格表：T恤 12 欧元，衬衫 18 欧元，夹克 39 欧元"}),
        "end": {"line": "All your accounts. Every language.<br>One window." if en else "所有账号，各种语言，<br>一个窗口。",
                "apps": [["wa", COL["wa"]], ["tg", COL["tg"]], ["bd", COL["bd"]], ["ig", COL["ig"]]],
                "cta": "glotchat.com", "sub": "Download for Windows 10 & 11" if en else "支持 Windows 10 和 11，立即下载",
                "legal": ("GlotChat is not affiliated with WhatsApp, Meta, Telegram or BAND." if en
                          else "GlotChat 与 WhatsApp、Meta、Telegram 或 BAND 无关联。")},
    }


pb.TEXT = {"en": text("en"), "zh": text("zh")}


def howto_sfx(data):
    s = {x["id"]: x for x in data["sections"]}; ev = []
    ev += [("woosh", s["hook"]["start"] + 0.3)] + [("pop", s["hook"]["start"] + 1.2 + i * 0.45) for i in range(4)]
    a = s["add"]; e = a["ev"]
    ev += [("tick", a["start"] + 1.15), ("pop", a["start"] + e["modal"]), ("tick", a["start"] + e["modal"] + 0.75), ("tick", a["start"] + e["modal"] + 2.15)]
    ev += [("pop", a["start"] + e["rows"] + i * e["rowGap"]) for i in range(6)] + [("chime", a["start"] + e["ok"])]
    p = s["apps"]
    ev += [("tick", p["start"] + 0.85)] + [("tick", p["start"] + w - 0.15) for w in p["ev"]["sw"]]
    c = s["translate"]; e = c["ev"]
    ev += [("tick", c["start"] + 1.0), ("pop", c["start"] + e["in1"]), ("pop", c["start"] + e["panel"]), ("woosh", c["start"] + e["sent"] - 0.1)]
    x = s["proxy"]; e = x["ev"]
    ev += [("tick", x["start"] + 1.05), ("chime", x["start"] + e["ring"] + 0.3), ("tick", x["start"] + e["b"] + 0.6), ("chime", x["start"] + e["b"] + e["ring"] + 0.3)]
    for k in ("voice", "photo"):
        m = s[k]; e = m["ev"]
        ev += [("pop", m["start"] + e["in"]), ("tick", m["start"] + e["click"]), ("chime", m["start"] + e["done"])]
    ev += [("chime", s["end"]["start"] + 0.1)]
    return ev


pb.SFX_EVENTS = howto_sfx

if __name__ == "__main__":
    pb.main()
