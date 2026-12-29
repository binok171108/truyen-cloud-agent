// node tools/loi.mjs [NN …]  — writes chNN/loi.js: every string of the chapter, copied from the locked list (loi/khoa-loi.json) with the
// renamed friends applied (loi/doi-ten.json). Chapter scripts never type a story line: they point at one by its code ('t1.l1', 't3.v1', 'ket').
import fs from 'node:fs';
const khoa = JSON.parse(fs.readFileSync('loi/khoa-loi.json')), doi = JSON.parse(fs.readFileSync('loi/doi-ten.json')), cu = JSON.parse(fs.readFileSync('loi/muc-luc-cu.json')), vai = JSON.parse(fs.readFileSync('loi/doi-vai.json'));
const BO = fs.existsSync('loi/bo-sung.json') ? JSON.parse(fs.readFileSync('loi/bo-sung.json')) : {};
const MOI = fs.existsSync('loi/loi-moi.json') ? JSON.parse(fs.readFileSync('loi/loi-moi.json')) : {};   // chương đã viết lại lời (tools/loi-moi.py)
const args = process.argv.slice(2), L = args.length ? args : fs.readdirSync('.').filter((d) => /^ch\d\d$/.test(d)).map((d) => d.slice(2));
for (const n of L) {
  const c = `cd${n}`, m = cu[c]; if (!m) throw new Error('no chapter ' + n); const chu = {};
  for (const k of khoa) if (k.chuong === c) chu[k.ma.slice(5)] = [vai[k.vai]?.[0] || k.vai || 'ke', vai[k.vai]?.[1] || k.ten || 'Dẫn truyện', doi[k.ma] ?? k.chu];
  fs.mkdirSync(`ch${n}`, { recursive: true });
  fs.writeFileSync(`ch${n}/loi.js`, `// Tự sinh bằng tools/loi.mjs từ bảng khóa lời, đừng sửa tay. Chương ${m.so}: ${m.ten}\nexport const LOI = ${JSON.stringify({ so: m.so, ten: m.ten, dung: m.dung, bo: BO[c] || {}, chu, ...(MOI[c] || {}) }, null, 1).replace(/\[\n\s+/g, '[').replace(/",\n\s+"/g, '", "').replace(/"\n\s+\]/g, '"]')};\n`);
  console.log(`ch${n}/loi.js`, Object.keys(chu).length, 'câu');
}
