"""GlotChat 1.6 full tutorial video (16:9, 1920x1080, ~5 min), English + Chinese. Chinese sellers: they write Chinese.

Step by step from a fresh install: download languages, add two WhatsApp accounts (customers in Chinese/English and
German), connect with the QR code, translate chats both ways, voice and photos, the top bar, more apps (Telegram,
BAND, Messenger, Instagram) with several accounts each, a proxy per account, more options.

Every GlotChat screen is a REAL screenshot of the app (tut-cap/<lang>-*.png, 1280x720 CSS @2x, made by the scratchpad
tutcap.js driver on an isolated test copy) with the exact position of every button (tut-cap/<lang>-rects.json).
The timeline is driven by the voice: every line is spoken first, then the cursor, clicks and screens are timed to
the line that talks about them (tut.html reads the line times).

    python _tools/ad/tut_build.py en zh
    python _tools/ad/tut_build.py en --preview          voice + timeline + still frames
    python _tools/ad/tut_build.py en --skip-voice       reuse the voice/timeline already made

Output: D:/glotchat-marketing/tutorial/glotchat-tutorial-<lang>.mp4 (+ cover, voice-over, script, chapters)
"""
import json
import os
import shutil
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import explainer_build as eb  # noqa: E402
import promo_build as pb  # noqa: E402

OUT = r"D:\glotchat-marketing\tutorial-161"
WORK = os.path.join(OUT, "_work")
FPS = 30
pb.DRUMS_AT = 1e9          # calm music under a tutorial: no hats

# every section: chapter chip + lines. A line: t = text (or (spoken, shown)), min = shortest slot (s) for its action,
# pre = pause before it. The section lasts until its last line ends + tail.
S = {
    "en": [
        {"id": "intro", "chip": "", "tail": 0.6, "lines": [
            {"t": "Welcome! In this video, I'll show you how to set up GlotChat, step by step.", "pre": 0.6},
            {"t": "We'll turn on AI translation, add your WhatsApp accounts, translate chats, add more apps, set a proxy, and see the plans.", "min": 7.0}]},
        {"id": "ai", "chip": "Step 1 · Turn on AI translation", "tail": 0.6, "lines": [
            {"t": "Step one: turn on AI translation. Click Languages, on the left.", "min": 4.2},
            {"t": "AI translation is already selected. It gives the best quality, and it works offline.", "min": 4.2},
            {"t": "Click Download AI. You only need to do this once.", "min": 3.8},
            {"t": "Wait a few minutes for the download. You can keep chatting meanwhile.", "min": 4.6},
            {"t": "Done! All major languages are ready. Nothing else to download.", "min": 3.8},
            {"t": "Want to test it? In Try a translation, type any message, and read it in Chinese.", "min": 5.2}]},
        {"id": "acc1", "chip": "Step 2 · Add a WhatsApp account", "tail": 0.4, "lines": [
            {"t": "Step two: add your first WhatsApp account. Click Add account.", "min": 4.0},
            {"t": "Give it a name, for example: USA Customers.", "min": 4.2},
            {"t": "Under I write in, choose your own language: Chinese.", "min": 3.8},
            {"t": "Under Customers speak, choose your customer's language: English.", "min": 4.0},
            {"t": "Then click Add and connect WhatsApp.", "min": 2.8}]},
        {"id": "connect1", "chip": "Step 2 · Connect: scan the QR code", "tail": 0.6, "lines": [
            {"t": "A QR code appears. Now take the phone with this WhatsApp number.", "min": 3.6},
            {"t": "Forgot the steps? Click here, at the top, and GlotChat shows them.", "min": 4.2},
            {"t": "Open WhatsApp on the phone. On Android, tap the three dots, then Linked devices. On iPhone: Settings, then Linked devices.", "min": 7.0},
            {"t": "Tap Link a device, and point the phone at the QR code.", "min": 4.2},
            {"t": "Done! The account is connected, and it stays logged in on this PC.", "min": 3.6}]},
        {"id": "acc2", "chip": "Step 2 · A second account", "tail": 0.6, "lines": [
            {"t": "Now let's add a second WhatsApp account, for Russian customers. Click Add account again.", "min": 4.5},
            {"t": "Name it: Russia Sales.", "min": 3.8},
            {"t": "I write in: Chinese. And Customers speak: Russian.", "min": 5.0},
            {"t": "Click Add and connect, and scan the QR code with the second phone.", "min": 5.0},
            {"t": "Now both accounts are on the left. Each one has its own login, completely separate.", "min": 4.0}]},
        {"id": "chat1", "chip": "Translate chats", "tail": 0.6, "lines": [
            {"t": "Let's chat. Open USA Customers. A customer writes in English.", "min": 3.8},
            {"t": "The AI translates it into Chinese for you, right under the message.", "min": 3.5},
            {"t": "Type your reply in Chinese, as usual.", "min": 3.8},
            {"t": "Before it's sent, you see the English translation the customer will read.", "min": 4.2},
            {"t": "Click Send. The customer receives it in English.", "min": 3.4}]},
        {"id": "chat2", "chip": "Text · voice · photos", "tail": 0.8, "lines": [
            {"t": "Now switch to Russia Sales. This customer writes in Russian, and you read it in Chinese.", "min": 4.8},
            {"t": "You reply in Chinese, and the customer gets Russian.", "min": 5.6},
            {"t": "Voice messages: click Transcribe. The voice becomes text, translated into Chinese.", "min": 4.8},
            {"t": "Photos too: click Read text, and the text in the picture is translated.", "min": 4.8}]},
        {"id": "header", "chip": "The top bar", "tail": 0.5, "lines": [
            {"t": "Now, the bar at the top. This switch turns translation on or off, for this account.", "min": 4.0},
            {"t": "This is the language you write in,", "min": 2.2},
            {"t": "and this is your customer's language. You can change both at any time.", "min": 3.6},
            {"t": "This arrow swaps the two languages.", "min": 2.6},
            {"t": "This button opens the account's settings. And here, more options, like reload or full screen.", "min": 4.6}]},
        {"id": "apps", "chip": "Step 3 · More apps", "tail": 0.6, "lines": [
            {"t": "Step three: more apps. Click Add app, on the left.", "min": 3.4},
            {"t": "Here are all the apps: WhatsApp, Telegram, Messenger, Instagram, Threads, Discord and BAND. Turn one on, or click Add account.", "min": 6.5},
            {"t": "Every app can have several accounts. Here's Telegram, with three accounts.", "min": 4.0},
            {"t": "BAND,", "min": 1.6},
            {"t": "Messenger,", "min": 1.6},
            {"t": "and Instagram. Switch between apps and accounts in one click.", "min": 3.6}]},
        {"id": "proxy", "chip": "Step 4 · Proxy IP", "tail": 0.6, "lines": [
            {"t": "Step four: a proxy, so each account can have its own IP address. Click the settings button, at the top.", "min": 5.0},
            {"t": "Paste your proxy here, with the user name and password.", "min": 3.8},
            {"t": "Click Check. GlotChat tests it, and shows the IP address the account will use.", "min": 4.4},
            {"t": "Then click Save. And if you make a mistake, nothing freezes: just fix it and save again.", "min": 4.6}]},
        {"id": "options", "chip": "More options", "tail": 0.6, "lines": [
            {"t": "A few more options. In the same settings, choose how your replies are sent: Preview, Instant, or Off.", "min": 5.6},
            {"t": "Press Control K to find any account, fast.", "min": 3.4},
            {"t": "Quick replies are ready answers. They're translated like everything you write.", "min": 4.0},
            {"t": "And in Settings, you can switch GlotChat between English and Chinese.", "min": 3.8}]},
        {"id": "buy", "chip": "Plans & payment", "tail": 0.6, "lines": [
            {"t": "When your free trial ends, GlotChat shows the plans. Choose monthly or yearly, and the plan you need.", "min": 5.6},
            {"t": "Then pay with USDT, and GlotChat unlocks by itself. Or pay via Telegram, and our team helps you.", "min": 6.0},
            {"t": "Your accounts and settings stay exactly as they are.", "min": 3.2}]},
        {"id": "end", "chip": "", "tail": 2.4, "lines": [
            {"t": "That's it! All your accounts, every language, in one window.", "pre": 0.4},
            {"t": ("Download GlotChat at glotchat dot com.", "Download GlotChat at glotchat.com")}]},
    ],
    "zh": [
        {"id": "intro", "chip": "", "tail": 0.6, "lines": [
            {"t": "大家好！这个视频一步一步教你怎么设置 GlotChat。", "pre": 0.6},
            {"t": "开启 AI 翻译，添加 WhatsApp 账号，翻译聊天，添加更多应用，设置代理，还有套餐和付款。", "min": 7.0}]},
        {"id": "ai", "chip": "第 1 步 · 开启 AI 翻译", "tail": 0.6, "lines": [
            {"t": "第一步：开启 AI 翻译。点击左边的“语言”。", "min": 4.2},
            {"t": "已经默认选择了“AI 翻译”。翻译质量最好，而且离线就能用。", "min": 4.2},
            {"t": "点击“下载 AI”。只需要下载一次。", "min": 3.8},
            {"t": "等几分钟下载完成。下载的时候，你可以照常聊天。", "min": 4.6},
            {"t": "好了！所有主流语言都已就绪，不用再下载别的。", "min": 3.8},
            {"t": "想试一试？在“试一试翻译”里输入任何消息，马上看到中文。", "min": 5.2}]},
        {"id": "acc1", "chip": "第 2 步 · 添加 WhatsApp 账号", "tail": 0.4, "lines": [
            {"t": "第二步：添加第一个 WhatsApp 账号。点击“添加账号”。", "min": 4.0},
            {"t": "给它起个名字，比如：美国客户。", "min": 3.4},
            {"t": "“我使用的语言”，选择你自己的语言：中文。", "min": 3.8},
            {"t": "“客户使用的语言”，选择客户的语言：英语。", "min": 4.0},
            {"t": "然后点击“添加并连接 WhatsApp”。", "min": 2.8}]},
        {"id": "connect1", "chip": "第 2 步 · 扫码连接", "tail": 0.6, "lines": [
            {"t": "这时会出现一个二维码。拿出这个 WhatsApp 号码的手机。", "min": 3.6},
            {"t": "忘了步骤？点击上面这里，GlotChat 会告诉你怎么做。", "min": 4.2},
            {"t": "在手机上打开 WhatsApp。安卓手机：点右上角的三个点，再点“已关联的设备”。苹果手机：设置，然后“已关联的设备”。", "min": 7.0},
            {"t": "点击“关联新设备”，用手机对准二维码扫描。", "min": 4.2},
            {"t": "完成！账号连接好了，而且会一直保持登录。", "min": 3.6}]},
        {"id": "acc2", "chip": "第 2 步 · 第二个账号", "tail": 0.6, "lines": [
            {"t": "接着添加第二个 WhatsApp 账号，给俄罗斯客户用。再点一次“添加账号”。", "min": 4.5},
            {"t": "名字叫：俄罗斯客户。", "min": 3.0},
            {"t": "我使用的语言：中文。客户使用的语言：俄语。", "min": 4.6},
            {"t": "点击“添加并连接”，用第二部手机扫码。", "min": 5.0},
            {"t": "现在左边有两个账号，每个账号独立登录，互不影响。", "min": 4.0}]},
        {"id": "chat1", "chip": "翻译聊天", "tail": 0.6, "lines": [
            {"t": "开始聊天。打开“美国客户”。客户发来一条英文消息。", "min": 3.8},
            {"t": "AI 会自动翻译成中文，显示在消息下面。", "min": 3.5},
            {"t": "你直接用中文回复就行。", "min": 3.8},
            {"t": "发送之前，可以先看到客户会收到的英文译文。", "min": 4.2},
            {"t": "点击发送，客户收到的就是英文。", "min": 3.4}]},
        {"id": "chat2", "chip": "文字 · 语音 · 图片", "tail": 0.8, "lines": [
            {"t": "切换到“俄罗斯客户”。这个客户用俄语写，你看到的是中文。", "min": 4.8},
            {"t": "你用中文回复，客户收到的是俄语。", "min": 5.6},
            {"t": "语音消息：点击“转文字”，语音就变成文字，并翻译成中文。", "min": 4.8},
            {"t": "图片也可以：点击“识别文字”，图片里的文字也会被翻译。", "min": 4.8}]},
        {"id": "header", "chip": "顶部工具栏", "tail": 0.5, "lines": [
            {"t": "再看看顶部这一栏。这个开关可以打开或关闭这个账号的翻译。", "min": 4.0},
            {"t": "这是你使用的语言，", "min": 2.2},
            {"t": "这是客户使用的语言，随时都可以更改。", "min": 3.6},
            {"t": "这个箭头，可以把两种语言互换。", "min": 2.6},
            {"t": "这个按钮打开账号设置；这里还有更多选项，比如重新加载和全屏。", "min": 4.6}]},
        {"id": "apps", "chip": "第 3 步 · 更多应用", "tail": 0.6, "lines": [
            {"t": "第三步：添加更多应用。点击左边的“添加应用”。", "min": 3.4},
            {"t": "这里有所有应用：WhatsApp、Telegram、Messenger、Instagram、Threads、Discord 和 BAND。打开开关，或者点击“添加账号”。", "min": 6.5},
            {"t": "每个应用都可以有多个账号。比如 Telegram，有三个账号。", "min": 4.0},
            {"t": "BAND，", "min": 1.6},
            {"t": "Messenger，", "min": 1.6},
            {"t": "还有 Instagram。一键就能切换应用和账号。", "min": 3.6}]},
        {"id": "proxy", "chip": "第 4 步 · 代理 IP", "tail": 0.6, "lines": [
            {"t": "第四步：设置代理，让每个账号使用不同的 IP。点击顶部的设置按钮。", "min": 5.0},
            {"t": "在这里粘贴你的代理，包括用户名和密码。", "min": 3.8},
            {"t": "点击“检测”，GlotChat 会测试代理，并显示账号使用的 IP 地址。", "min": 4.4},
            {"t": "然后点击“保存”。就算填错了也不会卡住，改好再保存就行。", "min": 4.6}]},
        {"id": "options", "chip": "更多功能", "tail": 0.6, "lines": [
            {"t": "还有几个实用功能。在同一个设置里，可以选择发送方式：预览、即时或关闭。", "min": 5.6},
            {"t": "按 Ctrl 加 K，快速找到任何账号。", "min": 3.4},
            {"t": "快捷回复就是常用的回答，也会像你写的消息一样自动翻译。", "min": 4.0},
            {"t": "在“设置”里，还可以把 GlotChat 切换成中文或英文。", "min": 3.8}]},
        {"id": "buy", "chip": "套餐与付款", "tail": 0.6, "lines": [
            {"t": "免费试用结束后，GlotChat 会显示套餐。选择按月或按年，再选你需要的套餐。", "min": 5.6},
            {"t": "然后用 USDT 付款，GlotChat 会自动解锁；也可以通过 Telegram 付款，我们的团队会帮你。", "min": 6.0},
            {"t": "你的账号和设置都会原样保留。", "min": 3.2}]},
        {"id": "end", "chip": "", "tail": 2.4, "lines": [
            {"t": "就这么简单！所有账号，各种语言，一个窗口搞定。", "pre": 0.4},
            {"t": ("访问 glotchat 点 com，下载 GlotChat。", "访问 glotchat.com，下载 GlotChat")}]},
    ],
}
import _tut16_ru_script as RUS  # noqa: E402
S["ru"] = RUS.RU
GAP = 0.35
VOICE_PY = r"D:\gc-voicetest\venv\Scripts\python.exe"     # Chatterbox Multilingual (MIT), its own built-in voice


def ru_voice():
    """Russian: every line is spoken once by Chatterbox (in its own venv, on the graphics card) and kept in a cache"""
    import hashlib
    cache = os.path.join(WORK, "ru-voice")
    os.makedirs(cache, exist_ok=True)
    key = lambda t: hashlib.sha1(t.encode("utf-8")).hexdigest()[:14]
    todo = []
    for s in S["ru"]:
        for ln in s["lines"]:
            t = RUS.spoken(ln["t"][0] if isinstance(ln["t"], tuple) else ln["t"])
            todo.append({"id": key(t), "text": t})
    jp = os.path.join(WORK, "ru-lines.json")
    json.dump(todo, open(jp, "w", encoding="utf-8"), ensure_ascii=False)
    env = dict(os.environ, HF_HOME=r"D:\gc-voicetest\hf", PYTHONIOENCODING="utf-8")
    subprocess.run([VOICE_PY, r"D:\gc-voicetest\ru_say.py", jp, cache], check=True, env=env, cwd=r"D:\gc-voicetest")

    def say(text, sp):
        a, sr = sf.read(os.path.join(cache, key(RUS.spoken(text)) + ".wav"), dtype="float32")
        if a.ndim > 1:
            a = a.mean(axis=1)
        return a, sr
    return say


def timeline(lang, speed):
    say = ru_voice() if lang == "ru" else pb.voice_model(lang)
    d = os.path.join(WORK, lang); os.makedirs(d, exist_ok=True)
    t, secs, track = 0.0, [], []
    for s in S[lang]:
        lt, lines, caps = 0.25, [], []
        for i, ln in enumerate(s["lines"]):
            spoken, shown = ln["t"] if isinstance(ln["t"], tuple) else (ln["t"], ln["t"])
            start = lt + ln.get("pre", 0.0)
            audio, sr = say(spoken, speed); audio = eb.trim(audio, sr); dur = len(audio) / sr
            p = os.path.join(d, f"{s['id']}-{i}.wav"); sf.write(p, audio, sr)
            end = max(start + dur + GAP, start + ln.get("min", 0))
            lines.append({"t0": round(start, 3), "t1": round(start + dur, 3), "end": round(end, 3)})
            caps.append({"t0": round(t + start, 3), "t1": round(t + start + dur, 3), "show": shown})
            track.append((t + start, p)); lt = end
            print(f"  {lang}/{s['id']}/{i}: {dur:.2f}s at {start:.2f} (slot {end - start:.2f})", flush=True)
        dur = round(lt - GAP + s["tail"], 3)
        secs.append({"id": s["id"], "chip": s["chip"], "start": round(t, 3), "dur": dur, "lines": lines, "caps": caps})
        t += dur
    return {"lang": lang, "duration": round(t, 3), "sections": secs}, track, sr


def mix(lang, data, track, vsr, events):
    total = data["duration"]
    v = np.zeros(int(total * vsr), dtype=np.float32)
    for t0, p in track:
        a, _ = sf.read(p, dtype="float32"); i = int(t0 * vsr); v[i:i + len(a)] += a[: len(v) - i]
    vp = os.path.join(WORK, f"voice-{lang}.wav"); sf.write(vp, v, vsr)
    mp = os.path.join(WORK, f"music-{lang}.wav"); sf.write(mp, pb.music(total), pb.SR)
    xp = os.path.join(WORK, f"sfx-{lang}.wav"); sf.write(xp, pb.sfx(total, events), pb.SR)
    final = os.path.join(WORK, f"mix-{lang}.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vp, "-i", mp, "-i", xp, "-filter_complex",
                    "[0:a]aresample=44100,aformat=channel_layouts=stereo,asplit=2[v1][v2];"
                    "[1:a]volume=0.2[m];[m][v1]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=400[md];"
                    "[2:a]volume=0.45[x];"
                    "[md][v2][x]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,apad,atrim=0:" + f"{total:.3f}" + "[a]",
                    "-map", "[a]", "-ar", "48000", final], check=True)
    shutil.copy(vp, os.path.join(OUT, f"glotchat-tutorial16-{lang}-voiceover.wav"))
    return final


def open_page(p, port, lang):
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 960, "height": 540}, device_scale_factor=2)
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
    pg.goto(f"http://127.0.0.1:{port}/_tools/ad/tut16.html?lang={lang}&record=1")
    pg.wait_for_function("window.READY === true", timeout=120000); pg.wait_for_timeout(300)
    return b, pg, errs


def render(lang, port, audio, data, preview=False, at=None):
    from playwright.sync_api import sync_playwright
    name = f"glotchat-tutorial16-{lang}"
    with sync_playwright() as p:
        b, pg, errs = open_page(p, port, lang)
        if preview:
            d = os.path.join(WORK, "preview"); os.makedirs(d, exist_ok=True)
            times = at or [s["start"] + l["t0"] + (l["end"] - l["t0"]) * f for s in data["sections"] for l in s["lines"] for f in (0.15, 0.85)]
            for t in times:
                pg.evaluate(f"seekAd({t})"); pg.screenshot(path=os.path.join(d, f"{lang}-{t:06.2f}.png"))
            print(name, "preview", len(times), "frames", errs or "", flush=True); b.close(); return
        n = int(round(data["duration"] * FPS))
        mp4 = os.path.join(OUT, name + ".mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-i", audio,
                               "-c:v", "libx264", "-preset", "medium", "-threads", "4", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
                               "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4 + ".tmp.mp4"], stdin=subprocess.PIPE)
        cover_t = next(s for s in data["sections"] if s["id"] == "intro")["dur"] * 0.85
        for i in range(n):
            pg.evaluate(f"seekAd({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=94))
            if i == int(cover_t * FPS):
                pg.screenshot(path=os.path.join(OUT, name + "-cover.png"))
            if i % 600 == 0:
                print(f"  {lang}: frame {i}/{n}", flush=True)
        ff.stdin.close(); ff.wait(); b.close()
    os.replace(mp4 + ".tmp.mp4", mp4)
    print(f"{name}: {data['duration']:.1f}s, {os.path.getsize(mp4) // 1024} KB {errs or ''}", flush=True)


def events_of(port, lang):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, pg, errs = open_page(p, port, lang)
        ev = pg.evaluate("window.SFX"); b.close()
        if errs:
            print("PAGE ERRORS:", errs, flush=True)
        return [(k, t) for k, t in ev]


def main():
    args = sys.argv[1:]
    preview, skip = "--preview" in args, "--skip-voice" in args
    langs = [a for a in args if not a.startswith("--")] or ["en", "zh"]
    os.makedirs(WORK, exist_ok=True)
    port = 8700 + (os.getpid() % 90)
    srv = eb.server(port)
    try:
        for lang in langs:
            jpath = os.path.join(HERE, f"tut16-{lang}.json"); tpath = os.path.join(WORK, f"track-{lang}.json")
            if skip and os.path.exists(jpath) and os.path.exists(tpath):
                data = json.load(open(jpath, encoding="utf-8")); tr = json.load(open(tpath, encoding="utf-8")); track, vsr = [tuple(x) for x in tr["track"]], tr["sr"]
            else:
                data, track, vsr = timeline(lang, 1.0 if lang == "en" else 1.0)
                json.dump(data, open(jpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                json.dump({"track": track, "sr": vsr}, open(tpath, "w", encoding="utf-8"))
            print(f"{lang}: timeline {data['duration']:.1f}s", flush=True)
            if preview:
                render(lang, port, None, data, preview=True); continue
            events = events_of(port, lang)
            mixed = mix(lang, data, track, vsr, events)
            with open(os.path.join(OUT, f"glotchat-tutorial16-{lang}-script.txt"), "w", encoding="utf-8") as f:
                for s in data["sections"]:
                    for c in s["caps"]:
                        m, sec = divmod(c["t0"], 60); f.write(f"[{int(m)}:{sec:05.2f}] {c['show']}\n")
            with open(os.path.join(OUT, f"glotchat-tutorial16-{lang}-chapters.txt"), "w", encoding="utf-8") as f:
                for s in data["sections"]:
                    if s["chip"] or s["id"] == "intro":
                        m, sec = divmod(int(s["start"]), 60); f.write(f"{m}:{sec:02d} {s['chip'] or ({'en': 'Intro', 'zh': '简介', 'ru': 'Введение'}[lang])}\n")
            render(lang, port, mixed, data)
    finally:
        srv.terminate()


if __name__ == "__main__":
    main()
