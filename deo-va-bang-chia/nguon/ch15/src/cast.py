# Ba chú gấu thật của chương 15: gấu bố, gấu mẹ, gấu bé. Thiết kế riêng: thân quả trứng, mõm kem to, tai tròn, bụng sáng.
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
import people2
from people2 import *
def gau(name, long='#b07e5c', dam='#8a604c', kem='#f8e6c8', khan='#458a88', b=1.0, h=0.0, dau=1.0, hoa=False, choi=False, may=False, mat=(.0145, .0185)):
    """b = bề ngang thân, h = thân cao thêm, dau = cỡ đầu"""
    hp, lx = .070, .034*b; by = .135+h*.5; bh = .078+h*.5; nk = by+bh-.012; hr = .092*dau; hy = nk+hr*.86; sy = nk-.030; sx = .066*b
    J = {'root': (None, (0,0,0)), 'spine': ('root', (0,hp,0)), 'head': ('spine', (0,nk,0)), 'armA': ('spine', (sx,sy,0)), 'armB': ('spine', (-sx,sy,0)), 'legA': ('root', (lx,hp,0)), 'legB': ('root', (-lx,hp,0)), 'mouth': ('head', (0,hy-hr*.52,hr*1.18)), 'eyes': ('head', (0,hy+hr*.10,hr*.9))}
    F = Figure(name, J); F.path = people2._path(name)
    lo = lambda c: (lambda P, n: mix(mix(c, dam, ss(nz3(P*np.array([1,.35,1]), 85, 4, 2), .15, 1.0)*.28), '#fff0d4', ss(n[:,1], .2, 1)*.16))
    F.part('head', [ell((0,hy,0), hr*1.06,hr*.92,hr*.90), ell((0,hy-hr*.34,.004), hr*1.02,hr*.62,hr*.84), cap((0,nk-.012,0), (0,nk+.03,0), .036)], lo(long))
    F.part('head', [ell((0,hy-hr*.36,hr*.72), hr*.52,hr*.37,hr*.44)], kem)
    for s in (-1, 1):
        F.part('head', [ell((s*hr*.80,hy+hr*.74,-.006), hr*.33,hr*.33,hr*.20)], lo(long)); F.part('head', [ell((s*hr*.80,hy+hr*.73,hr*.09), hr*.20,hr*.20,hr*.13)], '#f4bfa4')
    F.part('spine', [ell((0,by,0), .078*b,bh,.068*b), ell((0,by-bh*.34,.006), .084*b,bh*.62,.074*b), ball((0,nk-.012,0), .044)], lambda P, n: mix(lo(long)(P, n), kem, ss(.052*b-np.hypot(P[:,0], (P[:,1]-by+bh*.18)*.72), -.004, .004)*(P[:,2] > 0)))
    F.part('spine', [ball((0,by-bh*.45,-.072*b), .024*b)], kem)
    F.part('spine', [ring((0,nk+.002,.002), .046+.006*(b-1), .0105)], khan); F.part('spine', [ell((.012,nk-.006,.050), .013,.011,.010), cap((.012,nk-.010,.052), (.026,nk-.040,.058+.008*b), .009,.013), cap((.010,nk-.010,.052), (-.002,nk-.036,.060+.008*b), .008,.011)], khan)
    L = .072+h*.35
    for s, bn in ((1,'armA'), (-1,'armB')):
        F.part(bn, [cap((s*sx,sy,0), (s*(sx+.018),sy-L*.55,.014), .024,.023), cap((s*(sx+.018),sy-L*.55,.014), (s*(sx+.014),sy-L,.034), .023,.023)], lo(long)); F.part(bn, [ell((s*(sx+.014),sy-L-.004,.040), .024,.023,.023)], lo(dam)); F.part(bn, [ell((s*(sx+.013),sy-L-.004,.059), .012,.011,.006)], '#f4bfa4')
    for s, bn in ((1,'legA'), (-1,'legB')): F.part(bn, [cap((s*lx,hp+.004,0), (s*lx*1.10,.030,.004), .031,.029)], lo(long)); F.part(bn, [ell((s*lx*1.14,.019,.018), .031,.020,.039)], lo(dam))
    if hoa:
        c = (.052*dau, hy+hr*.80, hr*.42); F.part('head', [ell((c[0]+.017*math.cos(a), c[1]+.017*math.sin(a), c[2]), .0125,.0125,.008) for a in np.linspace(0,6.283,6)[:-1]], '#f6a8bc'); F.part('head', [ell((c[0],c[1],c[2]+.005), .010,.010,.008)], '#ffd060')
    if choi: F.part('head', lock([(0,hy+hr*.84,.006),(.006,hy+hr*1.16,.014),(.026,hy+hr*1.20,.018)], .012, .004) + lock([(-.004,hy+hr*.84,.004),(-.014,hy+hr*1.08,.010),(-.030,hy+hr*1.06,.012)], .010, .003), lo(dam))
    def st(o): crease(o, [(-.017,hy-hr*.56,hr*1.12), (0,hy-hr*.63,hr*1.15), (.017,hy-hr*.56,hr*1.12)], .003, .0014)
    eye_parts(F, hr*.40, hy+hr*.12, mat[0], mat[1], '#3a2620', '#8a5438', '#f0b878', ink='#33222c', lash=hoa)
    F.detail('head', [ell((0,hy-hr*.18,0), .021,.0145,.012)], '#4a3640', snap=(0,hy-hr*.18), lift=.004); F.detail('head', [ell((-.007,hy-hr*.13,0), .006,.0032,.003)], '#fff6ee', snap=(-.007,hy-hr*.13), lift=.0185, voxel=.0006)
    F.detail('mouth', [ell((0,hy-hr*.58,0), .0125,.0085,.005)], '#e88890', voxel=.0006, snap=(0,hy-hr*.58), lift=.0006)
    for s in (-1,1): F.detail('head', [ell((s*hr*.72,hy-hr*.24,0), .014,.0085,.003)], '#f6a08c', snap=(s*hr*.72,hy-hr*.24), lift=-.0004)
    if may:
        for s in (-1,1): F.detail('head', [cap((s*hr*.26,hy+hr*.54,0), (s*hr*.60,hy+hr*.44,0), .0050,.0036)], '#6e4a3c', snap=(s*hr*.40,hy+hr*.46), lift=.002)
    return F.build(strokes=st)
people_run('/home/user/book/ch15/src/_raw/cast', dict(
    gaubo=(gau, dict(long='#b28261', dam='#8a604c', khan='#458a88', b=1.36, h=.075, dau=.98, may=True)),
    gaume=(gau, dict(long='#c8966c', dam='#a07052', khan='#f0826c', b=1.18, h=.055, dau=1.0, hoa=True)),
    gaube=(gau, dict(long='#dcae7c', dam='#b98658', khan='#f2b84c', b=.92, h=-.018, dau=1.10, choi=True, mat=(.0165, .0205)))))
