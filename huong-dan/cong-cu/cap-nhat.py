"""Đặt (lần đầu) hoặc lấy lại bản đúng của lệnh kiểm, kho cây cối đồ vật và công cụ trong một truyện.
  python3 -I REPO/huong-dan/cong-cu/cap-nhat.py REPO /home/user/book
Dùng khi lệnh kiểm báo [KHOA], hoặc khi huong-dan/ trên repo có bản mới. Không đụng chương, kịch bản, bảng bối cảnh.
Công cụ trong tools/ sai thật: đặt bản sửa vào huong-dan/cong-cu/de-len/<đường dẫn trong bộ khung>, đẩy lên repo, chạy lại lệnh này."""
import sys, os, re, json, glob, shutil, hashlib, subprocess, zipfile
H = os.path.dirname(os.path.abspath(__file__)); HD = os.path.dirname(H)
def khoa_ds(R):      # file không ai được sửa trong lúc làm truyện
    P = ['tools/kiem-chuong.mjs', 'tools/nen-da-co.bin', 'tools/kiem.sh', 'tools/build.sh', 'tools/mkpub.mjs', 'tools/kiem-loi.mjs', 'huong-dan/kho/danh-muc.json', 'huong-dan/kho/kho.py'] + [p[len(R) + 1:] for d in ('tools/qa/*', 'tools/blender/*.py', 'tools/*.py') for p in glob.glob(f'{R}/{d}') if os.path.isfile(p)]
    return sorted({p for p in P if os.path.exists(f'{R}/{p}')})
def chep(R):
    for d in ('tools/qa', 'tools/blender', 'huong-dan'): os.makedirs(f'{R}/{d}', exist_ok=True)
    for f in ('wild.py', 'kitchen.py', 'deco.py', 'beast.py', 'lite.py', 'worldlib.py'):      # kho gọi tới
        D = glob.glob(os.path.dirname(HD) + '/doi-cuu-ho*/nguon/tools/blender/' + f)
        if D and not os.path.exists(f'{R}/tools/blender/{f}'): shutil.copy(D[0], f'{R}/tools/blender/{f}')
    shutil.copy(HD + '/kho/kho.py', R + '/tools/blender/kho.py'); shutil.rmtree(R + '/huong-dan/kho', ignore_errors=True); shutil.copytree(HD + '/kho', R + '/huong-dan/kho', ignore=shutil.ignore_patterns('__pycache__'))
    for f in ('kiem-chuong.mjs', 'nen-da-co.bin'): shutil.copy(f'{H}/{f}', f'{R}/tools/{f}')
    shutil.copy(H + '/soi-canh.mjs', R + '/tools/qa/soi-canh.mjs'); shutil.copy(os.path.dirname(HD) + '/AGENTS.md', R + '/AGENTS.md')
    for p in glob.glob(H + '/de-len/**/*', recursive=True):
        if os.path.isfile(p): q = p[len(H) + 9:]; os.makedirs(os.path.dirname(f'{R}/{q}'), exist_ok=True); shutil.copy(p, f'{R}/{q}')
def ghi_khoa(R): json.dump({'_doc': 'Mã của công cụ kiểm và thư viện dựng. Sửa file nào trong đây là lệnh kiểm dừng. Lấy lại bản đúng: cap-nhat.py', 'file': {p: hashlib.sha256(open(f'{R}/{p}', 'rb').read()).hexdigest()[:24] for p in khoa_ds(R)}}, open(R + '/tools/khoa-cong-cu.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def lap(R, ma, ten, n):      # hai lệnh tạo khung gọi ở bước cuối
    chep(R); s = open(R + '/tools/mkpub.mjs', encoding='utf-8').read(); moc = "const O = path.resolve(process.argv[2])"; assert s.count(moc) == 1
    cua = """// cửa: chương chưa có biên bản hợp lệ của tools/kiem-chuong.mjs thì không đóng gói
{ const { spawnSync } = await import('node:child_process'), L = JSON.parse(fs.readFileSync('book-index.json')).chapters.filter((c) => c.ready).map((c) => c.dir.slice(2)); if (spawnSync(process.execPath, ['tools/kiem-chuong.mjs', 'xet', ...L], { stdio: 'inherit' }).status !== 0) { console.error('KHÔNG ĐÓNG GÓI. Chạy: node tools/kiem-chuong.mjs NN cho từng chương ở trên'); process.exit(1); } }
"""
    open(R + '/tools/mkpub.mjs', 'w', encoding='utf-8').write(s.replace(moc, cua + moc))
    json.dump({'ban': '2027-01-02', 'ma': ma, 'ten': ten, 'soChuong': n}, open(R + '/quy-trinh.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.makedirs(R + '/loi', exist_ok=True)
    subprocess.run(['node', R + '/tools/kiem-chuong.mjs', '--mau-bang', str(n), R + '/loi/BANG-BOI-CANH.json'], check=True)
    nho = '> **Từ 02/01/2027, đọc `AGENTS.md` trước file này.** Trong `world.py` viết `from kho import *` rồi `mo(W)` thay cho `worldlib, lite, deco, wild, kitchen, track(W), small(W)`; cây và đồ đặt bằng `dat(W, tên, x, z)`, tên và ảnh ở `huong-dan/kho/KHO.md`. Chương xong khi `node tools/kiem-chuong.mjs NN soi` in `ĐẠT`.\n\n'
    for f in ('GUIDE.md', 'AGENT.md', 'README_AGENT.md'):
        if os.path.exists(f'{R}/{f}'): t = open(f'{R}/{f}', encoding='utf-8').read(); open(f'{R}/{f}', 'w', encoding='utf-8').write(nho + t)
    with zipfile.ZipFile(R + '/tools/goc-cong-cu.zip', 'w', zipfile.ZIP_DEFLATED) as z: [z.write(f'{R}/{p}', p) for p in khoa_ds(R)]
    ghi_khoa(R)
if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    R = os.path.abspath(sys.argv[2])
    if not os.path.exists(R + '/quy-trinh.json'): sys.exit(f'{R} không phải truyện tạo từ bộ khung có lệnh kiểm. Truyện mới: tao-bo-khung.py hoặc tao-truyen-moi.py')
    with zipfile.ZipFile(R + '/tools/goc-cong-cu.zip') as z:
        for p in z.namelist(): open(f'{R}/{p}', 'wb').write(z.read(p))
    chep(R); ghi_khoa(R); print('đã lấy lại bản đúng. Chạy: node tools/kiem-chuong.mjs')
