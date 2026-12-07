"""GlotChat ad (9:16 Reels / Shorts / TikTok ads, ~54 s): what GlotChat is: all chat apps in one window, many
accounts, AI translation (included, no per-message fees), chat both ways, voice + photos, a proxy per account, quick
replies. Chinese sellers: every translation goes INTO Chinese. No Arabic anywhere. REAL GlotChat 1.6.1 screenshots
(_tools/ad/ad161-cap/<lang>-*.png, captured from a test copy) + chats drawn with GlotChat's own styles.

    python _tools/ad/ad161_build.py en zh --fmt story
    python _tools/ad/ad161_build.py en --fmt story --preview
    python _tools/ad/ad161_build.py en zh --thumb

Uses the engine of promo_build.py. Template: _tools/ad/_ad161_src.html (+ _ai161_base.css) -> ad161.html
Output: D:/glotchat-marketing/ad-161/glotchat-ad-<lang>-story.mp4 (+ thumbnail, voice-over, script)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promo_build as pb  # noqa: E402
import v15_build as v15  # noqa: E402  (app icons)
import ai161_build as ai  # noqa: E402  (the AI's real chat answers)

pb.OUT = r"D:\glotchat-marketing\ad-161"
pb.WORK = os.path.join(pb.OUT, "_work")
pb.PAGE = "ad161"
pb.PREFIX = "glotchat-ad"
pb.DRUMS_AT = 3.6
pb.COVER = "apps"
pb.CAPS = {"hook", "apps", "accounts", "ai", "chat", "media", "proxy", "tpl", "end"}

pb.SECTIONS = [
    {"id": "hook", "dur": 4.0, "ev": {"win": 2.2}},
    {"id": "apps", "dur": 6.6, "ev": {"pan": [1.0, 5.6]}},
    {"id": "accounts", "dur": 6.2, "ev": {"list": 2.6}},
    {"id": "ai", "dur": 6.6, "ev": {"pills": 1.6}},
    {"id": "chat", "dur": 9.0, "ev": {"in1": 0.4, "tr1": 1.2, "type": 3.3, "typeEnd": 4.8, "panel": 5.1, "sent": 7.1}},
    {"id": "media", "dur": 5.6, "ev": {"vin": 0.2, "vclick": 0.9, "vdone": 1.7, "pin": 2.5, "pclick": 3.2, "pdone": 4.0}},
    {"id": "proxy", "dur": 5.2, "ev": {"ip1": 1.2, "ip2": 2.4}},
    {"id": "tpl", "dur": 5.0, "ev": {"click": 2.2}},
    {"id": "end", "dur": 5.0, "ev": {}},
]

pb.SCRIPT = {
    "en": {
        "hook": [{"t": "Too many chat apps and accounts? Meet GlotChat.", "at": 0.2}],
        "apps": [{"t": "WhatsApp, Telegram, Messenger, Instagram, Threads, Discord and BAND. All in one window.", "at": 0.2}],
        "accounts": [{"t": "Add several accounts for every app. Each one stays logged in, on its own.", "at": 0.2}],
        "ai": [{"t": "Turn on AI translation: top quality, every major language, and no per-message fees.", "at": 0.2}],
        "chat": [{"t": "Your customer writes English. You read Chinese.", "at": 0.3},
                 {"t": "You reply in Chinese. They read English.", "at": 3.4}],
        "media": [{"t": "Voice messages and photos? Translated into Chinese too.", "at": 0.2}],
        "proxy": [{"t": "Give every account its own proxy and IP address.", "at": 0.2}],
        "tpl": [{"t": "Save quick replies. Send them in one click, translated.", "at": 0.2}],
        "end": [{"t": ("GlotChat. Free seven day trial, at glotchat dot com.", "GlotChat. Free 7-day trial at glotchat.com"), "at": 0.3}],
    },
    "zh": {
        "hook": [{"t": "聊天软件太多、账号太多？试试 GlotChat。", "at": 0.2}],
        "apps": [{"t": "WhatsApp、Telegram、Messenger、Instagram、Threads、Discord、BAND，全在一个窗口。", "at": 0.2}],
        "accounts": [{"t": "每个应用都能添加多个账号，各自独立登录，互不影响。", "at": 0.2}],
        "ai": [{"t": "开启 AI 翻译：质量高，全球主流语言都支持，不按条收费。", "at": 0.2}],
        "chat": [{"t": "客户发英文，你看到的是中文。", "at": 0.3},
                 {"t": "你用中文回复，客户收到英文。", "at": 3.4}],
        "media": [{"t": "语音和图片里的文字，也能翻译成中文。", "at": 0.2}],
        "proxy": [{"t": "每个账号都能设置独立的代理和 IP。", "at": 0.2}],
        "tpl": [{"t": "保存常用回复，一键发送，自动翻译。", "at": 0.2}],
        "end": [{"t": ("GlotChat。访问 glotchat 点 com，免费试用 7 天。", "GlotChat。访问 glotchat.com，免费试用 7 天"), "at": 0.3}],
    },
}

IC = v15.IC
APPS7 = [["wa", "WhatsApp", "#25d366"], ["tg", "Telegram", "#229ed9"], ["ms", "Messenger", "linear-gradient(135deg,#0099ff,#a033ff 70%,#ff5280)"],
         ["ig", "Instagram", "linear-gradient(135deg,#feda75,#fa7e1e 25%,#d62976 55%,#962fbf 80%,#4f5bd5)"],
         ["th", "Threads", "#101010"], ["dc", "Discord", "#5865f2"], ["bd", "BAND", "#00c73c"]]
ICONS = dict(IC)
# Threads: GlotChat's own icon (static/shell.js), white on black
_sh = open(r"D:\polychat\static\shell.js", encoding="utf-8").read()
_m = re.search(r"threads: \{[^\n]*\n\s*svg: '(<svg[^']*</svg>)'", _sh)
ICONS["th"] = _m.group(1).replace("<svg ", '<svg fill="#fff" ', 1)


def text(lang):
    en = lang == "en"
    zh = not en
    return {
        "icons": ICONS, "acc": "#10b981", "apps7": APPS7,
        "rect": {"add": [450, 214, 1150, 785] if en else [450, 226, 1150, 775], "list": [0, 0, 400, 470],
                 "apps0": [443, 140, 1180, 655], "apps1": [820, 140, 1557, 655],
                 "ai": [458, 160, 1080, 418], "proxy": [1012, 662, 1560, 786] if en else [1012, 688, 1560, 808],
                 "tpl": [430, 312, 1008, 652], "tb": [400, 0, 1600, 70]},
        "steps": {
            "apps": {"t": '<span class="grad">7 chat apps</span>, one window' if en else '<span class="grad">7 款聊天软件</span>，一个窗口'},
            "accounts": {"t": 'Many <span class="grad">accounts</span>, all separate' if en else '<span class="grad">多账号</span>，互相独立'},
            "ai": {"t": '<span class="grad">AI translation</span> ✨' if en else '<span class="grad">AI 翻译</span> ✨'},
            "chat": {"t": 'Chat in <span class="grad">Chinese</span>' if en else '用<span class="grad">中文</span>聊全球'},
            "media": {"t": 'Voice &amp; photos <span class="grad">→ Chinese</span>' if en else '语音和图片 <span class="grad">→ 中文</span>'},
            "proxy": {"t": 'A <span class="grad">proxy &amp; IP</span> per account' if en else '每个账号<span class="grad">独立 IP</span>'},
            "tpl": {"t": '<span class="grad">Quick replies</span>' if en else '<span class="grad">快捷回复</span>'},
        },
        "hook": {"t1": "Too many apps?<br>Too many accounts?" if en else "软件太多？<br>账号太多？",
                 "t2": 'All in <span class="grad">one window</span>' if en else '全在<span class="grad">一个窗口</span>'},
        "accounts": {"ok": "✓ Each account: its own login" if en else "✓ 每个账号独立登录"},
        "ai": {"pills": (["✨ Top quality", "🌍 All major languages", "🔒 Offline & private", "💬 No per-message fees"] if en
                         else ["✨ 翻译质量高", "🌍 全球主流语言", "🔒 离线、私密", "💬 不按条收费"])},
        "chat": ai.text(lang)["chat"],
        "voice": ai.text(lang)["voice"],
        "photo": ai.text(lang)["photo"],
        "proxy": {"rows": ([["USA Customers", "140.238.32.108"], ["Russia Sales", "46.101.21.9"]] if en
                           else [["美国客户", "140.238.32.108"], ["俄罗斯客户", "46.101.21.9"]]), "ip": "IP"},
        "tpl": {"msg": ("Hello! Here is our latest price list. Orders over 500 pieces get a discount." if en else "您好！这是我们的最新价格表，500 件以上有优惠。"),
                "out": "Hello! Here is our latest price list. Orders over 500 pieces get a discount.",
                "label": "⚡ 1 click → sent in English" if en else "⚡ 一键发送 → 自动译成英文"},
        "end": {"line": "All your chat apps. Every language.<br>One window." if en else "所有聊天软件，所有语言，<br>一个窗口。",
                "cta": "glotchat.com", "sub": "Free 7-day trial · Windows 10 & 11" if en else "免费试用 7 天 · 支持 Windows 10 和 11",
                "legal": ("GlotChat is not affiliated with WhatsApp, Meta, Telegram, Discord or BAND." if en
                          else "GlotChat 与 WhatsApp、Meta、Telegram、Discord 或 BAND 无关联。")},
        "thumb": {"badge": "WhatsApp · Telegram · Instagram · +4" if en else "WhatsApp · Telegram · Instagram 等 7 款",
                  "t1": "All your accounts" if en else "一个窗口",
                  "t2": 'in <span class="grad">one window</span>' if en else '管理<span class="grad">所有账号</span>',
                  "sub": "✨ AI translation into Chinese · proxy per account" if en else "✨ AI 翻译成中文 · 每个账号独立 IP",
                  "zh": zh},
    }


pb.TEXT = {"en": text("en"), "zh": text("zh")}


def sfx(data):
    s = {x["id"]: x for x in data["sections"]}; ev = []
    h = s["hook"]["start"]
    ev += [("woosh", h + 0.1)] + [("pop", h + 0.5 + i * 0.18) for i in range(7)] + [("chime", h + s["hook"]["ev"]["win"])]
    a = s["apps"]
    ev += [("woosh", a["start"] + 0.2), ("tick", a["start"] + 1.0)]
    c = s["accounts"]
    ev += [("pop", c["start"] + 0.3), ("tick", c["start"] + 1.6), ("woosh", c["start"] + c["ev"]["list"]), ("chime", c["start"] + c["ev"]["list"] + 1.4)]
    x = s["ai"]
    ev += [("chime", x["start"] + 0.4)] + [("pop", x["start"] + x["ev"]["pills"] + i * 0.35) for i in range(4)]
    m = s["chat"]; e = m["ev"]
    ev += [("pop", m["start"] + e["in1"]), ("chime", m["start"] + e["tr1"]), ("pop", m["start"] + e["panel"]), ("woosh", m["start"] + e["sent"] - 0.1)]
    d = s["media"]; e = d["ev"]
    ev += [("pop", d["start"] + e["vin"]), ("tick", d["start"] + e["vclick"]), ("chime", d["start"] + e["vdone"]),
           ("pop", d["start"] + e["pin"]), ("tick", d["start"] + e["pclick"]), ("chime", d["start"] + e["pdone"])]
    p = s["proxy"]; e = p["ev"]
    ev += [("pop", p["start"] + 0.3), ("chime", p["start"] + e["ip1"]), ("chime", p["start"] + e["ip2"])]
    t = s["tpl"]
    ev += [("tick", t["start"] + t["ev"]["click"]), ("woosh", t["start"] + t["ev"]["click"] + 0.5)]
    ev += [("chime", s["end"]["start"] + 0.1)]
    return ev


pb.SFX_EVENTS = sfx


def assemble():
    src = open(os.path.join(HERE, "_ad161_src.html"), encoding="utf-8").read()
    css = open(os.path.join(HERE, "_ai161_base.css"), encoding="utf-8").read()
    open(os.path.join(HERE, "ad161.html"), "w", encoding="utf-8").write(src.replace("/*BASE*/", css))


def thumbs(langs):
    from playwright.sync_api import sync_playwright
    port = 8700 + (os.getpid() % 90)
    srv = pb.eb.server(port)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(channel="chrome")
            for lang in langs:
                pg = b.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
                pg.goto(f"http://127.0.0.1:{port}/_tools/ad/ad161.html?lang={lang}&thumb=1")
                pg.wait_for_function("window.READY === true", timeout=60000); pg.wait_for_timeout(400)
                out = os.path.join(pb.OUT, f"{pb.PREFIX}-{lang}-thumbnail.png")
                pg.screenshot(path=out); print("thumbnail", out, flush=True); pg.close()
            b.close()
    finally:
        srv.terminate()


if __name__ == "__main__":
    os.makedirs(pb.OUT, exist_ok=True)
    assemble()
    if "--thumb" in sys.argv:
        thumbs([a for a in sys.argv[1:] if not a.startswith("--")] or ["en", "zh"])
    else:
        pb.main()
