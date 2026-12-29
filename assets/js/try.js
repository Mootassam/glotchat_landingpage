/* /zh/demo/: on a computer the whole page is a GlotChat window (its real screens, in a frame: assets/demo-app); on a phone,
   the small clickable GlotChat (demo.js). The frame calls GCTry; nothing here talks to a server. */
(function () {
  'use strict';
  var T = window.GCT, $ = function (i) { return document.getElementById(i); }, w = $('tw'), pop = $('twPop'), task = $('twTask'), frame = null, back = null;
  function track(what) { if (window.gcTrack) window.gcTrack('demo_chapter', { ch: 'full-' + what }); }
  function close() { pop.hidden = true; if (back && back.focus) back.focus(); }
  pop.querySelector('.later').addEventListener('click', close);
  pop.addEventListener('click', function (e) { if (e.target === pop) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) close(); });
  /* the world clocks on a phone: grey with a moon while it is night there (22:00 - 07:00), like in the app */
  function clocks() {
    document.querySelectorAll('#twClk [data-tz]').forEach(function (s) {
      var hm = new Intl.DateTimeFormat('en-GB', { timeZone: s.dataset.tz, hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(new Date()), h = parseInt(hm, 10), night = h >= 22 || h < 7;
      s.classList.toggle('night', night); s.querySelector('b').textContent = hm;
    });
  }
  if (!matchMedia('(min-width: 900px)').matches) {
    $('twPhone').hidden = false; clocks(); setInterval(clocks, 5000); var s = document.createElement('script'); s.src = T.phone; document.body.appendChild(s); return;
  }
  document.documentElement.classList.add('try-on');
  function full() { if (document.fullscreenElement) document.exitFullscreen(); else if (w.requestFullscreen) document.documentElement.requestFullscreen().catch(function () {}); track('full'); }
  window.GCTry = {
    ask: function (what) { back = document.activeElement; $('twH').textContent = T.why[what] || T.why.app; pop.hidden = false; pop.querySelector('a').focus({ preventScroll: true }); track('ask-' + what); },
    download: function (place) { if (window.gcTrack) window.gcTrack('download_cta', { place: place }); location.href = T.dl; },
    track: track, full: full,
    min: function () { w.classList.add('min'); task.hidden = false; task.focus(); track('min'); },
    close: function () { track('close'); location.href = T.home; },
    theme: function (t) { w.dataset.theme = t; },
    ready: function () { w.classList.add('ready'); }
  };
  frame = document.createElement('iframe'); frame.title = 'GlotChat'; frame.src = T.app + location.search; $('twIn').appendChild(frame); w.hidden = false;
  task.addEventListener('click', function () { w.classList.remove('min'); task.hidden = true; });
})();
