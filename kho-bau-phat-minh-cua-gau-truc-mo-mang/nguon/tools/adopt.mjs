// node tools/adopt.mjs — rewrites the copies of ch01/ch02 index.html (from build9) so they open inside the book
import fs from 'node:fs';
const L = { '01': { n: 1, lesson: 'Một phút lỡ quên cũng có thể thành phát minh, nếu mình tò mò nhìn kỹ điều bất ngờ!' }, '02': { n: 2, lesson: 'Một điều nhỏ làm mình vướng bận có khi lại chỉ cho mình cách làm mới. Hãy nhìn thật gần nhé!' } };
for (const [k, o] of Object.entries(L)) {
  let h = fs.readFileSync(`/mnt/project-files/phatminh/build9/ch${k}/index.html`, 'utf8');
  h = h.replace('</head>', '  <link rel="stylesheet" href="../shared/chapter.css?v=2" />\n</head>').replace(/<script>\s*\/\/ WebGPU safety net[\s\S]*?<\/script>/, '<script src="../shared/gpu-guard.js"></script>');
  h = h.replace("import { CHAPTER_SCRIPT }", "import { adopt, withVoice } from '../shared/adopt.js';\n    import { installBook } from '../shared/book.js';\n    import { CHAPTER_SCRIPT }").replace('bootSeamlessStoryV9({ script: CHAPTER_SCRIPT, buildWorldStage, createActions: createChapterActions })', `installBook(adopt(CHAPTER_SCRIPT, ${JSON.stringify(o)}));\n    bootSeamlessStoryV9({ script: CHAPTER_SCRIPT, buildWorldStage, createActions: withVoice(createChapterActions) })`);
  if (!h.includes('installBook(adopt')) throw new Error('boot line not found in ch' + k); fs.writeFileSync(`ch${k}/index.html`, h);
}
// one line of chapter 1 counts the pages of the whole book, which has 41 chapters now
{ const f = 'ch01/chapter-script.js', s = fs.readFileSync(f, 'utf8'), t = s.replace('Còn hai mươi chín trang nữa', 'Còn bốn mươi trang nữa'); if (!t.includes('Còn bốn mươi trang nữa')) throw new Error('ch01: the line about the other pages has changed'); fs.writeFileSync(f, t); }
