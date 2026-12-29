/* after shell.js: what the demo can't do (buying, keys, reports, other interface languages) opens the download box instead */
(function () {
  'use strict';
  ['buyDialog', 'topupDialog', 'openTg', 'enterKey', 'reportDialog', 'setUiLang', 'copyMid', 'removeAcc', 'logout'].forEach(function (f) { if (typeof window[f] !== 'function') throw new Error('demo: ' + f + ' is gone from shell.js'); window[f] = function () { window.gdAsk(f === 'setUiLang' ? 'lang' : f === 'buyDialog' ? 'plan' : 'app'); }; });
  // typing your own text, the ⇄ button and links out of the app: they need the real app too
  document.addEventListener('focusin', function (e) { if (e.target.closest('.tryit') && e.target.tagName === 'TEXTAREA') { e.target.blur(); window.gdAsk(); } });
  document.addEventListener('click', function (e) { var a = e.target.closest('a[href], #tbSwap'); if (a) { e.preventDefault(); e.stopImmediatePropagation(); window.gdAsk(); } }, true);
  document.getElementById('tbSwap').onclick = null;
})();
