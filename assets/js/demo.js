/* The clickable GlotChat on the home page. Everything is prepared text inside the page (src/demo/<lang>.json, made once with
   the real AIs): switching apps, accounts, chats and AIs, translating a voice message or a photo and sending the prepared
   reply only shows what is already here. Nothing is typed, stored or sent anywhere. */
(function () {
  'use strict';
  var root = document.getElementById('demo'), src = document.getElementById('gd-data');
  if (!root || !src || !root.classList.contains('gd')) return;
  var D = JSON.parse(src.textContent), U = D.ui, E = D.engines, A = D.apps;
  var $ = function (s) { return root.querySelector(s); };
  var rail = $('.gd-rail'), accs = $('.gd-accs'), list = $('.gd-list'), top = $('.gd-top'), msgs = $('.gd-msgs'), prev = $('.gd-prev'), box = $('.gd-box'), menu = $('.gd-menu'), hint = $('.gd-hint'), pop = $('.gd-pop'), win = $('.gd-win');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var app = D.chats[0].app, acc = 0, cur = 0, switched = false, inView = false, timer = 0, tour = true, now = null, shade = $('.gd-shade'), skip = $('.gd-skip');
  D.chats.forEach(function (c) { c.step = 'draft'; c.eng = 'g'; c.unread = true; c.items.forEach(function (m) { m.e = 'd'; m.open = m.k !== 'voice' && m.k !== 'photo'; }); c.reply.k = 'in'; c.reply.e = 'd'; c.reply.open = true; });

  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function btn(cls, label, fn) { var b = el('button', cls); b.type = 'button'; if (label) b.setAttribute('aria-label', label); b.addEventListener('click', function (e) { e.stopPropagation(); fn(b); }); return b; }
  function mark(name) { var s = el('span', 'gd-mark'); s.innerHTML = D.marks[name]; return s; }
  function track(what) { if (window.gcTrack) window.gcTrack('demo_chapter', { ch: 'click-' + what }); }
  function text(cls, t) { var p = el('p', cls, t.split('\n').map(function (x) { return x.trim(); }).join('\n')); p.dir = 'auto'; return p; }
  function engineOf(k) { return E.filter(function (e) { return e.k === k; })[0]; }
  function chatsOf(a, n) { return D.chats.filter(function (c) { return c.app === a && c.acc === n; }); }

  /* the AI list, next to the button that opened it */
  function openMenu(at, now, pick) {
    var same = menu._at === at && !menu.hidden; closeMenu(); if (same) return;
    menu.textContent = ''; menu._at = at; at.setAttribute('aria-expanded', 'true');
    E.forEach(function (e) {
      var b = btn(e.k === now ? 'on' : '', '', function () { closeMenu(); switched = true; pick(e.k); track('ai'); });
      b.setAttribute('role', 'menuitem'); b.appendChild(mark(e.k)); b.appendChild(el('span', '', e.name)); menu.appendChild(b);
    });
    menu.hidden = false; place(menu, at, 8); guide();
    menu.querySelector('.on').focus({ preventScroll: true });
  }
  function closeMenu() { if (menu.hidden) return; menu.hidden = true; if (menu._at) menu._at.setAttribute('aria-expanded', 'false'); menu._at = null; guide(); }
  function place(box, at, gap) {
    var w = win.getBoundingClientRect(), r = at.getBoundingClientRect(), h = box.offsetHeight, bw = box.offsetWidth;
    if (box === hint) {                                            // beside a translate button or the app column, else above / below
      var side = at.classList.contains('gd-tr') || (at.parentNode === rail && rail.clientHeight > rail.clientWidth); hint.classList.toggle('side', side);
      if (side) { hint.classList.remove('below'); hint.style.top = (r.top - w.top + r.height / 2 - h / 2) + 'px'; hint.style.left = (r.right - w.left + 34) + 'px'; return; }
    }
    var up = r.top - w.top > h + gap + 4 && !(box === hint && (prev.contains(at) || list.contains(at)));
    box.style.top = (up ? r.top - w.top - h - gap : Math.min(r.bottom - w.top + gap, w.height - h - 6)) + 'px';
    box.style.left = Math.max(6, Math.min((box === hint ? r.left + r.width / 2 - bw / 2 : r.left) - w.left, w.width - bw - 6)) + 'px';
    if (box === hint) { box.classList.toggle('below', !up); box.style.setProperty('--x', (r.left + r.width / 2 - w.left - parseFloat(box.style.left)) + 'px'); box.style.setProperty('--h', (r.right - w.left - parseFloat(box.style.left) - (r.width > 60 ? 10 : r.width / 2 - 4)) + 'px'); }
  }

  function drawRail() {
    rail.textContent = '';
    A.forEach(function (a) {
      var b = btn('gd-app ' + a.k + (a.k === app ? ' on' : ''), a.name, function () { app = a.k; acc = 0; open(D.chats.indexOf(chatsOf(app, 0)[0])); track('app'); });
      b.title = a.name; b.setAttribute('aria-pressed', String(a.k === app)); b.innerHTML = '<span class="ic">' + a.icon + '</span><small>' + a.name + '</small>';
      if (D.chats.some(function (c) { return c.app === a.k && c.unread; }) && a.k !== app) b.appendChild(el('i', 'dot'));
      rail.appendChild(b);
    });
    var on = rail.querySelector('.on'); if (rail.scrollWidth > rail.clientWidth + 2) rail.scrollLeft = on.offsetLeft - rail.clientWidth / 2 + 26;
  }
  function drawList() {
    var a = A.filter(function (x) { return x.k === app; })[0];
    accs.textContent = ''; accs.appendChild(el('b', '', a.name));
    a.accounts.forEach(function (n, i) { var b = btn(i === acc ? 'on' : '', '', function () { acc = i; open(D.chats.indexOf(chatsOf(app, i)[0])); track('account'); }); b.setAttribute('aria-pressed', String(i === acc)); b.appendChild(el('i', '', String(i + 1))); b.appendChild(el('span', '', n)); accs.appendChild(b); });
    accs.appendChild(function () { var b = btn('add', U.add, ask); b.title = U.add; b.textContent = '+'; return b; }());
    list.textContent = '';
    chatsOf(app, acc).forEach(function (c) {
      var i = D.chats.indexOf(c), b = btn('gd-row' + (i === cur ? ' on' : ''), '', function () { open(i); track('chat'); });
      var av = el('span', 'av c' + (i % 6), c.name[0]), m = el('span', 'tx'), last = c.step === 'done' ? c.reply : c.items[c.items.length - 1];
      var n = el('b', '', c.name); n.dir = 'auto'; m.appendChild(n); m.appendChild(el('small', '', last.k === 'photo' ? U.photo : last.k === 'voice' ? U.voice : last.x[last.e]));
      b.appendChild(av); b.appendChild(m); b.appendChild(el('em', '', c.code)); if (c.unread) b.appendChild(el('i', 'dot')); list.appendChild(b);
    });
  }
  /* the voice messages really play (a small file, loaded only when somebody presses play) */
  var sound = null, playing = null;
  function voices() {
    [].forEach.call(msgs.querySelectorAll('.gd-voice'), function (v) {
      var on = playing === v._m, b = v.querySelector('.gd-play'), at = on && sound.duration ? sound.currentTime / sound.duration : 0, bars = v.querySelectorAll('.wave i');
      b.classList.toggle('on', on); b.setAttribute('aria-label', on ? U.pause : U.play);
      [].forEach.call(bars, function (x, i) { x.classList.toggle('on', on && i / bars.length < at); });
    });
    if (playing) requestAnimationFrame(voices);
  }
  function quiet() { if (sound) sound.pause(); playing = null; voices(); }
  function toggle(m) {
    if (playing === m) return quiet();
    quiet(); if (!sound) sound = new Audio();
    sound.src = m.a; sound.onended = sound.onerror = quiet; playing = m; voices(); track('play');
    var p = sound.play(); if (p && p.catch) p.catch(function () { if (playing === m && sound.paused) quiet(); });
  }
  function bubble(m, c, fresh) {
    var out = m.k === 'out', d = el('div', 'gd-m ' + (out ? 'out' : 'in') + (fresh ? ' fresh' : ''));
    if (m.k === 'photo') d.appendChild(function () { var p = el('div', 'gd-photo'); p.appendChild(text('', m.t)); return p; }());
    else if (m.k === 'voice') d.appendChild(function () { var v = el('div', 'gd-voice'); v.appendChild(btn('gd-play', U.play, function () { toggle(m); })); var w = el('span', 'wave'); for (var i = 0; i < 26; i++) { var s = el('i'); s.style.height = (5 + Math.abs(Math.sin(i * 1.7) * 12 + Math.cos(i * .9) * 6)).toFixed(0) + 'px'; w.appendChild(s); } v.appendChild(w); v.appendChild(el('small', '', m.len)); v._m = m; return v; }());
    else d.appendChild(text('', out && m.x ? m.x : m.t));
    if (out) { if (m.x) { d.appendChild(text('tr mine', m.t)); } return d; }
    if (!m.open) {
      var b = btn('gd-tr', '', function () { m.open = true; draw(); track(m.k); }); b.innerHTML = D.marks.tr; b.appendChild(el('span', '', m.k === 'voice' ? U.tr_voice : U.tr_photo)); d.appendChild(b); return d;
    }
    if (m.k !== 'in') { d.appendChild(el('small', 'lbl', U.orig)); d.appendChild(text('said', m.t)); }
    var line = el('div', 'tr'), pill = btn('gd-pill', U.change + ': ' + engineOf(m.e).name, function (at) { openMenu(at, m.e, function (k) { m.e = k; draw(true); drawList(); }); });
    pill.title = engineOf(m.e).name; pill.setAttribute('aria-haspopup', 'menu'); pill.appendChild(mark(m.e)); pill.appendChild(el('span', '', c.code)); pill.appendChild(el('i', 'v'));
    line.appendChild(pill); line.appendChild(text('', m.x[m.e])); d.appendChild(line); return d;
  }
  function draw(keep) {
    var c = D.chats[cur], y = msgs.scrollTop;
    win.setAttribute('data-app', c.app);
    top.textContent = ''; top.appendChild(el('span', 'av c' + (cur % 6), c.name[0]));
    var n = el('span', 'tx'), nb = el('b', '', c.name); nb.dir = 'auto'; n.appendChild(nb); n.appendChild(el('small', '', c.step === 'typing' ? U.typing : c.place + ' · ' + U.online)); top.appendChild(n); top.appendChild(el('em', '', c.code + ' ⇄ ' + U.mine));
    msgs.textContent = ''; msgs.appendChild(el('div', 'gd-day', U.today));
    c.items.forEach(function (m, i) { msgs.appendChild(bubble(m, c, m.fresh)); m.fresh = false; });
    if (c.step === 'typing') { var t = el('div', 'gd-m in gd-typing'); t.innerHTML = '<i></i><i></i><i></i>'; msgs.appendChild(t); }
    if (c.step === 'done') { var end = el('div', 'gd-end'), a = el('a', 'btn dl', U.get), say = el('span', '', U.end); a.href = pop.querySelector('a').href; a.dataset.place = 'demo-end'; say.appendChild(el('small', '', U.end_p)); end.appendChild(say); end.appendChild(a); msgs.appendChild(end); }
    prev.hidden = c.step !== 'preview'; prev.textContent = '';
    if (c.step === 'preview') {
      var h = el('div', 'h'), hx = el('span'); hx.innerHTML = U.send_as.replace('{l}', '<b>' + c.ln + '</b>'); h.appendChild(hx);
      h.appendChild(function () { var x = btn('x', U.close, function () { c.step = 'draft'; draw(); }); x.textContent = '×'; return x; }());
      prev.appendChild(h); prev.appendChild(text('gd-out' + (keep ? ' flash' : ''), c.draft.x[c.eng]));
      var bk = text('gd-back', c.draft.b[c.eng]); bk.insertBefore(el('b', '', U.back + '：'), bk.firstChild); prev.appendChild(bk);
      var f = el('div', 'f'), ai = btn('gd-ai', U.change + ': ' + engineOf(c.eng).name, function (at) { openMenu(at, c.eng, function (k) { c.eng = k; draw(true); }); });
      ai.setAttribute('aria-haspopup', 'menu'); ai.appendChild(mark(c.eng)); ai.appendChild(el('span', '', engineOf(c.eng).name)); ai.appendChild(el('i', 'v'));
      f.appendChild(ai); f.appendChild(function () { var s = btn('gd-go', '', send); s.textContent = U.send + ' ➤'; return s; }()); prev.appendChild(f);
    }
    var has = c.step === 'draft' || c.step === 'preview';
    box.textContent = ''; var inp = btn('gd-input' + (has ? '' : ' empty'), '', ask); inp.dir = 'auto'; inp.textContent = has ? c.draft.t : U.write; box.appendChild(inp);
    var go = btn('gd-send', U.send, function () { if (c.step === 'draft') { c.step = 'preview'; draw(); track('preview'); } else if (c.step === 'preview') send(); else ask(); }); go.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11.5 21 3l-6.5 18-3.2-7.3z" fill="currentColor"/></svg>'; box.appendChild(go);
    msgs.scrollTop = keep ? y : msgs.scrollHeight; if (playing) voices(); guide();
  }
  function send() {
    var i = cur, c = D.chats[i]; if (c.step !== 'preview') return;
    c.items.push({ k: 'out', t: c.draft.t, x: c.draft.x[c.eng], fresh: true }); c.step = 'sent'; draw(); track('send');
    setTimeout(function () { c.step = 'typing'; if (cur === i) draw(); }, reduce ? 200 : 700);
    setTimeout(function () { c.reply.fresh = true; c.items.push(c.reply); c.step = 'done'; if (cur === i) draw(); drawList(); }, reduce ? 500 : 2300);
  }
  function open(i) { closeMenu(); quiet(); cur = i; var c = D.chats[i]; app = c.app; acc = c.acc; c.unread = false; drawRail(); drawList(); draw(); }
  function ask() { closeMenu(); quiet(); pop.hidden = false; guide(); pop.querySelector('a').focus({ preventScroll: true }); track('ask'); }

  /* The guide: only in the first WhatsApp account. Everything but the place to click is a little darker: a text chat
     (send, change the AI, send), a voice message, a photo, then "now try the other apps". After that, or as soon as the
     visitor skips it or clicks something else, it is gone and the demo is free to try. */
  function row(i) { return list.children[i]; }
  function lastMsg() { var a = msgs.querySelectorAll('.gd-m'); return a[a.length - 1]; }
  function target() {                                              // -> { on: what to click, light: what stays bright, say, n: part 1-3, wait }
    var c = D.chats[cur], t = msgs.querySelector('.gd-tr');
    if (cur === 0) {
      if (c.step === 'draft') { var s = box.querySelector('.gd-send'); return { on: s, light: [s], say: U.h_send, n: 1 }; }
      if (c.step === 'preview' && !switched) { var ai = prev.querySelector('.gd-ai'); return { on: ai, light: menu.hidden ? [ai] : [ai, menu], say: menu.hidden ? U.h_ai : '', n: 1 }; }
      if (c.step === 'preview') { var go = prev.querySelector('.gd-go'); return { on: go, light: [prev], say: U.h_go, n: 1 }; }
      if (c.step === 'done') return { on: row(1), light: [row(1)], say: U.h_voice, n: 2, wait: 1500 };
      return { n: 1 };
    }
    if (t) return { on: t, light: [t.parentNode], say: U.h_tr, n: cur + 1 };
    if (cur === 1) return { on: row(2), light: [lastMsg(), row(2)], say: U.h_photo, n: 3, wait: 1200 };
    return { on: rail.children[1], light: [lastMsg(), rail], say: U.h_app, n: 3, wait: 1200, last: true };
  }
  function hole(n) {                                               // a bright rounded rectangle, never outside the part of the chat you can see
    var w = win.getBoundingClientRect(), r = n.getBoundingClientRect(), pad = 5, m = msgs.contains(n) ? msgs.getBoundingClientRect() : w;
    var x1 = Math.max(r.left - pad, m.left) - w.left, y1 = Math.max(r.top - pad, m.top) - w.top, x2 = Math.min(r.right + pad, m.right) - w.left, y2 = Math.min(r.bottom + pad, m.bottom) - w.top, q = Math.min(16, (y2 - y1) / 2, (x2 - x1) / 2);
    if (x2 - x1 < 8 || y2 - y1 < 8) return '';
    return 'M' + (x1 + q) + ' ' + y1 + 'H' + (x2 - q) + 'Q' + x2 + ' ' + y1 + ' ' + x2 + ' ' + (y1 + q) + 'V' + (y2 - q) + 'Q' + x2 + ' ' + y2 + ' ' + (x2 - q) + ' ' + y2 + 'H' + (x1 + q) + 'Q' + x1 + ' ' + y2 + ' ' + x1 + ' ' + (y2 - q) + 'V' + (y1 + q) + 'Q' + x1 + ' ' + y1 + ' ' + (x1 + q) + ' ' + y1 + 'z';
  }
  function paint() {
    if (!now || !now.on) return;
    shade.firstElementChild.setAttribute('d', 'M0 0H' + win.clientWidth + 'V' + win.clientHeight + 'H0z' + now.light.map(hole).join(''));
    if (now.say) place(hint, now.on, 10);
  }
  function calm() { hint.hidden = true; [].forEach.call(root.querySelectorAll('.gd-pulse'), function (n) { n.classList.remove('gd-pulse'); }); }
  function guide() {
    clearTimeout(timer); calm(); now = null;
    if (!tour) return;
    var t = target(), count = skip.querySelector('i'); count.textContent = t.n + '/3';
    if (!inView || !pop.hidden || !t.on || t.wait) shade.classList.remove('on');
    if (!inView || !pop.hidden || !t.on) return;
    timer = setTimeout(function () {
      now = target(); if (!tour || !now.on) return;
      if (now.last) rail.scrollLeft = 0;
      if (menu.hidden) now.on.classList.add('gd-pulse');
      if (now.say) { hint.querySelector('span').textContent = now.say; hint.hidden = false; }
      paint(); shade.classList.add('on');
    }, t.wait || (menu.hidden ? 260 : 0));
  }
  function endTour(how) { if (!tour) return; tour = false; clearTimeout(timer); calm(); now = null; shade.classList.remove('on'); skip.hidden = true; root.querySelector('.gd-tag').hidden = false; track('guide-' + how); }
  skip.addEventListener('click', function (e) { e.stopPropagation(); endTour('skip'); });
  win.addEventListener('click', function (e) {                    // their own way: any other button ends the guide, and still does its job
    var b = e.target.closest('button, a'); if (!tour || !b || b === skip || pop.contains(b) || b.classList.contains('gd-play')) return;
    var t = target();                                              // what is right to click now, also before the light is there
    if (t.last) return endTour('done');
    if (!t.on || !(t.on === b || menu.contains(b) || (t.light.indexOf(prev) >= 0 && prev.contains(b) && !b.classList.contains('x')))) endTour('own');
  }, true);
  msgs.addEventListener('scroll', function () { if (!menu.hidden) closeMenu(); paint(); }, { passive: true });
  [rail, list].forEach(function (n) { n.addEventListener('scroll', paint, { passive: true }); });
  pop.querySelector('.later').addEventListener('click', function () { pop.hidden = true; guide(); });
  win.addEventListener('click', function (e) { if (!menu.hidden && !menu.contains(e.target)) closeMenu(); });
  document.addEventListener('click', function (e) { if (!win.contains(e.target)) closeMenu(); });
  document.addEventListener('keydown', function (e) { if (e.key !== 'Escape') return; if (!menu.hidden) { var at = menu._at; closeMenu(); if (at) at.focus({ preventScroll: true }); } else if (!pop.hidden) { pop.hidden = true; guide(); } });
  addEventListener('resize', guide);
  open(0);
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { var on = es[0].isIntersecting; if (on !== inView) { inView = on; if (!on && playing) quiet(); guide(); } }, { threshold: 0.5 }).observe(win); else { inView = true; guide(); }
})();
