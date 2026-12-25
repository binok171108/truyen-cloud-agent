import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch21/src/_raw/props')
CORAL, MINT, BUT, SKY, LIL, PINK = '#f58d78', '#7fcdb4', '#ffd166', '#8fb6f0', '#c79ee6', '#f6a6c2'
def br(cx, y, cz, nx, nz, u, h):   # our own brick: soft corners, low domed button studs
    p = [box((cx, y+h/2, cz), nx*u/2-.003, h/2, nz*u/2-.003, u*.22)]
    for i in range(nx):
        for j in range(nz):
            x, z = cx+(i-(nx-1)/2)*u, cz+(j-(nz-1)/2)*u; p += [cyl((x,y+h-.004,z), (x,y+h+u*.13,z), u*.29), ell((x,y+h+u*.13,z), u*.29, u*.1, u*.29)]
    return p
def bcol(c, top): return lambda P_, n: mix(mix(c, '#ffffff', .0), mix(c, '#ffffff', np.array([.42]))[0], ss(P_[:,1], top-.004, top+.01))
def brick(nm, c, nx, nz, u, h, piv=None, at=(0,0,0), tm=1500): return sculpt(nm, [(br(at[0], at[1], at[2], nx, nz, u, h), bcol(c, at[1]+h))], u*.065, tris_max=tm, pivot=piv or (0,0,0), clay_amp=.0006)
# ── khu a
@P('thaplech')
def f():   # five plain smooth blocks, each its own node so that they tumble
    out = []
    for k, (c, w) in enumerate(((SKY,.075), (BUT,.07), (CORAL,.065), (MINT,.06), (LIL,.055))): y = .047+.094*k; out.append(sculpt(f'k{k}', [(box((.006*(k%2),y,0), w,.045,w*.8,.014), grad(c, tex(c), y-.05, y+.05))], .0062, tris_max=420, pivot=(.006*(k%2),y,0)))
    return out
def tex(c): return '#%02x%02x%02x' % tuple(int(v*255) for v in mix(c, '#ffffff', np.array([.3]))[0])
for n, c, nx in (('gA', CORAL, 3), ('gB', BUT, 2), ('gC', MINT, 3), ('gD', SKY, 2)): P(n)(lambda c=c, nx=nx: brick('g', c, nx, 2, .05, .048))
@P('hop')
def f():   # tidy-up box with a rope handle and a brick picture on the front
    W_ = wood('#e6bc80', '#b4804f', 40, 0); t = .012
    return sculpt('hop', [([box((0,t,0), .19,t,.13,.006), box((0,.1,-.125), .19,.095,t*.7,.006), box((-.185,.1,0), t*.7,.095,.13,.006), box((.185,.1,0), t*.7,.095,.13,.006), box((0,.085,.125), .19,.08,t*.7,.006)], W_), ([box((0,.165,.128), .192,.012,.014,.006), box((0,.195,-.125), .192,.012,.014,.006)], '#4a94ac'), (box((0,.085,.136), .045,.026,.006,.008), CORAL), ([ell((x,.116,.136), .011,.009,.006) for x in (-.026,0,.026)], '#ffc4b4')], .0068, tris_max=1700)
@P('nha')
def f():   # little brick house: rows of our bricks, a door, a roof of steps
    u = .044; h = .04; p = []; C = (MINT, BUT, CORAL, LIL)
    for r in range(4):
        q = [box((x*u, h*(r+.5), 0), u*w/2-.002, h/2-.001, u*1.0, .008) for x, w in (((-2,2),(2,2)) if r < 3 else ((0,6),))]; p.append((q, C[r % 2]))
    for r in range(3): p.append((br(0, h*(4+r), 0, 6-2*r, 2, u, h), CORAL if r % 2 == 0 else tex(CORAL)))
    p += [(box((0,h*1.5,.02), u*.95,h*1.5,.018,.004), '#4a94ac'), (ball((.018,h*1.4,.042), .006), BUT), (br(0, h*7, 0, 1, 1, u, h), BUT)]
    return sculpt('nha', p, .0056, tris_max=2600)
# ── khu b · vịt gỗ
def wh(cx, cy, cz): return [(cyl((cx,cy,cz-.013), (cx,cy,cz+.013), .05), '#e8705c'), (cyl((cx,cy,cz+.01), (cx,cy,cz+.018), .036), '#ffdf9c'), (cyl((cx,cy,cz+.014), (cx,cy,cz+.026), .012), '#4a94ac'), ([ell((cx+math.cos(a)*.024,cy+math.sin(a)*.024,cz+.018), .0065,.0065,.003) for a in np.linspace(0,6.28,5,endpoint=False)], '#4a94ac')]
@P('vitgo')
def f():   # pull-along wooden duck, faces +x; the two near wheels are separate
    W1 = wood('#f4c96c', '#d89c44', 26, 1)
    a = sculpt('than', [([ell((-.01,.2,0), .135,.082,.062), cap((-.11,.22,0), (-.18,.275,0), .034,.014), cap((.075,.23,0), (.1,.3,0), .042,.036)], W1), (ell((.105,.335,0), .064,.06,.054), '#4f9c88'), (ring((.092,.285,0), .037,.008), '#fff6e0'), ([ell((.178,.325,0), .036,.012,.028), ell((.172,.314,0), .028,.009,.024)], '#f08c4c'), (ell((-.03,.21,.058), .07,.04,.014,(0,0,14)), '#e88a5c'), (box((0,.092,0), .15,.018,.05,.01), '#4a94ac'), ([cyl((s*.085,.05,-.074), (s*.085,.05,.05), .009) for s in (-1,1)], '#c89460'), ([cyl((s*.085,.05,-.082), (s*.085,.05,-.058), .05) for s in (-1,1)], '#e8705c'), ([box((s*.085,.075,0), .012,.026,.04,.004) for s in (-1,1)], '#4a94ac'),
        (tube([(.15,.092,0), (.2,.06,.01), (.26,.02,.02), (.33,.012,.01), (.4,.012,.02)], .0055), '#fff0d0'), (ball((.41,.018,.02), .018), '#e8705c')], .0062, tris_max=3000)
    e = sculpt('mat', [([ell((.128,.347,.046), .0095,.0125,.007)], '#33283a')], .0024, tris_max=260, clay_amp=0)
    return [a, e] + [sculpt(f'b{k}', wh(x,.05,.07), .0046, tris_max=800, pivot=(x,.05,.07)) for k, x in ((1,-.085), (2,.085))]
for n in ('banhxe1', 'banhxe2'): P(n)(lambda: sculpt('b', wh(0,0,0), .0046, tris_max=800))
@P('mayep')
def f():   # plastic press, 1947: hopper, big screw wheel, clamp that closes, gauge. Grown-ups only
    T = '#4f94a4'; D_ = '#3f7486'
    body = sculpt('than', [([box((0,.2,0), .42,.2,.24,.03)], T), (box((0,.425,0), .44,.03,.26,.014), '#dfe8ec'), ([box((-.3,.72,-.04), .09,.28,.14,.03), box((.0,.98,-.04), .39,.07,.15,.03)], T), (cyl((.3,.45,-.02), (.3,.95,-.02), .035), '#dfe8ec'), (cyl((-.08,.45,-.02), (-.08,.95,-.02), .03), '#dfe8ec'), (lathe([(.05,0), (.06,.05), (.16,.2), (.17,.22), (.14,.22), (.04,.05), (0,.05)], (-.28,1.03,-.04)), '#f0b84a'), (box((.1,.5,0), .17,.045,.12,.01), D_), ([box((x,.2,.245), .13,.12,.012,.01) for x in (-.2,.2)], D_), ([ball((x,.3,.262), .02) for x in (.12,.2,.28)], '#f0b84a'), (box((-.2,.2,.262), .08,.05,.006,.004), '#fff6e0')], .014, tris_max=2600)
    dial = sculpt('dongho', [(cyl((-.3,.8,.1), (-.3,.8,.135), .07), '#fff6e0'), (ring((-.3,.8,.13), .07,.012,axis='z'), '#f0b84a'), (cap((-.3,.8,.142), (-.27,.835,.142), .007), '#e0604c')], .0062, tris_max=800)
    ram = sculpt('chay', [(box((.1,.76,0), .17,.05,.12,.014), '#f0a058'), (cyl((.1,.8,0), (.1,.96,0), .045), '#dfe8ec')], .011, tris_max=700, pivot=(.1,.76,0))
    whl = sculpt('banh', [(ring((.1,1.0,.16), .13,.02,axis='z'), '#e8705c'), ([cap((.1,1.0,.16), (.1+math.cos(a)*.13,1.0+math.sin(a)*.13,.16), .012) for a in np.linspace(0,6.28,5,endpoint=False)], '#e8705c'), (cyl((.1,1.0,.08), (.1,1.0,.19), .03), '#dfe8ec')], .009, tris_max=1100, pivot=(.1,1.0,.16))
    out = [body, dial, ram, whl]
    for k, (x, c) in enumerate(((.02, CORAL), (.1, BUT), (.18, MINT))): out.append(sculpt(f'vien{k}', [(br(x,.545,.03,2,2,.034,.032), bcol(c,.577))], .0042, tris_max=520, pivot=(x,.545,.03), clay_amp=0))
    return out
# ── khu c · gạch rỗng, gạch có ống
U, H = .1, .11
def shell(nm, c, tubes, w=.013, **k):   # origin = middle of the brick; hollow below, studs on top. 3 x 2 studs
    X, Z = 1.5*U-.003, U-.003; y1 = H/2
    p = [box((0,y1-w,0), X,w,Z,.018), box((0,0,Z-w), X,y1,w,.012), box((0,0,-Z+w), X,y1,w,.012), box((X-w,0,0), w,y1,Z,.012), box((-X+w,0,0), w,y1,Z,.012)] + [q for i in (-1,0,1) for j in (-.5,.5) for q in (cyl((i*U,y1-.004,j*U), (i*U,y1+.013,j*U), .029), ell((i*U,y1+.013,j*U), .029,.009,.029))]
    return sculpt(nm, [(p, bcol(c, y1))], .0056, tris_max=2600, clay_amp=0, **k)
TCOL = lambda P_, n: mix('#ef6f5a', '#ffb09c', ss(n[:,1]+n[:,2]*.4, -.4, .9))
def ong(nm, xs):   # hollow round tubes built from an open outline (a ring of small staves)
    p = [box((x+math.cos(a)*.0355,-.004,math.sin(a)*.0355), .0062,.048,.0062,.003,(0,-math.degrees(a),0)) for x in xs for a in np.linspace(0,2*math.pi,22,endpoint=False)]
    return sculpt(nm, [(p, TCOL)], .0036, tris_max=900*len(xs), clay_amp=0)
@P('gachto')
def f(): return [shell('glass', '#8fdcc6', False), ong('ong', (-.05,.05))]
for n in ('ongA', 'ongB'): P(n)(lambda: ong('o', (0,)))
@P('gachduoi')
def f(): return sculpt('g', [(br(0,0,0,3,2,U,H), bcol(BUT,H))], .0056, tris_max=2600, clay_amp=.0004)
for n, c in (('r1', SKY), ('r2', CORAL), ('r3', BUT), ('r4', MINT)): P(n)(lambda c=c: shell('g', c, False, .011))   # hollow old bricks
@P('gachcu')
def f(): return shell('g', '#ef8a78', False, .012)
@P('thapchac')
def f():   # tall tower of new bricks, one solid clicked-together piece
    p = []; y = 0
    for k, (c, dx) in enumerate(((SKY,0), (CORAL,.05), (BUT,0), (MINT,-.05), (LIL,0), (PINK,.05))): p.append((br(dx,y,0,3,2,U,H*.86), bcol(c,y+H*.86))); y += H*.86
    return sculpt('thap', p, .0088, tris_max=4200)
P.run()
