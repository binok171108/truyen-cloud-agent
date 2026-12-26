import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch15/src/_raw/props')
# Mọi thứ ở đây vẽ trong cùng không gian với bạn ngỗng bay đầu: +x là phía trước, y lên, z sang bên; bạn sau đứng ở (-.58, 0, ±.58)
def tube_(L, r, c): n = len(L); L = np.array(L)
@P('gio', elev=40, azim=-60)
def f():
    out = []; cam = lambda P_, n: mix('#ff8a2c', '#ffe08a', ss(n[:, 1]+n[:, 0]*.3, -.4, .9)); xam = lambda P_, n: mix('#4a78b0', '#b8d4f0', ss(n[:, 1], -.4, .9))
    L = []; t = np.linspace(0, 1, 74); 
    for sg in (1, -1):
        a = t*2*math.pi*3.6; r = .012+.052*t**.8; C = np.stack([-.045-.60*t, .128+.010*t+r*np.sin(a), sg*(.312+r*np.cos(a)*-1)], 1); n = len(C)   # cuộn: phía ngoài đi lên, phía trong đi xuống
        def g(U, V_, C=C): i = np.clip(np.round(U*(n-1)).astype(int), 0, n-1); T = np.gradient(C, axis=0)[i]; T /= np.linalg.norm(T, axis=1)[:, None]; A_ = np.cross(T, [1., 0, 0]); A_ /= np.linalg.norm(A_, axis=1)[:, None]; B_ = np.cross(T, A_); q = V_*2*math.pi; w = (.0130*(1-.45*U)*np.minimum(1, (1-U)*9+.1))[:, None]; return C[i]+(A_*np.cos(q)[:, None]+B_*np.sin(q)[:, None])*w
        L.append(grid('xoay'+('a' if sg > 0 else 'b'), g, n, 7, lambda P_, n_, sg=sg: mix('#5a8cc8', '#ffb03c', ss(sg*P_[:, 2], .285, .330)), flip=False))
    out += [fuse('xoay', L, (0, .128, 0))]
    def mui(x, z, y0, y1, w): s = 1 if y1 > y0 else -1; h = abs(y1-y0)*.42; return [cap((x, y0, z), (x, y1-s*h, z), w*.40, w*.48)] + [lathe([(0, 0), (w*1.3, 0), (0, h)], (x, y1-h, z), n=18) if s > 0 else lathe([(0, 0), (w*1.3, h), (0, h*1.01)], (x, y1, z), n=18)]
    out.append(sculpt('len', [([mui(x, sg*z, -.30, -.06, .037) for sg in (1, -1) for x, z in ((-.28, .42), (-.50, .40), (-.40, .60), (-.66, .54))], cam)], .0075, tris_max=2600))
    out.append(sculpt('xuong', [([mui(x, z, .45, .245, .034) for x, z in ((-.30, 0), (-.50, .11), (-.50, -.11), (-.70, 0))], xam)], .0070, tris_max=1500)); return out
@P('vong', elev=60, azim=-60)   # vòng sáng nét đứt đánh dấu chỗ đứng
def f():
    out = []
    for nm, x, z in (('v1', -.58, .58), ('v2', -.58, -.58), ('v3', -1.16, 1.16), ('v4', -1.16, -1.16)):
        R = .20; s = [cap((x+R*math.cos(a+k*.13), .0, z+R*math.sin(a+k*.13)), (x+R*math.cos(a+(k+1)*.13), .0, z+R*math.sin(a+(k+1)*.13)), .019) for a in np.linspace(0, 2*math.pi, 11)[:-1] for k in (0, 1, 2)]; out.append(sculpt(nm, [(s, lambda P_, n: mix('#f08a1c', '#ffd048', ss(n[:, 1], -.2, .9)))], .0080, tris_max=1000, pivot=(x, .0, z)))
    return out
P.run()
