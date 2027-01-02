// Kiểm tự động mỗi lần đẩy lên GitHub (.github/workflows/kiem-truyen.yml gọi). Chỉ chấm truyện và chương vừa đổi, không dựng hình, không mở trình duyệt.
//   node huong-dan/cong-cu/kiem-day.mjs BASE HEAD        chạy thử trên máy mình: kiem-day.mjs origin/main HEAD
// Truyện làm từ bộ khung (có quy-trinh.json): chương vừa đổi phải có biên bản hợp lệ. Truyện đã có hoặc đang làm trước 02/01/2027: chấm phần giấy, lỗi có sẵn ghi trong loi-cu.json chỉ nhắc.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url)), GOC = path.resolve(HERE, '../..'), git = (...a) => execFileSync('git', ['-c', 'core.quotepath=off', ...a], { cwd: GOC, maxBuffer: 1 << 28, stdio: ['ignore', 'pipe', 'inherit'] }).toString();
const [BASE, HEAD = 'HEAD'] = process.argv.slice(2), jdoc = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);
const BO_QUA = new Set(['.github', '.claude', 'huong-dan', 'tham-khao', 'truyen-cu', 'asset-chung']), CU = jdoc(`${HERE}/loi-cu.json`);      // CU.thuMuc: truyện có trên repo trước bộ khung; CU.ma: truyện đang làm dở bằng bộ khung cũ
const doi = git('diff', '--name-only', '--no-renames', '-z', BASE, HEAD).split('\0').filter(Boolean), co = new Set(git('ls-tree', '-r', '--name-only', '-z', HEAD).split('\0')), LOI = [], NHAC = [], XONG = [];
const loi = (noi, t, s) => LOI.push({ noi, t, s }), thoat = (t) => t.replace(/%/g, '%25').replace(/\r?\n/g, '%0A');
// lấy thêm đúng phần cần đọc (máy của GitHub chỉ tải trước phần hướng dẫn)
const lay = (...p) => { if (process.env.GITHUB_ACTIONS) execFileSync('git', ['sparse-checkout', 'add', ...p], { cwd: GOC, stdio: 'inherit' }); };
const nhom = {}; for (const f of doi) { const [t, ...r] = f.split('/'); if (r.length && !BO_QUA.has(t)) (nhom[t] ||= []).push(r.join('/')); }
for (const [t, F] of Object.entries(nhom)) {
  const con = [...co].filter((f) => f.startsWith(t + '/')); if (!con.length) { XONG.push(`${t}: đã xóa, không chấm`); continue; }
  const coChuong = con.some((f) => /\/ch\d\d\//.test(f)), nguon = [...new Set(con.filter((f) => /(^|\/)ch\d\d\/chapter-script\.js$/.test(f) && !/\/game\//.test(f)).map((f) => f.replace(/\/?ch\d\d\/chapter-script\.js$/, '')))].sort((a, b) => /\/nguon$/.test(b) - /\/nguon$/.test(a) || a.length - b.length)[0];
  if (!coChuong && !con.some((f) => /\.(html|glb|m?js)$/.test(f))) { XONG.push(`${t}: không có chương, không chấm`); continue; }
  if (!nguon) { loi(t, 'có file truyện mà không có mã nguồn chương (chNN/chapter-script.js)', 'truyện phải làm từ bộ khung và đẩy kèm thư mục nguon/: AGENTS.md bước 2 và 7'); continue; }
  const N = nguon.slice(t.length + 1), dn = F.filter((f) => !N || f.startsWith(N + '/')).map((f) => (N ? f.slice(N.length + 1) : f)), khung = co.has(`${nguon}/quy-trinh.json`);
  lay(`/${nguon}/*`, `!/${nguon}/docs/`, `!/${nguon}/vendor/`); const R = path.join(GOC, nguon), muc = jdoc(`${R}/book-index.json`), ma = muc?.book || [...new Set(con.map((f) => f.slice(nguon.length + 1)).filter((f) => /^ch\d\d\/chapter-script\.js$/.test(f)))].map((f) => (fs.readFileSync(`${R}/${f}`, 'utf8').match(/id:\s*['"]([a-z]+)-?ch\d/) || [])[1]).find(Boolean), K = await import('./kiem-chuong.mjs'), tonTai = (n) => co.has(`${nguon}/ch${n}/chapter-script.js`), nh = new Set(dn.map((f) => f.match(/^ch(\d\d)\/(.*)$/)).filter((m) => m && !/^(docs|audio)\/|\.(md|log)$/.test(m[2])).map((m) => m[1]).filter(tonTai));
  if (khung) {
    for (const x of [...K.khoa(R), ...K.kiemBang(R).slice(0, 15)]) loi(`${nguon}`, `[${x.m}] ${x.t}`, x.s);
    if (dn.some((f) => /^(quy-trinh\.json|book-index\.json|loi\/BANG-BOI-CANH\.json)$/.test(f)) || F.some((f) => f.startsWith('game/'))) for (const c of jdoc(`${R}/book-index.json`)?.chapters || []) if (c.ready) nh.add(c.dir.slice(2));
    for (const n of [...nh].sort()) { const X = await K.xet(R, [n]); if (X.length) loi(`${nguon}/ch${n}`, X[0][1], `node tools/kiem-chuong.mjs ${n}, rồi ${n} soi, đẩy kèm ch${n}/qa/bien-ban.json (AGENTS.md bước 5, 6)`); else XONG.push(`${t} ch${n}: biên bản hợp lệ`); }
  } else if (CU.thuMuc.includes(t) || CU.ma.includes(ma)) {
    for (const n of [...nh].sort()) { if (!co.has(`${nguon}/ch${n}/world.json`)) { XONG.push(`${t} ch${n}: bộ cũ, không chấm được`); continue; }
      const do_ = (k) => CU.ma.includes(ma) && muc && !muc.chapters?.find((c) => c.dir === `ch${k}`)?.ready; if (do_(n)) { NHAC.push(`${nguon}/ch${n}: chương đang làm dở (chưa mở trong mục lục), chưa chấm`); continue; }
      const g = await K.giay(R, n, { so: true }); g.LO = g.LO.filter((x) => !(x.m === 'NEN' && do_((x.t.match(/^khung cảnh giống ch(\d\d):/) || [])[1] || n)));      // đừng so với bản cũ của chương còn dở
      const cu = CU.loi[t]?.[n] || [], moi = g.LO.filter((x) => !cu.includes(x.m)), san = g.LO.filter((x) => cu.includes(x.m)); for (const x of moi) loi(`${nguon}/ch${n}`, `[${x.m}] ${x.t}`, x.s); if (san.length) NHAC.push(`${nguon}/ch${n}: còn ${san.length} lỗi có từ trước (${[...new Set(san.map((x) => x.m))].join(', ')})`); if (!moi.length) XONG.push(`${t} ch${n}: phần giấy đạt`); }
  } else loi(nguon, 'truyện không làm từ bộ khung (không có quy-trinh.json)', 'tạo khung bằng lệnh ở AGENTS.md bước 2, làm theo bảy bước rồi đẩy lại. Đừng tự viết quy-trinh.json');
  if (!nh.size) XONG.push(`${t}: không chương nào đổi`);
}
// đổi chính lệnh kiểm: chương tốt vẫn phải đạt, chương hỏng vẫn phải trượt
if (doi.some((f) => /^huong-dan\/cong-cu\/(kiem-chuong\.mjs|nen-da-co\.bin|loi-cu\.json)$/.test(f))) {
  const tot = 'kho-bau-chu-nghia/nguon', xau = 'biet-doi-ti-hon/nguon'; lay(`/${tot}/shared/`, `/${tot}/engine/`, `/${tot}/book-index.json`, ...['02', '05', '12'].map((n) => `/${tot}/ch${n}/`), `/${xau}/shared/`, `/${xau}/engine/`, `/${xau}/book-index.json`, ...['02', '03'].map((n) => `/${xau}/ch${n}/`));
  const K = await import('./kiem-chuong.mjs'), cham = async (r, n) => (await K.giay(path.join(GOC, r), n, { so: true })).LO; for (const n of ['02', '05', '12']) { const L = await cham(tot, n); if (L.length) loi(`${tot}/ch${n}`, `lệnh kiểm vừa sửa báo oan chương đã đạt: ${L[0].t}`, 'sửa lại lệnh kiểm'); } if (!(await cham(xau, '03')).length) loi('huong-dan/cong-cu/kiem-chuong.mjs', 'lệnh kiểm vừa sửa đã bị nới: chương hỏng làm mẫu giờ lại đạt', 'không nới ngưỡng cho vừa chương của mình (AGENTS.md, mục "Khi lệnh kiểm sai")'); XONG.push('lệnh kiểm: đã thử lại trên chương mẫu tốt và xấu');
}
for (const x of LOI) console.log(process.env.GITHUB_ACTIONS ? `::error title=${thoat(x.noi)}::${thoat(`${x.t}\nCách sửa: ${x.s}`)}` : `✗ ${x.noi}: ${x.t}\n    → ${x.s}`); for (const x of NHAC) console.log(process.env.GITHUB_ACTIONS ? `::warning::${thoat(x)}` : `· ${x}`); for (const x of XONG) console.log(`✓ ${x}`);
const tom = LOI.length ? `TRƯỢT: ${LOI.length} lỗi. Đọc AGENTS.md ở gốc repo, sửa rồi đẩy lại.` : Object.keys(nhom).length ? 'ĐẠT: phần vừa đẩy theo đúng AGENTS.md' : 'ĐẠT: không đụng truyện nào'; console.log(`\n${tom}`);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `## ${tom}\n\n${LOI.map((x) => `- ❌ **${x.noi}**: ${x.t}\n  - Cách sửa: ${x.s}`).join('\n')}\n\n${NHAC.map((x) => `- ⚠️ ${x}`).join('\n')}\n\n${XONG.map((x) => `- ✅ ${x}`).join('\n')}\n`);
process.exit(LOI.length ? 1 : 0);
