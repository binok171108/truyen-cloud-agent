// dongvatla shared boot screen (classic script, NOT part of the hash-locked kit; safe to edit).
// Include it right after the #loader markup and BEFORE playcanvas.min.js, so the progress shows at once:
//   <div id="loader" data-poster="./poster.webp" data-expect-kb="5200"> ... </div>
//   <script src="../engine/boot-progress.js"></script>
// It paints an optional poster of the first scene behind the loader, adds a progress bar, and counts the bytes of
// every model / texture request (XHR and fetch) plus the engine script until the kit shell hides #loader.
(function () {
  var loader = document.getElementById('loader');
  if (!loader) return;
  var t0 = performance.now();
  window.__bootMarks = window.__bootMarks || [];
  window.__bootMark = window.__bootMark || function (n) { window.__bootMarks.push({ name: n, t: Math.round(performance.now()) }); };

  var css = document.createElement('style');
  css.textContent =
    '#loader{background-size:cover;background-position:center bottom}' +
    '#loader.has-poster::before{content:"";position:absolute;inset:0;background:inherit;filter:blur(3px) saturate(1.05);transform:scale(1.03);z-index:-1}' +
    '#loader.has-poster{background-color:#cfe3f2}' +
    '#loader .boot-card{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;padding:12px 18px;border-radius:16px;background:rgba(255,252,244,.86);box-shadow:0 6px 24px rgba(20,30,40,.18)}' +
    '#loader .boot-bar{width:min(62vw,320px);height:10px;border-radius:999px;background:rgba(47,78,34,.16);overflow:hidden}' +
    '#loader .boot-fill{height:100%;width:2%;border-radius:999px;background:linear-gradient(90deg,#6cb654,#9cd04e);transition:width .25s ease}' +
    '#loader .boot-num{font:700 12px/1.2 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#2f4e22;min-height:15px}';
  document.head.appendChild(css);

  var poster = loader.getAttribute('data-poster');
  if (poster) { loader.style.backgroundImage = 'url("' + poster + '")'; loader.classList.add('has-poster'); }
  var expectKB = Number(loader.getAttribute('data-expect-kb')) || 0;

  // wrap the existing badge + text in a card, then the bar and the numbers under them
  var card = document.createElement('div'); card.className = 'boot-card';
  while (loader.firstChild) card.appendChild(loader.firstChild);
  loader.appendChild(card);
  var bar = document.createElement('div'); bar.className = 'boot-bar';
  var fill = document.createElement('div'); fill.className = 'boot-fill'; bar.appendChild(fill);
  var num = document.createElement('div'); num.className = 'boot-num'; num.textContent = 'Đang tải...';
  card.appendChild(bar); card.appendChild(num);

  var reqs = []; // {loaded, total, done}
  function track() { var r = { loaded: 0, total: 0, done: false }; reqs.push(r); return r; }

  var XO = XMLHttpRequest.prototype.open, XS = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.open = function () { this.__boot = track(); return XO.apply(this, arguments); };
  XMLHttpRequest.prototype.send = function () {
    var r = this.__boot;
    if (r) {
      this.addEventListener('progress', function (e) { r.loaded = e.loaded; if (e.lengthComputable) r.total = e.total; });
      this.addEventListener('loadend', function (e) { r.done = true; r.total = r.total || e.loaded || r.loaded; r.loaded = r.total; });
    }
    return XS.apply(this, arguments);
  };
  if (window.fetch) {
    var F = window.fetch;
    window.fetch = function (input, init) {
      var r = track();
      return F.apply(this, arguments).then(function (res) {
        var len = Number(res.headers.get('content-length')) || 0;
        r.total = len;
        if (!res.body || !res.clone || (init && init.method === 'HEAD')) { r.done = true; r.loaded = len; return res; }
        // count bytes as they arrive without consuming the caller's body
        try {
          var rd = res.clone().body.getReader();
          (function pump() { rd.read().then(function (c) { if (c.done) { r.done = true; r.total = r.total || r.loaded; r.loaded = r.total; return; } r.loaded += c.value.byteLength; pump(); }, function () { r.done = true; }); })();
        } catch (e) { r.done = true; r.loaded = len; }
        return res;
      }, function (err) { r.done = true; throw err; });
    };
  }
  // the engine script itself (largest single file) is a <script> tag: count it when it finishes
  var engineDone = false, engineKB = 0;
  try {
    new PerformanceObserver(function (list) {
      list.getEntries().forEach(function (e) {
        if (/playcanvas/.test(e.name)) { engineDone = true; engineKB = (e.encodedBodySize || e.transferSize || 0) / 1024; window.__bootMark('engine-script'); }
      });
    }).observe({ type: 'resource', buffered: true });
  } catch (e) { /* old browser: bar still moves with the models */ }

  var shown = 0;
  function mb(kb) { return (kb / 1024).toFixed(1).replace('.', ','); }
  function tick() {
    if (loader.classList.contains('hide')) { window.__bootMark('story-ready'); return; }
    var loaded = 0, total = 0, open = 0;
    for (var i = 0; i < reqs.length; i++) { var r = reqs[i]; loaded += r.loaded; total += Math.max(r.total, r.loaded); if (!r.done) open++; }
    var lKB = loaded / 1024 + (engineDone ? engineKB : 0), tKB = Math.max(expectKB, total / 1024 + (engineDone ? engineKB : 0));
    var frac = tKB > 0 ? Math.min(0.97, lKB / tKB) : 0;
    var building = reqs.length > 0 && open === 0 && engineDone;
    if (building) frac = Math.max(frac, 0.97);
    // never go backwards; creep a little while waiting so it never looks frozen
    shown = Math.max(shown, frac, Math.min(0.12, (performance.now() - t0) / 15000));
    fill.style.width = Math.round(shown * 100) + '%';
    num.textContent = building ? 'Đang dựng cảnh 3D...' : (tKB > 0 ? 'Đang tải ' + mb(lKB) + ' / ' + mb(tKB) + ' MB' : 'Đang tải...');
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();
