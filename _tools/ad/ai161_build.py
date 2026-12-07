"""GlotChat 1.6 Reel / Short (9:16, ~42 s): the NEW AI translation + multiple accounts, languages, voice, photos.
Target: Chinese sellers. Every translation in the video goes INTO Chinese (or from the seller's Chinese out to the
customer). No Arabic anywhere. Made from REAL GlotChat 1.6.1 screenshots (_tools/ad/ai161-cap/<lang>-*.png, captured
from a test copy of the app) + chats drawn with GlotChat's own styles. The chat translations are the AI's real output.

    python _tools/ad/ai161_build.py en zh --fmt story
    python _tools/ad/ai161_build.py en --fmt story --preview
    python _tools/ad/ai161_build.py en zh --thumb          (cover images only)

Uses the engine of promo_build.py. Template: _tools/ad/ai161.html
Output: D:/glotchat-marketing/ai-161/glotchat-ai-<lang>-story.mp4 (+ thumbnail, voice-over, script)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promo_build as pb  # noqa: E402
import v15_build as v15  # noqa: E402  (app icons)

pb.OUT = r"D:\glotchat-marketing\ai-161"
pb.WORK = os.path.join(pb.OUT, "_work")
pb.PAGE = "ai161"
pb.PREFIX = "glotchat-ai"
pb.DRUMS_AT = 3.2
pb.COVER = "chat"
pb.CAPS = {"hook", "accounts", "langs", "ai", "chat", "voice", "photo", "end"}

# ~42 s. "ev" = moments inside a scene (seconds from its start), used by ai161.html
pb.SECTIONS = [
    {"id": "hook", "dur": 3.9, "ev": {}},
    {"id": "accounts", "dur": 6.4, "ev": {"list": 2.7, "tg": 4.8}},
    {"id": "langs", "dur": 4.8, "ev": {"open": 0.9, "pick": 2.8}},
    {"id": "ai", "dur": 6.4, "ev": {"click": 1.3, "dl": 1.6, "ready": 4.0}},
    {"id": "chat", "dur": 9.2, "ev": {"in1": 0.5, "tr1": 1.3, "type": 3.4, "typeEnd": 4.9, "panel": 5.2, "sent": 7.3}},
    {"id": "voice", "dur": 4.2, "ev": {"in": 0.2, "click": 1.1, "done": 2.0}},
    {"id": "photo", "dur": 4.1, "ev": {"in": 0.2, "click": 1.1, "done": 2.0}},
    {"id": "end", "dur": 4.6, "ev": {}},
]

pb.SCRIPT = {
    "en": {
        "hook": [{"t": "New AI translation: chat with the world, in Chinese!", "at": 0.15}],
        "accounts": [{"t": "Add all your WhatsApp and Telegram accounts.", "at": 0.2},
                     {"t": "Each one stays separate, in one window.", "at": 3.2}],
        "langs": [{"t": "Pick your language, Chinese, and your customer's language.", "at": 0.2}],
        "ai": [{"t": "Download the AI once. Then every language is ready, offline and private.", "at": 0.2}],
        "chat": [{"t": "Your customer writes English. You read Chinese.", "at": 0.3},
                 {"t": "You reply in Chinese. They read English.", "at": 3.5}],
        "voice": [{"t": "Voice messages turn into text, in Chinese.", "at": 0.2}],
        "photo": [{"t": "Text in photos? Translated too.", "at": 0.2}],
        "end": [{"t": ("GlotChat. Try it free at glotchat dot com.", "GlotChat. Try it free at glotchat.com"), "at": 0.3}],
    },
    "zh": {
        "hook": [{"t": "不会外语？全新 AI 翻译，和全球客户轻松聊！", "at": 0.15}],
        "accounts": [{"t": "添加你所有的 WhatsApp 和 Telegram 账号。", "at": 0.2},
                     {"t": "每个账号互相独立，全在一个窗口。", "at": 3.2}],
        "langs": [{"t": "选择你的语言：中文，再选客户的语言。", "at": 0.2}],
        "ai": [{"t": "AI 只需下载一次，所有语言立即可用，离线又私密。", "at": 0.2}],
        "chat": [{"t": "客户发英文，你看到的是中文。", "at": 0.3},
                 {"t": "你用中文回复，客户收到英文。", "at": 3.5}],
        "voice": [{"t": "语音消息，自动转成中文。", "at": 0.2}],
        "photo": [{"t": "图片里的文字，也能翻译。", "at": 0.2}],
        "end": [{"t": ("GlotChat。访问 glotchat 点 com，免费试用。", "GlotChat。访问 glotchat.com 免费试用"), "at": 0.3}],
    },
}

IC = v15.IC
COL = {"wa": "#25d366", "tg": "#229ed9"}
# the AI's real answers (GlotChat 1.6.1, Qwen 1.7B, "Try a translation" box on the Languages page)
IN_EN = "Hi! How much for 500 pieces? Can you ship to Los Angeles next week?"
IN_ZH = "你好！500件多少钱？能下周把货送到洛杉矶吗？"
MINE_ZH = "您好！500 件每件 3.5 美元，下周可以发货到洛杉矶。"
OUT_EN = "Hello! 500 pieces, $3.5 each, will ship to Los Angeles next week."


def text(lang):
    en = lang == "en"
    return {
        "icons": IC, "acc": "#10b981",
        # where things are in the screenshots (1600 x 1000 px)
        "rect": {"add": [450, 214, 1150, 785] if en else [450, 226, 1150, 775], "list": [0, 0, 400, 400],
                 "sels": [1005, 8, 1480, 62], "card": [458, 200, 1080, 552], "ready": [458, 200, 1080, 418],
                 "tb": [400, 0, 1600, 70], "sub0": [176, 219, 330, 241], "sub1": [176, 289, 330, 311]},
        "sub0": "+1 415 555 0132",
        "steps": {
            "accounts": {"n": "STEP 1" if en else "第 1 步", "t": 'Add <span class="grad">all your accounts</span>' if en else '添加<span class="grad">所有账号</span>'},
            "langs": {"n": "STEP 2" if en else "第 2 步", "t": 'Choose <span class="grad">languages</span>' if en else '选择<span class="grad">语言</span>'},
            "ai": {"n": "STEP 3" if en else "第 3 步", "t": '<span class="grad">AI translation</span> ✨' if en else '<span class="grad">AI 翻译</span> ✨'},
            "chat": {"n": "STEP 4" if en else "第 4 步", "t": 'Chat in <span class="grad">Chinese</span>' if en else '用<span class="grad">中文</span>聊天'},
            "voice": {"n": "STEP 5" if en else "第 5 步", "t": 'Voice <span class="grad">→ Chinese text</span>' if en else '语音 <span class="grad">→ 中文</span>'},
            "photo": {"n": "STEP 6" if en else "第 6 步", "t": 'Photos <span class="grad">→ Chinese</span>' if en else '图片文字 <span class="grad">→ 中文</span>'},
        },
        "hook": {"badge": "NEW · GlotChat 1.6" if en else "全新 · GlotChat 1.6",
                 "title": 'Customers write <span class="grad">English</span>,<br>you read <span class="grad">Chinese</span>' if en
                 else '客户说<span class="grad">英文</span>，<br>你看<span class="grad">中文</span>',
                 "in": IN_EN, "out": IN_ZH, "ai": "✨ AI",
                 "chips": [["wa", "WhatsApp", COL["wa"]], ["tg", "Telegram", COL["tg"]]]},
        "accounts": {"ok": "✓ Each account: its own login" if en else "✓ 每个账号独立登录",
                     "chips": [["wa", "WhatsApp", COL["wa"]], ["tg", "Telegram", COL["tg"]]]},
        "langs": {"mine": "Chinese" if en else "中文",
                  "list": (["English", "Russian", "Spanish", "Japanese", "French", "German", "Korean", "Portuguese"] if en
                           else ["英语", "俄语", "西班牙语", "日语", "法语", "德语", "韩语", "葡萄牙语"]),
                  "note": "Every major language · ready with AI" if en else "全球主流语言 · AI 全部就绪"},
        "ai": {"ok": "✓ Every language ready — offline" if en else "✓ 所有语言已就绪 — 离线可用"},
        "chat": {
            "in1": IN_EN, "code1": "✨ AI · EN→ZH", "tr1": IN_ZH, "mine": MINE_ZH, "out": OUT_EN, "code2": "ZH",
            # GlotChat's own words (inject/polychat.js + i18n.js)
            "sendIn": "Send in <b>English</b>" if en else "以<b>英语</b>发送",
            "change": "Change language" if en else "更改语言", "back": "↩ They will read:" if en else "↩ 对方将读到：",
            "wrote": "You wrote:" if en else "你写的是：", "edit": "Edit" if en else "编辑", "orig": "Send original" if en else "发送原文",
            "send": "Send ➤" if en else "发送 ➤", "ph": "Type a message" if en else "输入消息",
            "backT": OUT_EN,
        },
        "voice": {"av": "M", "btn": "🎤 Transcribe" if en else "🎤 转文字", "l1": "ES",
                  "text": "¿Me puedes enviar el catálogo con los precios?", "code": "ES→ZH", "tr": "你能把带价格的目录发给我吗？"},
        "photo": {"btn": "🔤 Read text" if en else "🔤 识别文字", "l1": "EN", "paper": ["Price list", "T-shirt  $5", "Hoodie  $12", "Jacket  $25"],
                  "text": "Price list  T-shirt $5  Hoodie $12  Jacket $25", "code": "EN→ZH", "tr": "价格表：T恤 5 美元，连帽衫 12 美元，夹克 25 美元"},
        "end": {"line": "All your accounts. Every language.<br>One window." if en else "所有账号，所有语言，<br>一个窗口。",
                "apps": [["wa", COL["wa"]], ["tg", COL["tg"]]],
                "cta": "glotchat.com", "sub": "Free 7-day trial · Windows 10 & 11" if en else "免费试用 7 天 · 支持 Windows 10 和 11",
                "legal": ("GlotChat is not affiliated with WhatsApp, Meta or Telegram." if en
                          else "GlotChat 与 WhatsApp、Meta 或 Telegram 无关联。")},
        "thumb": {"badge": "NEW · AI" if en else "全新 · AI 翻译",
                  "t1": "Sell worldwide" if en else "不会外语",
                  "t2": 'in <span class="grad">Chinese</span>' if en else '也能做<span class="grad">外贸</span>',
                  "sub": "WhatsApp + Telegram · AI translator · offline" if en else "WhatsApp + Telegram · AI 翻译 · 离线可用"},
    }


pb.TEXT = {"en": text("en"), "zh": text("zh")}


def sfx(data):
    s = {x["id"]: x for x in data["sections"]}; ev = []
    h = s["hook"]["start"]
    ev += [("woosh", h + 0.1), ("pop", h + 0.9), ("chime", h + 1.7)]
    a = s["accounts"]; e = a["ev"]
    ev += [("pop", a["start"] + 0.3), ("tick", a["start"] + 1.6), ("woosh", a["start"] + e["list"]), ("tick", a["start"] + e["tg"] - 0.1)]
    g = s["langs"]; e = g["ev"]
    ev += [("tick", g["start"] + e["open"]), ("pop", g["start"] + e["open"] + 0.1), ("tick", g["start"] + e["pick"]), ("chime", g["start"] + e["pick"] + 0.2)]
    x = s["ai"]; e = x["ev"]
    ev += [("tick", x["start"] + e["click"]), ("woosh", x["start"] + e["dl"]), ("chime", x["start"] + e["ready"])]
    c = s["chat"]; e = c["ev"]
    ev += [("pop", c["start"] + e["in1"]), ("chime", c["start"] + e["tr1"]), ("pop", c["start"] + e["panel"]), ("woosh", c["start"] + e["sent"] - 0.1)]
    for k in ("voice", "photo"):
        m = s[k]; e = m["ev"]
        ev += [("pop", m["start"] + e["in"]), ("tick", m["start"] + e["click"]), ("chime", m["start"] + e["done"])]
    ev += [("chime", s["end"]["start"] + 0.1)]
    return ev


pb.SFX_EVENTS = sfx


def thumbs(langs):
    """the cover image (1080 x 1920) drawn by ai161.html?thumb=1"""
    from playwright.sync_api import sync_playwright
    port = 8700 + (os.getpid() % 90)
    srv = pb.eb.server(port)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(channel="chrome")
            for lang in langs:
                pg = b.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
                pg.goto(f"http://127.0.0.1:{port}/_tools/ad/ai161.html?lang={lang}&thumb=1")
                pg.wait_for_function("window.READY === true", timeout=60000); pg.wait_for_timeout(400)
                out = os.path.join(pb.OUT, f"{pb.PREFIX}-{lang}-thumbnail.png")
                pg.screenshot(path=out); print("thumbnail", out, flush=True); pg.close()
            b.close()
    finally:
        srv.terminate()


def assemble():
    """ai161.html = _ai161_src.html with the shared Reel styles (_ai161_base.css, from howto.html) put in"""
    src = open(os.path.join(HERE, "_ai161_src.html"), encoding="utf-8").read()
    css = open(os.path.join(HERE, "_ai161_base.css"), encoding="utf-8").read()
    open(os.path.join(HERE, "ai161.html"), "w", encoding="utf-8").write(src.replace("/*BASE*/", css))


if __name__ == "__main__":
    os.makedirs(pb.OUT, exist_ok=True)
    assemble()
    if "--thumb" in sys.argv:
        thumbs([a for a in sys.argv[1:] if not a.startswith("--")] or ["en", "zh"])
    else:
        pb.main()
