"""Tạo bộ khung cho một truyện cũ khác từ bản nguồn của Kho Báu Chữ Nghĩa.
  python3 -I tao-bo-khung.py THU-MUC-REPO THU-MUC-TRUYEN-CU [RA=/home/user/book]
vd python3 -I tao-bo-khung.py /home/user/truyen-cloud-agent 01-tam-ban-do-ky-thu
Chép shared engine tools qa hooks template vendor (không chép chương), đổi mã truyện, mã chương, số chương, tên truyện, lập sẵn loi/ và chNN/loi.js.
Không đụng file bị khóa mã trong qa/engine-hashes.json. RA phải chưa có hoặc rỗng."""
import sys,os,re,json,shutil,subprocess,glob,importlib.util
repo,ten=sys.argv[1:3]; R=sys.argv[3] if len(sys.argv)>3 else '/home/user/book'; N=repo+'/kho-bau-chu-nghia/nguon'; C=f'{repo}/truyen-cu/{ten}'; here=os.path.dirname(os.path.abspath(__file__))
if os.path.exists(R) and os.listdir(R): sys.exit(f'{R} đã có đồ, chọn chỗ khác hoặc dọn trước')
M=json.load(open(C+'/muc-luc.json')); ma,title,n=M['ma'],M['ten'],len(M['chuong']); pre=M['chuong'][0]['ma'][:-2]
for d in ('shared','engine','tools','qa','hooks','template','vendor','.claude'): shutil.copytree(f'{N}/{d}',f'{R}/{d}')
for f in ('index.html','package.json','GUIDE.md','LOOK.md','README_AGENT.md','README-TICH-HOP.md'): shutil.copy(f'{N}/{f}',R)
os.makedirs(R+'/tts'); shutil.copy(N+'/tts/cap-nhat-tieng.mjs',R+'/tts')
subprocess.run([sys.executable,'-I',here+'/khoa-loi.py',C,R+'/loi'],check=True); shutil.copytree(C+'/doc',R+'/loi/cu')
for f in ('doi-ten.json','doi-vai.json','cau-ghep.json'): open(f'{R}/loi/{f}','w').write('{}')
khoa=set(json.load(open(R+'/qa/engine-hashes.json'))['files']); a,b=len(ma)+1,len(ma)+5; dem=0
for p in glob.glob(R+'/**/*',recursive=True):
    q=p[len(R)+1:]
    if not os.path.isfile(p) or q in khoa or q.startswith(('loi/','vendor/','hooks/')) or not p.endswith(('.js','.mjs','.sh','.py','.html','.json')): continue
    s=t=open(p,encoding='utf-8').read()
    t=t.replace('slice(9, 13)',f'slice({a}, {b})').replace('Cốm và Kho Báu Chữ Nghĩa',title).replace('chunghia',ma)
    t=t.replace('`cn${',f'`{pre}${{').replace('cu/cn$N',f'cu/{pre}$N').replace('cn$N\\|',f'{pre}$N\\|').replace('COUNT = 30',f'COUNT = {n}')
    if t!=s: open(p,'w',encoding='utf-8').write(t); dem+=1
def va(f,*cap):
    s=open(f'{R}/{f}',encoding='utf-8').read()
    for x,y in cap:
        if s.count(x)!=1: sys.exit(f'{f}: chỗ cần vá không khớp ({s.count(x)} lần): {x[:60]}')
        s=s.replace(x,y)
    open(f'{R}/{f}','w',encoding='utf-8').write(s)
for f,d in (('com.glb','shared/models/cast/v2'),('tay.js','shared')): shutil.copy(f'{here}/../nhan-vat/com-hanbok/{f}',f'{R}/{d}/{f}')      # Cốm mặc hanbok, bản chuẩn, dù nguồn mượn còn Cốm cũ
for f in ('ba.glb','me.glb'): shutil.copy(f'{here}/../nhan-vat/ba-me/{f}',f'{R}/shared/models/cast/v2/{f}')      # Ba, Mẹ mẫu mới 29/12, bản chuẩn
v=int(re.search(r'com\.glb\?v=(\d+)',open(R+'/tools/mkindex.mjs').read()).group(1))
for f in ('shared/setup.js','tools/mkindex.mjs'): s=open(f'{R}/{f}').read(); open(f'{R}/{f}','w').write(s.replace(f'.glb?v={v}',f'.glb?v={v+1}'))
v+=1
# Bút Lông Thần, Bác Cú là bạn cố định của riêng truyện 10. Bạn cố định của truyện mới thêm vào FRIENDS (shared/setup.js) và hai dòng tải sẵn (tools/mkindex.mjs).
va('shared/setup.js',("const FRIENDS = ","export const FRIENDS = "))
va('tools/qa/walks.mjs',("new Set(['sao', ...(S.cast || []).filter((c) => c[3]?.hover).map((c) => c[0])])",'new Set([...BAY, ...(S.cast || []).filter((c) => c[3]?.hover).map((c) => c[0])])'),("import fs from 'node:fs'; import { createNav","import fs from 'node:fs'; import { FRIENDS, BAN } from '../../shared/setup.js'; import { createNav"),("let bad = 0, all = 0","const BAY = [...FRIENDS.filter((f) => f[3]?.hover).map((f) => f[0]), ...Object.keys(BAN).filter((k) => BAN[k][2]?.hover)]; let bad = 0, all = 0"))
s=open(R+'/shared/setup.js').read(); f=re.search(r"export const FRIENDS = .*\n",s).group(0)
va('shared/setup.js',(f,"export const FRIENDS = [['com', 'Cốm', 0.95], ['sao', 'Sao Ước', 0.42, { hover: true, yHover: 1.5 }]];\n"),
   ("order = [[1, 0, 2], [2, 1, 0], [0, 2, 1], [1, 2, 0]][(S.n * 3 + k * 5) % 4]","so = Object.keys(LOI.chu).filter((m) => m.startsWith(`${q}.lc`)).length, order = so === 3 ? [[1, 0, 2], [2, 1, 0], [0, 2, 1], [1, 2, 0]][(S.n * 3 + k * 5) % 4] : Array.from({ length: so }, (_, i) => (i + S.n + k) % so)"))
va('tools/mkindex.mjs',(''.join(f", '../shared/models/cast/v2/{i}.glb?v={v}'" for i in ('com','sao','baccu','butlong'))+']',", ...FRIENDS.filter(([id]) => !(S.away || []).includes(id)).map(([id]) => `../shared/models/cast/v2/${id}.glb?v=%d`)]"%v),("import fs from 'node:fs';","import fs from 'node:fs'; import { FRIENDS } from '../shared/setup.js';"))
# model của hãng khác và bạn riêng của truyện 10 không theo sang
for x in ('shared/cover.webp','tools/qa/bia.mjs','tools/qa/ech01.mjs',*(f'shared/models/cast/v2/{i}.glb' for i in ('doozie','pixie','puggie','butlong'))): os.path.exists(f'{R}/{x}') and os.remove(f'{R}/{x}')
for f in ('GUIDE.md','LOOK.md','README-TICH-HOP.md'):
    s=open(f'{R}/{f}').read(); open(f'{R}/{f}','w').write(s.replace('Cốm và Kho Báu Chữ Nghĩa',title).replace('chunghia',ma).replace('30 chương',f'{n} chương').replace('`cn01` đến `cn30`',f'`{pre}01` đến `{pre}{n:02d}`').replace('cn03.t1.l2',f'{pre}03.t1.l2'))
va('tools/tts.mjs',("for (const m of [1, 2, 3]) if (q.options.includes(LOI.chu[`q${k + 1}.lc${m}`][2]))","for (const m of [1, 2, 3, 4]) if (LOI.chu[`q${k + 1}.lc${m}`] && q.options.includes(LOI.chu[`q${k + 1}.lc${m}`][2]))"))
va('tools/meta.mjs',(", doi = [['Sân trường Nobita', 'Sân trường của Tí']]",''))
D=glob.glob(repo+'/doi-cuu-ho*/nguon/tools/blender')[0]      # thư viện thêm: nhà, bếp, cây lạ, con vật có khớp
for f in ('wild.py','kitchen.py','deco.py','beast.py'): shutil.copy(f'{D}/{f}',f'{R}/tools/blender/{f}')
mc=open(here+'/MOT-CHUONG-MAU.md',encoding='utf-8').read().replace('{TEN}',title).replace('{SO}',str(n)); open(R+'/MOT-CHUONG.md','w',encoding='utf-8').write(mc)
shutil.copy(here+'/khung-chuong.mjs',R+'/tools/khung-chuong.mjs'); shutil.copy(here+'/nang-chuong.mjs',R+'/tools/qa/nang-chuong.mjs')
sp=importlib.util.spec_from_file_location('tb',here+'/cai_trinh_bay.py'); tb=importlib.util.module_from_spec(sp); sp.loader.exec_module(tb)
tb.cai(R,ma,title,n,f'{title}: truyện 3D tương tác cho bé, {n} chương, có trang mục lục. Chương chưa xong hiện mờ và chưa mở được.')
# gia đình Dẻo (truyện 06, 07, 08, 09): mẫu gốc, không nặn lại
DEO={'deo':('Dẻo',.84),'deoem':('Dẻo em',.5),'bedeo':('Bé Dẻo',.7),'deo2':('Dẻo bản sao',.84)}; V=[x.split(',') for x in open(R+'/loi/vai.csv',encoding='utf-8-sig').read().splitlines()[1:]]; co={x[0]:int(x[3]) for x in V if x[0] in DEO}
if co:
    subprocess.run([sys.executable,'-I',here+'/nen-deo.py',repo,R],check=True); shutil.copy(here+'/deo.js',R+'/shared/deo.js')
    for k in {'deo','deoem','bedeo'}-{'deo' if k=='deo2' else k for k in co}:      # truyện không có vai này thì không mang model theo
        for f in glob.glob(f'{R}/shared/models/cast/v2/{k}.glb')+glob.glob(f'{R}/shared/models/cast/v2/mat-deo/{k}-*'): os.remove(f)
    va('shared/crowd.js',("import { grownUps } from './nguoilon.js';","import { grownUps } from './nguoilon.js'; import { giaDinhDeo } from './deo.js';"),("grownUps(all, elapsed, h);","grownUps(all, elapsed, h); giaDinhDeo(all, elapsed, h);"))
    va('shared/choreo.js',("      case 'hold': hold(","      case 'gian': { const c = cast.actors[a[0]]; if (c) { c.gian = a[1] || null; if (now) c.__gian = { tay: 1, chan: 1, ...(a[1] || {}) }; } break; }      // ['gian', 'deo', { tay: 1.6, chan: 1.4 }]\n      case 'hold': hold("))
    luon=[k for k in co if co[k]==n and k!='deo2']; ban=[k for k in co if k not in luon]
    if luon: va('shared/setup.js',("{ hover: true, yHover: 1.5 }]];\n","{ hover: true, yHover: 1.5 }]"+''.join(f", ['{k}', '{DEO[k][0]}', {DEO[k][1]}]" for k in luon)+"];\n"))
    if ban: va('shared/setup.js',("export const BAN = { ","export const BAN = { "+''.join(f"{k}: ['{DEO[k][0]}', {DEO[k][1]}"+(", { url: '../shared/models/cast/v2/deo.glb?v=%d' }"%v if k=='deo2' else '')+"], " for k in ban)))
for i in range(1,n+1): os.makedirs(f'{R}/ch{i:02d}',exist_ok=True)
subprocess.run(['node','tools/loi.mjs'],cwd=R,check=True,stdout=subprocess.DEVNULL); subprocess.run(['node','tools/mkbook.mjs','1'],cwd=R,check=True,stdout=subprocess.DEVNULL)
open(R+'/loi/KE-HOACH.md','w').write(f'# Kế hoạch: {title}\n\n| Ch | Khu A | Khu B | Khu C | Việc chính | Lời buộc cảnh |\n|---|---|---|---|---|---|\n'+''.join(f'| {i} | | | | | |\n' for i in range(1,n+1)))
open(R+'/loi/BOI-CANH.md','w').write('# Dáng riêng từng chương\n\n| Ch | chủ đề cây cỏ, lối đi | nét riêng khu A | khu C | ánh sáng từng cảnh |\n|---|---|---|---|---|\n'+''.join(f'| {i} | | | | |\n' for i in range(1,n+1)))
print(f'{R}: truyện {ma}, mã chương {pre}NN, {n} chương, đổi {dem} file')
sot=[p for p in glob.glob(R+'/**/*',recursive=True) if os.path.isfile(p) and p.endswith(('.js','.mjs','.sh','.py','.html')) and not p[len(R)+1:].startswith(('vendor/','loi/')) and re.search(r'chunghia|`cn\$\{|slice\(9, 13\)',open(p,encoding='utf-8').read())] if ma!='chunghia' else []
print('còn sót mã cũ:',sot or 'không')
sp=importlib.util.spec_from_file_location('cn',os.path.dirname(os.path.abspath(__file__))+'/cap-nhat.py'); cn=importlib.util.module_from_spec(sp); sp.loader.exec_module(cn); cn.lap(R,ma,title,n)      # lệnh kiểm, kho cây cối đồ vật, bảng bối cảnh, cửa đóng gói, khóa công cụ
print('\nBƯỚC KẾ TIẾP (AGENTS.md): điền loi/BANG-BOI-CANH.json cho mọi chương, rồi  node tools/kiem-chuong.mjs bang')
