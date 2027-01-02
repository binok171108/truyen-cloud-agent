# python3 tools/qa/covat.py NN…  — clears lawn cells whose middle lies inside something solid (world.json obstacles: walls, stones, benches), so no blade can come out of it
import os, sys, json, base64, math
for c in sys.argv[1:]:
    f = f'{os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))}/ch{c}/world.json'; s = open(f).read(); J = json.loads(s); M = J['meadow']; m = bytearray(base64.b64decode(M['mask'])); n = 0
    for o in J['obstacles']:
        if o['id'].startswith('dress'): continue
        circ = o.get('kind') == 'circle' or o.get('r'); R = (o.get('r') or 0) if circ else math.hypot(o['hx'], o['hz']); t = math.radians(o.get('yawDeg') or 0)
        for z in range(max(0, int((o['z']-R-M['z0'])/M['cs'])), min(M['nz'], int((o['z']+R-M['z0'])/M['cs'])+2)):
            for x in range(max(0, int((o['x']-R-M['x0'])/M['cs'])), min(M['nx'], int((o['x']+R-M['x0'])/M['cs'])+2)):
                X = M['x0']+x*M['cs']-o['x']; Z = M['z0']+z*M['cs']-o['z']; inn = math.hypot(X, Z) < R if circ else abs(X*math.cos(t)-Z*math.sin(t)) < o['hx'] and abs(X*math.sin(t)+Z*math.cos(t)) < o['hz']
                if inn and m[z*M['nx']+x]: m[z*M['nx']+x] = 0; n += 1
    if n: open(f, 'w').write(s.replace(M['mask'], base64.b64encode(bytes(m)).decode()))
    print(f'ch{c}:{n}', end=' ')
