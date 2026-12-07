"""2026-12 (GlotChat 1.7.0): home page marketing — no more 'offline / never leaves your PC' promise block.
hero eyebrow, the 'promise' block (why customers switch), + ai_engines + vs_others blocks, facts 'AI' line, trust line.
Run once."""
import json
import re

Y = lambda v: json.dumps(v, ensure_ascii=False)

T = {
 'en': dict(
    eyebrow="7 chat apps · Claude, ChatGPT & Qwen translation · Every major language",
    k="Why customers switch to GlotChat", h='Better translation. <span class="grad">About 5× cheaper.</span>',
    p="The same top AI that other chat translators keep for their most expensive plans — in every GlotChat plan, from $9 a month.",
    items=[("🧠", "The best AI on every plan", "Claude, ChatGPT and Qwen for everyone — never a weak, cheap engine."),
           ("💸", "About 5× cheaper", "2 million characters every month for $9. Others charge $48 for 1.5 million."),
           ("⚡", "Instant", "Translations appear in under a second, newest messages first."),
           ("🔒", "Private", "Messages are translated and never stored. Your chats stay on your PC.")],
    cta="Try it free — 50,000 characters",
    fact="Claude, ChatGPT & Qwen translation", trust="Every major language, translated by AI"),
 'zh': dict(
    eyebrow="7 款聊天应用 · Claude、ChatGPT、Qwen 翻译 · 全球主流语言",
    k="客户为什么换用 GlotChat", h='翻译更好，<span class="grad">价格便宜约 5 倍</span>',
    p="其他聊天翻译软件放在最贵套餐里的顶级 AI —— GlotChat 每个套餐都有，每月 $9 起。",
    items=[("🧠", "每个套餐都用最好的 AI", "人人都用 Claude、ChatGPT 和 Qwen —— 从不用弱的廉价引擎。"),
           ("💸", "便宜约 5 倍", "每月 $9 就有 200 万字符。别家 150 万字符要 $48。"),
           ("⚡", "秒出译文", "1 秒内出译文，最新消息优先翻译。"),
           ("🔒", "保护隐私", "消息翻译后从不保存。聊天记录只在你的电脑上。")],
    cta="免费试用 —— 送 5 万字符",
    fact="Claude、ChatGPT 和 Qwen 翻译", trust="全球主流语言，AI 翻译"),
 'ru': dict(
    eyebrow="7 мессенджеров · перевод Claude, ChatGPT и Qwen · все основные языки",
    k="Почему клиенты переходят на GlotChat", h='Перевод лучше. <span class="grad">Примерно в 5 раз дешевле.</span>',
    p="Тот же топовый ИИ, который другие переводчики чатов держат в самых дорогих тарифах, — в каждом тарифе GlotChat, от $9 в месяц.",
    items=[("🧠", "Лучший ИИ в каждом тарифе", "Claude, ChatGPT и Qwen для всех — никаких слабых дешёвых движков."),
           ("💸", "Примерно в 5 раз дешевле", "2 млн символов каждый месяц за $9. Другие берут $48 за 1,5 млн."),
           ("⚡", "Мгновенно", "Перевод появляется меньше чем за секунду, сначала новые сообщения."),
           ("🔒", "Приватно", "Сообщения переводятся и никогда не сохраняются. Переписка остаётся на вашем ПК.")],
    cta="Попробовать бесплатно — 50 000 символов",
    fact="перевод через Claude, ChatGPT и Qwen", trust="Все основные языки, перевод ИИ"),
 'ar': dict(
    eyebrow="7 تطبيقات دردشة · ترجمة Claude وChatGPT وQwen · كل اللغات الرئيسية",
    k="لماذا ينتقل العملاء إلى GlotChat", h='ترجمة أفضل. <span class="grad">أرخص بنحو 5 مرات.</span>',
    p="نفس الذكاء الاصطناعي الذي تحتفظ به برامج الترجمة الأخرى لأغلى خططها — في كل خطط GlotChat، من 9$ شهريًا.",
    items=[("🧠", "أفضل ذكاء اصطناعي في كل خطة", "Claude وChatGPT وQwen للجميع — لا محرك ضعيف رخيص أبدًا."),
           ("💸", "أرخص بنحو 5 مرات", "2 مليون حرف كل شهر مقابل 9$. غيرنا يطلب 48$ مقابل 1.5 مليون."),
           ("⚡", "فوري", "تظهر الترجمة في أقل من ثانية، والرسائل الأحدث أولًا."),
           ("🔒", "خصوصية", "تُترجم الرسائل ولا تُحفظ أبدًا. محادثاتك تبقى على جهازك.")],
    cta="جرّبه مجانًا — 50,000 حرف",
    fact="ترجمة Claude وChatGPT وQwen", trust="كل اللغات الرئيسية بترجمة الذكاء الاصطناعي"),
 'tr': dict(
    eyebrow="7 sohbet uygulaması · Claude, ChatGPT ve Qwen çevirisi · Tüm önemli diller",
    k="Müşteriler neden GlotChat'e geçiyor", h='Daha iyi çeviri. <span class="grad">Yaklaşık 5 kat daha ucuz.</span>',
    p="Diğer sohbet çevirmenlerinin en pahalı paketlerine sakladığı en iyi yapay zekâ — GlotChat'in her paketinde, ayda 9 $'dan başlayan fiyatlarla.",
    items=[("🧠", "Her pakette en iyi yapay zekâ", "Herkes için Claude, ChatGPT ve Qwen — asla zayıf, ucuz bir motor yok."),
           ("💸", "Yaklaşık 5 kat daha ucuz", "Her ay 9 $'a 2 milyon karakter. Diğerleri 1,5 milyon için 48 $ istiyor."),
           ("⚡", "Anında", "Çeviriler bir saniyeden kısa sürede gelir, önce en yeni mesajlar."),
           ("🔒", "Gizli", "Mesajlar çevrilir ve asla saklanmaz. Sohbetleriniz bilgisayarınızda kalır.")],
    cta="Ücretsiz deneyin — 50.000 karakter",
    fact="Claude, ChatGPT ve Qwen çevirisi", trust="Tüm önemli diller, yapay zekâ çevirisi"),
 'es': dict(
    eyebrow="7 apps de chat · Traducción con Claude, ChatGPT y Qwen · Todos los idiomas principales",
    k="Por qué los clientes se cambian a GlotChat", h='Mejor traducción. <span class="grad">Unas 5 veces más barato.</span>',
    p="La misma IA de primer nivel que otros traductores de chat reservan para sus planes más caros — en todos los planes de GlotChat, desde $9 al mes.",
    items=[("🧠", "La mejor IA en todos los planes", "Claude, ChatGPT y Qwen para todos — nunca un motor débil y barato."),
           ("💸", "Unas 5 veces más barato", "2 millones de caracteres cada mes por $9. Otros cobran $48 por 1,5 millones."),
           ("⚡", "Al instante", "Las traducciones aparecen en menos de un segundo, primero los mensajes nuevos."),
           ("🔒", "Privado", "Los mensajes se traducen y nunca se guardan. Tus chats se quedan en tu PC.")],
    cta="Pruébalo gratis — 50.000 caracteres",
    fact="traducción con Claude, ChatGPT y Qwen", trust="Todos los idiomas principales, traducidos con IA"),
 'pt': dict(
    eyebrow="7 apps de chat · Tradução com Claude, ChatGPT e Qwen · Todos os principais idiomas",
    k="Por que os clientes mudam para o GlotChat", h='Tradução melhor. <span class="grad">Cerca de 5 vezes mais barato.</span>',
    p="A mesma IA de ponta que outros tradutores de chat guardam para os planos mais caros — em todos os planos do GlotChat, a partir de $9 por mês.",
    items=[("🧠", "A melhor IA em todos os planos", "Claude, ChatGPT e Qwen para todos — nunca um motor fraco e barato."),
           ("💸", "Cerca de 5 vezes mais barato", "2 milhões de caracteres todo mês por $9. Outros cobram $48 por 1,5 milhão."),
           ("⚡", "Instantâneo", "As traduções aparecem em menos de um segundo, mensagens novas primeiro."),
           ("🔒", "Privado", "As mensagens são traduzidas e nunca guardadas. Suas conversas ficam no seu PC.")],
    cta="Teste grátis — 50 mil caracteres",
    fact="tradução com Claude, ChatGPT e Qwen", trust="Todos os principais idiomas, traduzidos com IA"),
}

for lang, t in T.items():
    f = f"src/content/{lang}.yaml"
    s = open(f, encoding='utf-8').read()
    hs = s.index("\n  home:\n")
    # hero eyebrow (first one inside home)
    m = re.compile(r'(\n      eyebrow: )(.*)\n').search(s, hs)
    s = s[:m.start(2)] + Y(t['eyebrow']) + s[m.end(2):]
    # the promise block -> why switch + AI engines + compare
    i = s.index("\n    - type: promise\n", hs)
    j = s.index("\n    - type: facts\n", i)
    blk = ["    - type: promise", "      id: why", f"      k: {Y(t['k'])}", f"      h: {Y(t['h'])}", f"      p: {Y(t['p'])}", "      items:"]
    for ic, h, p in t['items']:
        blk += [f"      - icon: {Y(ic)}", f"        h: {Y(h)}", f"        p: {Y(p)}"]
    blk += [f"      cta: {Y(t['cta'])}", "    - type: ai_engines", "      id: ai", "    - type: vs_others", "      soft: true"]
    s = s[:i] + "\n" + "\n".join(blk) + s[j:]
    # facts: the AI line
    m = re.compile(r'\n      - \["AI", "([^"]*)"\]').search(s, hs)
    s = s[:m.start(1)] + t['fact'] + s[m.end(1):]
    # trust: last line ("... offline")
    m = re.compile(r'\n  trust:(?: \[.*\]|(?:\n  - .*)+)').search(s)
    tr = m.group(0)
    if tr.startswith("\n  trust: ["):
        items = json.loads(tr.split("trust: ", 1)[1]); items[-1] = t['trust']; new = "\n  trust: " + Y(items)
    else:
        lines = tr.split("\n"); lines[-1] = "  - " + t['trust']; new = "\n".join(lines)
    s = s.replace(tr, new, 1)
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print(lang, "ok")
