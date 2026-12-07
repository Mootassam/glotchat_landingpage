"""2026-12: ui.ai_sec + ui.vs_others text in every language (inserted before ui.plan_f). Run once."""
import json
import sys

L = {}
L['en'] = dict(
    ai=dict(k="AI translation", h='Translated by the world\'s best AI — <span class="grad">on every plan</span>',
            p="Most chat translators give their cheapest plan a weak engine. GlotChat gives everyone Claude, ChatGPT and Qwen — even the free trial.",
            every="Every plan · free trial too", pro="Pro & Business", pc_name="Free offline AI on your PC",
            tag=dict(claude="Natural translations that read like a person wrote them — our top pick.",
                     openai="Fast, reliable everyday translation in every major language.",
                     qwen="Alibaba's AI — especially strong in Chinese and Asian languages.",
                     deepl="Premium translation for European languages, with your own DeepL key.",
                     pc="Translates on your own computer — no internet, no character limit. Best on PCs with 16 GB."),
            points=["Translation in under 1 second", "Every major language", "Messages are never stored", "Switch engines in one click"],
            cta="Try it free — 50,000 characters"),
    vs=dict(k="Compare", h='Same AI. <span class="grad">A fraction of the price.</span>',
            p="What sellers pay for chat translation elsewhere — and what they get with GlotChat.",
            them="Other chat translators",
            rows=[["Free trial", "20,000 characters", "50,000 characters"],
                  ["Cheapest plan translates with", "Youdao", "Claude, ChatGPT & Qwen"],
                  ["GPT-level translation", "$48 for 1.5M characters", "$9 a month for 2M characters"],
                  ["4.5 million characters", "$128–188", "$15 a month"],
                  ["DeepL", "Only in the $70 plan", "Included in Pro ($15)"],
                  ["Offline AI on your PC", "Not in their plans", "Included in Pro & Business"]],
            note="“Other chat translators”: public prices of a popular chat translation app for sellers, checked December 2026.",
            cta="Switch for free — 50,000 characters"))
L['zh'] = dict(
    ai=dict(k="AI 翻译", h='全球顶级 AI 为你翻译 —— <span class="grad">每个套餐都有</span>',
            p="很多聊天翻译软件给最便宜的套餐配弱翻译引擎。GlotChat 人人都用 Claude、ChatGPT 和 Qwen —— 免费试用也一样。",
            every="所有套餐 · 免费试用也有", pro="专业版和企业版", pc_name="免费离线 AI（电脑本机）",
            tag=dict(claude="译文自然流畅，像真人写的一样 —— 我们的首选。",
                     openai="快速可靠的日常翻译，支持所有主流语言。",
                     qwen="阿里巴巴的 AI，中文和亚洲语言尤其出色。",
                     deepl="欧洲语言的高端翻译，使用你自己的 DeepL 密钥。",
                     pc="在你自己的电脑上翻译 —— 不用联网，不限字符。16 GB 内存的电脑效果最佳。"),
            points=["1 秒内出译文", "支持所有主流语言", "消息从不保存", "一键切换翻译引擎"],
            cta="免费试用 —— 送 5 万字符"),
    vs=dict(k="对比", h='同样的 AI，<span class="grad">价格只要零头</span>',
            p="卖家在其他软件上花多少钱做聊天翻译 —— 在 GlotChat 又能得到什么。",
            them="其他聊天翻译软件",
            rows=[["免费试用", "2 万字符", "5 万字符"],
                  ["最便宜套餐的翻译引擎", "有道", "Claude、ChatGPT 和 Qwen"],
                  ["GPT 级别翻译", "$48 买 150 万字符", "每月 $9，200 万字符"],
                  ["450 万字符", "$128–188", "每月 $15"],
                  ["DeepL", "只有 $70 的套餐才有", "专业版（$15）就包含"],
                  ["电脑本机离线 AI", "套餐里没有", "专业版和企业版包含"]],
            note="“其他聊天翻译软件”：一款面向卖家的热门聊天翻译软件的公开价格，2026 年 12 月查询。",
            cta="免费换过来 —— 送 5 万字符"))
L['ru'] = dict(
    ai=dict(k="ИИ-перевод", h='Переводит лучший в мире ИИ — <span class="grad">в каждом тарифе</span>',
            p="Многие переводчики чатов дают самому дешёвому тарифу слабый движок. В GlotChat у всех Claude, ChatGPT и Qwen — даже в бесплатной пробной версии.",
            every="Все тарифы · и пробная версия", pro="Pro и Business", pc_name="Бесплатный офлайн-ИИ на вашем ПК",
            tag=dict(claude="Естественный перевод, как будто писал человек — наш главный выбор.",
                     openai="Быстрый и надёжный перевод на все основные языки.",
                     qwen="ИИ от Alibaba — особенно силён в китайском и азиатских языках.",
                     deepl="Премиальный перевод европейских языков с вашим ключом DeepL.",
                     pc="Переводит прямо на вашем компьютере — без интернета и без лимита символов. Лучше всего на ПК с 16 ГБ."),
            points=["Перевод меньше чем за 1 секунду", "Все основные языки", "Сообщения никогда не сохраняются", "Смена движка в один клик"],
            cta="Попробовать бесплатно — 50 000 символов"),
    vs=dict(k="Сравнение", h='Тот же ИИ. <span class="grad">За малую часть цены.</span>',
            p="Сколько продавцы платят за перевод чатов в других программах — и что они получают в GlotChat.",
            them="Другие переводчики чатов",
            rows=[["Пробная версия", "20 000 символов", "50 000 символов"],
                  ["Самый дешёвый тариф переводит через", "Youdao", "Claude, ChatGPT и Qwen"],
                  ["Перевод уровня GPT", "$48 за 1,5 млн символов", "$9 в месяц за 2 млн символов"],
                  ["4,5 млн символов", "$128–188", "$15 в месяц"],
                  ["DeepL", "Только в тарифе за $70", "Входит в Pro ($15)"],
                  ["Офлайн-ИИ на вашем ПК", "Нет в тарифах", "Входит в Pro и Business"]],
            note="«Другие переводчики чатов»: открытые цены популярной программы перевода чатов для продавцов, проверено в декабре 2026.",
            cta="Перейти бесплатно — 50 000 символов"))
L['ar'] = dict(
    ai=dict(k="الترجمة بالذكاء الاصطناعي", h='يترجم لك أفضل ذكاء اصطناعي في العالم — <span class="grad">في كل خطة</span>',
            p="كثير من برامج ترجمة الدردشة تعطي أرخص خطة محركًا ضعيفًا. في GlotChat يحصل الجميع على Claude وChatGPT وQwen — حتى في التجربة المجانية.",
            every="كل الخطط · والتجربة المجانية", pro="Pro و Business", pc_name="ذكاء اصطناعي مجاني بدون إنترنت على جهازك",
            tag=dict(claude="ترجمة طبيعية كأن إنسانًا كتبها — خيارنا الأول.",
                     openai="ترجمة يومية سريعة وموثوقة لكل اللغات الرئيسية.",
                     qwen="ذكاء علي بابا الاصطناعي — قوي خصوصًا في الصينية واللغات الآسيوية.",
                     deepl="ترجمة ممتازة للغات الأوروبية بمفتاح DeepL الخاص بك.",
                     pc="يترجم على جهازك أنت — بدون إنترنت وبدون حد للأحرف. الأفضل على أجهزة 16 جيجابايت."),
            points=["ترجمة في أقل من ثانية", "كل اللغات الرئيسية", "الرسائل لا تُحفظ أبدًا", "بدّل المحرك بنقرة واحدة"],
            cta="جرّبه مجانًا — 50,000 حرف"),
    vs=dict(k="مقارنة", h='نفس الذكاء الاصطناعي. <span class="grad">بجزء بسيط من السعر.</span>',
            p="كم يدفع البائعون لترجمة الدردشة في برامج أخرى — وماذا يحصلون عليه مع GlotChat.",
            them="برامج ترجمة الدردشة الأخرى",
            rows=[["التجربة المجانية", "20,000 حرف", "50,000 حرف"],
                  ["أرخص خطة تترجم بـ", "Youdao", "Claude وChatGPT وQwen"],
                  ["ترجمة بمستوى GPT", "48$ مقابل 1.5 مليون حرف", "9$ شهريًا مقابل 2 مليون حرف"],
                  ["4.5 مليون حرف", "128–188$", "15$ شهريًا"],
                  ["DeepL", "فقط في خطة 70$", "ضمن Pro (15$)"],
                  ["ذكاء اصطناعي بدون إنترنت على جهازك", "غير موجود في خططهم", "ضمن Pro وBusiness"]],
            note="«برامج ترجمة الدردشة الأخرى»: الأسعار المعلنة لبرنامج ترجمة دردشة شائع للبائعين، تم التحقق في ديسمبر 2026.",
            cta="انتقل مجانًا — 50,000 حرف"))
L['tr'] = dict(
    ai=dict(k="Yapay zekâ çevirisi", h='Dünyanın en iyi yapay zekâsı çevirir — <span class="grad">her pakette</span>',
            p="Çoğu sohbet çevirmeni en ucuz pakete zayıf bir motor verir. GlotChat'te herkes Claude, ChatGPT ve Qwen kullanır — ücretsiz denemede bile.",
            every="Tüm paketler · ücretsiz deneme de", pro="Pro ve Business", pc_name="Bilgisayarınızda ücretsiz çevrimdışı yapay zekâ",
            tag=dict(claude="Bir insan yazmış gibi doğal çeviriler — bizim ilk tercihimiz.",
                     openai="Tüm önemli dillerde hızlı ve güvenilir günlük çeviri.",
                     qwen="Alibaba'nın yapay zekâsı — özellikle Çince ve Asya dillerinde güçlü.",
                     deepl="Kendi DeepL anahtarınızla Avrupa dilleri için premium çeviri.",
                     pc="Kendi bilgisayarınızda çevirir — internet yok, karakter sınırı yok. En iyisi 16 GB'lık bilgisayarlarda."),
            points=["1 saniyeden kısa sürede çeviri", "Tüm önemli diller", "Mesajlar asla saklanmaz", "Tek tıkla motor değiştirin"],
            cta="Ücretsiz deneyin — 50.000 karakter"),
    vs=dict(k="Karşılaştırma", h='Aynı yapay zekâ. <span class="grad">Fiyatın çok küçük bir kısmına.</span>',
            p="Satıcıların başka uygulamalarda sohbet çevirisi için ne ödediği — ve GlotChat'te ne aldıkları.",
            them="Diğer sohbet çevirmenleri",
            rows=[["Ücretsiz deneme", "20.000 karakter", "50.000 karakter"],
                  ["En ucuz paketin çeviri motoru", "Youdao", "Claude, ChatGPT ve Qwen"],
                  ["GPT düzeyinde çeviri", "1,5 milyon karakter için 48 $", "Ayda 9 $'a 2 milyon karakter"],
                  ["4,5 milyon karakter", "128–188 $", "Ayda 15 $"],
                  ["DeepL", "Sadece 70 $'lık pakette", "Pro'da dahil (15 $)"],
                  ["Bilgisayarda çevrimdışı yapay zekâ", "Paketlerinde yok", "Pro ve Business'ta dahil"]],
            note="“Diğer sohbet çevirmenleri”: satıcılara yönelik popüler bir sohbet çeviri uygulamasının açık fiyatları, Aralık 2026'da kontrol edildi.",
            cta="Ücretsiz geçin — 50.000 karakter"))
L['es'] = dict(
    ai=dict(k="Traducción con IA", h='Traduce la mejor IA del mundo — <span class="grad">en todos los planes</span>',
            p="Muchos traductores de chat dan a su plan más barato un motor débil. En GlotChat todos usan Claude, ChatGPT y Qwen — incluso en la prueba gratuita.",
            every="Todos los planes · también la prueba", pro="Pro y Business", pc_name="IA sin conexión gratis en tu PC",
            tag=dict(claude="Traducciones naturales, como escritas por una persona — nuestra favorita.",
                     openai="Traducción diaria rápida y fiable en todos los idiomas principales.",
                     qwen="La IA de Alibaba — especialmente fuerte en chino y lenguas asiáticas.",
                     deepl="Traducción premium para idiomas europeos, con tu propia clave de DeepL.",
                     pc="Traduce en tu propio ordenador — sin internet y sin límite de caracteres. Mejor en PC con 16 GB."),
            points=["Traducción en menos de 1 segundo", "Todos los idiomas principales", "Los mensajes nunca se guardan", "Cambia de motor con un clic"],
            cta="Pruébalo gratis — 50.000 caracteres"),
    vs=dict(k="Comparación", h='La misma IA. <span class="grad">Por una fracción del precio.</span>',
            p="Lo que los vendedores pagan por traducir chats en otras apps — y lo que obtienen con GlotChat.",
            them="Otros traductores de chat",
            rows=[["Prueba gratis", "20.000 caracteres", "50.000 caracteres"],
                  ["El plan más barato traduce con", "Youdao", "Claude, ChatGPT y Qwen"],
                  ["Traducción nivel GPT", "$48 por 1,5M de caracteres", "$9 al mes por 2M de caracteres"],
                  ["4,5 millones de caracteres", "$128–188", "$15 al mes"],
                  ["DeepL", "Solo en el plan de $70", "Incluido en Pro ($15)"],
                  ["IA sin conexión en tu PC", "No está en sus planes", "Incluida en Pro y Business"]],
            note="«Otros traductores de chat»: precios públicos de una app de traducción de chat popular entre vendedores, consultados en diciembre de 2026.",
            cta="Cámbiate gratis — 50.000 caracteres"))
L['pt'] = dict(
    ai=dict(k="Tradução com IA", h='Quem traduz é a melhor IA do mundo — <span class="grad">em todos os planos</span>',
            p="Muitos tradutores de chat dão ao plano mais barato um motor fraco. No GlotChat todos usam Claude, ChatGPT e Qwen — até no teste grátis.",
            every="Todos os planos · teste grátis também", pro="Pro e Business", pc_name="IA offline grátis no seu PC",
            tag=dict(claude="Traduções naturais, como se uma pessoa tivesse escrito — a nossa favorita.",
                     openai="Tradução do dia a dia rápida e confiável em todos os principais idiomas.",
                     qwen="A IA da Alibaba — especialmente forte em chinês e idiomas asiáticos.",
                     deepl="Tradução premium para idiomas europeus, com a sua própria chave DeepL.",
                     pc="Traduz no seu próprio computador — sem internet e sem limite de caracteres. Melhor em PCs com 16 GB."),
            points=["Tradução em menos de 1 segundo", "Todos os principais idiomas", "As mensagens nunca são guardadas", "Troque de motor com um clique"],
            cta="Teste grátis — 50 mil caracteres"),
    vs=dict(k="Comparação", h='A mesma IA. <span class="grad">Por uma fração do preço.</span>',
            p="Quanto os vendedores pagam por tradução de chat em outros apps — e o que recebem com o GlotChat.",
            them="Outros tradutores de chat",
            rows=[["Teste grátis", "20 mil caracteres", "50 mil caracteres"],
                  ["O plano mais barato traduz com", "Youdao", "Claude, ChatGPT e Qwen"],
                  ["Tradução nível GPT", "$48 por 1,5 mi de caracteres", "$9 por mês por 2 mi de caracteres"],
                  ["4,5 milhões de caracteres", "$128–188", "$15 por mês"],
                  ["DeepL", "Só no plano de $70", "Incluído no Pro ($15)"],
                  ["IA offline no seu PC", "Não existe nos planos deles", "Incluída no Pro e Business"]],
            note="“Outros tradutores de chat”: preços públicos de um app de tradução de chat popular entre vendedores, verificados em dezembro de 2026.",
            cta="Mude grátis — 50 mil caracteres"))


def y(v):
    return json.dumps(v, ensure_ascii=False)


for lang, d in L.items():
    a, v = d['ai'], d['vs']
    out = ["  ai_sec:"]
    for k in ("k", "h", "p", "every", "pro", "pc_name"):
        out.append(f"    {k}: {y(a[k])}")
    out.append("    tag:")
    for k, t in a['tag'].items():
        out.append(f"      {k}: {y(t)}")
    out.append(f"    points: {y(a['points'])}")
    out.append(f"    cta: {y(a['cta'])}")
    out.append("  vs_others:")
    for k in ("k", "h", "p", "them"):
        out.append(f"    {k}: {y(v[k])}")
    out.append("    rows:")
    for r in v['rows']:
        out.append(f"    - {y(r)}")
    out.append(f"    note: {y(v['note'])}")
    out.append(f"    cta: {y(v['cta'])}")
    f = f"src/content/{lang}.yaml"
    s = open(f, encoding='utf-8').read()
    if "\n  ai_sec:\n" in s:
        sys.exit(f"{lang}: already has ai_sec")
    assert s.count("\n  plan_f:\n") == 1, lang
    s = s.replace("\n  plan_f:\n", "\n" + "\n".join(out) + "\n  plan_f:\n", 1)
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print(lang, "ok")
