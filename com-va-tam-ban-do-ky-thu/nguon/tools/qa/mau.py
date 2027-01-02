"""Kiểm màu ảnh chụp cảnh: có đậm quá, tối quá, hay bạc màu quá không. Chỉ cần Python + numpy + pillow.
  python3 tools/qa/mau.py NN                     mọi ảnh /tmp/shots/chNN/sXbY.jpg của tools/qa/look.sh, ánh sáng từng cảnh đọc từ chapter-script.js
  python3 tools/qa/mau.py ảnh.jpg … [--toi]      ảnh lẻ; --toi cho cảnh đêm, chạng vạng, biển sâu
Đo phần giữa khung hình (15 đến 82% chiều cao, bỏ bảng nút và phụ đề), trong hệ CIELAB: L 0 đen, 100 trắng; C độ đậm, 0 là xám, trên 60 là gắt.
Mức lấy từ 2.606 ảnh của bốn truyện đã xong (143 chương). Chương TRƯỢT khi trung vị ra ngoài mức, hoặc hơn một phần tư số ảnh bị gắn "xem lại". Vài ảnh lẻ xem lại (cận cảnh một món đồ đậm) là chuyện thường."""
import sys,os,re,glob,json,subprocess; import numpy as np; from PIL import Image
#        tên      mức sáng          mức tối           (thấp nhất, cao nhất)
MUC=dict(sang  =((55,79),(50,76)),  # L trung bình
         toi   =((0,10),(0,21)),    # % diện tích L < 35
         den   =((0,2.2),(0,2.6)),  # % diện tích gần đen, L < 15
         mau   =((12.5,37),(12.5,33)),  # C trung bình
         dinh  =((24,68),(24,62)),  # C của 5% đậm nhất
         gat   =((0,14),(0,6)),     # % diện tích C > 60
         damtoi=((0,7),(0,16)),     # % diện tích vừa tối vừa đậm, L < 45 và C > 35
         xam   =((0,45),(0,40)),    # % diện tích gần xám, C < 8
         tuongphan=((9,20),(8,20))) # độ lệch chuẩn của L
CHUONG=dict(sang=(57,76),mau=(14.8,33),dinh=(32,62),gat=(0,7.5),toi=(0,9))    # trung vị cả chương: ra ngoài là TRƯỢT. 143 chương đã xong đều nằm trong mức này
DEP=dict(sang=(60,75),mau=(15.5,31),dinh=(34,59),gat=(0,6),toi=(0,8))         # mức nên nhắm: ra ngoài chỉ nhắc
SUA=dict(sang=('tối quá: tăng màu tường, đất, trời, đừng tăng đèn','cháy sáng: bớt trắng tinh'),toi=('','nhiều mảng tối: làm sáng gỗ, mái, lòng nhà'),den=('','có mảng gần đen: đổi sang nâu tím hoặc lam đậm'),
  mau=('bạc màu: thêm hoa, vải, biển hiệu có màu','đậm quá: hạ độ đậm mảng lớn'),dinh=('không có điểm nhấn','điểm nhấn quá gắt'),gat=('','màu gắt chiếm chỗ quá rộng'),damtoi=('','màu vừa tối vừa đậm: pha sáng thêm'),
  xam=('','xám nhiều quá: pha ấm hoặc lam vào tường, đá'),tuongphan=('phẳng: thêm lớp gần xa, bóng','tương phản gắt'))
TOI={'night','dusk','biensau','biendem','toi','trang','amap','library','hoitho'}
def lab(a):
    x=a/255.; x=np.where(x>.04045,((x+.055)/1.055)**2.4,x/12.92); x=x@np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]).T/np.array([.9505,1,1.089]); f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116)
    return 116*f[...,1]-16,np.hypot(500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2]))
def do(im):
    im=im.convert('RGB'); im=im.resize((422,round(im.height/im.width*422)),Image.BILINEAR); a=np.asarray(im,float); h=len(a); L,C=lab(a[int(h*.15):int(h*.82)]); p=lambda m: float(m.mean()*100)
    return dict(sang=float(L.mean()),toi=p(L<35),den=p(L<15),mau=float(C.mean()),dinh=float(np.percentile(C,95)),gat=p(C>60),damtoi=p((L<45)&(C>35)),xam=p(C<8),tuongphan=float(L.std()))
def loi(v,dem=False,M=None): return [SUA[k][int(v[k]>(M or {q:m[dem] for q,m in MUC.items()})[k][1])] for k,(a,b) in (M or {q:m[dem] for q,m in MUC.items()}).items() if not a<=v[k]<=b]
def main():
    A=[x for x in sys.argv[1:] if x!='--toi']; den={}; G=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
    if re.fullmatch(r'\d\d',A[0]):
        n=A[0]; A=sorted(glob.glob(f'/tmp/shots/ch{n}/s*b*.jpg'))
        if not A: sys.exit(f'chưa có ảnh ở /tmp/shots/ch{n}: chạy tools/qa/look.sh {n} trước')
        den=dict(enumerate(json.loads(subprocess.run(['node','--input-type=module','-e',f"Object.assign(globalThis,{{innerWidth:844,innerHeight:390}});const m=await import('{G}/ch{n}/chapter-script.js');console.log(JSON.stringify(m.CHAPTER_SCRIPT.scenes.map(s=>s.light||'day')))"],capture_output=True,text=True,check=True).stdout),1))
    V=[]; bad=0
    for f in A:
        m=re.search(r's(\d)b\d',os.path.basename(f)); a=den.get(int(m[1]),'') if m else ''; d='--toi' in sys.argv or a in TOI; v=do(Image.open(f)); V.append(v); e=loi(v,d); bad+=bool(e)
        if e or len(A)<9: print('/'.join(f.split('/')[-3:]) if f.endswith('poster.webp') else os.path.basename(f),a,{k:round(x,1) for k,x in v.items()},'xem lại: '+'; '.join(e) if e else 'ok')
    if len(V)<9: print(f'MÀU: {len(V)} ảnh, {bad} ảnh cần xem lại'); sys.exit(bool(bad))
    t={k:float(np.median([v[k] for v in V])) for k in V[0]}; e=loi(t,M=CHUONG); nhac=[] if e else loi(t,M=DEP)
    if bad>len(V)/4: e.append(f'{bad} trên {len(V)} ảnh phải xem lại')
    print('MÀU cả chương:',{k:round(t[k],1) for k in CHUONG},f'· {bad}/{len(V)} ảnh xem lại ·','TRƯỢT '+'; '.join(e) if e else 'ok'+(' · nhắc: '+'; '.join(nhac) if nhac else '')); sys.exit(bool(e))
if __name__=='__main__': main()
