"""The things every chapter's last scene shares: the open Old Book on its stand, word tiles, the Idiom Tree with its leaves.
 In chNN/src/props.py:   from sachlib import *;  P = Props(...);  trang5(P, NN, tranh)      tranh() -> list of (prims, colour): the raised picture for the
   left page, drawn round (0,0) inside a circle of radius .235, z from -.01 to about +.04 (sky disc and ground disc are yours too); about 2600 triangles
   -> props: trang (picture, words, blanks, golden words)  la (old leaves + this chapter's new leaf)  the<g><k> (word tiles: group g = blank number, k = 0..2)
   -> chNN/sach.js: where the blanks are, which tile is right (read by shared/khuon.js)
 In chNN/src/world.py:   from sachworld import gia_sach;  gia_sach(W, GX, GZ, wood=('#b8845c','#8a5c4c'), guong=False)"""
import json, re, random
from claylib import *
from chu3d import chu, FONT
from PIL import ImageFont
A_ = -18; INK = '#35507c'; ZT = .050
GOLD = metal('#eab23c', '#fff2b4', '#b8782c')
def tilt(ob): ob.data.transform(Matrix.Rotation(math.radians(A_), 4, 'X')); ob.data.update(); return ob
_f = ImageFont.truetype(FONT, 200)
def rong(t, size): return _f.getlength(t)/200*size*.70      # width of a text in metres (checked against the 3D letters)
def cau(n):
    d = json.load(open('/home/user/book/loi/cau-ghep.json'))[f'{n:02d}']; return d['cau'], d['o']
TW, TH = .125, .078       # half size of a blank; a seated tile covers it
def xep(text):
    """break the idiom into 2 to 4 lines on the right page so that the letters come out as large as they can: list of words with x centre, width, line"""
    ws = [(w, re.match(r'^___(\W*)$', w)) for w in text.split()]; W_ = float(__import__('os').environ.get('XEP_W', .5)); best = None; n = len(ws)
    def width(l, size): return sum((2*TW+(rong(m.group(1), size) if m.group(1) else 0)) if m else rong(w, size) for w, m in l)+size*.26*(len(l)-1)
    from itertools import combinations
    for nl in range(1, min(4, n)+1):
        cap_ = .150 if nl < 4 else .128
        for cut in combinations(range(1, n), nl-1):
            L = [ws[a:b] for a, b in zip((0,)+cut, cut+(n,))]; size = cap_
            while size > .06 and max(width(l, size) for l in L) > W_: size -= .002
            bad = sum(1 for l in L if len(l) == 1 and not l[0][1])*.019+sum(.020 for l in L[:-1] if any(re.search(r',$', w) for w, m in l[:-1]))+max(0, nl-2)*.001-sum(.003 for l in L[:-1] if re.search(r',$', l[-1][0]))
            if best is None or size-bad > best[0]: best = (size-bad, size, L)
    _, size, L = best; sp = size*.26; nl = len(L); pitch = {1: .20, 2: .205, 3: .190, 4: .162}[nl]; y0 = (nl-1)*pitch/2+(.02 if nl < 4 else .008); out = []
    for i, l in enumerate(L):
        x = .325-width(l, size)/2; y = y0-i*pitch
        for w, m in l: wd = width([(w, m)], size); out.append(dict(w=None if m else w, tail=m.group(1) if m else '', x=x+(TW if m else wd/2), y=y, wd=wd, line=i)); x += wd+sp
    return size, out, nl, y0, pitch
def trang5(P, n, tranh, tiles=True):
    text, O = cau(n); size, W_, nl, y0, pitch = xep(text); base = lambda y: y-size*.30       # y = middle of the line, base = baseline
    blanks = [w for w in W_ if w['w'] is None]; rnd = random.Random(n*7+1); info = {'cau': text, 'o': [], 'dong': nl}
    for g, (b, o) in enumerate(zip(blanks, O)):
        opt = o['the'][:]; rnd.shuffle(opt)
        if len(opt) > 1 and g and opt.index(o['dung']) == info['o'][-1]['dung']: opt = opt[1:]+opt[:1]
        info['o'].append({'x': round(b['x'], 4), 'y': round(b['y'], 4), 'the': opt, 'dung': opt.index(o['dung'])})
    lines = {}
    for w in W_: lines.setdefault(w['line'], []).append(w)
    gi = iter([o['dung'] for o in O]); full = []
    for i in sorted(lines): full.append(' '.join((next(gi)+w['tail']) if w['w'] is None else w['w'] for w in lines[i]))
    info['vang'] = [{'y': round(y0-i*pitch, 4), 'w': round(min(.56, rong(t, size*1.04)), 4)} for i, t in enumerate(full)]
    open(f'/home/user/book/ch{n:02d}/sach.js', 'w').write('// written by src/props.py (tools/blender/sachlib.py)\nexport const SACH = '+json.dumps(info, ensure_ascii=False)+';\n')
    @P('trang')
    def f():
        out = [tilt(_shift(sculpt('tranh', tranh(), .0050, tris_max=2600, clay_amp=.0004, ao=.12), (-.325, 0, ZT-.002)))]
        L = [chu(f'w{k}', w['w'], size, .010, (w['x'], base(w['y']), ZT), INK) for k, w in enumerate(W_) if w['w'] is not None]+[chu(f't{k}', w['tail'], size, .010, (w['x']+TW+rong(w['tail'], size)/2, base(w['y']), ZT), INK) for k, w in enumerate(blanks) if w['tail']]
        if L: out.append(tilt(L[0] if len(L) == 1 else join(L, 'chu')))
        out[-1].name = 'chu' if L else out[-1].name
        for g, b in enumerate(blanks):
            x, y = b['x'], b['y']; out.append(tilt(sculpt(f'o{g+1}', [([box((x, y+s*TH, ZT), TW, .0085, .009, .006) for s in (-1,1)]+[box((x+s*TW, y, ZT), .0085, TH, .009, .006) for s in (-1,1)], '#f0903c'), (box((x, y, ZT-.006), TW-.006, TH-.006, .004, .003), '#ffe6b0')], .0052, tris_max=700, clay_amp=0)))
        for i, t in enumerate(full): out.append(tilt(chu(f'vang{i+1}', t, size*1.04, .016, (.325, base(y0-i*pitch), ZT), '#d8601c', hi='#f08a24', w_max=.56)))
        return out
    @P('la')
    def f():
        tips = canh()[1]; order = list(range(30)); random.Random(4).shuffle(order); order.remove(3); order.insert(0, 3); old = []; r = random.Random(9)   # leaf 1 sits where chapter 1 put it
        for k in range(n-1): e = tips[order[k]]; old.append(la(f'l{k}', (e[0], e[1]+.01, e[2]+.03), r.uniform(-25, 25), r.uniform(.95, 1.25), r.uniform(-40, 40)*(1 if e[0] > 0 else -1), tris=150))
        # the new leaf: the free tip that shows best (in front, left or right half open)
        free = order[n-1:]; best = max(free, key=lambda i: tips[i][2]*1.6+abs(tips[i][0])*.8+tips[i][1]*.3); e = tips[best]
        moi = la('lamoi', (e[0], e[1]+.01, e[2]+.05), 14 if e[0] < 0 else -14, 1.5, 12, tris=520)
        return ([join(old, 'lacu')] if old else [])+[moi]
    if tiles:
        for g, o in enumerate(info['o']):
            for k, t in enumerate(o['the']): P(f'the{g+1}{k}')(lambda t=t: the(t))
    return info
def _shift(ob, d): ob.data.transform(Matrix.Translation(Vector(B(d)))); ob.data.update(); return ob
def the(text, w=.118, size=.112):       # one word tile, stands on its lower edge
    ob = sculpt('go', [(box((0,.075,0), w, .072, .026, .018), wood('#f2cc8c', '#d8a464', 34, amt=.5)), ([box((0,.075+s*.058,.0245), w-.018, .0040, .004, .003) for s in (-1,1)]+[box((s*(w-.016),.075,.0245), .0040, .058, .004, .003) for s in (-1,1)], '#e08a4c')], .0055, tris_max=900); return fuse('the', [ob, chu('chu', text, size, .012, (0, .052 if size > .1 else .056, .024), INK, w_max=w*2-.05)])
def canh():
    T_ = [((0,.30,0), (.02,.62,.01), .052, .040), ((.02,.62,.01), (-.02,.92,.0), .040, .030)]; tips = []
    for a, y, l, up in ((20,.55,.36,.22), (165,.60,.36,.24), (95,.66,.26,.26), (-50,.70,.32,.26), (215,.76,.32,.28), (40,.84,.30,.30), (140,.88,.28,.30), (-90,.86,.24,.30), (0,.92,.22,.36), (180,.92,.20,.36)):
        q = math.radians(a); b = (.02*(1-y), y, 0); m = (b[0]+math.cos(q)*l*.55, y+up*.40, math.sin(q)*l*.45); e = (b[0]+math.cos(q)*l, y+up, math.sin(q)*l*.75); T_ += [(b, m, .021, .015), (m, e, .015, .008)]; tips.append(e); tips.append((m[0], m[1]+.012, m[2]+.016)); tips.append((e[0]*.8+m[0]*.2+.03, e[1]*.8+m[1]*.2-.03, e[2]+.02))
    return T_, tips
def la(name, at, yaw, s=1.0, tiltz=0, tris=520):
    pr = [ell((0,.115*s,0), .062*s, .110*s, .010*s), cap((0,0,0), (0,.05*s,0), .009*s, .010*s)]
    ob = sculpt(name, [(pr, lambda P, n: mix(mix('#4fae4c', '#c8f070', ss(P[:,1]/s, .02, .22)), '#fff6b0', ss(.006-np.abs(P[:,0]), 0, .005)*.8)), (cap((0,.02*s,.006*s), (0,.195*s,.009*s), .0045*s), '#f6f0a0')], .0052 if tris > 300 else .0085, tris_max=tris, clay_amp=.0006); ob.data.transform(Matrix.Rotation(math.radians(tiltz), 4, 'Y') @ Matrix.Rotation(math.radians(yaw), 4, 'Z')); ob.location = B(at)
    if name != 'lamoi': ob.data.transform(Matrix.Translation(ob.location)); ob.location = (0, 0, 0)
    return ob
