"""GlotChat ad #5 (9:16, YouTube Shorts / Reels / TikTok): MULTIPLE ACCOUNTS on every app, in the real GlotChat look
(app rail + account list), translation, the main tools, and "Visit glotchat.com". No trial, no counts, no language number.

    python _tools/ad/accounts_build.py en zh --fmt story
    python _tools/ad/accounts_build.py en --fmt story --preview

Uses the engine of promo_build.py. Template: _tools/ad/accounts.html
Output: D:/glotchat-marketing/ads-accounts/glotchat-accounts-<lang>-story.mp4 (+ cover, voice-over, script)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promo_build as pb  # noqa: E402
import v15_build as v15  # noqa: E402  (the website's app icons)

pb.OUT = r"D:\glotchat-marketing\ads-accounts"
pb.WORK = os.path.join(pb.OUT, "_work")
pb.PAGE = "accounts"
pb.PREFIX = "glotchat-accounts"
pb.DRUMS_AT = 5.0
pb.CAPS = {"accounts", "notify", "chat", "feat"}

pb.SECTIONS = [
    {"id": "hook", "dur": 5.0, "ev": {"t": [0.15, 0.35, 0.55, 0.75, 0.95, 1.15], "no": 3.0}},
    {"id": "brand", "dur": 4.6, "ev": {}},
    {"id": "accounts", "dur": 10.4, "ev": {"rail": 0.15, "list": 0.9, "add": 2.5, "sw": [3.5, 6.7]}},
    {"id": "notify", "dur": 6.4, "ev": {"toasts": [0.4, 1.4, 2.4]}},
    {"id": "chat", "dur": 8.0, "ev": {"in1": 0.4, "tr1": 0.9, "in2": 1.6, "tr2": 2.1, "type": 3.4, "out": 5.6}},
    {"id": "feat", "dur": 6.6, "ev": {"pop": 0.15, "hl": [0.3, 2.2, 4.1]}},
    {"id": "end", "dur": 6.0, "ev": {}},
]

pb.SCRIPT = {
    "en": {
        "hook": [{"t": "Too many accounts, on too many apps?", "at": 0.25}, {"t": "Logging out, missing customers?", "at": 2.9}],
        "brand": [{"t": "Meet GlotChat.", "at": 0.3}, {"t": "Every account, every app, in one window."}],
        "accounts": [{"t": "Add all your WhatsApp accounts.", "at": 0.3},
                     {"t": "Telegram, Instagram, Messenger and Discord too.", "at": 3.5},
                     {"t": "Each one stays logged in, separate and safe.", "at": 7.1}],
        "notify": [{"t": "Messages from every account land in one place,", "at": 0.3}, {"t": "already translated.", "at": 3.5}],
        "chat": [{"t": "Your customer writes in Spanish. You read English.", "at": 0.3},
                 {"t": "You reply in your language, they read theirs.", "at": 4.2}],
        "feat": [{"t": "Voice notes become text.", "at": 0.3}, {"t": "Photos get translated.", "at": 2.2}, {"t": "Quick replies in one click.", "at": 4.1}],
        "end": [{"t": "See it for yourself.", "at": 0.3}, {"t": ("Visit glotchat dot com, and download GlotChat today.", "Visit glotchat.com and download GlotChat today.")}],
    },
    "zh": {
        "hook": [{"t": "账号太多，应用太多？", "at": 0.25}, {"t": "来回登录，错过客户？", "at": 2.9}],
        "brand": [{"t": "试试 GlotChat。", "at": 0.3}, {"t": "所有账号，所有应用，一个窗口。"}],
        "accounts": [{"t": "所有 WhatsApp 账号，都能加进来。", "at": 0.3},
                     {"t": "Telegram、Instagram、Messenger、Discord 也一样。", "at": 3.5},
                     {"t": "每个账号独立登录，安全分开。", "at": 7.1}],
        "notify": [{"t": "所有账号的消息，汇集一处，", "at": 0.3}, {"t": "而且已经翻译好。", "at": 3.5}],
        "chat": [{"t": "客户写西班牙语，你看到中文。", "at": 0.3}, {"t": "你用中文回复，客户读到西班牙语。", "at": 4.2}],
        "feat": [{"t": "语音变文字。", "at": 0.3}, {"t": "图片能翻译。", "at": 2.2}, {"t": "快捷回复，一键发送。", "at": 4.1}],
        "end": [{"t": "眼见为实。", "at": 0.3}, {"t": ("访问 glotchat 点 com，立即下载。", "访问 glotchat.com，立即下载。")}],
    },
}

IC = v15.IC
RAIL = [["wa", "WhatsApp", "#25d366"], ["tg", "Telegram", "#229ed9"], ["ms", "Messenger", "linear-gradient(135deg,#0099ff,#a033ff 60%,#ff5280)"],
        ["ig", "Instagram", "linear-gradient(135deg,#feda75,#fa7e1e 25%,#d62976 55%,#962fbf 80%,#4f5bd5)"], ["dc", "Discord", "#5865f2"]]

ACC = {
    "en": {
        0: [["Sales EU", "+44 7700 900123"], ["Support", "+1 202 555 0143"], ["Shop UAE", "+971 50 123 4567"], ["Export", "+86 138 0013 8000"],
            ["Store BR", "+55 11 91234 5678"], ["B2B DE", "+49 151 2345 6789"]],
        1: [["Sales Asia", "@sales_asia"], ["VIP Clients", "@vip_clients"], ["Support TG", "@help_desk"], ["Wholesale", "@wholesale_hub"]],
        3: [["shop.dubai", "Instagram shop"], ["store.brazil", "Instagram shop"], ["brand.official", "Brand account"]],
    },
    "zh": {
        0: [["欧洲销售", "+44 7700 900123"], ["客服", "+1 202 555 0143"], ["迪拜店铺", "+971 50 123 4567"], ["出口", "+86 138 0013 8000"],
            ["巴西门店", "+55 11 91234 5678"], ["德国批发", "+49 151 2345 6789"]],
        1: [["亚洲销售", "@sales_asia"], ["VIP 客户", "@vip_clients"], ["客服 TG", "@help_desk"], ["批发", "@wholesale_hub"]],
        3: [["shop.dubai", "Instagram 店铺"], ["store.brazil", "Instagram 店铺"], ["brand.official", "品牌账号"]],
    },
}


def text(lang):
    en = lang == "en"
    return {
        "rail": [[k, n, c, IC[k]] for k, n, c in RAIL],
        "railLab": {"add": "Add app" if en else "添加应用", "all": "All apps" if en else "所有应用", "tpl": "Templates" if en else "快捷回复",
                    "lang": "Languages" if en else "语言", "set": "Settings" if en else "设置"},
        "acc": ACC[lang], "addAcc": "Add account" if en else "添加账号", "all": "All" if en else "所有", "unread": "Unread" if en else "未读",
        "hook": {"title": 'Too many accounts<br>on <span class="grad">too many apps</span>?' if en else '账号太多，<br><span class="grad">应用太多</span>？',
                 "no": "Logging out, missing customers 😩" if en else "来回登录，错过客户 😩",
                 "cards": [[0, "Sales EU", 4], [1, "Sales Asia", 6], [0, "Shop UAE", 3], [3, "shop.dubai", 5], [2, "Brand page", 2], [4, "Community", 8]]
                 if en else [[0, "欧洲销售", 4], [1, "亚洲销售", 6], [0, "迪拜店铺", 3], [3, "shop.dubai", 5], [2, "品牌主页", 2], [4, "社群", 8]],
                 "out": "Logged out" if en else "已退出登录"},
        "brand": {"line": "Every account. Every app.<br>One window." if en else "所有账号，所有应用，<br>一个窗口。"},
        "accounts": {"title": 'Multiple accounts. <span class="grad">Every app.</span>' if en else '多账号，<span class="grad">全应用</span>',
                     "safe": "Each account: own login · own notifications" if en else "每个账号：独立登录 · 独立通知"},
        "notify": {"title": 'Every account. <span class="grad">One inbox.</span>' if en else '所有账号，<span class="grad">一处收消息</span>',
                   "toasts": [[0, "Shop UAE", "Fatima Al Zahra", "#8b5cf6", "شكرا جزيلا، متى يصل الطلب؟", "AR→EN" if en else "AR→ZH",
                               "Thank you! When will the order arrive?" if en else "非常感谢！订单什么时候到？"],
                              ([1, "Sales Asia", "Wang Lei", "#ef4444", "你好，明天可以发货吗？", "ZH→EN", "Hi, can you ship tomorrow?"] if en else
                               [1, "亚洲销售", "Tanaka", "#ef4444", "明日発送できますか？", "JA→ZH", "明天可以发货吗？"]),
                              [3, "shop.dubai", "Ahmet Yılmaz", "#f97316", "Merhaba, fiyat ne kadar?", "TR→EN" if en else "TR→ZH",
                               "Hi, what's the price?" if en else "你好，多少钱？"]]},
        "chat": {"title": 'Translated <span class="grad">both ways</span>' if en else '<span class="grad">双向</span>即时翻译',
                 "acc": "Sales EU" if en else "欧洲销售", "num": "+44 7700 900123", "conn": "Connected" if en else "已连接",
                 "who": "María López", "status": "online" if en else "在线", "auto": "Auto · Spanish" if en else "自动 · 西班牙语",
                 "tpl": "Templates" if en else "快捷回复", "pair": "English" if en else "中文",
                 "in1": "Hola, ¿tienen esta camisa en talla L?", "code1": "ES→EN" if en else "ES→ZH",
                 "tr1": "Hi, do you have this shirt in size L?" if en else "你好，这件衬衫有 L 码吗？",
                 "in2": "¿Cuánto cuesta el envío a Madrid?", "tr2": "How much is shipping to Madrid?" if en else "寄到马德里运费多少？",
                 "reply": "Yes, we have size L! Shipping to Madrid is free this week." if en else "有 L 码！本周寄到马德里免运费。",
                 "out": "¡Sí, tenemos la talla L! El envío a Madrid es gratis esta semana.",
                 "wrote": "You wrote" if en else "你写的", "placeholder": "Type a message" if en else "输入消息"},
        "feat": {"title": 'Everything <span class="grad">you need</span>' if en else '你需要的，<span class="grad">全都有</span>',
                 "tiles": ([["👥", "#dcfce7", "Multiple accounts", "Every app, one window"], ["🌐", "#e0f2fe", "Auto-translate", "Both ways, many languages"],
                            ["🎤", "#fce7f3", "Voice → text", "Read voice notes, translated"], ["📷", "#fef3c7", "Photo → text", "Text in photos, translated"],
                            ["⚡", "#ede9fe", "Quick replies", "Saved answers, one click"], ["✅", "#d1fae5", "Check before send", "See what they will read"]]
                           if en else
                           [["👥", "#dcfce7", "多账号", "所有应用，一个窗口"], ["🌐", "#e0f2fe", "自动翻译", "双向翻译，多种语言"],
                            ["🎤", "#fce7f3", "语音 → 文字", "语音消息，翻译成文字"], ["📷", "#fef3c7", "图片 → 文字", "图片里的文字也能翻译"],
                            ["⚡", "#ede9fe", "快捷回复", "常用回复，一键发送"], ["✅", "#d1fae5", "发送前核对", "知道客户会读到什么"]]),
                 "hl": [2, 3, 4]},
        "end": {"line": "All your accounts. Every language.<br>One window." if en else "所有账号，各种语言，<br>一个窗口。",
                "cta": "Visit glotchat.com" if en else "访问 glotchat.com", "sub": "Download for Windows 10 & 11" if en else "下载 Windows 10 和 11 版",
                "legal": ("GlotChat is not affiliated with WhatsApp, Meta, Telegram or Discord." if en
                          else "GlotChat 与 WhatsApp、Meta、Telegram 或 Discord 无关联。")},
    }


pb.TEXT = {"en": text("en"), "zh": text("zh")}


def acc_sfx(data):
    s = {x["id"]: x for x in data["sections"]}; ev = []
    ev += [("pop", s["hook"]["start"] + b) for b in s["hook"]["ev"]["t"]]
    ev += [("woosh", s["brand"]["start"] + 0.05), ("chime", s["brand"]["start"] + 0.45)]
    a = s["accounts"]; e = a["ev"]
    ev += [("tick", a["start"] + e["list"] + i * 0.22) for i in range(6)] + [("pop", a["start"] + e["add"])]
    for w in e["sw"]:
        ev += [("tick", a["start"] + w)] + [("tick", a["start"] + w + 0.4 + i * 0.2) for i in range(3)]
    ev += [("pop", s["notify"]["start"] + x) for x in s["notify"]["ev"]["toasts"]]
    c = s["chat"]; e = c["ev"]
    ev += [("pop", c["start"] + e["in1"]), ("pop", c["start"] + e["in2"]), ("woosh", c["start"] + e["out"] - 0.1)]
    f = s["feat"]
    ev += [("tick", f["start"] + 0.15 + i * 0.12) for i in range(6)] + [("pop", f["start"] + x) for x in f["ev"]["hl"]]
    ev += [("chime", s["end"]["start"] + 0.1)]
    return ev


pb.SFX_EVENTS = acc_sfx

if __name__ == "__main__":
    pb.main()
