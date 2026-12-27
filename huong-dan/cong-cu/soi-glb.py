"""Chụp model GLB ra một tấm để xem, chỉ cần Python + numpy + pillow (không cần Blender, trình duyệt).
  python3 soi-glb.py RA.jpg COT CAO RONG YAW FIT file.glb[=nhãn] …
COT số cột · CAO RONG cỡ ô (px) · YAW góc xoay (độ, 20 = nghiêng nhẹ) · FIT 0 = phóng vừa ô, hoặc chiều cao thật (m) để so cỡ các model với nhau.
Dưới mỗi hình: cao (m), nghìn tam giác, KB. Không đọc được GLB nén Draco (kinhlup.glb cũ)."""
import math, json,struct,io,sys,os
from multiprocessing import Pool
import numpy as np
from PIL import Image
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def load(f):
    b=open(f,'rb').read(); n=struct.unpack_from('<I',b,12)[0]; j=json.loads(b[20:20+n]); return j,b[20+n+8:]
def acc(j,B,i):
    a=j['accessors'][i]; t=CT[a['componentType']]; c=NC[a['type']]; bv=j['bufferViews'][a['bufferView']]; o=bv.get('byteOffset',0)+a.get('byteOffset',0); s=np.dtype(t).itemsize*c; st=bv.get('byteStride',s)
    r=np.lib.stride_tricks.as_strided(np.frombuffer(B,np.uint8,offset=o,count=st*(a['count']-1)+s),(a['count'],s),(st,1)).copy().view(t).reshape(-1,c)
    if a.get('normalized') and t!=np.float32: r=np.maximum(r.astype(np.float32)/np.iinfo(t).max,-1)
    return r
def M(n):
    if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
    x,y,z,w=n.get('rotation',[0,0,0,1]); R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    m=np.eye(4); m[:3,:3]=R*np.array(n.get('scale',[1,1,1])); m[:3,3]=n.get('translation',[0,0,0]); return m
def tris(f):
    j,B=load(f); out=[]; img={}; W={}
    if 'KHR_draco_mesh_compression' in j.get('extensionsUsed',[]): raise ValueError('draco')
    def tex(mt):
        p=mt.get('pbrMetallicRoughness',{}); t=p.get('baseColorTexture') or mt.get('emissiveTexture')
        if not t: return None
        t=j['textures'][t['index']]; s=t.get('extensions',{}).get('EXT_texture_webp',{}).get('source',t.get('source'))
        if s not in img:
            im=j['images'][s]; bv=j['bufferViews'][im['bufferView']]; o=bv.get('byteOffset',0); img[s]=np.asarray(Image.open(io.BytesIO(B[o:o+bv['byteLength']])).convert('RGBA'))/255.
        return img[s]
    def walk(i,m):
        n=j['nodes'][i]; m=m@M(n); W[i]=m
        for c in n.get('children',[]): walk(c,m)
    for r in j['scenes'][j.get('scene',0)]['nodes']: walk(r,np.eye(4))
    nt=0
    for i,m in W.items():
        n=j['nodes'][i]
        if 'mesh' not in n: continue
        for p in j['meshes'][n['mesh']]['primitives']:
            P=acc(j,B,p['attributes']['POSITION']).astype(float)[:,:3]
            if 'skin' in n:
                sk=j['skins'][n['skin']]; ib=acc(j,B,sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); JM=np.stack([W[a]@ib[k] for k,a in enumerate(sk['joints'])]); Jn=acc(j,B,p['attributes']['JOINTS_0']).astype(int); w=acc(j,B,p['attributes']['WEIGHTS_0']).astype(float); w/=w.sum(1,keepdims=True)
                h=np.c_[P,np.ones(len(P))]; P=sum(w[:,k:k+1]*np.einsum('nij,nj->ni',JM[Jn[:,k]],h) for k in range(4))[:,:3]
            else: P=P@m[:3,:3].T+m[:3,3]
            I=acc(j,B,p['indices']).ravel().astype(int) if 'indices' in p else np.arange(len(P)); I=I[:len(I)//3*3].reshape(-1,3); nt+=len(I)
            mt=j['materials'][p['material']] if 'material' in p else {}; f0=np.array(mt.get('pbrMetallicRoughness',{}).get('baseColorFactor',[1,1,1,1]),float); T=tex(mt); C=np.tile(f0,(len(P),1)); lin=np.ones(len(P))
            if 'COLOR_0' in p['attributes']:
                c=acc(j,B,p['attributes']['COLOR_0']).astype(float); c=c if c.max()<=1.001 else c/255; C[:,:3]*=c[:,:3]
            uv=acc(j,B,p['attributes']['TEXCOORD_0']).astype(float) if T is not None and 'TEXCOORD_0' in p['attributes'] else None
            ex=((mt.get('pbrMetallicRoughness',{}).get('baseColorTexture') or {}).get('extensions',{}) or {}).get('KHR_texture_transform')
            if uv is not None and ex: uv=uv*np.array(ex.get('scale',[1,1]))+np.array(ex.get('offset',[0,0]))
            out.append((P,I,C,uv,T,mt.get('alphaMode','OPAQUE')))
    return j,W,out,nt
def srgb(c): return np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
def lin(c): return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def ve(out,H=300,WW=240,yaw=0.45,pitch=.12,fit=None,bg=(.93,.95,.96)):
    ss=2; h,w=H*ss,WW*ss; cy,sy=np.cos(yaw),np.sin(yaw); cp,sp=np.cos(pitch),np.sin(pitch)
    V=np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])@np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]])
    A=np.concatenate([o[0] for o in out]); lo,hi=A.min(0),A.max(0); q=A@V.T; a,b=q.min(0),q.max(0); s=min(w*.92/max(b[0]-a[0],1e-6),h*.92/max(b[1]-a[1],1e-6)); 
    if fit: s=min(s,h*.92/fit)
    cx=(a[0]+b[0])/2; y0=a[1] if fit else (a[1]+b[1])/2-h/2/s
    im=np.ones((h,w,3))*np.array(bg); Z=np.full((h,w),-1e9); L=np.array([.45,.75,.6]); L/=np.linalg.norm(L)
    for P,I,C,uv,T,al in sorted(out,key=lambda o:o[5]=='BLEND'):
        Q=P@V.T; X=(Q[:,0]-cx)*s+w/2; Y=h-((Q[:,1]-y0)*s+(h*.04 if fit else 0)); N=np.zeros_like(Q); t=Q[I]; fn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
        key=np.unique(np.round(Q/ (np.ptp(Q,axis=0).max()+1e-9)*1e5).astype(np.int64),axis=0,return_inverse=True)[1].ravel(); acc_=np.zeros((key.max()+1,3))
        for k in range(3): np.add.at(acc_,key[I[:,k]],fn)
        N=acc_[key]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
        for ia,ib,ic in I:
            xa,xb,xc=X[ia],X[ib],X[ic]; ya,yb,yc=Y[ia],Y[ib],Y[ic]; d=(xb-xa)*(yc-ya)-(xc-xa)*(yb-ya)
            if d>=-1e-9: continue
            x0,x1=max(int(min(xa,xb,xc)),0),min(int(max(xa,xb,xc))+1,w-1); y_0,y1=max(int(min(ya,yb,yc)),0),min(int(max(ya,yb,yc))+1,h-1)
            if x1<x0 or y1<y_0: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y_0,y1+1)+.5); u=((xb-xa)*(gy-ya)-(gx-xa)*(yb-ya))/d; v=((gx-xa)*(yc-ya)-(xc-xa)*(gy-ya))/d; o=1-u-v
            z=o*Q[ia,2]+v*Q[ib,2]+u*Q[ic,2]; zz=Z[y_0:y1+1,x0:x1+1]; k=(u>=0)&(v>=0)&(o>=0)&(z>zz)
            if not k.any(): continue
            wa,wb,wc=o[k][:,None],v[k][:,None],u[k][:,None]; c=wa*C[ia]+wb*C[ib]+wc*C[ic]; n=wa*N[ia]+wb*N[ib]+wc*N[ic]
            if uv is not None:
                q2=wa*uv[ia]+wb*uv[ib]+wc*uv[ic]; tx=T[(q2[:,1]%1*T.shape[0]).astype(int)%T.shape[0],(q2[:,0]%1*T.shape[1]).astype(int)%T.shape[1]]; c=c*np.c_[lin(tx[:,:3]),tx[:,3]]
            sh=.62+.5*np.clip(n@L,0,1)/(np.linalg.norm(n,axis=1)+1e-9); col=np.clip(srgb(c[:,:3]*sh[:,None]),0,1); a_=np.ones(len(col)) if al=='OPAQUE' else c[:,3]
            m_=a_>.3; kk=np.argwhere(k)[m_]; sub=im[y_0:y1+1,x0:x1+1]; sub[kk[:,0],kk[:,1]]=(col*a_[:,None]+sub[k]*(1-a_[:,None]))[m_]; zz[kk[:,0],kk[:,1]]=z[k][m_]
    return Image.fromarray((im*255).astype(np.uint8)).resize((WW,H),Image.LANCZOS),(lo,hi)
from PIL import ImageDraw,ImageFont
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
except OSError: F=ImageFont.load_default()
def one(a):
    f,l,H,W,yaw,fit=a
    try:
        j,Wm,o,nt=tris(f); im,(lo,hi)=ve(o,H,W,yaw,fit=fit); nd=[n.get('name') for n in j['nodes']]; return l,im,f'{hi[1]-lo[1]:.2f}m {nt/1000:.1f}k {os.path.getsize(f)//1024}K'
    except Exception as e: return l,Image.new('RGB',(W,H),(255,200,200)),repr(e)[:30]
if __name__=='__main__':
    ra,cot,H,W,yaw,fit=sys.argv[1],*map(int,sys.argv[2:5]),math.radians(float(sys.argv[5])),float(sys.argv[6]) or None; L=[(x.rsplit('=',1)+[os.path.basename(x)[:-4]])[:2] for x in sys.argv[7:]]
    R=Pool(4).map(one,[(f,l,H,W,yaw,fit) for f,l in L],chunksize=1); r=-(-len(R)//cot); S=Image.new('RGB',(cot*W,r*(H+34)),'white'); d=ImageDraw.Draw(S)
    for i,(l,im,t) in enumerate(R): x,y=i%cot*W,i//cot*(H+34); S.paste(im,(x,y)); d.text((x+4,y+H),l,font=F,fill='black'); d.text((x+4,y+H+15),t,font=F,fill=(110,110,110))
    S.save(ra,quality=88)
