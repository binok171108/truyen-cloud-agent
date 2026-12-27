"""Lập bảng khóa lời từ bản chữ gốc.  python3 -I khoa-loi.py THU-MUC-TRUYEN-CU THU-MUC-RA
Mỗi câu có một mã vị trí cố định, vai, chữ nguyên gốc và mã băm. Không sửa chữ gốc.
Ra: khoa-loi.json/.csv (mọi chuỗi) · muc-luc-cu.json (tên chương, tên trang, đáp án) · bo-sung.json (phép tính, phim, nguồn: thứ bảng khóa không chứa)
    vai.csv (ai nói bao nhiêu câu, ở chương nào) · cau-ten-hang.csv (câu có tên nhân vật hãng khác, để lập câu đề xuất)"""
import json,glob,hashlib,csv,sys,os,re,collections
src,out=sys.argv[1:3]; L=[]
HANG='Nobita|Shizuka|Jaian|Suneo|Doraemon|Peppa|George|Gabby|Pandy|Cakey|Carlita|CatRat'
# Rộng hơn bản đầu: thêm các bạn mèo còn lại và nhà cún. Cột coTenHang giữ nghĩa cũ để khoa-loi.json của truyện 10 không đổi.
HANG2=HANG+r'|Catrat|Pillow|Baby Box|Catnip|\bDJ\b|Kitty Fairy|Cô Tiên|Doozie|Pixie Pup|Puggie|Sequin|Box Pup|Swaggy|Crouton|Dream Pup|Game Pup|Cream Pup'
def add(ch,ma,loai,vai,ten,chu): L.append(dict(ma=ma,chuong=ch,loai=loai,vai=vai,ten=ten,chu=chu,bam=hashlib.sha256((vai+'\n'+chu).encode()).hexdigest()[:16],coTenHang=bool(re.search(HANG,chu))))
ML={}; BS={}
for f in sorted(glob.glob(src+'/du-lieu/*.json')):
    j=json.load(open(f,encoding='utf-8')); c=j['chuong']; b=BS[c]={}
    ML[c]=dict(so=j['so'],ten=j['ten'],noi=[p.get('noi','') for p in j['trang']],dung=[q['luaChon'].index(q['dung']) for q in j.get('cauHoi',[])])
    if j.get('ghiChuNguon'): b['ghiChuNguon']=j['ghiChuNguon']
    for p in j['trang']:
        t=f"{c}.t{p['trang']}"
        for k in ('phim','nguon'):
            if p.get(k): b[f't{p["trang"]}.{k}']=p[k]
        for i,l in enumerate(p['loi'],1):
            add(c,f'{t}.l{i}','chinh',l['ai'],l['ten'],l['loi'])
            if l.get('phepTinh'): b[f't{p["trang"]}.l{i}.phepTinh']=l['phepTinh']
        for i,l in enumerate(p.get('loiKhiCham',[]),1): add(c,f'{t}.c{i}','cham',l['ai'],l['ten'],l['loi'])
        for k,v in enumerate(p.get('viecBeLam',[]),1):
            for q in ('start','wrong','hint','done'):
                if q in v['loi']: l=v['loi'][q]; add(c,f'{t}.v{k}.{q}','viec',l['ai'],l['ten'],l['loi'])
    for i,q in enumerate(j.get('cauHoi',[]),1):
        for k in ('cauHoi','goiY','khen'): add(c,f'{c}.q{i}.{k}','cauhoi','','',q[k])
        for n,x in enumerate(q['luaChon'],1): add(c,f'{c}.q{i}.lc{n}','cauhoi','','',x)
        if q.get('hinh'): b[f'q{i}.hinh']=q['hinh']
    if j.get('cauKet'): add(c,f'{c}.ket','ket','','',j['cauKet'])
assert len({x['ma'] for x in L})==len(L)
os.makedirs(out,exist_ok=True); W=lambda n,x: json.dump(x,open(f'{out}/{n}','w',encoding='utf-8'),ensure_ascii=False,indent=0)
W('khoa-loi.json',L); W('muc-luc-cu.json',ML); W('bo-sung.json',BS)
def C(n,head,rows):
    with open(f'{out}/{n}','w',encoding='utf-8-sig',newline='') as h: w=csv.writer(h); w.writerow(head); w.writerows(rows)
C('khoa-loi.csv',[*L[0],'maGiongTrongGame'],[[*x.values(),''] for x in L])
V=collections.defaultdict(list)
for x in L:
    if x['vai']: V[(x['vai'],x['ten'])].append(x)
C('vai.csv',['vai','ten','soCau','soChuong','chuong'],[[a,b,len(v),len({x['chuong'] for x in v}),' '.join(sorted({x['chuong'] for x in v}))] for (a,b),v in sorted(V.items(),key=lambda t:-len(t[1]))])
T=[x for x in L if re.search(HANG2,x['chu'])]; noi=[x for x in T if x['loai'] in ('chinh','cham','viec')]
C('cau-ten-hang.csv',['ma','loai','vai','chuGoc','chuDeXuat','coGiongPhaiThuLai'],[[x['ma'],x['loai'],x['ten'],x['chu'],'','có' if x in noi else 'chỉ khi game đọc câu hỏi, câu kết'] for x in T]+[[f'{c}.{m}','tentrang' if m[0]=='t' and m!='ten' else 'tenchuong','',t,'','không, chỉ hiện chữ'] for c,v in ML.items() for m,t in [('ten',v['ten'])]+[(f't{i}.noi',n) for i,n in enumerate(v['noi'],1)] if re.search(HANG2,t or '')])
print(len(L),'chuỗi',dict(collections.Counter(x['loai'] for x in L)),'|',len(ML),'chương |',len(T),'chuỗi có tên hãng, trong đó',len(noi),'câu có giọng | bổ sung',dict(collections.Counter(k.split('.')[-1] for b in BS.values() for k in b)))
