"""GlotChat YouTube video (16:9, 1920x1080, ~92 s): multiple accounts on WhatsApp, Telegram, Messenger, Instagram and BAND
in one window, switching apps and accounts, translation both ways, no character limit, voice -> text, photo -> text,
a proxy IP per account, offline translation (no per-message fees). English + Chinese (the app's own Chinese interface).

Every GlotChat screen is a REAL screenshot of the app (_tools/ad/yt-cap/<lang>-*.png, originals in
D:/glotchat-marketing/youtube-multi/captures); the chats are drawn with GlotChat's own styles and words.

    python _tools/ad/yt_build.py en zh
    python _tools/ad/yt_build.py en --preview

Engine: promo_build.py (voice, music, sound effects), with a 960x540 page rendered at 2x.
Output: D:/glotchat-marketing/youtube-multi/glotchat-yt-<lang>-wide.mp4 (+ cover, voice-over, script)
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promo_build as pb  # noqa: E402
import v15_build as v15  # noqa: E402  (app icons)

pb.OUT = r"D:\glotchat-marketing\youtube-multi"
pb.WORK = os.path.join(pb.OUT, "_work")
pb.PAGE = "yt"
pb.PREFIX = "glotchat-yt"
pb.DRUMS_AT = 6.0
pb.COVER = "apps"
pb.CAPS = {"hook", "apps", "accounts", "add", "translate", "long", "voice", "photo", "proxy"}

pb.SECTIONS = [
    {"id": "hook", "dur": 6.0, "ev": {}},
    {"id": "apps", "dur": 17.0, "ev": {"seg": 3.4}},
    {"id": "accounts", "dur": 11.0, "ev": {"a2": 3.0, "a3": 5.0, "sw": 7.2}},
    {"id": "add", "dur": 7.0, "ev": {"done": 4.6}},
    {"id": "translate", "dur": 13.0, "ev": {"chat": 2.8, "in1": 3.2, "tr1": 3.9, "type": 5.4, "typeEnd": 7.2, "panel": 7.5, "sent": 10.2}},
    {"id": "long", "dur": 8.0, "ev": {"in": 0.3, "tr": 1.6}},
    {"id": "voice", "dur": 7.0, "ev": {"in": 0.3, "click": 1.6, "done": 2.7}},
    {"id": "photo", "dur": 7.0, "ev": {"in": 0.3, "click": 1.6, "done": 2.7}},
    {"id": "proxy", "dur": 9.0, "ev": {"b": 4.5}},
    {"id": "end", "dur": 7.0, "ev": {}},
]

pb.SCRIPT = {
    "en": {
        "hook": [{"t": "Running many chat accounts? GlotChat puts them all in one window, in every language.", "at": 0.4}],
        "apps": [{"t": "WhatsApp, Telegram, Messenger, Instagram and BAND.", "at": 0.4},
                 {"t": "Switch between them with one click.", "at": 5.6},
                 {"t": "And every message is translated into your language.", "at": 10.4}],
        "accounts": [{"t": "Add multiple accounts for every app.", "at": 0.3},
                     {"t": "Each one stays logged in, separately.", "at": 3.4},
                     {"t": "Press Control K to jump to any account.", "at": 7.2}],
        "add": [{"t": "To add one, click Add account, and scan the QR code.", "at": 0.4}],
        "translate": [{"t": "Customers write in their language. You read yours.", "at": 0.3},
                      {"t": "You reply in English. GlotChat shows the translation, and sends it in Spanish.", "at": 5.4}],
        "long": [{"t": "No character limits. Even long messages are translated in full.", "at": 0.4}],
        "voice": [{"t": "Voice messages become text, translated.", "at": 0.4}],
        "photo": [{"t": "Text in photos is read, and translated too.", "at": 0.4}],
        "proxy": [{"t": "Give each account its own proxy, and its own IP address.", "at": 0.3},
                  {"t": "Click Check to see which IP it uses.", "at": 4.8}],
        "end": [{"t": "Translation runs on your PC. No per-message fees.", "at": 0.3},
                {"t": ("Download GlotChat at glotchat dot com.", "Download GlotChat at glotchat.com"), "at": 3.6}],
    },
    "zh": {
        "hook": [{"t": "聊天账号太多？GlotChat 把它们放进一个窗口，还能翻译各种语言。", "at": 0.4}],
        "apps": [{"t": "WhatsApp、Telegram、Messenger、Instagram 和 BAND。", "at": 0.4},
                 {"t": "一键切换，随时查看。", "at": 5.6},
                 {"t": "每条消息，都自动翻译成你的语言。", "at": 10.4}],
        "accounts": [{"t": "每个应用，都能添加多个账号。", "at": 0.3},
                     {"t": "每个账号独立登录，互不影响。", "at": 3.4},
                     {"t": "按 Ctrl 加 K，快速找到任何账号。", "at": 7.2}],
        "add": [{"t": "点击添加账号，扫码登录就行。", "at": 0.4}],
        "translate": [{"t": "客户用他的语言，你看你的语言。", "at": 0.3},
                      {"t": "你用中文回复，先看翻译，再用西班牙语发出。", "at": 5.4}],
        "long": [{"t": "不限字数，长消息也能完整翻译。", "at": 0.4}],
        "voice": [{"t": "语音消息，转成文字并翻译。", "at": 0.4}],
        "photo": [{"t": "图片里的文字，也能识别并翻译。", "at": 0.4}],
        "proxy": [{"t": "每个账号可以设置自己的代理，使用不同的 IP。", "at": 0.3},
                  {"t": "点击检测，就能看到它使用的 IP。", "at": 4.8}],
        "end": [{"t": "翻译在你的电脑上运行，不按条收费。", "at": 0.3},
                {"t": ("访问 glotchat 点 com，下载 GlotChat。", "访问 glotchat.com，下载 GlotChat"), "at": 3.6}],
    },
}

IC = dict(v15.IC)
IC.update({"ok": "✓", "key": "⌘", "plus": "+", "eye": "👁", "pen": "✍", "long": "¶", "mic": "🎤", "img": "🔤", "ip": "🌍", "sh": "🔒"})
COL = {"wa": "#25d366", "tg": "#229ed9", "ms": "linear-gradient(135deg,#0099ff,#a033ff 70%,#ff5280)",
       "ig": "linear-gradient(135deg,#feda75,#fa7e1e 25%,#d62976 55%,#962fbf 80%,#4f5bd5)", "bd": "#00c73c"}


def text(lang):
    en = lang == "en"
    t = lambda a, b: a if en else b  # noqa: E731
    return {
        "icons": IC, "acc": "#10b981", "ph": t("Type a message", "输入消息"),
        "hook": {"title": t('All your chat accounts.<br><span class="grad">One window.</span><br>Every language.', '所有聊天账号，<br><span class="grad">一个窗口</span>，<br>各种语言。'),
                 "apps": [["wa", COL["wa"]], ["tg", COL["tg"]], ["ms", COL["ms"]], ["ig", COL["ig"]], ["bd", COL["bd"]]],
                 "sub": t("WhatsApp · Telegram · Messenger · Instagram · BAND", "WhatsApp · Telegram · Messenger · Instagram · BAND")},
        # chats shown when switching apps (the account each real screenshot has open)
        "apps": {
            "wa": {"who": "María López", "sub": t("online", "在线"), "col": "#e11d48", "tm": "10:42", "in": "Hola, ¿tienen esta camisa en talla L?",
                   "code": t("ES→EN", "ES→ZH"), "tr": t("Hi, do you have this shirt in size L?", "你好，这件衬衫有 L 码吗？")},
            "tg": ({"who": "Wang Lei", "sub": "online", "col": "#ef4444", "tm": "09:30", "in": "你好，明天可以发货吗？", "code": "ZH→EN", "tr": "Hi, can you ship tomorrow?"} if en else
                   {"who": "James Carter", "sub": "在线", "col": "#ef4444", "tm": "09:30", "in": "Hi, can you ship tomorrow?", "code": "EN→ZH", "tr": "你好，明天可以发货吗？"}),
            "ms": {"who": "Camille Martin", "sub": t("Active now", "在线"), "col": "#8b5cf6", "tm": "11:05", "in": "Bonjour, vous livrez en France ?",
                   "code": t("FR→EN", "FR→ZH"), "tr": t("Hello, do you deliver to France?", "你好，你们送货到法国吗？")},
            "ig": {"who": "Fatima Al Zahra", "sub": t("Active now", "在线"), "col": "#f97316", "tm": "12:18", "in": "مرحبا، هل هذا متوفر باللون الأسود؟",
                   "code": t("AR→EN", "AR→ZH"), "tr": t("Hi, is this available in black?", "你好，这个有黑色的吗？")},
            "bd": {"who": "Kim Min-jun", "sub": "Team Seoul" if en else "首尔团队", "col": "#10b981", "tm": "14:02", "in": "내일 회의는 오후 3시입니다.",
                   "code": t("KO→EN", "KO→ZH"), "tr": t("Tomorrow's meeting is at 3 PM.", "明天的会议在下午 3 点。")},
        },
        "translate": {
            "who": "María López", "sub": t("online", "在线"),
            "in1": "Hola, ¿tienen esta camisa en talla L?", "code1": t("ES→EN", "ES→ZH"), "tr1": t("Hi, do you have this shirt in size L?", "你好，这件衬衫有 L 码吗？"),
            "mine": t("Yes! Size L is in stock, and shipping is free.", "有的！L 码有现货，而且包邮。"),
            "out": "¡Sí! La talla L está disponible y el envío es gratis.",
            "backT": t("Yes! Size L is available and shipping is free.", "有的！L 码有货，而且免运费。"), "code2": t("EN", "ZH"),
            "sendIn": t("Send in <b>Spanish</b>", "以<b>西班牙语</b>发送"), "change": t("Change language", "更改语言"),
            "back": t("↩ They will read:", "↩ 对方将读到："), "wrote": t("You wrote:", "你写的是："), "edit": t("Edit", "编辑"),
            "orig": t("Send original", "发送原文"), "send": t("Send ➤", "发送 ➤"),
        },
        "long": {"text": "Hola, quiero hacer un pedido grande:\n- 20 camisas talla M\n- 15 camisas talla L\n- 10 chaquetas negras\n- 30 gorras azules\nEnvío a Madrid, por favor.\n¿Pueden enviarlo antes del viernes?",
                 "code": t("ES→EN", "ES→ZH"),
                 "tr": t("Hi, I want to place a big order:\n- 20 shirts size M\n- 15 shirts size L\n- 10 black jackets\n- 30 blue caps\nShipping to Madrid, please.\nCan you send it before Friday?",
                         "你好，我想下一个大订单：\n- 20 件 M 码衬衫\n- 15 件 L 码衬衫\n- 10 件黑色夹克\n- 30 顶蓝色帽子\n请寄到马德里。\n周五之前能发货吗？")},
        "voice": {"btn": t("🎤 Transcribe", "🎤 转文字"), "l1": "ES", "text": "¿Me puedes enviar el catálogo con los precios?", "code": t("ES→EN", "ES→ZH"),
                  "tr": t("Can you send me the catalog with the prices?", "你能把带价格的目录发给我吗？")},
        "photo": ({"btn": "🔤 Read text", "l1": "ZH", "paper": ["价格表", "T恤 ¥35", "衬衫 ¥58", "外套 ¥120"], "text": "价格表 T恤 ¥35 衬衫 ¥58 外套 ¥120",
                   "code": "ZH→EN", "tr": "Price list: T-shirt ¥35, shirt ¥58, jacket ¥120"} if en else
                  {"btn": "🔤 识别文字", "l1": "ES", "paper": ["Lista de precios", "Camiseta 12 €", "Camisa 18 €", "Chaqueta 39 €"],
                   "text": "Lista de precios Camiseta 12 € Camisa 18 € Chaqueta 39 €", "code": "ES→ZH", "tr": "价格表：T恤 12 欧元，衬衫 18 欧元，夹克 39 欧元"}),
        "proxy": {"off": 0 if en else 45, "ips": [[t("Sales EU", "欧洲销售"), "140.238.32.108"], [t("Shop UAE", "迪拜店铺"), "46.101.21.9"]]},
        "side": {
            "apps": {"n": t("5 APPS · 1 WINDOW", "5 个应用 · 1 个窗口"), "t": t('Every chat app,<br><span class="grad">one click away</span>', '所有聊天应用，<br><span class="grad">一键切换</span>'),
                     "pts": [["wa", COL["wa"], "WhatsApp"], ["tg", COL["tg"], "Telegram"], ["ms", COL["ms"], "Messenger"], ["ig", COL["ig"], "Instagram"], ["bd", COL["bd"], "BAND"]]},
            "accounts": {"n": t("MULTIPLE ACCOUNTS", "多账号"), "t": t('Many accounts<br><span class="grad">per app</span>', '每个应用<br><span class="grad">多个账号</span>'),
                         "pts": [["ok", "#10b981", t("Each account logged in on its own", "每个账号独立登录")], ["ok", "#0ea5e9", t("Switch in one click", "一键切换账号")],
                                 ["key", "#7c3aed", t("Ctrl + K: find any account", "Ctrl + K：快速找账号")]]},
            "add": {"n": t("ADD AN ACCOUNT", "添加账号"), "t": t('Add one in<br><span class="grad">seconds</span>', '几秒钟<br><span class="grad">添加账号</span>'),
                    "pts": [["plus", "#10b981", t("Click Add account", "点击添加账号")], ["pen", "#0ea5e9", t("Name it, pick the languages", "填写名称，选择语言")],
                            ["ok", "#7c3aed", t("Scan the QR code, done", "扫码登录，完成")]]},
            "translate": {"n": t("TRANSLATION", "翻译"), "t": t('Translated<br><span class="grad">both ways</span>', '<span class="grad">双向</span><br>自动翻译'),
                          "pts": [["eye", "#0ea5e9", t("You read your language", "你看你的语言")], ["pen", "#10b981", t("You reply in yours", "你用你的语言回复")],
                                  ["ok", "#7c3aed", t("Check it before it's sent", "发送前先确认译文")]]},
            "long": {"n": t("NO LIMITS", "不限字数"), "t": t('No character<br><span class="grad">limits</span>', '<span class="grad">不限</span><br>字数'),
                     "pts": [["long", "#0ea5e9", t("Long messages, in full", "长消息完整翻译")], ["ok", "#10b981", t("Every line translated", "每一行都翻译")],
                             ["sh", "#7c3aed", t("Runs offline on your PC", "在你的电脑上离线运行")]]},
            "voice": {"n": t("VOICE", "语音"), "t": t('Voice messages<br><span class="grad">→ text</span>', '语音消息<br><span class="grad">→ 文字</span>'),
                      "pts": [["mic", "#0ea5e9", t("Click Transcribe", "点击转文字")], ["ok", "#10b981", t("Read it as text", "直接看文字")],
                              ["eye", "#7c3aed", t("Translated for you", "自动翻译")]]},
            "photo": {"n": t("PHOTOS", "图片"), "t": t('Text in photos<br><span class="grad">→ translated</span>', '图片文字<br><span class="grad">→ 翻译</span>'),
                      "pts": [["img", "#f59e0b", t("Click Read text", "点击识别文字")], ["ok", "#10b981", t("Price lists, screenshots", "价目表、截图都行")],
                              ["eye", "#7c3aed", t("Translated for you", "自动翻译")]]},
            "proxy": {"n": t("PROXY", "代理"), "t": t('A different IP<br><span class="grad">per account</span>', '每个账号<br><span class="grad">不同 IP</span>'),
                      "pts": [["ip", "#0ea5e9", t("Own proxy for each account", "每个账号单独设置代理")], ["ok", "#10b981", t("Check shows the real IP", "检测显示真实 IP")]]},
        },
        "end": {"line": t("All your accounts. Every language. One window.", "所有账号，各种语言，一个窗口。"),
                "tiles": [["👥", t("Multiple accounts", "多账号")], ["🌐", t("Translation both ways", "双向翻译")], ["🎤", t("Voice → text", "语音转文字")],
                          ["🔤", t("Photo → text", "图片识别")], ["🌍", t("Proxy IP per account", "每账号独立 IP")]],
                "cta": "glotchat.com", "sub": t("Download for Windows 10 & 11 · Translation runs offline: no per-message fees", "支持 Windows 10 和 11 · 离线翻译，不按条收费"),
                "legal": t("GlotChat is not affiliated with WhatsApp, Meta, Telegram, Instagram or BAND.", "GlotChat 与 WhatsApp、Meta、Telegram、Instagram 或 BAND 无关联。")},
    }


pb.TEXT = {"en": text("en"), "zh": text("zh")}


def yt_sfx(data):
    s = {x["id"]: x for x in data["sections"]}; ev = [("woosh", 0.2)] + [("pop", 1.6 + i * 0.25) for i in range(5)]
    a = s["apps"]; seg = a["ev"]["seg"]
    ev += [("tick", a["start"] + i * seg + seg - 0.3) for i in range(4)] + [("pop", a["start"] + i * seg + 0.4) for i in range(5)]
    c = s["accounts"]; e = c["ev"]; ev += [("tick", c["start"] + e["a2"] - 0.25), ("tick", c["start"] + e["a3"] - 0.25), ("woosh", c["start"] + e["sw"])]
    d = s["add"]; ev += [("tick", d["start"] + 1.45), ("tick", d["start"] + 3.45), ("chime", d["start"] + d["ev"]["done"])]
    tr = s["translate"]; e = tr["ev"]; ev += [("tick", tr["start"] + 1.25), ("pop", tr["start"] + e["in1"]), ("pop", tr["start"] + e["panel"]), ("woosh", tr["start"] + e["sent"] - 0.1)]
    lg = s["long"]; ev += [("pop", lg["start"] + 0.3), ("chime", lg["start"] + lg["ev"]["tr"])]
    for k in ("voice", "photo"):
        m = s[k]; e = m["ev"]; ev += [("pop", m["start"] + e["in"]), ("tick", m["start"] + e["click"]), ("chime", m["start"] + e["done"])]
    p = s["proxy"]; ev += [("tick", p["start"] + 1.15), ("chime", p["start"] + 1.7), ("tick", p["start"] + p["ev"]["b"] + 1.15), ("chime", p["start"] + p["ev"]["b"] + 1.7)]
    ev += [("chime", s["end"]["start"] + 0.1)]
    return ev


pb.SFX_EVENTS = yt_sfx


def render(lang, fmt, port, audio, preview=False):
    """promo_build.render, for a 960x540 page (1920x1080 video)."""
    from playwright.sync_api import sync_playwright
    name = f"{pb.PREFIX}-{lang}-wide"
    data = json.load(open(os.path.join(HERE, f"{pb.PAGE}-{lang}.json"), encoding="utf-8"))
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 960, "height": 540}, device_scale_factor=2)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:{port}/_tools/ad/{pb.PAGE}.html?lang={lang}&record=1")
        pg.wait_for_function("window.READY === true", timeout=90000); pg.wait_for_timeout(300)
        if preview:
            d = os.path.join(pb.WORK, "preview"); os.makedirs(d, exist_ok=True)
            for s in data["sections"]:
                for f in (0.3, 0.65, 0.95):
                    t = s["start"] + s["dur"] * f
                    pg.evaluate(f"seekAd({t})"); pg.screenshot(path=os.path.join(d, f"{name}-{t:05.2f}-{s['id']}.png"))
            print(name, "preview", errs or "", flush=True); b.close(); return
        tmp = os.path.join(pb.WORK, "frames", name); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        n = int(round(data["duration"] * pb.FPS))
        for i in range(n):
            pg.evaluate(f"seekAd({i / pb.FPS})"); pg.screenshot(path=os.path.join(tmp, f"{i:05d}.png"))
        b.close()
    cov = next((s for s in data["sections"] if s["id"] == pb.COVER), data["sections"][-1])
    shutil.copy(os.path.join(tmp, f"{int((cov['start'] + cov['dur'] * 0.15) * pb.FPS):05d}.png"), os.path.join(pb.OUT, name + "-cover.png"))
    mp4 = os.path.join(pb.OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(pb.FPS), "-i", os.path.join(tmp, "%05d.png"), "-i", audio,
                    "-c:v", "libx264", "-preset", "medium", "-threads", "4", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4 + ".tmp.mp4"], check=True)
    try:
        os.replace(mp4 + ".tmp.mp4", mp4)
    except PermissionError:
        os.replace(mp4 + ".tmp.mp4", mp4[:-4] + "-new.mp4"); mp4 = mp4[:-4] + "-new.mp4"
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"{name}: {data['duration']:.1f}s, {os.path.getsize(mp4) // 1024} KB {errs or ''}", flush=True)


pb.render = render

if __name__ == "__main__":
    if "--fmt" not in sys.argv:
        sys.argv += ["--fmt", "wide"]
    pb.main()
