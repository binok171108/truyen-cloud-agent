"""Đưa gia đình Dẻo (mẫu gốc, không nặn lại) vào khung mới: chỉ đổi cách ghi số trong file GLB, giữ nguyên hình, màu, khớp và ảnh mặt.
  python3 -I nen-deo.py REPO /home/user/book
Chép ra shared/models/cast/v2/{deo,deoem,bedeo}.glb và shared/models/cast/v2/mat-deo/*.webp (nén không mất điểm ảnh nào).
Đừng chạy tools/blender/quantize.py cho ba mẫu này: nó bỏ ảnh trong file, mất mặt."""
import sys,os,json,struct,glob; import numpy as np; from PIL import Image
CT={5126:('<f4',4),5121:('u1',1),5123:('<u2',2),5125:('<u4',4)}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def nen(src,dst):
    b=open(src,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+L]); B=b[28+L:]; out=bytearray(); V=[]; A=[]
    def doc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t,w=CT[a['componentType']]; n=NC[a['type']]; assert v.get('byteStride',w*n)==w*n; return np.frombuffer(B,t,a['count']*n,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
    def view(raw,**k):
        while len(out)%4: out.append(0)
        V.append(dict(buffer=0,byteOffset=len(out),byteLength=len(raw),**k)); out.extend(raw); return len(V)-1
    def ghi(x,ct,ty,norm=False,mm=False,tg=34962):
        k=dict(target=tg) if tg else {}
        if tg==34962: k['byteStride']=x.nbytes//len(x)
        a=dict(bufferView=view(x.tobytes(),**k),componentType=ct,count=len(x),type=ty)
        if norm: a['normalized']=True
        if mm: a.update(min=[float(q) for q in x.min(0)],max=[float(q) for q in x.max(0)])
        A.append(a); return len(A)-1
    for m in j['meshes']:
        for p in m['primitives']:
            n={}
            for k,i in p['attributes'].items():
                x=doc(i)
                if k=='POSITION': n[k]=ghi(x.astype('<f4'),5126,'VEC3',mm=True)
                elif k=='NORMAL': n[k]=ghi(np.c_[np.clip(np.round(x*127),-127,127),np.zeros(len(x))].astype('i1'),5120,'VEC4',True)
                elif k=='COLOR_0': n[k]=ghi(np.round(np.clip(x,0,1)*65535).astype('<u2'),5123,'VEC4',True)      # 16 bit: thân đen không lệch màu
                elif k=='TEXCOORD_0': n[k]=ghi(np.round(np.clip(x,0,1)*65535).astype('<u2'),5123,'VEC2',True)
                elif k=='JOINTS_0': n[k]=ghi(x.astype('u1'),5121,'VEC4')
                elif k=='WEIGHTS_0':
                    w=x/x.sum(1,keepdims=True); u=np.floor(w*255).astype(int); u[np.arange(len(u)),w.argmax(1)]+=255-u.sum(1); n[k]=ghi(u.astype('u1'),5121,'VEC4',True)
                else: sys.exit('thuộc tính lạ '+k)
            p['attributes']=n; p['indices']=ghi(doc(p['indices']).astype('<u2'),5123,'SCALAR',tg=34963)
    for s in j['skins']: s['inverseBindMatrices']=ghi(doc(s['inverseBindMatrices']).astype('<f4'),5126,'MAT4',tg=None)
    for i in j['images']: v=j['bufferViews'][i['bufferView']]; o=v.get('byteOffset',0); i['bufferView']=view(B[o:o+v['byteLength']])      # ảnh mặt: chép nguyên từng byte
    while len(out)%4: out.append(0)
    j.update(accessors=A,bufferViews=V,buffers=[dict(byteLength=len(out))],extensionsUsed=['KHR_mesh_quantization'],extensionsRequired=['KHR_mesh_quantization'])
    s=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode(); s+=b' '*(-len(s)%4); open(dst,'wb').write(struct.pack('<III',0x46546C67,2,28+len(s)+len(out))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(out),0x004E4942)+bytes(out))
    return len(b)//1024,os.path.getsize(dst)//1024
def main(repo,book):
    N=repo+'/truyen-cu/nhan-vat'; D=book+'/shared/models/cast/v2'; os.makedirs(D+'/mat-deo',exist_ok=True)
    for a,b in (('deo','deo'),('deo-em','deoem'),('be-deo','bedeo')):
        print(b,'%d -> %d KB'%nen(f'{N}/{a}.glb',f'{D}/{b}.glb'))
        for f in sorted(glob.glob(f'{N}/mat-deo/{a}-*.png')):
            k=os.path.basename(f)[len(a)+1:-4]
            if a=='deo' and k.startswith('em-'): continue
            im=Image.open(f); g=f'{D}/mat-deo/{b}-{k}.webp'; im.save(g,'WEBP',lossless=True,exact=True); assert Image.open(g).convert('RGBA').tobytes()==im.convert('RGBA').tobytes()
    print('mặt:',len(os.listdir(D+'/mat-deo')),'ảnh')
if __name__=='__main__': main(*sys.argv[1:3])
