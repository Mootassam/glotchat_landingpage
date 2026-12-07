"""2026-12: add ai_engines / vs_others blocks to pricing, compare and translator pages (all languages). Run once."""
import re

TR = ["whatsapp-translator", "telegram-translator", "messenger-translator", "instagram-dm-translator",
      "discord-translator", "band-translator", "threads-translator", "ai-chat-translator", "all-in-one-messenger"]


def run(lang):
    f = f"src/content/{lang}.yaml"
    s = open(f, encoding="utf-8").read()
    done = []

    def add(pid, after_type, btype, soft):
        nonlocal s
        m = re.search(r"\n  " + re.escape(pid) + r":\n", s)
        if not m:
            return
        n = re.compile(r"\n  [a-z0-9_-]+:\n").search(s, m.end())
        a, b = m.end(), (n.start() if n else len(s))
        body = s[a:b]
        ind = "      " if "\n      - type: " in body else "    "
        if f"- type: {btype}\n" in body:
            return
        starts = [x.start() for x in re.finditer("\n" + ind + "- type: ", body)]
        if not starts:
            return
        if after_type:
            mm = re.search("\n" + ind + "- type: " + after_type + "\n", body)
            if not mm:
                return
            nxt = [x for x in starts if x > mm.start()]
        else:
            nxt = starts[1:]
        pos = a + (nxt[0] if nxt else len(body))
        text = "\n" + ind + "- type: " + btype + ("\n" + ind + "  soft: true" if soft else "")
        s = s[:pos] + text + s[pos:]
        done.append(pid)

    for p in TR:
        add(p, None, "ai_engines", True)
    add("pricing", "plans", "vs_others", True)
    add("pricing", "vs_others", "ai_engines", False)
    add("compare", None, "vs_others", False)
    open(f, "w", encoding="utf-8", newline="").write(s)
    print(lang, len(done), done)


for lang in ["en", "zh", "ru", "ar", "tr", "es", "pt"]:
    run(lang)
