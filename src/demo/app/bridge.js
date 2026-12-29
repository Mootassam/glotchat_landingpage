/* The full-page demo (/zh/demo/): GlotChat's real screens (shell.js, copied from the app) run here without the app behind them.
   This file answers everything the screens ask for, from memory: no request ever leaves the page and nothing is stored.
   What needs the real app opens the "download" box of the page around this frame. */
(function () {
  'use strict';
  var G = window.GD, wait = function (ms, v) { return new Promise(function (r) { setTimeout(r, ms, v); }); }, copy = function (x) { return JSON.parse(JSON.stringify(x)); };
  var outer = null; try { outer = window.parent !== window ? window.parent.GCTry : null; } catch (e) { /* opened alone */ }
  if (!outer) { location.replace('/zh/demo/'); return; }
  var ask = window.gdAsk = function (what) { outer.ask(what || 'app'); };
  window.gdTrack = function (what) { outer.track(what); };

  /* a clean start on every visit: the screens' small settings live in memory only */
  var mem = { 'pc-checklist-off': '1', 'pc-active': 'wa0', 'pc-app': 'whatsapp', 'pc-sb': 'auto', 'pc-theme': 'light' };
  Object.defineProperty(window, 'localStorage', { value: { getItem: function (k) { return k in mem ? mem[k] : null; }, setItem: function (k, v) { mem[k] = String(v); }, removeItem: function (k) { delete mem[k]; } } });
  document.documentElement.dataset.theme = 'light';
  window.confirm = function () { ask(); return false; };
  window.open = function () { ask(); return null; };

  /* the accounts */
  var PF = { wa: 'whatsapp', tg: 'telegram', ms: 'messenger', ig: 'instagram', dc: 'discord', band: 'band', th: 'threads', tt: 'tiktok' };
  var accounts = [], live = {}, handlers = {}, n = 0;
  function make(id, name, platform, color, st) {
    return { id: id, name: name, color: color, created: 0, sort: n++, state: {}, settings: Object.assign(copy(G.state.account), { my_lang: 'zh', platform: platform, proxy: '' }, st || {}) };
  }
  var COLORS = ['#10b981', '#7c5cff', '#f59e0b', '#ef4444', '#06b6d4', '#ec4899', '#84cc16', '#f97316', '#3b82f6'];
  G.apps.forEach(function (a) { a.accounts.forEach(function (nm, i) { var id = a.k + i; accounts.push(make(id, nm, PF[a.k], COLORS[accounts.length % 9], id === 'wa0' ? { proxy: G.proxy } : null)); live[id] = { id: id, state: 'online', unread: 0 }; }); });
  var settings = Object.assign(copy(G.state.settings), { ui_lang: 'zh', rail_apps: Object.keys(PF).map(function (k) { return PF[k]; }), back_tr: true,
    /* the app's own world clocks, in its top row: the countries of the first customers; and the customer's local time in a chat */
    clocks_on: true, clocks_pos: 'top', cust_time: true, clocks: [{ r: 'RU', tz: 'Europe/Moscow', city: '' }, { r: 'MX', tz: 'America/Mexico_City', city: '' }, { r: 'AE', tz: 'Asia/Dubai', city: '' }, { r: 'GB', tz: 'Europe/London', city: '' }] });
  var templates = G.templates.map(function (t, i) { return { id: 't' + i, account_id: 'shared', category: t.cat, title: t.title, body: t.t, media: null }; });
  var lic = { state: 'valid', plan: 'trial', accounts: 0, expires: 0, issued: 1, limit: 50000, used: 1280, extra: 0, online: true, daysLeft: null, keyId: 'demo', machineId: 'DEMO-GLOT-CHAT' };
  var fire = function (name, d) { (handlers[name] || []).forEach(function (f) { f(d); }); };
  var find = function (id) { return accounts.filter(function (a) { return a.id === id; })[0]; };

  /* the engine's answers */
  function answer(path, method, b) {
    var p = path.split('?')[0], m;
    if (p === '/static/changelog.json') return G.changelog;
    if (p === '/api/state') return { ok: true, version: G.version, accounts: copy(accounts), settings: copy(settings), installed: G.state.installed, names: G.state.names };
    if (p === '/api/settings') { Object.assign(settings, b); setTimeout(function () { G.stage && G.stage.redraw(); }, 0); return { ok: true, settings: copy(settings) }; }
    if (p === '/api/accounts') { var id = 'new' + (++n), a = make(id, String(b.name || '').slice(0, 60), (b.settings || {}).platform || 'whatsapp', b.color || COLORS[n % 9], b.settings); accounts.push(a); live[id] = { id: id, state: 'qr', unread: 0 }; setTimeout(function () { fire('State', copy(live[id])); }, 400); return { ok: true, account: copy(a) }; }
    if (p === '/api/accounts/reorder') return { ok: true };
    if ((m = /^\/api\/accounts\/(\w+)$/.exec(p))) {
      var x = find(m[1]); if (!x) return { ok: false, error: 'Account not found.' };
      if (method === 'DELETE') { accounts.splice(accounts.indexOf(x), 1); return { ok: true }; }
      if (b.name) x.name = b.name; if (b.color) x.color = b.color; Object.assign(x.settings, b.settings || {}); setTimeout(function () { G.stage && G.stage.redraw(); }, 0);
      return { ok: true, account: copy(x) };
    }
    if (p === '/api/templates') { if (method === 'GET') return { ok: true, templates: /account=shared/.test(path) ? copy(templates) : [] }; ask(); return { ok: false, error: G.ui.need }; }
    if (/^\/api\/templates\//.test(p)) { ask(); return { ok: false, error: G.ui.need }; }
    if (p === '/api/try') { ask(); return { ok: false, error: G.ui.need }; }
    if (p === '/api/languages') return G.state.languages;
    if (p === '/api/cloud') return { ok: true, engine: null, hasLicense: true, status: null, usage: { used: lic.used, limit: lic.limit } };
    if (p === '/api/deepl') return method === 'GET' ? { ok: true, hasKey: false, hint: '', status: null, usage: null, free: null } : (ask(), { ok: false, error: G.ui.need });
    if (p === '/api/voice') return G.state.voice;
    if (p === '/api/ai') return { installed: false, enough_ram: true, removed: true, ram_gb: 16, download: { state: 'idle' } };
    if (p === '/api/stats') return { ok: true, accounts: accounts.length, translations: 128, replies: 46, voice: 9, photos: 7 };
    return { ok: true };
  }
  window.fetch = function (path, o) {
    o = o || {}; var b = {}; try { b = JSON.parse(o.body || '{}'); } catch (e) { /* none */ }
    var d = answer(String(path), o.method || 'GET', b);
    return Promise.resolve(new Response(JSON.stringify(d), { status: 200, headers: { 'Content-Type': 'application/json' } }));      // a complete answer: some browser extensions read it too
  };

  /* the app window's side */
  var real = {
    sync: function (l) { return Promise.resolve(l.map(function (a) { if (G.stage) G.stage.zoom(a.id, a.zoom); return live[a.id]; })); },
    show: function (id) { if (id && live[id] && live[id].state === 'asleep') { live[id].state = 'loading'; fire('State', live[id]); setTimeout(function () { live[id].state = 'online'; fire('State', live[id]); G.stage.show(id); }, 900); } G.stage && G.stage.show(id); return Promise.resolve(true); },
    sleep: function (id, on) { live[id].state = on === false ? 'online' : 'asleep'; fire('State', live[id]); G.stage.redraw(); return Promise.resolve(true); },
    reload: function (id) { live[id].state = 'loading'; fire('State', live[id]); G.stage.redraw(); setTimeout(function () { live[id].state = id.indexOf('new') === 0 ? 'qr' : 'online'; fire('State', live[id]); G.stage.redraw(); }, 900); return Promise.resolve(true); },
    chatCmd: function (id, cmd) { if (cmd !== 'setlang:detect' && cmd !== 'setlang:default') ask('lang'); return Promise.resolve(true); },
    license: function () { return Promise.resolve(copy(lic)); },
    update: function () { return Promise.resolve({ phase: 'current', current: G.version, latest: G.version }); },
    updateCheck: function () { return wait(900, { phase: 'current', current: G.version, latest: G.version }); },
    clearCache: function () { return wait(500, { ok: true, mb: 0 }); },
    titlebar: function (o) { if (o && 'hide' in o) ask(); return Promise.resolve({ hidden: false, wanted: false }); },
    fullscreen: function () { outer.full(); return Promise.resolve(true); },
    ready: function () { return Promise.resolve({}); },
    /* the example proxy "answers" with its own example address; the page says it is a demo */
    proxyCheck: function (id, text) { var t = text === undefined ? (find(id) || { settings: {} }).settings.proxy : text; if (!t) return wait(700, { ok: true, proxy: false, ip: '192.0.2.10' }); if (t === G.proxy) return wait(1300, { ok: true, proxy: true, ip: G.proxyIp }); ask('proxy'); return wait(200, null); },
    pick: pick,
    autoSleep: function () { return Promise.resolve(true); }, event: function () { return Promise.resolve(true); }, lang: function () { return Promise.resolve(true); }, config: function () { G.stage && G.stage.redraw(); return Promise.resolve(true); },
    overlay: function () { return Promise.resolve(true); }, stage: function () { return Promise.resolve(true); }, pickWarm: function () { return Promise.resolve(true); }, planNews: function () { return Promise.resolve(null); }, plans: function () { return Promise.resolve(null); }, order: function () { return Promise.resolve(null); }, osNotify: function () { return Promise.resolve(true); }, badge: function () { return Promise.resolve(true); }, peeks: function () { return Promise.resolve([]); }, debug: function () { return Promise.resolve(null); }, licenseRefresh: function () { return Promise.resolve(null); }, tplThumb: function () { return Promise.resolve(null); }, planNewsSeen: function () { return Promise.resolve(true); }
  };
  window.desk = new Proxy(real, { get: function (t, k) {
    if (k in t) return t[k];
    if (typeof k === 'string' && /^on[A-Z]/.test(k)) return function (f) { (handlers[k.slice(2)] = handlers[k.slice(2)] || []).push(f); };
    return function () { ask(); return Promise.resolve(null); };                       // anything else needs the real app
  } });

  /* GlotChat's own language list (a small window of the app, see PICK_HTML in desktop/main.js) */
  function pick(o) {
    return new Promise(function (done) {
      var old = document.getElementById('gdPick'); if (old) old.remove();
      var favs = (o.favs || []).slice(), S = o.strings, box = document.createElement('div'), q = document.createElement('input'), l = document.createElement('div'), hd = document.createElement('div');
      box.id = 'gdPick'; hd.className = 'hd'; hd.textContent = S.head || ''; q.placeholder = S.search; q.spellcheck = false; l.className = 'l'; box.append(hd, q, l);
      box.style.top = o.y + 'px'; box.style.left = Math.max(6, Math.min(o.x, innerWidth - 306)) + 'px';
      function end(v) { document.removeEventListener('mousedown', out, true); document.removeEventListener('keydown', esc, true); box.remove(); done({ value: null, favs: favs }); if (v != null && v !== o.value) { ask('lang'); } }
      function out(e) { if (!box.contains(e.target)) end(null); } function esc(e) { if (e.key === 'Escape') { e.stopPropagation(); end(null); } }
      function row(x) {
        var r = document.createElement('div'), b = document.createElement('button'); r.className = 'r' + (x.v === o.value ? ' on' : ''); b.className = 'it'; b.textContent = x.label; b.onclick = function () { end(x.v); }; r.append(b);
        if (!x.special) { var s = document.createElement('button'), f = favs.indexOf(x.v) >= 0; s.className = 'st' + (f ? ' on' : ''); s.textContent = f ? '★' : '☆'; s.onclick = function () { favs = f ? favs.filter(function (v) { return v !== x.v; }) : favs.concat(x.v); draw(); }; r.append(s); }
        l.append(r);
      }
      function head(t) { var d = document.createElement('div'); d.className = 'h'; d.textContent = t; l.append(d); }
      function draw() {
        var t = q.value.trim().toLowerCase(), hit = function (x) { return x.v !== '__ai' && (!t || x.label.toLowerCase().indexOf(t) >= 0 || x.v.toLowerCase() === t); }; l.textContent = '';
        o.items.filter(function (x) { return x.special && hit(x); }).forEach(row);
        var my = o.items.filter(function (x) { return !x.special && favs.indexOf(x.v) >= 0 && hit(x); }), rest = o.items.filter(function (x) { return !x.special && favs.indexOf(x.v) < 0 && hit(x); });
        if (my.length) { head('★ ' + S.mine); my.forEach(row); } if (rest.length) { head(S.all); rest.forEach(row); }
        if (!l.children.length) head(S.none.replace('{q}', q.value.trim()));
      }
      q.oninput = draw; draw(); document.body.append(box); q.focus(); window.gdTrack('langs');
      setTimeout(function () { document.addEventListener('mousedown', out, true); document.addEventListener('keydown', esc, true); }, 0);
    });
  }

  G.engineOf = function (dir) { var e = dir === 'out' ? settings.engine_out || settings.engine : settings.engine; return { gpt: 'g', deepseek: 'd', gemini: 'm', claude: 'c', qwen: 'q' }[e] || 'd'; };
  G.settings = settings; G.account = find; G.live = live; G.fire = fire; G.platform = PF;
  G.unread = function (id, k) { live[id].unread = k; fire('State', copy(live[id])); };
  G.spend = function (chars) { lic.used = Math.min(lic.limit, lic.used + chars); fire('License', copy(lic)); };
})();
