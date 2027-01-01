/* GlotChat website: Telegram links with a pre-filled message in the visitor's language, menus,
   language redirect (first visit only), demo player + lazy demo clips, plan finder, time-saved
   calculator, sticky contact buttons, exit offer, copy buttons and click tracking.
   Page language + texts come from window.GC (written by src/build.py). */
(function () {
  'use strict';
  var GC = window.GC || { lang: 'en', tg: 'GlotChat', msg: {}, plans: {}, langs: ['en'], alts: {} };
  var lang = GC.lang, vlang = GC.vlang || lang;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var contacted = false;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } return null; }
  /* -------- our own analytics (license server → admin "Website & growth"): no cookies, the IP is never stored.
     view = page shown, leave = seconds really on screen since the last one + how far down, plus every tracked click.
     Not counted: robots / automated browsers, and the owner (open the site once with ?gcme=1; ?gcme=0 undoes it). -------- */
  var BEACON = 'https://glotchat-license.vercel.app/api/v1/p';
  var me = false, ref = document.referrer, qs = location.search;
  try {
    var mm = /[?&]gcme=([01])/.exec(location.search); if (mm) localStorage.setItem('gc-me', mm[1]);
    me = localStorage.getItem('gc-me') === '1';
    var sr = sessionStorage.getItem('gc-ref');                      // came through the language redirect: keep the real source
    if (sr !== null) { ref = sr; qs = sessionStorage.getItem('gc-qs') || qs; sessionStorage.removeItem('gc-ref'); sessionStorage.removeItem('gc-qs'); }
  } catch (e) { /* private mode */ }
  var utm = (function () { try { var p = new URLSearchParams(qs); return { s: p.get('utm_source') || '', m: p.get('utm_medium') || '', c: p.get('utm_campaign') || '' }; } catch (e) { return {}; } })();
  var pvid = Math.random().toString(36).slice(2, 12);              // this page view (groups its view, leaves and clicks)
  var off = me || navigator.webdriver || !/(^|\.)glotchat\.com$/.test(location.hostname);
  function beacon(e, extra) {
    if (off) return;
    var b = { e: e, p: location.pathname, r: ref, u: utm, w: screen.width, k: pvid };
    for (var x in extra) if (Object.prototype.hasOwnProperty.call(extra, x)) b[x] = extra[x];
    var body = JSON.stringify(b);
    try { if (navigator.sendBeacon && navigator.sendBeacon(BEACON, new Blob([body], { type: 'text/plain' }))) return; } catch (er) { /* fall back */ }
    try { fetch(BEACON, { method: 'POST', body: body, keepalive: true, mode: 'no-cors', headers: { 'Content-Type': 'text/plain' } }); } catch (er) { /* never break the page */ }
  }
  var shownAt = 0, seen = 0, deepest = 0, viewed = false, redirecting = false;
  function scrolled() { var h = document.documentElement; var v = ((window.scrollY || h.scrollTop) + window.innerHeight) / Math.max(1, h.scrollHeight) * 100; if (v > deepest) deepest = Math.min(100, v); }
  function startAnalytics() {
    if (redirecting) return;
    function show() { if (document.visibilityState !== 'visible') return; shownAt = Date.now(); if (!viewed) { viewed = true; scrolled(); beacon('view'); } }
    function hide() { if (!viewed) return; if (shownAt) { seen += Date.now() - shownAt; shownAt = 0; } if (seen >= 500) { beacon('leave', { t: seen / 1000, s: deepest }); seen = 0; } }
    window.addEventListener('scroll', scrolled, { passive: true });
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') hide(); else show(); });
    window.addEventListener('pagehide', hide);
    show();
  }
  function track(name, data) {
    beacon(name, { d: data || {} });
    try { if (window.va) window.va('event', { name: name, data: data }); } catch (e) { /* optional */ }
    // Also send to Microsoft Clarity (free): a named event + a tag for the "place", so
    // downloads, buy clicks etc. are countable and recordings are filterable there.
    try { if (window.clarity) { window.clarity('event', name); if (data && data.place) window.clarity('set', name + '_place', String(data.place)); } } catch (e) { /* optional */ }
  }

  /* -------- the home page opens in Chinese (2026-12-08, the owner's rule) --------
     glotchat.com/ always goes to /zh/ (繁體 for Taiwan / Hong Kong / Macau browsers). Picking English in the language
     menu keeps English for this visit only (sessionStorage); the next visit opens Chinese again. Search robots are never
     redirected (Bing keeps the English pages). Other English pages: first visit follows the browser's language, as before. */
  (function () {
    if (lang !== GC['default'] || /[?&]nolang/.test(location.search) || !GC.alts) return;
    if (/bot|crawl|spider|slurp|bingpreview|lighthouse|headless/i.test(navigator.userAgent || '')) return;
    var picked = null; try { picked = sessionStorage.getItem('gc-pick'); } catch (e) { /* private mode */ }
    if (picked === lang) return;                                    // chose English in this visit
    var go = function (code) {
      store('gc-lang', code); redirecting = true;
      try { sessionStorage.setItem('gc-ref', document.referrer); sessionStorage.setItem('gc-qs', location.search); } catch (e) { /* private mode */ }
      location.replace(GC.alts[code] + location.search + location.hash);
    };
    var prefs = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || '']);
    var home = location.pathname === '/' || location.pathname === '/index.html';
    if (home) {
      var hant = /^zh-(tw|hk|mo|hant)/i.test(String(prefs[0] || ''));
      return go(hant && GC.alts['zh-hant'] ? 'zh-hant' : 'zh');
    }
    if (store('gc-lang') || picked) return;                         // a manual choice wins on the other pages
    for (var i = 0; i < prefs.length; i++) {
      var tag = String(prefs[i]).toLowerCase(), code = tag.split('-')[0];
      if (code === 'en') break;
      if (/^zh-(tw|hk|mo|hant)/.test(tag)) code = 'zh-hant';
      if (GC.alts[code]) return go(code);
    }
  })();
  startAnalytics();
  $$('[data-lang]').forEach(function (a) { a.addEventListener('click', function () { store('gc-lang', a.getAttribute('data-lang')); try { sessionStorage.setItem('gc-pick', a.getAttribute('data-lang')); } catch (e) { /* private mode */ } track('language', { lang: a.getAttribute('data-lang') }); }); });

  /* -------- gentle, dismissible "read this in your language" bar --------
     Complements the first-visit redirect above. That redirect only fires when the
     visitor's TOP browser language is a supported non-English one. Many bilingual
     people (Malaysia, Singapore, Hong Kong…) run an English phone yet prefer to READ
     in Chinese: their top language is English, so the redirect rightly leaves them on
     English and they have to hunt for the switch. For them we show a small bar that
     offers their other language. It never redirects on its own, so search engines
     still see the English page. Shows only when their language list includes a
     supported language that this page also exists in, and isn't the current one. */
  (function () {
    if (/[?&]nolang/.test(location.search)) return;
    if (store('gc-lang') || store('gc-langbar')) return;          // already picked a language, or closed this bar
    if (!GC.alts) return;
    var prefs = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || '']);
    var want = null;
    for (var i = 0; i < prefs.length && !want; i++) {
      var tag = String(prefs[i]).toLowerCase(), code = tag.split('-')[0];
      if (/^zh-(tw|hk|mo|hant)/.test(tag)) code = 'zh-hant';      // Taiwan / Hong Kong / Macau read 繁體
      if (code === lang) continue;                                // that preference is already this page's language
      if (GC.alts[code]) want = code;                             // a supported language this page exists in
    }
    if (!want) return;
    var menuLink = $('.lang-dd [data-lang="' + want + '"]') || $('[data-lang="' + want + '"]');
    var url = (menuLink && menuLink.getAttribute('href')) || GC.alts[want];
    var name = (menuLink && (menuLink.textContent || '').trim()) || want;
    var INVITE = { 'zh': '看中文版？', 'zh-hant': '看繁體中文版？', 'ar': 'هل تريد العربية؟', 'tr': 'Türkçe görüntüle', 'es': '¿Ver en español?', 'pt': 'Ver em português?', 'ru': 'Открыть на русском?', 'en': 'View in English?' };
    var invite = INVITE[want] || name;
    var bar = document.createElement('div');
    bar.className = 'langbar';
    bar.setAttribute('dir', want === 'ar' ? 'rtl' : 'ltr');
    var a = document.createElement('a');
    a.className = 'langbar-go';
    a.href = url;
    a.setAttribute('data-lang', want);
    a.setAttribute('hreflang', want);
    a.setAttribute('lang', want === 'zh-hant' ? 'zh-Hant' : want);
    a.innerHTML = '<span class="langbar-globe" aria-hidden="true">🌐</span><span>' + invite + '</span><span class="langbar-arrow" aria-hidden="true">→</span>';
    a.addEventListener('click', function () { store('gc-lang', want); track('langbar_switch', { lang: want }); });
    var x = document.createElement('button');
    x.type = 'button';
    x.className = 'langbar-x';
    x.setAttribute('aria-label', 'Close');
    x.textContent = '×';
    x.addEventListener('click', function () { store('gc-langbar', '1'); bar.remove(); track('langbar_dismiss', { lang: want }); });
    bar.appendChild(a);
    bar.appendChild(x);
    document.body.insertBefore(bar, document.body.firstChild);
  })();

  /* -------- Telegram links -------- */
  function links() {
    $$('[data-tg]').forEach(function (a) {
      var kind = a.getAttribute('data-tg');
      var text = GC.msg[kind] || GC.msg.general || '';
      var plan = a.getAttribute('data-plan'), price = a.getAttribute('data-price');
      var pcs = a.getAttribute('data-pcs');            // Business for more computers: "Business (8 computers)"
      if (plan) text = text.replace('{plan}', (GC.plans[plan] || plan) + (pcs ? ' (' + pcs + ')' : '')).replace('{price}', price || '');
      text = text.replace('{n}', a.getAttribute('data-n') || '');
      a.href = 'https://t.me/' + GC.tg + (text ? '?text=' + encodeURIComponent(text) : '');
    });
  }
  links();

  /* -------- header menus -------- */
  var dds = $$('.dd');
  function closeDd(except) { dds.forEach(function (d) { if (d !== except) { d.classList.remove('open'); var b = $('.dd-b', d); if (b) b.setAttribute('aria-expanded', 'false'); } }); }
  dds.forEach(function (d) {
    var b = $('.dd-b', d);
    b.addEventListener('click', function (e) { e.stopPropagation(); var on = !d.classList.contains('open'); closeDd(d); d.classList.toggle('open', on); b.setAttribute('aria-expanded', String(on)); });
    if (window.matchMedia && window.matchMedia('(hover: hover)').matches && !d.classList.contains('lang-dd')) {
      var t;
      d.addEventListener('mouseenter', function () { clearTimeout(t); closeDd(d); d.classList.add('open'); b.setAttribute('aria-expanded', 'true'); });
      d.addEventListener('mouseleave', function () { t = setTimeout(function () { d.classList.remove('open'); b.setAttribute('aria-expanded', 'false'); }, 180); });
    }
  });
  document.addEventListener('click', function (e) { if (!(e.target.closest && e.target.closest('.dd'))) closeDd(); });
  var burger = $('.burger'), mnav = $('#mnav');
  if (burger && mnav) burger.addEventListener('click', function () { var on = mnav.hidden; mnav.hidden = !on; burger.setAttribute('aria-expanded', String(on)); });

  /* -------- demo clips: the phone or desktop version, loaded when visible, paused when not -------- */
  var PORT = window.matchMedia ? window.matchMedia('(max-width: 700px)') : null;
  function fmt() { return PORT && PORT.matches ? 'port' : 'land'; }
  function srcOf(scene) { return '/assets/media/' + scene + '-' + vlang + '-' + fmt() + '.mp4' + (GC.mv ? '?v=' + GC.mv : ''); }
  function setSrc(v, scene) { var s = srcOf(scene); if (v.getAttribute('src') !== s) { v.classList.remove('on'); v.src = s; } }
  function play(v) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
  var clips = $$('video.vid');
  clips.forEach(function (v) { v.addEventListener('playing', function () { v.classList.add('on'); }); });
  if ('IntersectionObserver' in window) {
    var vo = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        var v = en.target; v.dataset.visible = en.isIntersecting ? '1' : '';
        if (en.isIntersecting) { setSrc(v, v.dataset.scene); if (!reduce) play(v); } else v.pause();
      });
    }, { threshold: 0.3 });
    clips.forEach(function (v) { vo.observe(v); });
  }
  clips.forEach(function (v) { v.parentNode.addEventListener('click', function () { setSrc(v, v.dataset.scene); if (v.paused) play(v); else v.pause(); }); });

  /* -------- hero demo player: 5 chapters in a row, progress per chapter, full-screen view -------- */
  var pl = $('.player');
  if (pl) (function () {
    var tabs = $$('[data-ch]', pl), vids = $$('video.pv', pl), cap = $('.cap', pl);
    var cur = 0, k = 0, started = false, full = false, shown = '';
    function show(v) { vids.forEach(function (x) { x.classList.toggle('on', x === v); }); }
    vids.forEach(function (v) {
      v.addEventListener('playing', function () { if (v === vids[k]) show(v); });
      v.addEventListener('ended', function () { if (v === vids[k]) go(cur + 1); });
    });
    function go(i, user) {
      cur = (i + tabs.length) % tabs.length;
      var prev = vids[k], next = vids[1 - k];
      k = 1 - k;
      var s = srcOf(tabs[cur].dataset.ch); shown = fmt();
      if (next.getAttribute('src') !== s) next.src = s;   // keeps showing the old picture until the new one plays
      try { next.currentTime = 0; } catch (e) { /* not loaded yet */ }
      prev.pause();
      tabs.forEach(function (t, j) {
        t.setAttribute('aria-selected', String(j === cur));
        var bar = $('.bar i', t); if (bar) bar.style.width = j < cur ? '100%' : '0';
      });
      if (cap) cap.textContent = tabs[cur].dataset.cap;
      var strip = tabs[cur].parentNode;                          // keep the current chapter in view on phones
      if (strip.scrollWidth > strip.clientWidth) {
        var x = tabs[cur].offsetLeft - strip.offsetLeft - 16;
        if (getComputedStyle(strip).direction === 'rtl') x = tabs[cur].offsetLeft + tabs[cur].offsetWidth - strip.offsetLeft + 16 - strip.scrollWidth;
        strip.scrollTo({ left: x, behavior: reduce ? 'auto' : 'smooth' });
      }
      if (!reduce || user) play(next);
      // get the following chapter ready in the hidden video once the cross-fade is over
      setTimeout(function () {
        if (vids[1 - k] !== prev) return;
        var n = srcOf(tabs[(cur + 1) % tabs.length].dataset.ch);
        if (prev.getAttribute('src') !== n) { prev.preload = 'auto'; prev.src = n; }
      }, 900);
      if (user) track('demo_chapter', { ch: tabs[cur].dataset.ch });
    }
    (function tick() {
      var v = vids[k], bar = $('.bar i', tabs[cur]);
      if (bar && v.duration && started) bar.style.width = Math.min(100, v.currentTime / v.duration * 100) + '%';
      requestAnimationFrame(tick);
    })();
    tabs.forEach(function (t, j) { t.addEventListener('click', function () { started = true; go(j, true); }); });
    function setFull(on) {
      full = on; pl.classList.toggle('full', on); document.body.classList.toggle('noscroll', on);
      if (on) { play(vids[k]); track('demo_fullscreen', {}); }
    }
    $$('[data-expand]', pl).forEach(function (b) { b.addEventListener('click', function (e) { e.stopPropagation(); setFull(!full); }); });
    $('.screen', pl).addEventListener('click', function () { if (!full) { if (!started) { started = true; go(0, true); } setFull(true); } });
    pl.addEventListener('click', function (e) { if (full && e.target === pl) setFull(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && full) setFull(false); });
    $$('[data-watch]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); started = true; go(0, true); setFull(true); });
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        var on = es[0].isIntersecting;
        if (on && !started && !reduce) { started = true; go(0); }
        else if (on && started && !reduce) play(vids[k]);
        else if (!on && !full) vids[k].pause();
      }, { threshold: 0.08 }).observe($('.screen', pl));
    }
    // phone <-> computer layout (rotation, resizing): restart the chapter in the other format
    if (PORT && PORT.addEventListener) PORT.addEventListener('change', function () { if (started && fmt() !== shown) go(cur, true); });
  })();
  if (PORT && PORT.addEventListener) PORT.addEventListener('change', function () { clips.forEach(function (v) { if (v.dataset.visible) { setSrc(v, v.dataset.scene); play(v); } }); });

  /* -------- sticky contact: after the hero, hidden over the final contact block -------- */
  var fab = $('.fab'), mbar = $('.mbar'), hero = $('.hero') || $('.phero') || $('.ptop'), fin = $('.final') || $('.foot');
  var heroOut = false, finIn = false;
  function stick() { var on = heroOut && !finIn; if (fab) fab.classList.toggle('show', on); if (mbar) mbar.classList.toggle('show', on); }
  if ('IntersectionObserver' in window && hero) {
    new IntersectionObserver(function (es) { heroOut = !es[0].isIntersecting; stick(); }, { threshold: 0.05 }).observe(hero);
    if (fin) new IntersectionObserver(function (es) { finIn = es[0].isIntersecting; stick(); }, { threshold: 0.2 }).observe(fin);
  }

  /* -------- monthly / yearly prices -------- */
  $$('.period').forEach(function (sw) {
    var plans = sw.nextElementSibling;
    $$('button', sw).forEach(function (b) {
      b.addEventListener('click', function () {
        var per = b.getAttribute('data-period');
        $$('button', sw).forEach(function (x) { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', String(x === b)); });
        plans.setAttribute('data-period', per);
        $$('[data-plan-card]', plans).forEach(function (card) {
          var btn = $('[data-tg="plan"], [data-tg="planMonth"]', card);
          if (!btn) return;
          btn.setAttribute('data-tg', per === 'year' ? 'plan' : 'planMonth');
          btn.setAttribute('data-price', card.getAttribute(per === 'year' ? 'data-py' : 'data-pm'));
        });
        links();
        track('plan_period', { period: per });
      });
    });
  });

  /* -------- Business: how many computers -> what it costs (same numbers as in the app) -------- */
  $$('[data-more]').forEach(function (card) {
    var o = JSON.parse(card.getAttribute('data-more')), n = o.base, out = $('output', card), bs = $$('.pcs button', card);
    var amt = $$('.price .amt', card), cny = $$('.price .cny', card), ch = $('.chars b', card), ch0 = ch.textContent, sent = 0;
    function draw() {
      var x = n - o.base, m = o.pm + x * o.am, y = o.py + x * o.ay;
      out.textContent = n; bs[0].disabled = n <= o.base; bs[1].disabled = n >= o.max;
      amt[0].textContent = m; amt[1].textContent = y;
      [m, y].forEach(function (v, i) { if (cny[i]) cny[i].textContent = '≈ ¥' + Math.round(v * o.cny); });
      $('.once.p-m', card).textContent = o.or.replace('{p}', y); $('.once.p-y', card).textContent = o.eq.replace('{p}', (y / 12).toFixed(2));
      ch.textContent = ch0.replace(/\d+/, function (d) { return String(Math.round(d * (o.ch + x * o.ac) / o.ch)); });     // "12 million" / "1200 万"
      card.setAttribute('data-pm', m); card.setAttribute('data-py', y);
      var a = $('[data-tg="plan"], [data-tg="planMonth"]', card);
      if (a) { a.setAttribute('data-price', a.getAttribute('data-tg') === 'plan' ? y : m); if (x) a.setAttribute('data-pcs', o.n.replace('{n}', n)); else a.removeAttribute('data-pcs'); }
      links();
    }
    bs.forEach(function (b) {
      b.addEventListener('click', function () {
        n = Math.max(o.base, Math.min(o.max, n + Number(b.getAttribute('data-d')))); draw();
        if (b.disabled) bs[b === bs[0] ? 1 : 0].focus();
        clearTimeout(sent); sent = setTimeout(function () { track('plan_computers', { n: n }); }, 1500);
      });
    });
  });

  /* -------- plan finder -------- */
  var chips = $$('.chips [role="radio"]');
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      chips.forEach(function (x) { x.setAttribute('aria-checked', String(x === c)); });
      var plan = c.dataset.plan, btn = $('#finderBtn');
      btn.setAttribute('data-plan', plan); btn.setAttribute('data-n', c.dataset.n);
      $('#finderPlan').textContent = GC.plans[plan] || plan;
      $('#finderA').hidden = false;
      $$('[data-plan-card]').forEach(function (p) { p.classList.toggle('pick', p.dataset.planCard === plan); });
      links();
      track('plan_finder', { accounts: c.dataset.n, plan: plan });
    });
  });

  /* -------- time-saved calculator -------- */
  $$('[data-calc]').forEach(function (box) {
    var loc = document.documentElement.lang;
    function get(k) { return +$('[data-c="' + k + '"]', box).value; }
    function out(k, v) { $$('[data-o="' + k + '"]', box).forEach(function (o) { o.textContent = v; }); }
    function calc() {
      var msgs = get('msgs'), secs = get('secs'), people = get('people');
      out('msgs', msgs); out('secs', secs); out('people', people);
      var hours = msgs * secs * people * 22 / 3600;          // 22 working days a month
      out('hours', Math.round(hours).toLocaleString(loc));
      out('days', (hours / 8).toLocaleString(loc, { maximumFractionDigits: 1 }));
    }
    $$('input', box).forEach(function (i) {
      i.addEventListener('input', calc);
      i.addEventListener('change', function () { track('calculator', { msgs: get('msgs'), people: get('people') }); });
    });
    calc();
  });

  /* -------- leaving without contacting? one gentle offer (desktop) -------- */
  var leave = $('#leave'), start = Date.now();
  function closeLeave() { if (leave) leave.hidden = true; }
  if (leave && window.matchMedia && window.matchMedia('(pointer: fine)').matches) {
    document.addEventListener('mouseout', function (e) {
      if (e.relatedTarget || e.clientY > 8 || contacted || Date.now() - start < 12000) return;
      try { if (sessionStorage.getItem('gc-leave') === '1') return; sessionStorage.setItem('gc-leave', '1'); } catch (er) { /* ignore */ }
      leave.hidden = false; track('exit_popup', {});
    });
    leave.addEventListener('click', function (e) { if (e.target === leave || (e.target.closest && e.target.closest('[data-close]'))) closeLeave(); });
  }

  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    var a = t.closest('[data-tg]');
    if (a) { contacted = true; closeLeave(); track('telegram_click', { place: a.getAttribute('data-place') || '', plan: a.getAttribute('data-plan') || '', lang: lang }); return; }
    // real installer file grabbed (the true download conversion)
    var dl = t.closest('[data-dl]');
    if (dl) {
      contacted = true; closeLeave(); track('download', { place: dl.getAttribute('data-dl') || '', lang: lang });
      // the download page says so where the button was (after this click has started the file)
      var bx = $('#dlbox');
      if (bx) setTimeout(function () {
        document.body.classList.add('dl-on'); $('.dlnow > div', bx).hidden = false;
        $$('[data-dl]').forEach(function (x) { if (!bx.contains(x)) $('span > span', x).textContent = bx.dataset.again; });
      }, 60);
      return;
    }
    // clicked a button that leads to the download page (download intent)
    var dm = t.closest('.peek, .dband, .trycta, .demo-b, [data-place="exit-demo"]');
    if (dm && !/\/download\//.test(dm.getAttribute('href') || '')) { contacted = true; track('demo_chapter', { ch: 'open-' + (dm.getAttribute('data-place') || '') }); return; }
    var cta = t.closest('a.dl[href], a.dlo[href], a.peek, a.dband, a.promo');
    if (cta && /\/download\/?([?#]|$)/.test(cta.getAttribute('href') || '')) track('download_cta', { place: cta.getAttribute('data-place') || '', lang: lang });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeLeave(); closeDd(); } });

  window.gcTrack = track;                                          // the clickable demo (demo.js) counts its clicks too

  /* -------- copy buttons -------- */
  var toast = $('#toast');
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.preventDefault();
      var txt = b.getAttribute('data-copy');
      // "send the link to my PC": the phone's share sheet (WhatsApp, WeChat, mail…) when there is one
      if (b.hasAttribute('data-share') && navigator.share) {
        navigator.share({ title: document.title, url: b.getAttribute('data-share') }).catch(function () {});
        track('share', { place: b.getAttribute('data-place') || '' });
        return;
      }
      var done = function () {
        if (!toast) return;
        toast.textContent = (GC.copied || 'Copied') + ' ' + txt; toast.classList.add('show');
        setTimeout(function () { toast.classList.remove('show'); }, 1800);
      };
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(done, done); else done();
      track('copy', { what: txt });
    });
  });

  /* -------- comparison pages: how many accounts -> what you save -------- */
  $$('[data-duel]').forEach(function (box) {
    var q = function (k) { return box.querySelector('[' + k + ']'); }, raf = 0;
    var plans = JSON.parse(box.dataset.plans), nums = $$('.duel-seg button', box), tabs = $$('.duel-tabs button', box);
    function on(list) { return list.findIndex(function (b) { return b.getAttribute('aria-pressed') === 'true'; }); }
    function press(list, b) { list.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); }
    function put(them, us) {
      q('data-them-v').textContent = them; q('data-us-v').textContent = us;
      q('data-save').textContent = them - us; if (q('data-year')) q('data-year').textContent = ((them - us) * 12).toLocaleString('en-US');
    }
    var sec = box.closest('.duel'), hn = sec.querySelector('[data-h-n]'), hs = sec.querySelector('[data-h-save]');
    function show() {
      var p = plans[Math.max(0, on(tabs))], d = p.tiers[Math.max(0, on(nums))], from = +q('data-them-v').textContent, t0 = 0;
      q('data-them-p').textContent = p.them_plan; q('data-us-p').textContent = p.us_plan;
      if (hn) hn.textContent = d[0];
      if (hs) hs.textContent = d[1] - d[2];
      cancelAnimationFrame(raf);
      if (reduce) put(d[1], d[2]);
      else raf = requestAnimationFrame(function step(t) {
        t0 = t0 || t; var k = Math.min(1, (t - t0) / 450);
        put(Math.round(from + (d[1] - from) * k), d[2]);
        if (k < 1) raf = requestAnimationFrame(step);
      });
      track('duel', { accounts: d[0], plan: on(tabs) });
    }
    [nums, tabs].forEach(function (list) { list.forEach(function (b) { b.addEventListener('click', function () { press(list, b); show(); }); }); });
  });

  /* -------- reveal on scroll -------- */
  if ('IntersectionObserver' in window && !reduce) {
    var ro = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); ro.unobserve(en.target); } }); }, { threshold: 0.1 });
    $$('.card, .steps li, .plan, .vs .col, .shot, .srow, .head, .calc, .tbl-wrap, .extras, .tcard, .appcard, .buy li').forEach(function (el) { el.classList.add('rv'); ro.observe(el); });
  }
  $$('.year').forEach(function (y) { y.textContent = new Date().getFullYear(); });
})();
