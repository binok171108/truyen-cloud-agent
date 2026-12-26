#!/usr/bin/env python3
# tools/goi.py STAGE ZIPDIR : game + light source folders, zips, and parts under 28 MB (each part unzips by itself into the same folder)
import os, re, sys, shutil, subprocess, zipfile
B='/home/user/book'; S,Z=sys.argv[1:3]; N='dongvatla'; os.chdir(B)
if os.path.exists(S) and os.listdir(S): sys.exit('STAGE must be new or empty')
os.makedirs(S,exist_ok=True); G=f'{S}/{N}'; src=f'{S}/{N}-nguon'
print(subprocess.run(['node','tools/mkpub.mjs',G,'game'],capture_output=True,text=True).stdout.split('\n')[0])
SKIP=re.compile(r'(^|/)(_raw|_pub|__pycache__|node_modules|audio)(/|$)|^ch\d\d/(qa[^/]*|docs)/|^docs/look|\.(log|blend|zip|pyc)$|\.raw\.glb$|^ch\d\d/.*\.png$|^\.(page|published)\.json$')
for d,ds,fs in os.walk('.'):
    r=os.path.relpath(d,'.'); r='' if r=='.' else r+'/'
    ds[:]=[x for x in ds if not SKIP.search(r+x+'/')]
    for f in fs:
        if SKIP.search(r+f): continue
        os.makedirs(f'{src}/{r}',exist_ok=True); shutil.copy2(r+f,f'{src}/{r}{f}')
def walk(p): return sorted(os.path.join(d,f) for d,_,fs in os.walk(p) for f in fs)
def mk(name,files):
    os.makedirs(os.path.dirname(name),exist_ok=True); t=f'/tmp/_{os.path.basename(name)}'
    with zipfile.ZipFile(t,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for f in files: z.write(f,os.path.relpath(f,S))
    assert zipfile.ZipFile(t).testzip() is None; shutil.copyfile(t,name); n=os.path.getsize(t); os.remove(t); print(os.path.relpath(name,Z),len(files),round(n/1e6,1),'MB')
import zlib
def parts(files,lim=27e6):
    out,cur,s=[],[],0
    for f in files:
        k=len(zlib.compress(open(f,'rb').read(),6))+200
        if s+k>lim: out.append(cur); cur,s=[],0
        cur.append(f); s+=k
    return out+[cur]
for p,big,small in ((G,f'{N}-36-chuong-game',f'{N}-game'),(src,f'{N}-36-chuong-nguon-nhe',f'{N}-nguon')):
    l=walk(p); mk(f'{Z}/{big}.zip',l); P=parts(l)
    for i,c in enumerate(P,1): mk(f'{Z}/chia-nho/{small}-phan{i}-tren-{len(P)}.zip',c)
