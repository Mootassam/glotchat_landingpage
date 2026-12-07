"""GlotChat story video #1 (9:16, YouTube Shorts content, not an ad): "Sam's day".
Sam runs many WhatsApp numbers in separate browser profiles + Telegram + BAND windows, copies every foreign message
into a translator, loses a big customer, finds GlotChat: all accounts (BAND too) in one window, translated inside.
Dark desktop style, chapters, word-by-word captions: looks nothing like the ads.

    python _tools/ad/story_build.py en zh --fmt story
    python _tools/ad/story_build.py en --fmt story --preview
Output: D:/glotchat-marketing/story-sam/glotchat-story-sam-<lang>-story.mp4
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promo_build as pb  # noqa: E402
import v15_build as v15  # noqa: E402  (the website's app icons)

pb.OUT = r"D:\glotchat-marketing\story-sam"
pb.WORK = os.path.join(pb.OUT, "_work")
pb.PAGE = "story"
pb.PREFIX = "glotchat-story-sam"
pb.DRUMS_AT = 30.5          # calm first half, the beat starts when GlotChat shows up
pb.COVER = "intro"
pb.SECTIONS = [
    {"id": "intro", "dur": 5.2, "ev": {"chips": [1.6, 1.8, 2.0, 2.2, 2.4, 2.6]}},
    {"id": "profiles", "dur": 9.2, "ev": {"prof": [0.5, 0.7, 0.9, 1.1, 1.3], "wins": [3.9, 4.2, 4.5, 4.8, 5.1, 5.4], "ram": 6.6}},
    {"id": "translate", "dur": 10.4, "ev": {"msg": 0.4, "copy": 3.0, "tr": 3.6, "paste": 4.3, "res": 4.7, "back": 5.9, "ff": 7.2}},
    {"id": "lost", "dur": 5.8, "ev": {"flood": [0.2, 0.45, 0.7, 0.95, 1.2], "left": 2.6}},
    {"id": "found", "dur": 5.4, "ev": {"type": 0.3, "typeEnd": 1.9, "result": 2.4, "click": 3.9}},
    {"id": "inside", "dur": 12.8, "ev": {"rail": 0.2, "list": 0.8, "band": 3.9, "msg": 4.6, "tr": 5.1, "type": 7.6, "out": 9.8}},
    {"id": "after", "dur": 7.2, "ev": {"before": 0.3, "after": 3.4}},
    {"id": "end", "dur": 5.6, "ev": {}},
]
pb.CAPS = {s["id"] for s in pb.SECTIONS}

pb.SCRIPT = {
    "en": {
        "intro": [{"t": "This is Sam.", "at": 0.3}, {"t": "He sells online, to customers in six countries.", "at": 1.5}],
        "profiles": [{"t": "Every WhatsApp number needs its own browser profile.", "at": 0.3},
                     {"t": "Telegram in one window, BAND in another…", "at": 4.0}, {"t": "His laptop can barely breathe.", "at": 6.6}],
        "translate": [{"t": "And every message in another language?", "at": 0.3},
                      {"t": "Copy. Open the translator. Paste. Copy the answer back.", "at": 3.0}, {"t": "All day long.", "at": 7.8}],
        "lost": [{"t": "One day, a big customer waited too long…", "at": 0.3}, {"t": "and bought somewhere else.", "at": 3.0}],
        "found": [{"t": "So Sam looked for a better way.", "at": 0.3}, {"t": "He found GlotChat.", "at": 2.7}],
        "inside": [{"t": "Now all his accounts live in one window.", "at": 0.3},
                   {"t": "WhatsApp, Telegram, Instagram, and even BAND.", "at": 3.3},
                   {"t": "Messages arrive already translated, and he replies in his own language.", "at": 6.7}],
        "after": [{"t": "No more browser profiles. No more copy and paste.", "at": 0.3}, {"t": "Just one window, and fast replies.", "at": 4.2}],
        "end": [{"t": "Want to work like Sam?", "at": 0.3}, {"t": ("Take a look at glotchat dot com.", "Take a look at glotchat.com.")}],
    },
    "zh": {
        "intro": [{"t": "这是小林。", "at": 0.3}, {"t": "他在网上卖货，客户来自六个国家。", "at": 1.5}],
        "profiles": [{"t": "每个 WhatsApp 号码，都要开一个浏览器账户。", "at": 0.3},
                     {"t": "Telegram 一个窗口，BAND 又一个……", "at": 4.0}, {"t": "电脑都快卡死了。", "at": 6.8}],
        "translate": [{"t": "客户发来外语消息怎么办？", "at": 0.3},
                      {"t": "复制，打开翻译，粘贴，再复制回去。", "at": 3.0}, {"t": "一整天都这样。", "at": 7.8}],
        "lost": [{"t": "有一天，一个大客户等太久……", "at": 0.3}, {"t": "去别家买了。", "at": 3.0}],
        "found": [{"t": "小林开始找更好的办法。", "at": 0.3}, {"t": "他找到了 GlotChat。", "at": 2.7}],
        "inside": [{"t": "现在，所有账号都在一个窗口里。", "at": 0.3},
                   {"t": "WhatsApp、Telegram、Instagram，连 BAND 也可以。", "at": 3.3},
                   {"t": "消息一进来就翻译好了，他直接用中文回复。", "at": 6.7}],
        "after": [{"t": "不用再开浏览器账户，不用再复制粘贴。", "at": 0.3}, {"t": "一个窗口，回复更快。", "at": 4.2}],
        "end": [{"t": "想像小林一样工作吗？", "at": 0.3}, {"t": ("看看 glotchat 点 com。", "看看 glotchat.com。")}],
    },
}

IC = v15.IC
APPS = {k: [k, n, c, IC[k]] for k, n, c in v15.APPS}   # wa tg ms ig dc bd
RAIL = ["wa", "tg", "bd", "ms", "ig", "dc"]
KO_IN = "안녕하세요! 다음 주까지 50박스 주문 가능할까요?"
KO_OUT = "네! 금요일까지 50박스 준비됩니다 📦"


def text(lang):
    en = lang == "en"
    who = "Sam" if en else "小林"
    return {
        "apps": APPS, "rail": RAIL, "who": who,
        "chap": (["1 · Meet Sam", "2 · Too many windows", "3 · Copy, paste, repeat", "4 · The lost customer", "5 · A better way",
                  "6 · One window", "7 · Before / after", ""] if en else
                 ["1 · 认识小林", "2 · 窗口太多", "3 · 复制，粘贴，重复", "4 · 丢掉的大客户", "5 · 更好的办法", "6 · 一个窗口", "7 · 之前 / 之后", ""]),
        "intro": {"role": "Online seller" if en else "网店卖家",
                  "chips": ["UAE", "Korea", "Spain", "Brazil", "Turkey", "Russia"] if en else ["阿联酋", "韩国", "西班牙", "巴西", "土耳其", "俄罗斯"]},
        "profiles": {"q": "Who's using this browser?" if en else "谁在使用此浏览器？",
                     "profs": [["WA Sales 1", "#22c55e"], ["WA Sales 2", "#0ea5e9"], ["WA Shop UAE", "#f59e0b"], ["WA Support", "#a855f7"], ["WA Export", "#ef4444"]]
                     if en else [["WA 销售1", "#22c55e"], ["WA 销售2", "#0ea5e9"], ["WA 迪拜店", "#f59e0b"], ["WA 客服", "#a855f7"], ["WA 出口", "#ef4444"]],
                     "wins": [["wa", "WhatsApp · Sales 1" if en else "WhatsApp · 销售1"], ["wa", "WhatsApp · Shop UAE" if en else "WhatsApp · 迪拜店"],
                              ["tg", "Telegram"], ["bd", "BAND · Korea" if en else "BAND · 韩国"], ["wa", "WhatsApp · Support" if en else "WhatsApp · 客服"],
                              ["ig", "Instagram"]],
                     "ram": "Memory 94%" if en else "内存 94%"},
        "translate": {"band": "BAND · Korea Wholesale" if en else "BAND · 韩国批发", "from": "Min-jun", "in": KO_IN,
                      "copy": "Ctrl + C", "paste": "Ctrl + V", "trT": "Translator" if en else "翻译",
                      "pair": "Korean → English" if en else "韩语 → 中文",
                      "res": "Hello! Can I order 50 boxes by next week?" if en else "你好！下周之前可以订 50 箱吗？",
                      "count": "Copy-pastes today" if en else "今天复制粘贴", "clock": ["09:00", "18:40"]},
        "lost": {"toasts": [["wa", "Shop UAE" if en else "迪拜店", "3"], ["tg", "Sales Asia" if en else "亚洲销售", "5"], ["bd", "Korea Wholesale" if en else "韩国批发", "2"],
                            ["wa", "Support" if en else "客服", "4"], ["ig", "shop.dubai", "6"]],
                 "msg": "Sorry, you took too long. I ordered from another supplier.",
                 "tr": None if en else "抱歉，你回复太慢了，我已经在别家下单了。", "loss": "Lost order: 50 boxes" if en else "丢单：50 箱"},
        "found": {"q": "all chat accounts in one window + translate" if en else "所有聊天账号 一个窗口 自动翻译",
                  "rt": "GlotChat: all your chat apps in one window" if en else "GlotChat：所有聊天应用，一个窗口",
                  "rd": "WhatsApp, Telegram, BAND, Instagram, Messenger, Discord, every chat translated." if en
                  else "WhatsApp、Telegram、BAND、Instagram、Messenger、Discord，每个聊天都能翻译。"},
        "inside": {"wa": [["Sales 1" if en else "销售1", "+971 50 123 4567"], ["Sales 2" if en else "销售2", "+44 7700 900123"],
                          ["Shop UAE" if en else "迪拜店", "+971 55 765 4321"], ["Support" if en else "客服", "+1 202 555 0143"], ["Export" if en else "出口", "+86 138 0013 8000"]],
                   "add": "Add account" if en else "添加账号", "band": "Korea Wholesale" if en else "韩国批发", "from": "Min-jun", "status": "online" if en else "在线",
                   "pair": "English ⇄ 한국어" if en else "中文 ⇄ 한국어", "in": KO_IN, "code": "KO→EN" if en else "KO→ZH",
                   "tr": "Hello! Can I order 50 boxes by next week?" if en else "你好！下周之前可以订 50 箱吗？",
                   "reply": "Yes! 50 boxes ready by Friday 📦" if en else "可以！周五前备好 50 箱 📦", "out": KO_OUT, "code2": "EN→KO" if en else "ZH→KO",
                   "ph": "Type in English…" if en else "用中文输入…", "sent": "Sent in Korean" if en else "已用韩语发送"},
        "after": {"b": "Before" if en else "之前", "a": "After" if en else "之后",
                  "bl": ["6 browser profiles", "A translator tab open all day", "Copy-paste, all day", "Slow replies, lost orders"] if en
                  else ["6 个浏览器账户", "翻译网页开一整天", "整天复制粘贴", "回复慢，丢订单"],
                  "al": ["1 window, every account", "Translation built in", "No copy-paste", "Replies in seconds"] if en
                  else ["1 个窗口，所有账号", "内置翻译", "不用复制粘贴", "几秒就能回复"]},
        "end": {"line": f"{who} now replies in seconds." if en else f"{who}现在几秒就能回复。",
                "cta": "See how it works" if en else "看看怎么用", "legal": ("GlotChat is not affiliated with WhatsApp, Meta, Telegram, Discord or NAVER BAND." if en
                                                                           else "GlotChat 与 WhatsApp、Meta、Telegram、Discord 或 NAVER BAND 无关联。")},
    }


pb.TEXT = {"en": text("en"), "zh": text("zh")}


def story_sfx(data):
    s = {x["id"]: x for x in data["sections"]}; ev = []
    ev += [("tick", s["intro"]["start"] + x) for x in s["intro"]["ev"]["chips"]]
    p = s["profiles"]; ev += [("tick", p["start"] + x) for x in p["ev"]["prof"]] + [("pop", p["start"] + x) for x in p["ev"]["wins"]]
    t = s["translate"]; e = t["ev"]
    ev += [("pop", t["start"] + e["msg"]), ("tick", t["start"] + e["copy"]), ("woosh", t["start"] + e["tr"]), ("tick", t["start"] + e["paste"]),
           ("woosh", t["start"] + e["back"])] + [("tick", t["start"] + e["ff"] + i * 0.25) for i in range(8)]
    ev += [("pop", s["lost"]["start"] + x) for x in s["lost"]["ev"]["flood"]] + [("woosh", s["lost"]["start"] + s["lost"]["ev"]["left"])]
    f = s["found"]; ev += [("pop", f["start"] + f["ev"]["result"]), ("tick", f["start"] + f["ev"]["click"]), ("chime", f["start"] + f["ev"]["click"] + 0.2)]
    i = s["inside"]; e = i["ev"]
    ev += [("tick", i["start"] + e["list"] + k * 0.2) for k in range(5)] + [("tick", i["start"] + e["band"]), ("pop", i["start"] + e["msg"]), ("woosh", i["start"] + e["out"] - 0.1)]
    a = s["after"]; ev += [("pop", a["start"] + a["ev"]["before"]), ("chime", a["start"] + a["ev"]["after"])]
    ev += [("chime", s["end"]["start"] + 0.2)]
    return ev


pb.SFX_EVENTS = story_sfx

if __name__ == "__main__":
    pb.main()
