// node tools/mkindex.mjs [NN …]  — writes chNN/index.html (thin page: preloads only this chapter's files) and chNN/world-stage.js
import fs from 'node:fs'; import { FRIENDS } from '../shared/setup.js'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), args = process.argv.slice(2), L = args.length ? args : fs.readdirSync(R).filter((d) => /^ch\d\d$/.test(d)).map((d) => d.slice(2));
const TB = JSON.parse(fs.readFileSync(`${R}/trinh-bay.json`));
for (const n of L) {
  const D = `${R}/ch${n}`; if (!fs.existsSync(`${D}/chapter-script.js`)) continue; const { CHAPTER_SCRIPT: S } = await import(`${D}/chapter-script.js?x=${Date.now()}`), { LOI } = await import(`${D}/loi.js?x=${Date.now()}`), J = JSON.parse(fs.readFileSync(`${D}/world.json`)), v = S.v || 1; S.title ||= LOI.ten;
  const pre = [`<link rel="modulepreload" href="../shared/stage.js?v=11" />`, `<link rel="preload" as="fetch" crossorigin href="./world.json?v=${v}.3" />`, ...[`./models/world.glb?v=${v}`, ...FRIENDS.filter(([id]) => !(S.away || []).includes(id)).map(([id]) => `../shared/models/cast/v2/${id}.glb?v=5`)].map((u) => `<link rel="preload" as="fetch" crossorigin href="${u}" />`)].join('\n  ');
  const poster = fs.existsSync(`${D}/textures/poster.webp`) ? ' data-poster="./textures/poster.webp"' : '';
  fs.writeFileSync(`${D}/index.html`, `<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
  <title>${TB.ten} · Chương ${S.n}: ${S.title}</title>
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ctext y='24' font-size='24'%3E%F0%9F%93%96%3C/text%3E%3C/svg%3E" />
  ${pre}
  <link rel="stylesheet" href="../engine/story-ui.css?v=v9" />
  <link rel="stylesheet" href="../shared/chapter.css?v=2" />
</head>
<body>
  <div id="app-shell">
    <canvas id="pc-canvas"></canvas>
    <div id="mode-badge">Chương ${S.n} · ${S.title}</div>
    <div id="perf-pill">Đang đo hiệu năng...</div>
    <div id="loader"${poster} data-expect-kb="0"><div class="loader-badge">${S.icon || '📖'}</div><div class="loader-text">Đang mở chương ${S.n}: ${S.title}</div></div>
    <script src="../engine/boot-progress.js?v=1"></script>
    <div id="action-zone" class="action-zone"></div>
    <div id="quiz-overlay" class="quiz-overlay hidden" role="dialog" aria-label="Câu hỏi ôn tập"><div id="quiz-q" class="quiz-q"></div><div id="quiz-choices" class="quiz-choices"></div><div id="quiz-feedback" class="quiz-feedback"></div></div>
    <footer class="subtitle-dock" aria-label="Lời dẫn và thoại truyện">
      <button id="btn-prev" class="nav-btn" type="button" aria-label="Câu trước">‹</button>
      <p class="sub-line"><span id="speaker-badge" class="speaker-badge">Dẫn truyện</span><span id="subtitle-text" class="subtitle-text">Đang tải...</span></p>
      <div class="sub-right" aria-hidden="true"><span id="beat-counter" class="beat-counter"></span><span id="tap-hint" class="tap-hint">▸</span></div>
    </footer>
  </div>
  <script src="../shared/gpu-guard.js?v=6"></script>
  <script src="../vendor/playcanvas.min.js?v=v9"></script>
  <script type="module">
    import { bootSeamlessStoryV9 } from '../engine/story-shell-v9.js?v=6';
    import { CHAPTER_SCRIPT } from './chapter-script.js?v=${v}.3';
    import { buildWorldStage, createChapterActions } from './world-stage.js?v=${v}.9';
    import { LOI } from './loi.js?v=${v}.1';
    import { setup } from '../shared/setup.js?v=4';
    import { installBook } from '../shared/book.js';
    if (/[?&]debug/.test(location.search)) document.documentElement.classList.add('debug');
    installBook(setup(CHAPTER_SCRIPT, LOI));
    bootSeamlessStoryV9({ script: CHAPTER_SCRIPT, buildWorldStage, createActions: createChapterActions }).catch((err) => {
      console.error('Story v9 boot error:', err); const m = document.querySelector('.loader-text'); if (m) m.textContent = 'Lỗi tải truyện: ' + err.message;
    });
  </script>
</body>
</html>
`);
  fs.writeFileSync(`${D}/world-stage.js`, `// Chương ${S.n}: dữ liệu thế giới nằm ở models/world.glb + world.json; phần chạy dùng chung ở ../shared/stage.js\nexport { buildWorldStage, createChapterActions } from '../shared/stage.js?v=11';\n`);
}
