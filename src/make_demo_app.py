"""The full-page demo (/zh/demo/) shows GlotChat's own screens. This copies them from the app's source (never changes it),
without comments and without the parts the demo doesn't use, and puts them with our small files into assets/demo-app/.

    PYTHONUTF8=1 python src/make_demo_app.py        after a GlotChat release that changed the interface, then build.py

The chats and texts (data.js) come from src/demo/zh.json + zh.yaml and are written by build.py.
"""
import json
import os
import re
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets", "demo-app")
SRC = os.path.join(HERE, "demo", "app")
APP = os.environ.get("GC_APP", "D:/polychat/static")
ESBUILD = os.environ.get("ESBUILD", "D:/quoteapp/node_modules/@esbuild/win32-x64/esbuild.exe")
read = lambda p: open(p, encoding="utf-8").read()


def small(text, loader):
    # comments and spaces go; names stay (after.js replaces some of shell.js' functions by name)
    r = subprocess.run([ESBUILD, "--minify-whitespace", "--minify-syntax", "--legal-comments=none", "--charset=utf8", "--loader=" + loader],
                       input=text.encode("utf-8"), capture_output=True)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
    return r.stdout.decode("utf-8")


def main():
    os.makedirs(os.path.join(OUT, "flags"), exist_ok=True)
    out = {}
    shell = read(os.path.join(APP, "shell.js")).replace("/static/flags/", "/assets/demo-app/flags/")
    # "+1" is measured with its number (without it the button could drop out of the clock row at some widths)
    shell = shell.replace("  more.hidden = false;\n  for (let i = kids.length - 1", "  more.hidden = false; more.querySelector('b').textContent = '+1';\n  for (let i = kids.length - 1")
    i18n, k = re.subn(r"  const RU = \{\n.*?\n  \};\n", "  const RU = {};\n", read(os.path.join(APP, "i18n.js")), count=1, flags=re.S)
    assert k == 1, "i18n.js changed: the Russian texts were not found"
    out["shell.js"], out["i18n.js"] = small(shell, "js"), small(i18n, "js")
    for f in ("app.css", "shell.css"):
        out[f] = small(read(os.path.join(APP, f)), "css")
    for f in ("bridge.js", "after.js", "stage.js"):
        out[f] = small(read(os.path.join(SRC, f)), "js")
    out["stage.css"] = small(read(os.path.join(SRC, "stage.css")), "css")
    for f, t in out.items():
        with open(os.path.join(OUT, f), "w", encoding="utf-8", newline="\n") as h:
            h.write(t)
    for f in ("zh", "en", "ru"):
        shutil.copyfile(os.path.join(APP, "flags", f + ".svg"), os.path.join(OUT, "flags", f + ".svg"))
    shutil.copytree(os.path.join(APP, "flags", "cc"), os.path.join(OUT, "flags", "cc"), dirs_exist_ok=True)      # the world clocks
    # the page: the app's own shell.html body, then our scripts
    body = re.search(r"<body>\n(.*?)\s*<script src=\"/static/i18n.js\">", read(os.path.join(APP, "shell.html")), re.S).group(1)
    log = json.loads(read(os.path.join(APP, "changelog.json")))
    keep = {"body": re.sub(r"<!--.*?-->\s*", "", body, flags=re.S), "version": log[0]["v"], "changelog": [{k: e[k] for k in ("v", "at", "zh") if k in e} for e in log[:8]]}
    with open(os.path.join(SRC, "from-app.json"), "w", encoding="utf-8", newline="\n") as h:
        json.dump(keep, h, ensure_ascii=False, indent=1)
    print("GlotChat", keep["version"], {f: len(t) // 1024 for f, t in out.items()}, "KB")


if __name__ == "__main__":
    main()
