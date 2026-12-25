"""Parametric story people and puppies, painted version: same human(...) / puppy(...) arguments as people.py, built with figlib.py
(separate crisp shells + one painted 1024 px texture instead of vertex colour).   Usage in a chapter's src/cast.py:
    from people2 import *          # instead of: from people import *
    people_run(OUT, dict(name=(human, dict(...)), ...))
"""
from figlib import *

def fabric(c, amt=.30, seed=3):
    """soft folds, a fine weave and lighter upper sides on any garment colour"""
    g = colfn(c)
    def f(P, n):
        k = np.asarray(g(P, n), float); fold = ss(nz3(P * np.array([1.0, .35, 1.0]), 46, seed, 2), .0, 1.0)[:, None]; k = k * (1 - amt * .55 * fold * (1 - np.array([.74, .66, .80])))
        k = k * (1 + .018 * np.sin(P[:, 0:1] * 900) * np.sin(P[:, 1:2] * 900)); return np.clip(k + (1 - k) * (ss(n[:, 1], .1, 1.0) * .16)[:, None], 0, 1)
    return f
class Figure(Fig):
    def __init__(self, name, J): super().__init__(name, J); self.k = .56; self.lines = []; self.nh = 0; self.face = None
    def part(self, bone, prims, color, clip=None, **kw):
        limb = bone.startswith(('arm', 'leg')); first = bone == 'head' and not any(p['bone'] == 'head' for p in self.parts); nm = 'head' if first else f'{bone}{len(self.parts)}'
        skin = isinstance(color, str) and color == getattr(self, 'skin', None)
        c = self.face if first and self.face else (color if skin or bone == 'head' and not isinstance(color, str) else fabric(color))
        kw = {**dict(tris=None, density=1.45 if first else 1.0, ao=.9, occl=not bone.startswith('arm')), **kw}
        super().part(nm, None, c, bone, **kw); self.parts[-1]['prims'] = flat(prims); self.parts[-1]['kk'] = .012 if first else .007; self.parts[-1]['clipy'] = clip
    def hair(self, prims, col, c, f):
        dark = mix(col, '#2a1a34', np.array([.42]))[0]; hi = mix(col, '#fff4e0', np.array([.55]))[0]; cr = (.004, c + .092 * f, -.012 * f); L = 0.299 * hexrgb(col)[0] + .587 * hexrgb(col)[1] + .114 * hexrgb(col)[2]
        self.part('head', prims, hair_paint(col, dark, hi, cr, 28, (.50, .13), 4, .30 + .35 * min(1, L * 1.6)), density=1.1, tint=(.62, .50, .62)); self.parts[-1]['kk'] = .010; self.parts[-1]['disp'] = strands(cr, 26, .0016 * f, 3)
    def detail(self, bone, prims, color, voxel=0.0009, snap=None, lift=0.0, dz=None): self.parts.append(dict(name=f'd{len(self.parts)}', f=None, prims=flat(prims(0) if callable(prims) else prims), kk=.0015, color=color, voxel=max(.0008, voxel * 1.1), tris=700 if len(flat(prims(0) if callable(prims) else prims)) > 12 else None, density=1.2, ao=0, box=None, cull=False, tint=np.array((1, 1, 1.)), smooth=1, occl=False, weights=None, bone=bone, snap=snap, lift=lift))
    def build(self, strokes=None, **kw):
        if strokes: strokes(self)
        lines = [l for l in self.lines if l[2] > 0]
        def grooves(P):
            g = np.zeros(len(P))
            for pts, r, d in lines:
                for a, b in zip(pts[:-1], pts[1:]): g = np.minimum(g, -d * np.clip(1 - seg3(P, a, b) / r, 0, 1) ** 1.5)
            return g
        def groove_col(c):
            def f(P, n):
                k = np.asarray(colfn(c)(P, n), float)
                for pts, r, d in lines:
                    for a, b in zip(pts[:-1], pts[1:]): k = k * (1 - (ss(1 - seg3(P, a, b) / (r * .8), 0, 1) * .22)[:, None] * np.array([.8, 1, .8]))
                return k
            return f
        spine = [p for p in self.parts if p['bone'] == 'spine' and p.get('prims') and p.get('snap') is None]
        for p in self.parts:
            if p['f'] is not None: continue
            if p.get('snap') is not None: continue
            dsp = p.get('disp'); cy = p.get('clipy'); p['f'] = field(p['prims'], k=p['kk'], disp=grooves if p in spine and lines else dsp, clip=(lambda P, cy=cy: P[:, 1] - cy) if cy else None)
            if p in spine and lines: p['color'] = groove_col(p['color'])
        solid_ = [p['f'] for p in self.parts if p['f'] is not None and p['occl']]
        for p in self.parts:          # small pieces slide along z until they sit on the figure
            if p.get('snap') is None: continue
            x, y = p['snap']; z = np.linspace(.20, 0, 201); Q = np.stack([np.full(201, x), np.full(201, y), z], 1); d = np.min(np.stack([g(Q) for g in solid_], 1), 1); hit = np.nonzero(d <= 0)[0]; z0 = z[hit[0]] if len(hit) else .05
            f0 = field(p['prims'], k=p['kk']); zz = np.linspace(-.08, .20, 281); R = [f0(np.stack([np.full(281, x + dx), np.full(281, y + dy), zz], 1)) for dx in (-.004, 0, .004) for dy in (-.004, 0, .004)]; back = min([zz[np.nonzero(r <= 0)[0][0]] for r in R if (r <= 0).any()] or [0]); off = z0 + p['lift'] - back - .0012
            p['f'] = (lambda P, f0=f0, off=off: f0(P - np.array([0, 0, off]))); p['cullz'] = off
        return super().build(self.path)
def seg3(P, a, b):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; t = np.clip(((P - a) @ ab) / max(1e-12, ab @ ab), 0, 1); return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)
def crease(F, pts, r, depth): F.lines.append((pts, r * 1.3, depth * 1.6))
def ridge(F, pts, r, h): crease(F, pts, r, -h)

def human(name, age='adult', skin='#f8d6bc', hair='short', hair_col='#72585c', beard=None, hat=None, hat_col='#e0794f', hat_col2='#fcf8f0',
          top='shirt', top_col='#fcf6ea', top_col2='#7ab4ec', bottom='pants', bottom_col='#7d8fb4', shoes='#8a6250', glasses=None, extras=(), glove_col='#f0e4d0', coat_len=None,
          eye='#3a2a2e', blush='#f4a0a0', brows=True, sleeves=True, stout=1.0, smile=True):
    """age: kid|adult|old. hair: short side bun long bob bald curly topknot ponytail wig braids none. beard: moustache goatee full white-full.
    hat: beanie flatcap chef scholar beret straw bandana bowler hood nemes turban band police skull. top: shirt vest coat robe labcoat tunic sweater dress uniform kimono.
    bottom: pants knickers skirt robe shorts. glasses: colour. extras: apron tie bowtie scarf belt braces collar badge necklace pocketpen sash."""
    kid = age == 'kid'
    if kid: hy, hr, nk, sy, sx, hp, lx = .275, .1, .182, .168, .054, .078, .026
    else: hy, hr, nk, sy, sx, hp, lx = .425, .092, .335, .304, .064 * (0.7 + .3 * stout), .165, .032
    al = .062 if kid else .108   # arm length
    J = {'root': (None, (0,0,0)), 'spine': ('root', (0, hp, 0)), 'head': ('spine', (0, nk, 0)), 'armA': ('spine', (sx, sy, 0)), 'armB': ('spine', (-sx, sy, 0)),
         'legA': ('root', (lx, hp, 0)), 'legB': ('root', (-lx, hp, 0)), 'mouth': ('head', (0, hy - hr*.31, hr*.98)), 'eyes': ('head', (0, hy, hr*.94))}
    F = Figure(name, J); f = hr / .1; F.path = _path(name); F.skin = skin; bc = (hair_col if hair != 'none' and beard != 'white-full' else ('#d8d0c8' if beard == 'white-full' else '#6a5058'))
    F.face = face_paint(skin, blush, None, mix(bc, '#3a2030', np.array([.25]))[0] if brows else None, [(.0235*f, hy + .0310*f), (.036*f, hy + .0335*f), (.049*f, hy + .0292*f)] if brows else None, bl=(.056*f, hy - .028*f, .0165*f, .0095*f), nose=(hy - .017*f, .4, '#e98f7c')); Y = lambda t: hp + (nk - hp) * t; tw = (.057 if kid else .062) * stout; td = .048 * (1 if kid else 1.02) * stout
    # head
    F.part('head', [ell((0, hy, 0), hr, hr, hr*.97), ell((0, hy - .026*f, .03*f), .086*f, .06*f, .068*f), cap((0, nk - .01, 0), (0, nk + .03, 0), .026*f)], skin)
    for s in (-1, 1): F.part('head', [ell((s*hr*.98, hy - .008*f, 0), .014*f, .02*f, .012*f)], mix(skin, '#e8a888', np.array([.35]))[0].tolist() and (lambda P, n: np.tile(mix(skin, '#e8a888', .35), (len(P), 1))))
    # hair
    H = []; cap0 = [ell((0, hy + .026*f, -.012*f), .107*f, .088*f, .1*f)]
    under = hat in ('chef', 'flatcap', 'beret', 'straw', 'bowler', 'scholar', 'police', 'beanie', 'skull')
    def bangs(n=7, y=.05, drop=.014, z=.078): return [cap(((-.06 + k*.12/(n-1))*f, hy + (y + .012)*f, (z - .012 - abs(k-(n-1)/2)*.004)*f), ((-.06 + k*.12/(n-1) + .003)*f, hy + (y - drop + .004*(k % 2))*f, (z + .012 - abs(k-(n-1)/2)*.006)*f), .011*f) for k in range(n)]
    sides = [cap((s*.093*f, hy + .035*f, .028*f), (s*.098*f, hy - .008*f, .036*f), .013*f) for s in (-1, 1)]
    if hair == 'short': H = cap0 + bangs() + sides
    elif hair == 'side': H = cap0 + [ell((-.03*f, hy + .083*f, .045*f), .06*f, .03*f, .045*f, rot=(20, 0, 18)), ell((.05*f, hy + .078*f, .04*f), .045*f, .028*f, .045*f, rot=(20, 0, -20))] + sides
    elif hair == 'curly':
        r_ = random.Random(3); H = cap0 + [ball((math.cos(a)*.088*f*math.sin(b), hy + (.03 + .085*math.cos(b))*f, (-.012 + math.sin(a)*.085*math.sin(b))*f), .024*f) for a in np.linspace(0, 6.28, 12, endpoint=False) for b in (.35, .85, 1.35) if not (math.sin(a) > .35 and b > 1.0)]
    elif hair == 'bun': H = cap0 + bangs(5, .056, .008) + sides + [ball((0, hy + .108*f, -.045*f), .036*f)]
    elif hair == 'topknot': H = cap0 + [ball((0, hy + .125*f, -.012*f), .026*f), cap((0, hy + .09*f, -.012*f), (0, hy + .11*f, -.012*f), .016*f)] + sides
    elif hair == 'bob': H = cap0 + bangs(7, .046, .012) + [ell((s*.092*f, hy - .02*f, -.002*f), .026*f, .06*f, .045*f) for s in (-1, 1)] + [ell((0, hy - .02*f, -.06*f), .09*f, .065*f, .045*f)]
    elif hair in ('long', 'braids'):
        H = cap0 + bangs(5, .055, .01) + sides
        if hair == 'long': H += [ell((s*.09*f, hy - .045*f, -.018*f), .028*f, .09*f, .04*f) for s in (-1, 1)] + [ell((0, hy - .055*f, -.062*f), .088*f, .1*f, .04*f)]
        else: H += [ball((s*.105*f, hy - .03*f - k*.026*f, .0), .02*f - k*.0016*f) for s in (-1, 1) for k in range(4)]
    elif hair == 'ponytail': H = cap0 + bangs(5, .055, .01) + sides + [ell((0, hy + .02*f, -.118*f), .03*f, .055*f, .028*f, rot=(-20, 0, 0))]
    elif hair == 'wig':
        H = cap0 + [ell((0, hy + .085*f, .02*f), .07*f, .032*f, .06*f)] + [ball((s*(.1 + .008*(k % 2))*f, hy + (.04 - k*.03)*f, (.012 - .01*(k % 2))*f), .028*f) for s in (-1, 1) for k in range(6)] + [ell((0, hy - .04*f, -.07*f), .09*f, .11*f, .04*f)]
    elif hair == 'bald': H = [ell((s*.088*f, hy + .004*f, -.012*f), .022*f, .036*f, .05*f) for s in (-1, 1)] + [ell((0, hy + .0*f, -.078*f), .07*f, .04*f, .03*f)]
    if H: F.hair(H, hair_col, hy, f)
    # beard / moustache on the head surface
    if beard in ('full', 'white-full', 'goatee'):
        bc = '#f2ece4' if beard == 'white-full' else hair_col
        g = [ell((0, hy - .082*f, .066*f), .034*f, .034*f, .026*f)] if beard == 'goatee' else [ell((0, hy - .08*f, .05*f), .068*f, .044*f, .045*f), ell((0, hy - .115*f, .056*f), .04*f, .042*f, .028*f)] + [cap((s*.09*f, hy - .01*f, .022*f), (s*.066*f, hy - .065*f, .05*f), .016*f) for s in (-1, 1)]
        F.part('head', g, lambda P, n: mix(bc, mix(bc, '#ffffff', .25), ss(np.sin(P[:, 0]*260/f), .2, 1)*.5))
    # hats
    top_y = hy + .06*f
    if hat == 'beanie':
        F.part('head', [ell((0, hy + .075*f, -.008*f), .101*f, .066*f, .099*f), ell((0, hy + .046*f, -.004*f), .114*f, .024*f, .113*f)], lambda P, n: fabric(hat_col)(P, n) * (1 - .20 * ss(np.sin(np.arctan2(P[:, 0], P[:, 2]) * 34), .2, 1) * ss(hy + .068*f - P[:, 1], 0, .003))[:, None]); F.part('head', [ball((0, hy + .15*f, -.01*f), .024*f)], hat_col2)
    elif hat == 'flatcap': F.part('head', [ell((0, hy + .073*f, .002*f), .11*f, .034*f, .112*f), ell((0, hy + .058*f, .09*f), .08*f, .011*f, .046*f)], hat_col)
    elif hat == 'beret': F.part('head', [ell((.014*f, hy + .092*f, -.006*f), .12*f, .028*f, .11*f, rot=(0, 0, -8)), ball((.018*f, hy + .125*f, -.006*f), .012*f)], hat_col)
    elif hat == 'chef':
        F.part('head', [cyl((0, hy + .052*f, -.006*f), (0, hy + .115*f, -.006*f), .094*f, .09*f), *[ball((math.cos(a)*.062*f, hy + .15*f, -.006*f + math.sin(a)*.06*f), .05*f) for a in np.linspace(0, 6.28, 7, endpoint=False)], ball((0, hy + .17*f, -.006*f), .056*f)], '#fdfaf4')
    elif hat == 'scholar':   # Eastern Han / official gauze cap
        F.part('head', [ell((0, hy + .075*f, -.004*f), .1*f, .05*f, .098*f), box((0, hy + .128*f, -.02*f), .058*f, .034*f, .05*f, .014*f)], hat_col); F.part('head', [ring((0, hy + .06*f, -.004*f), .1*f, .009*f)], hat_col2)
    elif hat == 'straw': F.part('head', [ell((0, hy + .06*f, -.004*f), .165*f, .012*f, .16*f), ell((0, hy + .088*f, -.004*f), .094*f, .05*f, .092*f)], lambda P, n: mix('#f2d894', '#d8b060', ss(np.sin(np.hypot(P[:, 0], P[:, 2])*420/f), .1, .9)*.6)); F.part('head', [ring((0, hy + .072*f, -.004*f), .095*f, .009*f)], hat_col)
    elif hat == 'conical': F.part('head', [lathe([(0, .0), (.165*f, .0), (.165*f, .008*f), (.0, .1*f)], (0, hy + .05*f, -.004*f))], lambda P, n: mix('#f2dca4', '#cfa662', ss(np.sin(np.hypot(P[:, 0], P[:, 2])*380/f), .1, .9)*.6))
    elif hat == 'bandana': F.part('head', [ell((0, hy + .05*f, -.01*f), .108*f, .064*f, .103*f), ell((0, hy + .02*f, -.112*f), .03*f, .022*f, .02*f)], speck(hat_col, hat_col2, 90/f, .45))
    elif hat == 'bowler': F.part('head', [ell((0, hy + .058*f, -.002*f), .135*f, .012*f, .13*f), ell((0, hy + .094*f, -.004*f), .09*f, .058*f, .09*f)], hat_col); F.part('head', [ring((0, hy + .07*f, -.003*f), .093*f, .008*f)], hat_col2)
    elif hat == 'police': F.part('head', [ell((0, hy + .075*f, -.004*f), .108*f, .036*f, .106*f), ell((0, hy + .054*f, .09*f), .07*f, .008*f, .04*f)], hat_col); F.part('head', [ell((0, hy + .08*f, .1*f), .016*f, .018*f, .007*f)], '#f0c65a')
    elif hat == 'nemes': F.part('head', [ell((0, hy + .035*f, -.01*f), .112*f, .082*f, .1*f)] + [ell((s*.098*f, hy - .06*f, .012*f), .03*f, .085*f, .04*f) for s in (-1, 1)], lambda P, n: mix('#4f86c6', '#f4cf6a', ss(np.sin(P[:, 1]*330/f), -.1, .2)))
    elif hat == 'turban': F.part('head', [ell((0, hy + .078*f, -.004*f), .118*f, .05*f, .112*f, rot=(0, 0, 8)), ell((0, hy + .1*f, -.004*f), .1*f, .05*f, .1*f, rot=(0, 0, -10))], stripes(hat_col, mix(hat_col, '#ffffff', .25), 30/f, 1))
    elif hat == 'band': F.part('head', [ring((0, hy + .045*f, -.004*f), .105*f, .011*f)], hat_col)
    elif hat == 'skull': F.part('head', [ell((0, hy + .07*f, -.012*f), .1*f, .05*f, .094*f)], hat_col)
    elif hat == 'hood': F.part('head', [ell((0, hy + .03*f, -.022*f), .114*f, .1*f, .098*f), ell((0, hy - .08*f, -.05*f), .08*f, .05*f, .05*f)], hat_col)
    # torso
    gar = top_col
    if 'braces' in extras:
        def gar(P, n, c0=top_col): return mix(colfn(c0)(P, n), top_col2, ss(.009 - np.abs(np.abs(P[:, 0]) - .03), 0, .003) * ss(P[:, 1], Y(.05), Y(.1)))
    if top == 'uniform' or 'stripes' in extras:
        base_ = gar
        if 'stripes' in extras:
            def gar(P, n): return mix(colfn(base_)(P, n), top_col2, ss(np.sin(P[:, 1]*260), .3, .6))
    torso = [ell((0, Y(.56), 0), tw, (nk - hp)*.5, td), ell((0, Y(.18), .002), tw*1.02, (nk-hp)*.32, td*1.04), ball((0, Y(.86), 0), .034 if kid else .038)]
    def skirt_(y0, y1, r0, r1): return lathe(curve([(r1*.9, y1), (r1, y1 + .008), (r0 + (r1-r0)*.62, y1 + (y0-y1)*.35), (r0, y0), (r0*.6, y0 + .02)], 4), kz=.86)
    apr = None
    if 'apron' in extras:
        apr = '#fdfaf4' if hat == 'chef' else hat_col2; g0 = gar; alow = hp * (.5 if top == 'dress' or bottom in ('skirt', 'robe') else .4)
        def gar(P, n, g0=g0):
            w = np.where(P[:, 1] > Y(.42), tw*.6, tw*.9); m = ss(w - np.abs(P[:, 0]), -.002, .002) * ss(Y(.8) - P[:, 1], -.002, .002) * ss(P[:, 1] - alow, -.002, .002) * (P[:, 2] > 0)
            return mix(colfn(g0)(P, n), apr, m)
    long_ = bottom in ('robe', 'skirt') or top in ('robe', 'kimono', 'dress')
    if top in ('coat', 'labcoat', 'tunic', 'dress'):
        dl = hp * (coat_len or (.45 if top != 'tunic' else .66)); torso += [skirt_(Y(.16), dl, tw*.98, tw*(1.42 if top == 'dress' else 1.2))]
    if top in ('robe', 'kimono') or bottom == 'robe': torso += [skirt_(Y(.14), .022, tw*.98, tw*1.24)]
    F.part('spine', torso, gar)
    if top == 'vest':
        F.part('spine', [ell((0, Y(.42), .001), tw*1.06, (nk - hp)*.56, td*1.08)], lambda P, n: np.where(((np.abs(P[:, 0]) < .012 + (P[:, 1] - Y(.35))*.22) & (P[:, 2] > 0) & (P[:, 1] > Y(.4)))[:, None], colfn(top_col)(P, n), colfn(top_col2)(P, n)))
    if top in ('coat', 'labcoat', 'uniform'):
        F.part('spine', [ell((s*.019, Y(.84), td*.66), .015, .03 if not kid else .02, .009, rot=(-24, 0, s*26)) for s in (-1, 1)], lambda P, n: np.tile(mix(top_col, '#ffffff' if top == 'labcoat' else '#5a4a58', .18), (len(P), 1)))
    if top == 'kimono' or top == 'robe':
        F.part('spine', [cap((s*.036, Y(.93), td*.74), (-s*.012, Y(.45), td*1.10), .0095) for s in (-1, 1)], top_col2); F.part('spine', [ring((0, Y(.26), .001), tw*1.02, .012)], top_col2)
    if 'collar' in extras or top in ('shirt', 'vest'): F.part('spine', [ell((0, Y(.98), .008), .038 if not kid else .034, .013, .034)], top_col if isinstance(top_col, str) else '#fdfaf2')
    if 'whitecollar' in extras: F.part('spine', [ell((0, Y(.93), .004), .058, .014, .052)], '#fdfaf2')
    if 'scarf' in extras: F.part('spine', [ring((0, Y(.98), .002), .044, .015), cap((.02, Y(.92), .044), (.028, Y(.5), td*1.08), .012)], top_col2)
    if 'belt' in extras: F.part('spine', [ring((0, Y(.02), .001), tw*.99, .0085)], '#6e4c44')
    if 'sash' in extras: F.part('spine', [ring((0, Y(.1), .001), tw*1.0, .015)], top_col2)
    if apr and not (bottom in ('robe', 'skirt') or top in ('robe', 'kimono', 'dress')): F.part('spine', [box((0, (alow + hp)/2, td*.92), tw*.86, (hp - alow)/2 + .012, .006, .006)], apr)
    if apr: F.part('spine', [ring((0, Y(.3), .001), tw*1.0, .005)], '#e8dcc8')
    # pelvis + legs
    lw = .024 if kid else .028
    if not long_: F.part('spine', [ell((0, hp + .010, .001), tw*(1.01 if top in ('shirt', 'vest', 'sweater') else .97), .034 if not kid else .025, td*(1.09 if top in ('shirt', 'vest', 'sweater') else .97))] + ([(cap((s*lx, hp, 0), (s*lx*1.03, hp*.80, .001), (.024 if kid else .028)*1.03, (.024 if kid else .028)*1.0)) for s in (-1, 1)] if top in ('shirt', 'vest', 'sweater') else []), bottom_col, **({} if top not in ('shirt', 'vest', 'sweater') else dict(clip=hp + (.022 if not kid else .016))))
    elif bottom == 'skirt': F.part('spine', [skirt_(Y(.1), hp*.34, tw*.98, tw*1.5)], (lambda P, n: mix(bottom_col, apr, ss(tw*1.0 - np.abs(P[:, 0]), -.002, .002) * (P[:, 2] > 0) * ss(P[:, 1] - hp*.5, -.002, .002))) if apr else bottom_col)
    kneeY = hp * .52
    for s, bone in ((1, 'legA'), (-1, 'legB')):
        x = s * lx
        if long_: F.part(bone, [cap((x, hp*.6, 0), (x, .02, .002), lw*.7, lw*.62)], skin if bottom == 'skirt' or top == 'dress' else bottom_col)
        elif bottom == 'pants': F.part(bone, [cap((x, hp, 0), (x*1.05, .034, .003), lw, lw*.92)], bottom_col)
        elif bottom == 'knickers': F.part(bone, [cap((x, hp, 0), (x*1.06, kneeY, .003), lw*1.05, lw*.95)], bottom_col); F.part(bone, [cap((x*1.05, kneeY, .003), (x*1.05, .03, .004), lw*.66, lw*.6)], '#f3ead8')
        elif bottom == 'shorts': F.part(bone, [cap((x, hp, 0), (x*1.05, kneeY*1.1, .003), lw, lw*1.05)], bottom_col); F.part(bone, [cap((x*1.05, kneeY, .003), (x*1.05, .03, .004), lw*.66, lw*.6)], skin)
        if shoes == 'bare': F.part(bone, [ell((x*1.06, .013, .014), .021, .014, .031)], skin)
        else: F.part(bone, [ell((x*1.06, .0165, .012), .0245 if not kid else .022, .018, .036 if not kid else .031)], shoes)
    # arms
    ex, ez = sx + al*.2, al*.24; hx, hz = sx + al*.12, al*.62; aw = (.02 if kid else .0225)
    slc = top_col if top != 'robe' else top_col
    for s, bone in ((1, 'armA'), (-1, 'armB')):
        sh, el, ha = (s*sx, sy, 0), (s*ex, sy - al*.48, ez), (s*hx, sy - al*.9, hz)
        if sleeves is True:
            F.part(bone, [cap(sh, el, aw*1.05, aw), cap(el, (s*(hx + .001), sy - al*.78, hz*.86), aw, aw*(1.5 if top in ('robe', 'kimono') else .98))], slc)
        else: F.part(bone, [cap(sh, (s*(sx+ex)/2*1.02, sy - al*.3, ez*.6), aw*1.15, aw*1.12)], slc); F.part(bone, [cap(sh, el, aw*.8, aw*.78), cap(el, ha, aw*.78, aw*.72)], skin)
        F.part(bone, [ell((s*hx, sy - al*.94, hz*1.04), .0185 if kid else .0175, .0195, .0175)], skin if 'gloves' not in extras else glove_col)
    def st(o):
        yy = hy - .036*f; zz = hr*1.0
        pass
        if top in ('shirt', 'coat', 'labcoat', 'uniform'): crease(o, [(.002, Y(.85), td*.9), (.002, Y(.05), td*1.1)], .003, .0011)
        if top in ('coat', 'labcoat', 'dress', 'robe', 'kimono') or bottom in ('robe', 'skirt'):
            for a in np.linspace(.4, 2.75, 6): crease(o, [(math.cos(a)*tw*1.02, Y(.0), math.sin(a)*td*1.05), (math.cos(a)*tw*1.15, hp*.4, math.sin(a)*td*1.3)], .005, .0014)
        crease(o, [(s_*tw*.98, Y(.02), 0) for s_ in (-1, 1)], .003, .0)
    eye_parts(F, .0370*f, hy - .002*f, .0150*f, .0195*f, eye, mix(eye, '#c8784a', np.array([.55]))[0], mix(eye, '#ffc890', np.array([.85]))[0], ink='#33222c', lash=age != 'old', wing=.96 if hair in ('bun', 'bob', 'long', 'braids', 'ponytail') else 0)
    bc = hair_col if hair != 'none' and beard != 'white-full' else ('#d8d0c8' if beard == 'white-full' else '#6a5058')
    for s in (-1, 1):
        if age == 'old': F.detail('head', [cap((s*.052*f, hy - .012*f, 0), (s*.062*f, hy - .016*f, -.002), .0011)], mix(skin, '#c98a70', .5).tolist() and (lambda P, n: np.tile(mix(skin, '#c98a70', .5), (len(P), 1))), voxel=.0005, snap=(s*.056*f, hy - .014*f), lift=0)
    F.detail('head', [ell((0, hy - .017*f, 0), .0058*f, .0048*f, .0050*f)], lambda P, n: np.tile(mix(skin, '#e79c80', .26), (len(P), 1)), voxel=.0006, snap=(0, hy - .017*f), lift=.0012)
    if beard in ('moustache', 'full', 'white-full', 'handlebar'):
        mc = '#f2ece4' if beard == 'white-full' else hair_col; k = 1.35 if beard == 'handlebar' else 1
        F.detail('head', [cap((0, hy - .0285*f, .002), (s*.019*f*k, hy - .0325*f + (.008*f if beard == 'handlebar' else 0), -.002), .0042*f, .0018*f) for s in (-1, 1)], mc, voxel=.0007, snap=(0, hy - .03*f), lift=.001)
    mouth_part(F, hy - .0395*f, (.0105 if smile else .0060)*f, .0062*f)
    if glasses:
        g = []
        for s in (-1, 1): g += ring((s*.037*f, hy - .002*f, hr*1.06), .0215*f, .0021*f, 'z', 18) + [cap((s*.058*f, hy, hr*1.03), (s*hr*.99, hy + .006*f, .012*f), .0018*f)]
        g.append(cap((-.0155*f, hy + .003*f, hr*1.075), (.0155*f, hy + .003*f, hr*1.075), .0019*f)); F.detail('head', g, glasses, voxel=.0008)
    zc = td * 1.02
    if top in ('shirt', 'coat', 'vest', 'labcoat', 'uniform', 'dress') and 'apron' not in extras and 'tie' not in extras:
        for t in (.72, .48, .24): F.detail('spine', [ell((.003, Y(t), 0), .0045, .0045, .0026)], '#f0c65a' if top in ('uniform', 'coat') else '#a88a70', voxel=.0006, snap=(.003, Y(t)), lift=.0006)
    if 'tie' in extras: F.detail('spine', [extr([(0, Y(.35)), (.011, Y(.44)), (.005, Y(.86)), (-.005, Y(.86)), (-.011, Y(.44))], .005), ell((0, Y(.88), 0), .008, .007, .005)], top_col2 if top != 'vest' else '#c8524c', voxel=.0008, snap=(0, Y(.6)), lift=.0015)
    if 'bowtie' in extras: F.detail('spine', [ell((s*.011, Y(.93), 0), .011, .008, .004) for s in (-1, 1)] + [ball((0, Y(.93), .001), .005)], '#c8524c', voxel=.0008, snap=(0, Y(.93)), lift=.002)
    if 'badge' in extras: F.detail('spine', [extr(star(.012, .0055), .004, (.03, Y(.66), 0))], '#f0c65a', voxel=.0006, snap=(.03, Y(.66)), lift=.001)
    if 'necklace' in extras: F.part('spine', [ell((0, Y(.92), .004), .06, .016, .054)], stripes('#f0b84a', '#4fb0b8', 90, 0))
    if 'pen' in extras: F.detail('spine', [cap((.03, Y(.62), 0), (.03, Y(.78), 0), .0024)], '#4a78c0', voxel=.0006, snap=(.03, Y(.7)), lift=.0015)
    return F.build(strokes=st)

def puppy(name, fur='#d99a5c', dark='#a86a44', cream='#fbeed6', ears='floppy', spots=False, collar='#e4574c', extra=None, eye='#2c1e22'):
    """standing-on-two-legs chibi puppy in the kit's 9-joint rig (arms can hold things). ears: floppy|up|round. extra: beret goggles cap scarf bow hardhat vest."""
    hy, hr, nk, sy, sx, hp, lx = .272, .1, .176, .16, .052, .074, .028; J = {'root': (None, (0,0,0)), 'spine': ('root', (0, hp, 0)), 'head': ('spine', (0, nk, 0)), 'armA': ('spine', (sx, sy, 0)), 'armB': ('spine', (-sx, sy, 0)), 'legA': ('root', (lx, hp, 0)), 'legB': ('root', (-lx, hp, 0)), 'mouth': ('head', (0, hy-.04, hr*1.1)), 'eyes': ('head', (0, hy+.006, hr*.92))}
    F = Figure(name, J); F.path = _path(name)
    def face(P, n):
        c = np.tile(hexrgb(fur), (len(P), 1)); bl = ss(.021 - np.abs(P[:, 0]), -.006, .006) * ss(P[:, 1], hy - .02, hy) * (P[:, 2] > 0); c = mix(c, cream, bl)
        if spots:
            d = np.hypot(P[:, 0] - .042, P[:, 1] - hy - .008); c = mix(c, dark, ss(.036 - d, -.004, .004) * (P[:, 2] > 0))
        return c
    F.part('head', [ell((0, hy, 0), hr, hr*.93, hr*.93), cap((0, nk - .008, 0), (0, nk + .03, 0), .03)], face)
    F.part('head', [ell((0, hy - .03, .075), .046, .034, .038)], cream)
    for s in (-1, 1):
        if ears == 'floppy': F.part('head', [ell((s*.102, hy + .008, -.004), .022, .058, .034, rot=(0, 0, s*10)), ell((s*.082, hy + .058, -.006), .03, .022, .026)], dark)
        elif ears == 'up': F.part('head', [extr([(-.034, 0), (.034, 0), (.004*s, .075)], .026, (s*.062, hy + .062, -.004), (0, 0, -s*18))], dark)
        else: F.part('head', [ball((s*.075, hy + .08, -.004), .032)], dark)
    F.part('spine', [ell((0, .118, 0), .06, .062, .052), ball((0, .155, 0), .036)], lambda P, n: mix(fur, cream, ss(.034 - np.hypot(P[:, 0], (P[:, 1] - .112)*.75), -.006, .006) * (P[:, 2] > 0)))
    F.part('spine', [cap((0, .085, -.045), (0, .12, -.085), .014, .013), ball((0, .132, -.09), .015)], grad(fur, cream, .11, .135))
    F.part('spine', [ring((0, nk - .006, .002), .042, .0085)], collar)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part(b, [cap((s*sx, sy, 0), (s*(sx+.012), sy - .03, .022), .02, .018), cap((s*(sx+.012), sy - .03, .022), (s*(sx+.006), sy - .054, .044), .018, .018)], fur); F.part(b, [ell((s*(sx+.006), sy - .06, .05), .019, .019, .018)], cream)
    for s, b in ((1, 'legA'), (-1, 'legB')): F.part(b, [cap((s*lx, hp, 0), (s*lx*1.05, .03, .003), .024, .021)], fur); F.part(b, [ell((s*lx*1.06, .016, .014), .024, .017, .032)], cream)
    if extra == 'beret': F.part('head', [ell((.012, hy + .094, -.006), .094, .024, .088, rot=(0, 0, -8)), ball((.018, hy + .122, -.006), .011)], '#c8524c')
    if extra == 'cap': F.part('head', [ell((0, hy + .07, -.004), .085, .04, .085), ell((0, hy + .058, .09), .056, .009, .04)], '#5a94d8')
    if extra == 'hardhat': F.part('head', [ell((0, hy + .062, -.004), .098, .058, .096), ell((0, hy + .05, .012), .112, .01, .115), cap((0, hy + .118, -.06), (0, hy + .118, .05), .012)], '#f6c545')
    if extra == 'goggles': F.part('head', [ring((s*.036, hy + .066, .076), .026, .008, 'z') for s in (-1, 1)] + [ring((0, hy + .058, -.006), .098, .009)], '#a8703e'); F.part('head', [ell((s*.036, hy + .066, .078), .022, .022, .008) for s in (-1, 1)], '#bfe4f4')
    if extra == 'scarf': F.part('spine', [ring((0, nk - .002, .002), .046, .015), cap((.022, nk - .012, .042), (.03, .1, .056), .012)], stripes('#f0b84a', '#fdf4dc', 45, 1))
    if extra == 'bow': F.part('head', [ell((s*.026 + .05, hy + .09, .012), .026, .018, .012, rot=(0, 0, s*18)) for s in (-1, 1)] + [ball((.05, hy + .09, .016), .012)], '#f29eb6')
    if extra == 'vest': F.part('spine', [ell((0, .116, .0), .063, .056, .055)], lambda P, n: np.where(((np.abs(P[:, 0]) < .014) & (P[:, 2] > 0))[:, None], hexrgb(cream), hexrgb('#4f9e8a')))
    def st(o): crease(o, [(-.014, hy-.046, .108), (0, hy-.05, .112), (.014, hy-.046, .108)], .003, .0014); crease(o, [(0, hy-.026, .113), (0, hy-.047, .112)], .0022, .001)
    eye_parts(F, .0385, hy + .009, .0150, .0190, eye, mix(eye, '#b86a3a', np.array([.55]))[0], '#ffc27a', ink='#33222c', lash=False)
    F.detail('head', [ell((0, hy - .014, 0), .0145, .0105, .009)], '#41303a', snap=(0, hy - .014), lift=.003)
    F.detail('mouth', [ell((0, hy - .052, 0), .008, .006, .004)], '#ee8a94', voxel=.0006, snap=(0, hy - .051), lift=.0004)
    for s in (-1, 1): F.detail('head', [ell((s*.066, hy - .02, 0), .013, .007, .003)], '#f6a8a8', snap=(s*.066, hy - .02), lift=-.0004)
    return F.build(strokes=st)

OUTP = '/tmp/look'
def _path(name): return f'{OUTP}/{name}.glb'
def people_run(out, specs, only=None):
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; only = only or (a[0].split(',') if a else None); os.makedirs(out + '/_shots', exist_ok=True)
    import time; global OUTP; OUTP = out
    for name, (fn, kw) in specs.items():
        if only and name not in only: continue
        t = time.time(); reset(); arm = fn(name, **kw); objs = [arm]
        if '/src/_raw/cast' in os.path.abspath(out):      # already squeezed, with its texture: goes straight to models/cast (tools/build.sh then leaves it alone)
            import shutil; d = os.path.abspath(out).replace('/src/_raw/cast', '/models/cast'); os.makedirs(d, exist_ok=True); time.sleep(.05); shutil.copyfile(f'{out}/{name}.glb', f'{d}/{name}.glb')
        snapshot(f'{out}/_shots/{name}.png', objs, elev=5, azim=-18)
        print('CHAR', name, 'tris', sum(tris(c) for o in objs for c in o.children_recursive if c.type == 'MESH'), f'{time.time()-t:.1f}s', flush=True)
