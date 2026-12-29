/* The chats of the full-page demo: the place where the real app shows WhatsApp, Telegram… Every sentence and every
   translation is prepared text (src/demo/zh.json, made once with the real AIs). Nothing is typed, stored or sent. */
(function () {
  'use strict';
  var G = window.GD, U = G.ui, $ = function (i) { return document.getElementById(i); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var stage = $('stage'), shade = $('gdShade'), hint = $('gdHint'), skip = $('gdSkip');
  var root = el('div', 'gs'), list = el('div', 'gs-list'), chat = el('div', 'gs-chat'), top = el('div', 'gs-top'), msgs = el('div', 'gs-msgs'), prev = el('div', 'gs-prev'), box = el('div', 'gs-box'), pop = el('div', 'gs-pop');
  msgs.tabIndex = 0; msgs.setAttribute('aria-live', 'polite'); pop.hidden = prev.hidden = root.hidden = true;
  chat.append(top, msgs, prev, box); root.append(list, chat); stage.append(root); document.body.append(pop);
  var C = G.chats, cur = -1, shown = null, picked = {}, zooms = {}, switched = false, tour = false, solo = false, now = null, timer = 0, intro = true, later = [];
  C.forEach(function (c) {
    c.id = c.app + c.acc; c.unread = 0; c.step = 'draft'; c.now = c.draft; c.own = '';
    c.items.forEach(function (m) { m.own = ''; m.open = m.k !== 'voice' && m.k !== 'photo'; }); c.reply.k = 'in'; c.reply.own = ''; c.reply.open = true;
  });

  function el(tag, cls, t) { var n = document.createElement(tag); if (cls) n.className = cls; if (t != null) n.textContent = t; return n; }
  function btn(cls, label, fn) { var b = el('button', cls); b.type = 'button'; if (label) { b.setAttribute('aria-label', label); b.title = label; } b.addEventListener('click', function (e) { e.stopPropagation(); fn(b); }); return b; }
  function mark(k) { var s = el('span', 'gs-mark'); s.innerHTML = G.marks[k]; return s; }
  function text(cls, t) { var p = el('p', cls, t.split('\n').map(function (x) { return x.trim(); }).join('\n')); p.dir = 'auto'; return p; }
  function aiName(k) { return G.engines.filter(function (e) { return e.k === k; })[0].name; }
  function aiIn(m) { return m.own || G.engineOf('in'); }
  function aiOut(c) { return c.own || G.engineOf('out'); }
  function conf() { var a = G.account(shown); return a ? a.settings : {}; }
  function mine(id) { return C.filter(function (c) { return c.id === id; }); }
  function track(w) { window.gdTrack(w); }

  /* ---- the customer's local time at the top right of a chat (the app shows it in WhatsApp and Telegram) ---- */
  var ZONES = { '莫斯科': ['RU', 'Europe/Moscow'], '墨西哥城': ['MX', 'America/Mexico_City'], '迪拜': ['AE', 'Asia/Dubai'], '伦敦': ['GB', 'Europe/London'], '伊斯坦布尔': ['TR', 'Europe/Istanbul'], '喀山': ['RU', 'Europe/Moscow'], '里昂': ['FR', 'Europe/Paris'] };
  function localTime(c) {
    var z = ZONES[c.place]; if (!z || !G.settings.cust_time || (c.app !== 'wa' && c.app !== 'tg')) return null;
    var hm = new Intl.DateTimeFormat('en-GB', { timeZone: z[1], hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(new Date()), h = parseInt(hm, 10), night = h >= 22 || h < 7, s = el('span', 'gs-tz' + (night ? ' night' : ''));
    s.title = window.PCI18N.t(night ? 'Customer’s local time — probably sleeping now' : 'Customer’s local time');
    s.innerHTML = '<svg viewBox="0 0 24 24">' + (night ? '<path d="M21 12.800A9 9 0 1 1 11.200 3a7 7 0 0 0 9.800 9.800z"/>' : '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.900 4.900l1.400 1.400M17.700 17.700l1.400 1.400M2 12h2M20 12h2M4.900 19.100l1.400-1.400M17.700 6.300l1.400-1.400"/>') + '</svg>'; s.append(el('b', '', hm), new Intl.DisplayNames(['zh-Hans'], { type: 'region' }).of(z[0])); return s;
  }
  setInterval(function () { var old = top.querySelector('.gs-tz'), n = old && C[cur] && localTime(C[cur]); if (n && n.textContent !== old.textContent) old.replaceWith(n); }, 5000);

  /* ---- small lists over the chat: the AIs, the quick replies ---- */
  function openPop(at, cls, fill) {
    var same = pop._at === at && !pop.hidden; closePop(); if (same) return;
    pop.className = 'gs-pop ' + cls; pop.textContent = ''; fill(pop); pop._at = at; at.setAttribute('aria-expanded', 'true'); pop.hidden = false;
    var r = at.getBoundingClientRect(), h = pop.offsetHeight, up = r.top > h + 14;
    pop.style.top = (up ? r.top - h - 8 : Math.min(r.bottom + 8, innerHeight - h - 6)) + 'px'; pop.style.left = Math.max(6, Math.min(r.left, innerWidth - pop.offsetWidth - 6)) + 'px'; guide();
  }
  function closePop() { if (pop.hidden) return; pop.hidden = true; if (pop._at) pop._at.setAttribute('aria-expanded', 'false'); pop._at = null; guide(); }
  function aiList(at, on, pick) {
    openPop(at, 'ai', function (p) { G.engines.forEach(function (e) { var b = btn(e.k === on ? 'on' : '', '', function () { closePop(); switched = true; pick(e.k); track('ai'); }); b.append(mark(e.k), el('span', '', e.name)); p.append(b); }); });
  }
  function quick(at) {
    openPop(at, 'tpl', function (p) {
      p.append(el('b', '', '⚡ ' + U.quick));
      G.templates.forEach(function (t) { var b = btn('', '', function () { closePop(); var c = C[cur], l = t.l[c.code]; c.now = { t: t.t, x: l.x, b: l.b }; c.own = ''; c.step = 'preview'; draw(); track('quick'); }); b.append(el('strong', '', t.title), el('small', '', t.t)); p.append(b); });
    });
  }

  /* ---- the voice messages really play ---- */
  var sound = null, playing = null;
  function voices() {
    msgs.querySelectorAll('.gs-voice').forEach(function (v) { var on = playing === v._m, at = on && sound.duration ? sound.currentTime / sound.duration : 0, bars = v.querySelectorAll('.wave i'), b = v.querySelector('.gs-play'); b.classList.toggle('on', on); b.setAttribute('aria-label', on ? U.pause : U.play); bars.forEach(function (x, i) { x.classList.toggle('on', on && i / bars.length < at); }); });
    if (playing) requestAnimationFrame(voices);
  }
  function quiet() { if (sound) sound.pause(); playing = null; voices(); }
  function toggle(m) {
    if (playing === m) return quiet();
    quiet(); if (!sound) sound = new Audio(); sound.src = m.a; sound.onended = sound.onerror = quiet; playing = m; voices(); track('play');
    var p = sound.play(); if (p && p.catch) p.catch(function () { if (playing === m && sound.paused) quiet(); });
  }

  /* ---- drawing ---- */
  function bubble(m, c) {
    var out = m.k === 'out', d = el('div', 'gs-m ' + (out ? 'out' : 'in') + (m.fresh ? ' fresh' : '')), st = conf(), on = st.enabled !== false; m.fresh = false;
    if (m.k === 'photo') { var ph = el('div', 'gs-photo'); ph.append(text('', m.t)); d.append(ph); }
    else if (m.k === 'voice') { var v = el('div', 'gs-voice'), w = el('span', 'wave'); v._m = m; for (var i = 0; i < 26; i++) { var s = el('i'); s.style.height = (5 + Math.abs(Math.sin(i * 1.7) * 11 + Math.cos(i * .9) * 6)) + 'px'; w.append(s); } v.append(btn('gs-play', U.play, function () { toggle(m); }), w, el('small', '', m.len)); d.append(v); }
    else d.append(text('', out ? m.x : m.t));
    if (out) { if (on) d.append(text('tr mine', m.t)); return d; }
    if (!on || (m.k === 'in' && st.translate_incoming === false) || (m.k === 'voice' && st.voice_translate === false) || (m.k === 'photo' && st.photo_translate === false)) return d;
    if (!m.open) { var b = btn('gs-tr', '', function () { if (m.busy) return; m.busy = true; b.classList.add('busy'); guide(); setTimeout(function () { m.busy = false; m.open = true; draw(); G.spend(m.t.length); }, reduce ? 0 : 650); track(m.k); }); b.innerHTML = G.marks.tr; b.append(el('span', '', m.k === 'voice' ? U.tr_voice : U.tr_photo)); d.append(b); return d; }
    if (m.k !== 'in') d.append(el('small', 'lbl', U.orig), text('said', m.t));
    var k = aiIn(m), line = el('div', 'tr'), pill = btn('gs-pill', U.change + ': ' + aiName(k), function (at) { aiList(at, k, function (x) { m.own = x; draw(true); drawList(); }); });
    pill.append(mark(k), el('span', '', c.code), el('i', 'v')); line.append(pill, text('', m.x[k])); d.append(line); return d;
  }
  function drawList() {
    list.textContent = ''; list.append(el('div', 'gs-search', U.chats));
    mine(shown).forEach(function (c) {
      var i = C.indexOf(c), b = btn('gs-row' + (i === cur ? ' on' : ''), '', function () { stopIntro(); open(i); track('chat'); }), last = c.items[c.items.length - 1], m = el('span', 'tx'), n = el('b', '', c.name); n.dir = 'auto';
      m.append(n, el('small', '', c.step === 'typing' ? U.typing : last.k === 'photo' ? U.photo : last.k === 'voice' ? U.voice : last.k === 'out' ? last.t : conf().enabled === false ? last.t : last.x[aiIn(last)]));
      b.append(el('span', 'av c' + (i % 6), c.name[0]), m, el('em', '', c.code)); if (c.unread) b.append(el('u', '', String(c.unread))); list.append(b);
    });
  }
  function draw(keep) {
    var c = C[cur], y = msgs.scrollTop, on = conf().enabled !== false; if (!c) return;
    top.textContent = ''; var n = el('span', 'tx'), nb = el('b', '', c.name); nb.dir = 'auto'; n.append(nb, el('small', '', c.step === 'typing' ? U.typing : c.place + ' · ' + U.online)); top.append(el('span', 'av c' + (cur % 6), c.name[0]), n); var tz = localTime(c); if (tz) top.append(tz); top.append(el('em', '', c.code + ' ⇄ ' + U.mine));
    msgs.textContent = ''; msgs.append(el('div', 'gs-day', U.today)); c.items.forEach(function (m) { if (!m.wait) msgs.append(bubble(m, c)); });
    if (c.step === 'typing') { var t = el('div', 'gs-m in gs-typing'); t.innerHTML = '<i></i><i></i><i></i>'; msgs.append(t); }
    if (c.end) { var end = el('div', 'gs-end'), say = el('span', '', U.end); say.append(el('small', '', U.end_p)); end.append(say, btn('btn primary', '', function () { window.parent.GCTry.download('demo-end'); })); end.lastChild.textContent = U.get; msgs.append(end); }
    prev.hidden = c.step !== 'preview'; prev.textContent = '';
    if (c.step === 'preview') {
      var k = aiOut(c), hd = el('div', 'h'), hx = el('span'); hx.innerHTML = U.send_as.replace('{l}', '<b>' + c.ln + '</b>'); hd.append(hx, btn('x', U.close, function () { c.step = 'draft'; draw(); })); hd.lastChild.textContent = '×';
      prev.append(hd, text('gs-out' + (keep ? ' flash' : ''), c.now.x[k]));
      if (G.settings.back_tr) { var bk = text('gs-back', c.now.b[k]); bk.prepend(el('b', '', U.back + '：')); prev.append(bk); }
      var f = el('div', 'f'), ai = btn('gs-ai', U.change + ': ' + aiName(k), function (at) { aiList(at, k, function (x) { c.own = x; draw(true); }); }); ai.append(mark(k), el('span', '', aiName(k)), el('i', 'v')); var go = btn('gs-go', '', send); go.textContent = U.send + ' ➤'; f.append(ai, go); prev.append(f);
    }
    box.textContent = ''; var has = !!c.now && (c.step === 'draft' || c.step === 'preview');
    var q = btn('gs-quick', U.quick, function (at) { if (c.step !== 'typing' && c.step !== 'sent') quick(at); }); q.innerHTML = '<svg viewBox="0 0 24 24"><path d="M13 3 5 14h6l-1 7 8-11h-6z"/></svg>';
    var inp = btn('gs-input' + (has ? '' : ' empty'), '', function () { window.gdAsk('type'); }); inp.dir = 'auto'; inp.textContent = has ? c.now.t : U.write;
    var go2 = btn('gs-send', U.send, function () { if (!has) return window.gdAsk('type'); if (!on) return send(true); if (c.step === 'draft') { c.step = 'preview'; draw(); track('preview'); } else send(); }); go2.innerHTML = '<svg viewBox="0 0 24 24"><path d="M3 11.5 21 3l-6.500 18-3.700-7.800z"/></svg>';
    box.append(q, inp, go2); msgs.scrollTop = keep ? y : msgs.scrollHeight; if (playing) voices();
    G.fire('ChatInfo', { id: shown, chat: c.name, name: c.name, lang: { ready: true, code: c.code.toLowerCase(), own: false, def: '', mode: 1 } }); guide();
  }
  function send(plain) {
    var i = cur, c = C[i], d = c.now; if (!d) return;
    c.items.push({ k: 'out', t: d.t, x: plain === true ? d.t : d.x[aiOut(c)], fresh: true }); c.now = null; c.own = ''; c.step = 'sent'; draw(); drawList(); track('send'); if (plain !== true) G.spend(d.t.length);
    if (c.end) { c.step = 'draft'; return draw(); }                        // the customer has one prepared answer
    setTimeout(function () { c.step = 'typing'; if (cur === i) draw(); drawList(); }, reduce ? 200 : 700);
    setTimeout(function () { c.reply.fresh = true; c.items.push(c.reply); c.step = 'draft'; c.end = true; if (cur === i) draw(); drawList(); }, reduce ? 500 : 2300);
  }
  function count(id) { G.unread(id, mine(id).reduce(function (n, c) { return n + c.unread; }, 0)); }
  function open(i) { closePop(); quiet(); cur = i; var c = C[i]; picked[c.id] = i; if (c.unread) { c.unread = 0; count(c.id); } drawList(); draw(); }

  /* ---- the app tells which account is on screen ---- */
  var qr = el('div', 'gs-qr'); qr.hidden = true; stage.append(qr);
  G.stage = {
    show: function (id) {
      if (id && id !== shown) { quiet(); closePop(); }
      if (id && !intro && id !== 'wa0') endTour(tour && now && now.last ? 'done' : 'own'); if (!id) { root.hidden = qr.hidden = true; quiet(); closePop(); endTour('own'); return; }
      shown = id; var ok = G.live[id] && G.live[id].state === 'online'; root.hidden = !ok; qr.hidden = !(G.live[id] && G.live[id].state === 'qr');
      if (!qr.hidden) { qr.textContent = ''; var b = btn('btn primary big', '', function () { window.parent.GCTry.download('demo-login'); }); b.textContent = U.get; qr.append(el('b', '', U.login_h), el('p', '', U.login_p), b); track('add'); }
      if (!ok) return; root.dataset.app = id.replace(/\d+$/, ''); root.style.zoom = (zooms[id] || 100) / 100;
      open(picked[id] != null ? picked[id] : C.indexOf(mine(id)[0]));
    },
    redraw: function () { if (shown && document.body.contains(root)) { var id = shown; if (!root.hidden && G.live[id].state === 'online') { drawList(); draw(true); } else if (!document.getElementById('stage').hidden) G.stage.show(id); } },
    zoom: function (id, z) { zooms[id] = z; if (id === shown) root.style.zoom = z / 100; }
  };

  /* the guide is over: the world clocks light up once */
  function glow() { var k = $('tbClocks'); if (k && !k.hidden) { k.classList.add('gs-glow'); setTimeout(function () { k.classList.remove('gs-glow'); }, 4200); } }

  /* ---- the first seconds: GlotChat opens, customers write in every app ---- */
  function after(ms, fn) { later.push([setTimeout(function () { later = later.filter(function (x) { return x[1] !== fn; }); fn(); }, reduce ? 0 : ms), fn]); }
  function stopIntro() { if (!intro) return; intro = false; later.forEach(function (x) { clearTimeout(x[0]); }); later.forEach(function (x) { x[1](); }); later = []; $('gdSplash').remove(); }
  function note(c) {
    var n = $('gdNote'), a = G.apps.filter(function (x) { return x.k === c.app; })[0], m = c.items[c.items.length - 1], t = el('span'); if (!intro || reduce) return;
    n.textContent = ''; var i = el('i', c.app); i.innerHTML = a.icon; t.append(el('b', '', a.name + ' · ' + c.name), el('small', '', m.k === 'in' ? m.x[aiIn(m)] : c.items[0].x[G.engineOf('in')])); n.append(i, t); n.hidden = false; n.onclick = function () { n.hidden = true; }; setTimeout(function () { n.hidden = true; }, 2700);
  }
  function start() {
    var first = C[0], last = first.items[first.items.length - 1]; last.wait = true;
    after(700, function () { var s = $('gdSplash'); if (s) s.classList.add('off'); document.body.classList.add('gs-in'); setTimeout(function () { document.body.classList.remove('gs-in'); }, 2200); });
    after(900, function () { first.step = 'typing'; if (cur === 0) draw(); });
    after(1900, function () { last.wait = false; last.fresh = true; first.step = 'draft'; if (cur === 0) draw(); drawList(); });
    C.slice(1).forEach(function (c, i) { after(1300 + i * 210, function () { c.unread = c.items.filter(function (m, j) { return j > 0 && m.k !== 'out'; }).length || 1; if (C[cur] === c) c.unread = 0; count(c.id); if (c.id === shown) drawList(); }); });
    after(1500, function () { note(C[5]); });
    after(4400, function () { stopIntro(); if (shown === 'wa0' && cur === 0) { tour = true; skip.hidden = false; guide(); } });
  }
  document.addEventListener('pointerdown', function () { if (intro) { stopIntro(); } }, true);

  /* ---- the guide: only the first WhatsApp account; everything but the place to click is a little darker ---- */
  function row(i) { return list.querySelectorAll('.gs-row')[i]; }
  function lastMsg() { var a = msgs.querySelectorAll('.gs-m'); return a[a.length - 1]; }
  function target() {
    var c = C[cur], t = msgs.querySelector('.gs-tr');
    if (cur === 0 || (solo && !t)) {
      if (c.step === 'draft' && !c.end) { var s = box.querySelector('.gs-send'); return { on: s, light: [box], say: U.h_send, n: 1 }; }
      if (c.step === 'preview' && !switched) { var ai = prev.querySelector('.gs-ai'); return { on: ai, light: pop.hidden ? [prev] : [prev, pop], say: pop.hidden ? U.h_ai : '', n: 1 }; }
      if (c.step === 'preview') return { on: prev.querySelector('.gs-go'), light: [prev], say: U.h_go, n: 1 };
      if (solo) return { n: 3 };
      return c.end ? { on: row(1), light: [row(1)], say: U.h_voice, n: 2, wait: 1500 } : { n: 1 };
    }
    if (t) return { on: t, light: [t.parentNode], say: U.h_tr, n: solo ? 1 : cur + 1, busy: t.classList.contains('busy') };
    if (cur === 1) return { on: row(2), light: [lastMsg(), row(2)], say: U.h_photo, n: 3, wait: 1300 };
    return { on: document.querySelector('.app-btn[data-app="telegram"]'), light: [lastMsg(), $('rail')], say: U.h_app, n: 3, wait: 1300, last: true };
  }
  function hole(n) {
    var r = n.getBoundingClientRect(), pad = 5, m = msgs.contains(n) ? msgs.getBoundingClientRect() : { left: 0, top: 0, right: innerWidth, bottom: innerHeight };
    var x1 = Math.max(r.left - pad, m.left), y1 = Math.max(r.top - pad, m.top), x2 = Math.min(r.right + pad, m.right), y2 = Math.min(r.bottom + pad, m.bottom), q = Math.min(16, (y2 - y1) / 2, (x2 - x1) / 2); if (x2 - x1 < 8 || y2 - y1 < 8) return '';
    return 'M' + (x1 + q) + ' ' + y1 + 'H' + (x2 - q) + 'Q' + x2 + ' ' + y1 + ' ' + x2 + ' ' + (y1 + q) + 'V' + (y2 - q) + 'Q' + x2 + ' ' + y2 + ' ' + (x2 - q) + ' ' + y2 + 'H' + (x1 + q) + 'Q' + x1 + ' ' + y2 + ' ' + x1 + ' ' + (y2 - q) + 'V' + (y1 + q) + 'Q' + x1 + ' ' + y1 + ' ' + (x1 + q) + ' ' + y1 + 'z';
  }
  function paint() {
    if (!now || !now.on) return; shade.firstElementChild.setAttribute('d', 'M0 0H' + innerWidth + 'V' + innerHeight + 'H0z' + now.light.map(hole).join('')); if (!now.say) return;
    var r = now.on.getBoundingClientRect(), side = now.on.classList.contains('gs-tr') || now.last || list.contains(now.on), w = hint.offsetWidth, h = hint.offsetHeight; hint.classList.toggle('gs-side', side);
    if (side) { hint.style.top = (r.top + r.height / 2 - h / 2) + 'px'; hint.style.left = (r.right + 34) + 'px'; hint.classList.remove('gs-below'); return; }
    var x = Math.max(6, Math.min(r.left + r.width / 2 - w / 2, innerWidth - w - 6)), below = now.on.classList.contains('gs-ai') || now.on.classList.contains('gs-go'); hint.classList.toggle('gs-below', below); hint.style.left = x + 'px'; hint.style.top = (below ? r.bottom + 12 : r.top - h - 12) + 'px'; hint.style.setProperty('--x', (r.left + r.width / 2 - x) + 'px');
  }
  function calm() { hint.hidden = true; document.querySelectorAll('.gs-pulse').forEach(function (n) { n.classList.remove('gs-pulse'); }); }
  function guide() {
    clearTimeout(timer); calm(); now = null; if (!tour) return;
    if (solo && C[cur].end) return endTour('done');
    var t = target(); skip.innerHTML = ''; skip.append(U.guide + ' ' + t.n + '/3 · ', el('b', '', U.skip)); if (!t.on || t.wait || t.busy) shade.classList.remove('on'); if (!t.on || t.busy) return;
    timer = setTimeout(function () { now = target(); if (!tour || !now.on || now.busy) return; if (pop.hidden) now.on.classList.add('gs-pulse'); if (now.say) { hint.querySelector('span').textContent = now.say; hint.hidden = false; } paint(); shade.classList.add('on'); }, t.wait || (pop.hidden ? 260 : 0));
  }
  function endTour(how) { if (!tour) return; tour = false; clearTimeout(timer); calm(); now = null; shade.classList.remove('on'); skip.hidden = true; track('guide-' + how); glow(); }
  skip.addEventListener('click', function (e) { e.stopPropagation(); endTour('skip'); });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('button, a, .sa, .srow'); if (!tour || !b || b === skip || b.classList.contains('gs-play')) return; var t = target(); if (t.last) return endTour('done');
    if (!t.on || !(t.on === b || pop.contains(b) || (t.light.indexOf(prev) >= 0 && prev.contains(b) && !b.classList.contains('x')))) endTour('own');
  }, true);
  document.addEventListener('click', function (e) { if (!pop.hidden && !pop.contains(e.target)) closePop(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePop(); if (e.key === 'F11') { e.preventDefault(); window.desk.fullscreen(); } });
  msgs.addEventListener('scroll', paint, { passive: true }); addEventListener('resize', function () { closePop(); guide(); setTimeout(window.fitTopClocks, 400); });

  window.gdTheme = function () { return document.documentElement.dataset.theme || 'auto'; };
  new MutationObserver(function () { window.parent.GCTry.theme(window.gdTheme()); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  /* the window's buttons sit at the end of the free-trial line; the app redraws that line, so they are put back each time */
  var wins = el('span', 'gs-win'), dlb = btn('btn primary sm', '', function () { window.parent.GCTry.download('demo-bar'); }); dlb.textContent = U.get; wins.append(dlb);
  [[U.min, 'M1 6h10', 'min'], [U.max, 'M1.500 1.500h9v9h-9z', 'full'], [U.close, 'm1.500 1.500 9 9m0-9-9 9', 'close']].forEach(function (w) { var b = btn('gs-wb ' + w[2], w[0], function () { window.parent.GCTry[w[2]](); }); b.innerHTML = '<svg viewBox="0 0 12 12"><path d="' + w[1] + '"/></svg>'; wins.append(b); });
  function winButtons() { var bar = $('licbar'); if (bar) { if (bar.lastChild !== wins) bar.append(wins); } else if (!wins.isConnected) document.body.append(wins); }
  new MutationObserver(winButtons).observe(document.querySelector('.app'), { childList: true, subtree: true }); winButtons();

  /* a page about Telegram, Arabic… opens its own chat (?chat=5), with the guide on that chat */
  var want = +new URLSearchParams(location.search).get('chat') || 0;
  if (C[want] && want > 0) after(1500, function () {
    setTimeout(function () {
      stopIntro(); endTour('own'); var c = C[want]; picked[c.id] = want;
      if (c.id !== shown) { if (c.app !== 'wa') document.querySelector('.app-btn[data-app="' + { tg: 'telegram', ms: 'messenger', ig: 'instagram', dc: 'discord', band: 'band', th: 'threads', tt: 'tiktok' }[c.app] + '"]').click(); if (c.id !== shown) { var s = document.querySelector('.sa[data-id="' + c.id + '"]'); if (s) s.click(); } }
      setTimeout(function () { if (shown !== c.id) return; if (cur !== want) open(want); solo = tour = true; skip.hidden = false; guide(); }, 500);
    }, 0);
  });
  G.stage.show('wa0'); start(); setTimeout(function () { G.spend(0); }, 1200); window.parent.GCTry.ready();
})();
