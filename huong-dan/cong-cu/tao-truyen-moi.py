"""Tạo bộ khung cho một truyện MỚI từ bản nguồn mới nhất của kiểu "4 cảnh, đoán sai rồi đính chính" (Đội Cứu Hộ Động Vật), kèm cách đóng gói nhẹ của Kho Báu Chữ Nghĩa.
  python3 -I tao-truyen-moi.py THU-MUC-REPO MA-TRUYEN "Tên truyện" SO-CHUONG [RA=/home/user/book]
vd python3 -I tao-truyen-moi.py /home/user/truyen-cloud-agent thoitiet "Trạm Thời Tiết Của Mây Lơ Đãng" 30
MA-TRUYEN: chữ thường không dấu, liền nhau, chưa truyện nào dùng. Không chép chương cũ, không chép nhân vật riêng của truyện kia (vẹt, cún kiểm lâm)."""
import sys,os,re,json,shutil,glob,importlib.util
repo,ma,title,n=sys.argv[1:5]; n=int(n); R=sys.argv[5] if len(sys.argv)>5 else '/home/user/book'; N=repo+'/doi-cuu-ho-dong-vat-cua-vet-loa-phong-thanh/nguon'; K=repo+'/kho-bau-chu-nghia/nguon'
CU={'com','lehoi','traidat','kinhthanh','visao','cuuchuong','cuuchia','cothe','thamtu','chunghia','phatminh','bephoahoc','dongvatla'}
if not re.fullmatch('[a-z]{3,14}',ma) or ma in CU: sys.exit('mã truyện phải là 3 đến 14 chữ thường không dấu và chưa dùng: '+' '.join(sorted(CU)))
if os.path.exists(R) and os.listdir(R): sys.exit(f'{R} đã có đồ, chọn chỗ khác hoặc dọn trước')
for d in ('shared','engine','tools','qa','hooks','template','vendor','.claude'): shutil.copytree(f'{N}/{d}',f'{R}/{d}')
for f in ('index.html','package.json','GUIDE.md','AGENT.md','LOOK.md','README_AGENT.md','README-TICH-HOP.md'): shutil.copy(f'{N}/{f}',R)
for f in ('vet','cunkl'): os.remove(f'{R}/shared/models/cast/v2/{f}.glb')
for f in ('sao',): shutil.copy(f'{K}/shared/models/cast/v2/{f}.glb',f'{R}/shared/models/cast/v2/')
for f in ('tools/mkpub.mjs','shared/pack.js','tools/cai-may.sh','tools/qa/thu.mjs','tools/qa/webgpu.mjs','tools/qa/webgpu-shim.js','tools/qa/nho.mjs','tools/qa/sokhop.mjs','tools/qa/walks.mjs','tools/qa/runs.mjs','tools/qa/solidmap.py','tools/kiem.sh','tools/qa/look.sh','tools/qa/gate.sh','tools/blender/worldlib.py','tools/blender/lite.py','tools/blender/cast_ban.py','tools/blender/cast_nguoi.py','tools/blender/ba_me3.py','tools/blender/figlib.py','shared/crowd.js','shared/nguoilon.js','tools/qa/tay.mjs','tools/qa/tay-soat.mjs','tools/qa/tay-anh.mjs','shared/nav-walk.js','tools/qa/quay.mjs','tools/qa/covat.py','tools/qa/giua.mjs'): shutil.copy(f'{K}/{f}',f'{R}/{f}')      # bản mới hơn
here=os.path.dirname(os.path.abspath(__file__))
for f,d in (('com.glb','shared/models/cast/v2'),('tay.js','shared')): shutil.copy(f'{here}/../nhan-vat/com-hanbok/{f}',f'{R}/{d}/{f}')      # Cốm mặc hanbok, bản chuẩn, dù nguồn mượn còn Cốm cũ
v=5      # một số bản cho mọi model dùng chung (nguồn mượn mỗi bạn một số)
for f in ('shared/setup.js','tools/mkindex.mjs'): x=open(f'{R}/{f}',encoding='utf-8').read(); x=re.sub(r"(cast/v2/(?:\w+|\$\{id\})\.glb\?v=)(?:\d+|\$\{id === 'com' \? \d+ : \d+\})",lambda m:m[1]+str(v),x); open(f'{R}/{f}','w',encoding='utf-8').write(x)
os.makedirs(R+'/tts'); shutil.copy(K+'/tts/cap-nhat-tieng.mjs',R+'/tts'); os.makedirs(R+'/facts')
os.remove(R+'/tools/sync.sh'); os.remove(R+'/tools/goi.py')
khoa=set(json.load(open(R+'/qa/engine-hashes.json'))['files']); a,b=len(ma)+1,len(ma)+5; dem=0
for p in glob.glob(R+'/**/*',recursive=True):
    q=p[len(R)+1:]
    if not os.path.isfile(p) or q in khoa or q.startswith(('vendor/','hooks/')) or not p.endswith(('.js','.mjs','.sh','.py','.html','.json')): continue
    s=open(p,encoding='utf-8').read(); t=s
    for x in ('slice(10, 14)','slice(9, 13)'): t=t.replace(x,f'slice({a}, {b})')
    t=t.replace('Đội Cứu Hộ Động Vật Của Vẹt Loa Phóng Thanh',title).replace('dongvatla',ma).replace('chunghia',ma).replace('DA-SUA-SO-VOI-BAN-CU','DA-SUA-SO-VOI-THIET-KE')
    if t!=s: open(p,'w',encoding='utf-8').write(t); dem+=1
s=open(R+'/shared/setup.js').read(); s,k=re.subn(r"const FRIENDS = .*\n","export const FRIENDS = [['com', 'Cốm', 0.95]];   // thêm bạn cố định của truyện: ['id', 'Tên', chiều cao trong truyện (m), { hover: true, yHover: 1.2 } nếu bạn ấy bay], model ở shared/models/cast/v2/id.glb\n",s); assert k==1; open(R+'/shared/setup.js','w').write(s)
def va(f,*cap):
    s=open(f'{R}/{f}',encoding='utf-8').read()
    for x,y in cap:
        if s.count(x)!=1: sys.exit(f'{f}: chỗ cần vá không khớp ({s.count(x)} lần): {x[:60]}')
        s=s.replace(x,y)
    open(f'{R}/{f}','w',encoding='utf-8').write(s)
va('tools/qa/walks.mjs',("new Set(['sao', ...(S.cast || []).filter((c) => c[3]?.hover).map((c) => c[0])])",'new Set([...BAY, ...(S.cast || []).filter((c) => c[3]?.hover).map((c) => c[0])])'),("import fs from 'node:fs'; import { createNav","import fs from 'node:fs'; import { FRIENDS } from '../../shared/setup.js'; import { createNav"),("let bad = 0, all = 0","const BAY = FRIENDS.filter((f) => f[3]?.hover).map((f) => f[0]); let bad = 0, all = 0"))
va('tools/qa/play.mjs',("import { open } from './lib.mjs';","import { open } from './lib.mjs'; import { watch, report } from './watch.mjs';"),("fs.mkdirSync(out, { recursive: true });","fs.mkdirSync(out, { recursive: true }); await watch(p);"),("'no errors'); await close();","'no errors'); await report(p, n, 'play', errs); await close();"))
va('tools/build.sh',("done; wait\ngrep","done; wait\n[ -f ../world.json ] && [[ \" $W \" == *\" world \"* ]] && python3 ../../tools/qa/solidmap.py -- fix $N   # khai vật chắn cho mọi thứ người có thể chạy xuyên\n[ -f ../world.json ] && [[ \" $W \" == *\" world \"* ]] && python3 ../../tools/qa/comat.py fix $N   # không để cỏ mọc xuyên gạch, bậc, sàn\ngrep"))
# đổi cảnh ngay tại chỗ cũng lướt, khung ảnh không nhảy (đã sửa ở Kho Báu Chữ Nghĩa)
if 'travel.o0' not in open(R+'/shared/chapter-kit.js',encoding='utf-8').read():
    va('shared/chapter-kit.js',("f0: c?.camera.fov };","f0: c?.camera.fov, o0: c?.camera.camera.projectionOffset.y ?? 0 };"),
       ("if (travel.glide && travel.p0) {","if (travel.p0) {"),("const lift = Math.sin(Math.PI * e);\n          p.lerp","const lift = travel.glide ? Math.sin(Math.PI * e) : 0;\n          p.lerp"),
       ("if (!c || focus.k <= 0) return;\n    const H = app.graphicsDevice.canvas.getBoundingClientRect().height || 1;","if (!c || (focus.k <= 0 && !travel)) return;\n    const H = app.graphicsDevice.canvas.getBoundingClientRect().height || 1;\n    if (travel) { off.set(0, mixN(travel.o0, -2 * safe.shift / H, ease(Math.min(1, travel.acc / travel.ms)))); c.camera.camera.projectionOffset = off; return; }"))
va('tools/qa/playall.sh',('N=$1; export NODE_PATH','N=$1; export LD_LIBRARY_PATH=/tmp; export NODE_PATH'))
va('tools/kiem.sh',("run choi node tools/qa/play.mjs $N;","for r in 1-2 3-3 4-4; do run choi$r node tools/qa/play.mjs $N /tmp/play/ch$N 844x390 $r; done;"),("run cham node tools/qa/thu.mjs $N 844x390 cham; ",""),("timeout 170","timeout 420"))
s=open(R+'/tools/kiem.sh').read(); s=re.sub(r'node tools/tts\.mjs \$N > .*\n','echo "LỜI: $(node tools/tts.mjs 2>&1 | tail -1 | cut -c1-200)"\n',s,count=1); open(R+'/tools/kiem.sh','w').write(s)
va('tools/mkindex.mjs',(', '.join(f"'../shared/models/cast/v2/{i}.glb?v={v}'" for i in ('com','doozie','vet','cunkl')),"...FRIENDS.map(([id]) => `../shared/models/cast/v2/${id}.glb?v=%d`)"%v),("import fs from 'node:fs';","import fs from 'node:fs'; import { FRIENDS } from '../shared/setup.js';"))
for x in ('shared/models/cast/v2/doozie.glb','tools/blender/cast_vet.py'): os.path.exists(f'{R}/{x}') and os.remove(f'{R}/{x}')
dau=f'''> **Khung mượn từ truyện Đội Cứu Hộ Động Vật, dùng cho "{title}".** Phần chuẩn hình, lệnh và bài học giữ nguyên giá trị.
> `ch01` và các `chNN` nhắc trong bài là chương của truyện kia: `{repo}/doi-cuu-ho-dong-vat-cua-vet-loa-phong-thanh/nguon/chNN`. `/home/user/bep` là `{repo}/bep-quay-hoa-hoc-cua-noi-loc-coc/nguon`. `docs/look` không có, xem ảnh bìa `chNN/textures/poster.webp`.
> **Đọc thêm trước khi làm chương:** `huong-dan/BANG-MAU.md` (màu tươi mà dịu, không đậm quá) và `huong-dan/TRINH-BAY.md` mục 1, 4, 5. Chương không tự viết CSS. Xong chương thì `python3 tools/qa/mau.py NN` ra `ok` và `node tools/qa/trinh-bay.mjs NN` ra `0 lỗi`.
> Người điều phối phải viết lại phần nhân vật, Xe Tin, Bảng Tin và khung bốn cảnh cho truyện này trước khi giao chương.

'''
for f in ('GUIDE.md','AGENT.md','LOOK.md','README-TICH-HOP.md'):
    s=open(f'{R}/{f}',encoding='utf-8').read().replace('dongvatla',ma).replace('Đội Cứu Hộ Động Vật Của Vẹt Loa Phóng Thanh',title).replace('36 chương',f'{n} chương'); open(f'{R}/{f}','w',encoding='utf-8').write((dau if f!='README-TICH-HOP.md' else '')+s)
K_="'cần kiểm local'"
open(R+'/tools/meta.mjs','w').write(f"""// Tên chương, chủ đề, bản đồ, trò chơi, phần thưởng. Mã trong game chưa biết thì để null và ghi {K_}, không đoán.
export const T = ['', {', '.join(f"'Chương {i}'" for i in range(1,n+1))}];
export const SUB = ['', {', '.join("''" for _ in range(n))}];
const MAP = {{}}, GAME = {{}}, GIFT = {{}};   // GIFT = {{ 3: ['pet', 'Tên món'], … }}
const K = {K_}, tag = (o, n) => (o[n] ? {{ name: o[n], id: null, status: K }} : null);
export const BOOK = '{ma}', COUNT = T.length - 1, TITLE = {json.dumps(title,ensure_ascii=False)};
export const meta = (n) => ({{ n, dir: `ch${{String(n).padStart(2, '0')}}`, title: T[n], topic: SUB[n], map: tag(MAP, n), minigame: tag(GAME, n), reward: GIFT[n] ? {{ name: GIFT[n][1], type: GIFT[n][0], id: null, status: K }} : null }});
""")
os.remove(R+'/shared/cover.webp')
sp=importlib.util.spec_from_file_location('tb',os.path.dirname(os.path.abspath(__file__))+'/cai_trinh_bay.py'); tb=importlib.util.module_from_spec(sp); sp.loader.exec_module(tb)
tb.cai(R,ma,title,n,f'{title}: truyện 3D tương tác cho bé, {n} chương, có trang mục lục. Chương chưa xong hiện mờ và chưa mở được.')
shutil.copy(os.path.dirname(os.path.abspath(__file__))+'/nang-chuong.mjs',R+'/tools/qa/nang-chuong.mjs')
con=sorted({p[len(R)+1:] for p in glob.glob(R+'/**/*',recursive=True) if os.path.isfile(p) and p.endswith(('.js','.mjs','.html','.sh','.md')) and not p[len(R)+1:].startswith(('vendor/','template/','docs/')) and p[len(R)+1:] not in khoa and re.search(r"dongvatla|chunghia|'vet|'cunkl|cunkl|Vẹt|Bảng Tin|Động Vật|doozie|'khan'",open(p,encoding='utf-8').read())})
print(f'{R}: truyện {ma}, {n} chương, đổi {dem} file'); print('còn phần riêng của truyện kia phải thay (vẹt, cún, xe tin, bảng tin):',' '.join(con) or 'không')
here=os.path.dirname(os.path.abspath(__file__)); open(R+'/MOT-CHUONG.md','w',encoding='utf-8').write(open(here+'/MOT-CHUONG-MOI-MAU.md',encoding='utf-8').read().replace('{TEN}',title).replace('{SO}',str(n)))
s=open(R+'/tools/mkbook.mjs',encoding='utf-8').read(); open(R+'/tools/mkbook.mjs','w',encoding='utf-8').write(s.replace('phần thưởng theo danh sách chốt 26/12/2026; ',''))
sp=importlib.util.spec_from_file_location('cn',os.path.dirname(os.path.abspath(__file__))+'/cap-nhat.py'); cn=importlib.util.module_from_spec(sp); sp.loader.exec_module(cn); cn.lap(R,ma,title,n)      # lệnh kiểm, kho cây cối đồ vật, bảng bối cảnh, cửa đóng gói, khóa công cụ
print('\nBƯỚC KẾ TIẾP (AGENTS.md): điền loi/BANG-BOI-CANH.json cho mọi chương, rồi  node tools/kiem-chuong.mjs bang')
