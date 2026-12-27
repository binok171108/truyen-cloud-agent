# python3 tools/qa/uot.py [fix] NN…  — grass that stands in the water at the shore (the drawn ground under it lies lower than the drawn water)
# lawn cells whose drawn ground really lies under the drawn water; fix clears them
import sys,re,json,base64,struct,numpy as np
src=open('/home/user/book/tools/qa/comat.py').read()
ns={}; exec(src.split("for c in [x")[0].replace("a = sys.argv[1:]","a = []"),ns); mat=ns['mat'];T=ns['T'];NM=ns['NM']
fix='fix' in sys.argv
for c in [x for x in sys.argv[1:] if x!='fix']:
    D=f'/home/user/book/ch{c}'; s=open(D+'/world.json').read(); J=json.loads(s)
    if not J['water']: continue
    b=open(D+'/models/world.glb','rb').read(); L=struct.unpack('<I',b[12:16])[0]; G=json.loads(b[20:20+L]); B=b[28+L:]
    def acc(i):
        A=G['accessors'][i];V=G['bufferViews'][A['bufferView']];k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[A['type']];t=np.dtype(T[A['componentType']]);st=V.get('byteStride') or t.itemsize*k;o=V.get('byteOffset',0)+A.get('byteOffset',0)
        r=np.lib.stride_tricks.as_strided(np.frombuffer(B,t,offset=o,count=((A['count']-1)*st)//t.itemsize+k),(A['count'],k),(st,t.itemsize)).astype(float)
        return np.maximum(r/NM[A['componentType']],-1) if A.get('normalized') else r
    M=J['meadow'];nx,nz,cs=M['nx'],M['nz'],M['cs'];mask=np.frombuffer(base64.b64decode(M['mask']),'u1').reshape(nz,nx).copy(); S=3;q=cs/S; top=np.full((nz*S,nx*S),-9.); names=set()
    def walk(i,P,nm):
        n=G['nodes'][i];W=P@mat(n);nm=n.get('name','') or nm
        if 'mesh' in n:
            names.add(nm)
            if re.search('terrain|ground|lawn|meadow',nm,re.I):
              for p in G['meshes'][n['mesh']]['primitives']:
                v=acc(p['attributes']['POSITION'])[:,:3];v=(W@np.c_[v,np.ones(len(v))].T).T[:,:3]
                for A,Bq,C in v[acc(p['indices']).astype(int).reshape(-1,3)]:
                    X=np.arange(max(0,int((min(A[0],Bq[0],C[0])-M['x0'])/q)),min(nx*S,int((max(A[0],Bq[0],C[0])-M['x0'])/q)+1));Z=np.arange(max(0,int((min(A[2],Bq[2],C[2])-M['z0'])/q)),min(nz*S,int((max(A[2],Bq[2],C[2])-M['z0'])/q)+1))
                    if not len(X) or not len(Z): continue
                    x,z=np.meshgrid(M['x0']+(X+.5)*q,M['z0']+(Z+.5)*q);d=(Bq[2]-C[2])*(A[0]-C[0])+(C[0]-Bq[0])*(A[2]-C[2])
                    if abs(d)<1e-9: continue
                    l1=((Bq[2]-C[2])*(x-C[0])+(C[0]-Bq[0])*(z-C[2]))/d;l2=((C[2]-A[2])*(x-C[0])+(A[0]-C[0])*(z-C[2]))/d;y=l1*A[1]+l2*Bq[1]+(1-l1-l2)*C[1];ok=(l1>=-1e-6)&(l2>=-1e-6)&(l1+l2<=1+1e-6);t=top[Z[0]:Z[-1]+1,X[0]:X[-1]+1];t[ok]=np.maximum(t[ok],y[ok])
        for k in n.get('children',[]): walk(k,W,nm)
    for r in G['scenes'][G.get('scene',0)]['nodes']: walk(r,np.eye(4),'')
    zz,xx=np.mgrid[0:nz*S,0:nx*S];X=M['x0']+(xx+.5)*q;Z=M['z0']+(zz+.5)*q; wet=np.zeros(top.shape,bool)
    for w in J['water']: wet|=(X>w[0]-1.5)&(X<w[1]+1.5)&(Z>w[2]-1.5)&(Z<w[3]+1.5)&(top<w[4]+.01)&(top>-8)
    u=np.clip((xx+.5)/S,0,nx-1.001);v=np.clip((zz+.5)/S,0,nz-1.001);i=u.astype(int);j=v.astype(int);f=u-i;g=v-j;m=mask/255;k=(m[j,i]*(1-f)+m[j,i+1]*f)*(1-g)+(m[j+1,i]*(1-f)+m[j+1,i+1]*f)*g
    bad=wet&(k>.14); P=np.argwhere(bad); msg=''
    if fix:
        n=0
        for z in range(nz):
            for x in range(nx):
                w=wet[max(0,z*S-2):z*S+3,max(0,x*S-2):x*S+3]
                if mask[z,x] and w.mean()>.25: mask[z,x]=0;n+=1
        open(D+'/world.json','w').write(s.replace(M['mask'],base64.b64encode(mask.tobytes()).decode()));msg=f' xoa {n} o'
    print(c,'co trong nuoc',round(bad.sum()*q*q,1),'m2 z',(round(M['z0']+P[:,0].min()*q,1),round(M['z0']+P[:,0].max()*q,1)) if len(P) else '','nen phu',round((top>-8).mean(),2),msg, sorted(names)[:3] if (top>-8).mean()<.5 else '',flush=True)
