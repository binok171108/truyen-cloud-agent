"""Cài chuẩn trình bày và bảng màu vào khung vừa tạo. Hai lệnh tao-bo-khung.py và tao-truyen-moi.py tự gọi cai(); không chạy riêng.
Cài: trang mục lục theo khuôn, shared/chapter.css chung, màn hết chương chung, tools/mktrang.mjs, tools/qa/trinh-bay.mjs, tools/qa/mau.py, bản chuẩn để so ở tools/trinh-bay/chuan/."""
import os,re,json,shutil,subprocess
H=os.path.dirname(os.path.abspath(__file__))
KHOA=('shared/chapter.css','shared/book.js','engine/book-fixes.js','engine/story-ui.css','engine/story-shell-v9.js','engine/boot-progress.js','tools/mkindex.mjs','tools/mktrang.mjs','tools/trinh-bay/muc-luc.html')
def cai(R,ma,title,n,mota):
    def va(f,*cap):
        s=open(f'{R}/{f}',encoding='utf-8').read()
        for x,y in cap:
            if s.count(x)!=1: raise SystemExit(f'{f}: chỗ cần vá không khớp ({s.count(x)} lần): {x[:70]}')
            s=s.replace(x,y)
        open(f'{R}/{f}','w',encoding='utf-8').write(s)
    os.makedirs(R+'/tools/trinh-bay/chuan',exist_ok=True); B=H+'/trinh-bay'
    shutil.copy(B+'/muc-luc.html',R+'/tools/trinh-bay/'); shutil.copy(B+'/mktrang.mjs',R+'/tools/'); shutil.copy(B+'/trinh-bay.mjs',R+'/tools/qa/'); shutil.copy(H+'/mau.py',R+'/tools/qa/'); shutil.copy(B+'/chapter.css',R+'/shared/'); shutil.copy(H+'/xem-thu.mjs',R+'/tools/')
    os.makedirs(R+'/huong-dan',exist_ok=True)      # để subagent làm chương đọc được
    for f in ('CHUNG.md','MODEL.md','BANG-MAU.md','BANG-MAU.jpg','BANG-MAU-CO-THE.md','BANG-MAU-CO-THE.jpg','THE-GIOI.md','THE-GIOI.jpg','TRINH-BAY.md','TRINH-BAY.jpg'): shutil.copy(H+'/../'+f,R+'/huong-dan/')
    # màn hết chương: câu dự phòng giống nhau ở mọi truyện (khi chương không có lesson)
    s=open(R+'/shared/book.js',encoding='utf-8').read(); s,k=re.subn(r"script\.lesson \|\| (?:`[^`]*`|'[^']*')","script.lesson || `Bé đã đọc ${n} trên ${idx?.chapters?.length || n} chương.`",s); assert k==1,'book.js'; open(R+'/shared/book.js','w',encoding='utf-8').write(s)
    # trang chương: tên truyện lấy từ trinh-bay.json, một biểu tượng chung khi chương không ghi icon
    s=open(R+'/tools/mkindex.mjs',encoding='utf-8').read(); s,k=re.subn(r'<title>[^<$]* · Chương','<title>${TB.ten} · Chương',s); assert k==1,'mkindex title'; s,k=re.subn(r"S\.icon \|\| '[^']*'","S.icon || '📖'",s); assert k==1,'mkindex icon'; s,k=re.subn(r"%3E(?:%[0-9A-F]{2}){4}%3C/text",'%3E%F0%9F%93%96%3C/text',s); assert k==1,'mkindex favicon'; s,k=re.subn(r"\nfor \(const n of L\) \{","\nconst TB = JSON.parse(fs.readFileSync(`${R}/trinh-bay.json`));\nfor (const n of L) {",s,count=1); assert k==1; open(R+'/tools/mkindex.mjs','w',encoding='utf-8').write(s)
    json.dump(dict(ma=ma,ten=title,tenNgan=title,moTa=mota,altBia=title,bia='50% 62%',mau=dict(nen='#fbf0d9',the='#fffdf6',chu='#24306b',nhan='#c8432c',vien='#e6cf9f')),open(R+'/trinh-bay.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    # look.sh in thêm kết quả màu, kiem.sh in thêm kết quả trình bày
    s=open(R+'/tools/qa/look.sh',encoding='utf-8').read().rstrip('\n'); open(R+'/tools/qa/look.sh','w',encoding='utf-8').write(s+'\n[ -z "$2" ] && bpy311 tools/qa/mau.py $N   # màu đậm quá, tối quá, bạc quá\n')
    s=open(R+'/tools/kiem.sh',encoding='utf-8').read(); x='echo "ĐƯỜNG ĐI:'; assert s.count(x)==1; open(R+'/tools/kiem.sh','w',encoding='utf-8').write(s.replace(x,'node tools/qa/trinh-bay.mjs $N 2>&1 | tail -8\n'+x))
    subprocess.run(['node','tools/mktrang.mjs'],cwd=R,check=True,stdout=subprocess.DEVNULL)
    for f in KHOA: os.makedirs(os.path.dirname(f'{R}/tools/trinh-bay/chuan/{f}'),exist_ok=True); shutil.copy(f'{R}/{f}',f'{R}/tools/trinh-bay/chuan/{f}')
    os.makedirs(R+'/tools/trinh-bay/chuan/shared/fonts',exist_ok=True)
    for f in sorted(os.listdir(R+'/shared/fonts')):
        if f.endswith('.woff2'): shutil.copy(f'{R}/shared/fonts/{f}',f'{R}/tools/trinh-bay/chuan/shared/fonts/')
