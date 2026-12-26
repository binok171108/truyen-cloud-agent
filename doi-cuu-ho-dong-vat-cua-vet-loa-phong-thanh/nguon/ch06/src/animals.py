import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch06')
# Cá heo mũi chai Ấn Độ Dương – Thái Bình Dương (Tursiops aduncus): lưng xám đậm, sườn xám, bụng gần trắng có đốm, vây lưng cao cong, mõm mập, môi hơi hồng. Dài .50, đầu hướng +x
J = dict(root=(None, (0, 0, 0)), than=('root', (.03, .120, 0)), dau=('than', (.128, .118, 0)), ham=('dau', (.176, .1035, 0)), duoi1=('than', (-.055, .122, 0)), duoi2=('duoi1', (-.140, .124, 0)), quat=('duoi2', (-.216, .124, 0)),
         vayA=('than', (-.005, .160, 0)), vayB=('than', (-.005, .160, 0)), nguc=('than', (.098, .092, .038)), nguc2=('than', (.098, .092, -.038)))
D0, D1, S0, S1, BE, HO = '#50647a', '#3e5066', '#879cb0', '#9db1c2', '#f4f3ee', '#f0b8b4'
def da(P, n):      # áo choàng sẫm trên lưng, sườn xám, bụng sáng có đốm nhỏ
    x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); w = .003*nz3(P, 26, 4)
    cape = .139+.020*np.exp(-((x+.02)/.07)**2)*-1+.10*np.clip(x-.10, 0, .1)*-.25+w; c = mix(S0, S1, ss(-y, -.135, -.095)); c = mix(c, mix(D1, D0, ss(n[:, 1], .2, .95)), ss(y-cape, -.007, .010))
    bel = .094-.030*ss(-x, .06, .17)+.006*ss(x, .10, .15)+w; c = mix(c, BE, ss(bel-y, -.005, .008)); c = mix(c, '#a8c4d8', ss(np.sin(x*24+1.3)*np.sin(z*60)*0+n[:, 1], .80, 1)*.35)
    sp = ss(nz3(P*np.array([1, 1.3, 1]), 150, 8), .50, .66)*ss(bel-y, .002, .010)*ss(.10-x, 0, .03)*ss(x, -.13, -.09); c = mix(c, '#a4b6c4', sp*.75)
    ey = ss(-np.abs(y-.1125-(x-.155)*-.35), -.0045, -.0015)*ss(x, .108, .118)*ss(.150-x, 0, .008)*ss(z, .025, .032); return mix(c, D0, ey*.7)
def dau(P, n):
    x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); c = da(P, n); c = mix(c, D0, ss(-np.hypot((x-.160)*.8, y-.1235)-.0, -.019, -.010)*ss(z, .02, .028)*.55)
    c = mix(c, '#9cb4c8', ss(-np.abs(z-.006-.10*np.clip(x-.17, 0, .04)), -.0035, -.0012)*ss(x, .165, .172)*ss(.206-x, 0, .008)*ss(y, .132, .138)*.75)      # hai vệt sáng từ lỗ thở ra trán
    lip = ss(-(y-.1085-.012*ss(.182-x, 0, .02)), -.0040, -.0012)*ss(x, .172, .180); return mix(c, HO, lip*.85)
XS, YS, RY, RZ = zip(*((-.222, .124, .0085, .0060), (-.195, .124, .0135, .0085), (-.160, .1238, .0215, .0130), (-.120, .1230, .0315, .0215), (-.080, .1220, .0405, .0325), (-.035, .1200, .0490, .0430), (.010, .1180, .0530, .0495), (.050, .1165, .0530, .0510), (.088, .1165, .0500, .0490), (.122, .1180, .0450, .0440), (.150, .1200, .0395, .0385), (.172, .1215, .0320, .0320)))
@A('caheo', J, tall=.26, reach=.285, azim=-24, elev=8, q=80)
def f(F):
    def tham(P):      # thân thoi trơn mượt theo trục x
        x = np.clip(P[:, 0], XS[0], XS[-1]); cy, ry, rz = (np.interp(x, np.linspace(XS[0], XS[-1], 60), np.convolve(np.pad(np.interp(np.linspace(XS[0], XS[-1], 60), XS, a), 3, 'edge'), np.ones(7)/7, 'valid')) for a in (YS, RY, RZ)); d = np.sqrt(((P[:, 1]-cy)/ry)**2+(P[:, 2]/rz)**2); ex = np.maximum(XS[0]-P[:, 0], P[:, 0]-XS[-1]); r = np.minimum(ry, rz); return np.maximum((d-1)*r, 0*r-1)*(ex <= 0)+np.where(ex > 0, np.hypot(np.maximum((d-.0)*r-r*np.sqrt(np.clip(1-(ex/r)**2, 0, 1)), -1)*0+np.maximum((d-1)*r, 0), 0)+np.maximum(ex-r*.8*np.sqrt(np.clip(1-np.minimum(d, 1)**2, 0, 1)), -r), 0)
    F.part('than', field([sdf(lambda P: np.maximum(np.maximum(tham(P), P[:, 0]-.150), -.228-P[:, 0])), ell((.150, .1200, 0), .036, .0385, .0380), ell((.178, .1290, 0), .0300, .0270, .0270), ell((.170, .1130, 0), .026, .0230, .0260), cap((.196, .1130, 0), (.2420, .1100, 0), .0125, .0095)], k=.010), dau, 'than', tris=4300, voxel=.0022, density=1.25, tint=(.5, .56, .66), weights=chain(['quat', 'duoi2', 'duoi1', 'than', 'dau'], 0, [-.222, -.150, -.070, .000, .150]), box=((-.236, .055, -.060), (.258, .182, .060)))
    F.part('ham', field([cap((.180, .1010, 0), (.2380, .0995, 0), .0125, .0080), ell((.186, .1005, 0), .018, .011, .0185)], k=.008), lambda P, n: mix(mix(BE, '#dfe4e4', ss(-P[:, 0], -.24, -.18)), HO, ss(P[:, 1], .1030, .1070)*.9), 'ham', tris=420, voxel=.0018, density=1.4)
    F.part('mieng', field([cap((.236, .1050, 0), (.196, .1048, 0), .0098, .0140), cap((.196, .1048, 0), (.172, .1085, 0), .0140, .0140)], clip=lambda P: np.abs(P[:, 1]-np.interp(P[:, 0], [.170, .184, .196, .24], [.1130, .1078, .1055, .1048]))-.0011), '#5a5468', 'dau', tris=260, voxel=.0012, occl=False, cull=False) if 0 else None
    for s in (1, -1):   # nét cười: khe miệng cong lên phía mắt
        q = [(.2440, .1040, s*.0066), (.226, .1036, s*.0117), (.208, .1036, s*.0148), (.194, .1048, s*.0218), (.182, .1080, s*.0284), (.1740, .1118, s*.0318)]
        F.part('mieng', field([tube(q, .0013)], k=.001), '#4c4a60', 'dau', tris=170, voxel=.0008, cull=False, occl=False)
        eye3(F, (.161, .1240, s*.0312), .0114, 'dau', '#4a3024', s, ring='#33475f', look=(.3, .2))
        # vây ngực
        def ng(P, s=s): u = np.clip(((P-np.array([.106, .090, s*.036])) @ np.array([-.62, -.52, s*.587]))/.078, -.1, 1); return u
        a, b, c_ = np.array([.108, .092, s*.036]), np.array([.086, .070, s*.066]), np.array([.052, .050, s*.082])
        def vn(P, a=a, b=b, c_=c_, s=s):
            d = c_-a; L = np.linalg.norm(d); d = d/L; nn = np.cross(d, [1, 0, .15*s]); nn /= np.linalg.norm(nn); w = np.cross(nn, d); q = P-a; u = q @ d/L; X = q @ w; Y = q @ nn; ww = .0165*np.sqrt(np.clip(1-(np.clip(u, 0, 1)*1.02-.18)**2/.72, 0, 1)); bend = .010*np.sin(np.clip(u, 0, 1)*math.pi); X = X-bend*(1 if w[0] > 0 else -1); return np.maximum(np.maximum(np.abs(X)-ww, np.maximum(-u-.05, u-1.01)*L), np.abs(Y)-.0046*(1-.6*np.clip(u, 0, 1)))*.8
        F.part('nguc', field([sdf(vn)]), lambda P, n: mix(D0, S0, ss(P[:, 1], .055, .092)*.7), 'nguc' if s > 0 else 'nguc2', tris=360, voxel=.0017, box=((.030, .036, min(s*.022, s*.100)), (.135, .112, max(s*.022, s*.100))), cull=False, occl=False)
    F.part('lotho', field([ell((.158, .1585, 0), .0042, .0020, .0068)]), '#23303f', 'dau', tris=90, voxel=.0010, cull=False, occl=False); F.part('vien', field([ring((.158, .1580, 0), .0062, .0014, 'y')]), '#33485e', 'dau', tris=170, voxel=.0009, cull=False, occl=False)
    def fin(P, khuyet):   # vây lưng cao, cong về sau; khuyet: hai vết khuyết ở mép sau
        t = (P[:, 1]-.155)/.066; q = np.clip(t, 0, 1); lead = .044-.090*q**1.35; tr = -.044+.013*np.sin(math.pi*q)-.010*q; d = np.maximum(np.maximum(P[:, 0]-lead, tr-P[:, 0]), np.maximum(-t-.15, t-1)*.066)*.75
        if khuyet: d = np.maximum(d, np.maximum(.0078-np.hypot(P[:, 0]+.0255, P[:, 1]-.183), .0062-np.hypot(P[:, 0]+.0330, P[:, 1]-.2005)))
        return np.maximum(d, np.abs(P[:, 2])-.0062*(1-q*.75))
    for nm, kh in (('vayA', 0), ('vayB', 1)): F.part(nm, field([sdf(lambda P, kh=kh: fin(P, kh))]), lambda P, n: mix(D0, D1, ss(P[:, 1], .165, .215)), nm, tris=420, voxel=.0017, box=((-.060, .144, -.010), (.045, .226, .010)), cull=False, occl=False)
    def quat(P):      # vây đuôi nằm ngang
        z = np.clip(np.abs(P[:, 2])/.068, 0, 1); lead = -.208-.046*z**1.5; tr = -.2455-.018*np.sin(math.pi*np.clip(z*1.15, 0, 1))-.011*z**2; e = np.maximum(np.maximum(P[:, 0]-lead, tr-P[:, 0]), np.abs(P[:, 2])-.068)*.75; return np.maximum(e, np.abs(P[:, 1]-.124)-.0055*(1-z*.75))
    F.part('quat', field([sdf(quat)]), lambda P, n: mix(D1, D0, ss(P[:, 0], -.262, -.215)), 'quat', tris=520, voxel=.0018, box=((-.275, .112, -.074), (-.200, .136, .074)), cull=False, occl=False)
A.run()
