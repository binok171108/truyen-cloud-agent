# python3 tools/qa/soico.py NN…  — clears slivers of lawn only one cell (30 cm) wide in world.json: tufts squeezed between a dock and the water, a wall and a path
import sys, json, base64, numpy as np
for n in sys.argv[1:]:
    f = f'/home/user/book/ch{n}/world.json'; s = open(f).read(); M = json.loads(s)['meadow']; m = np.frombuffer(base64.b64decode(M['mask']), 'u1').reshape(M['nz'], M['nx']).copy(); on = np.pad(m > 36, 1); sq = on[:-1, :-1] & on[1:, :-1] & on[:-1, 1:] & on[1:, 1:]
    keep = np.zeros_like(on); keep[:-1, :-1] |= sq; keep[1:, :-1] |= sq; keep[:-1, 1:] |= sq; keep[1:, 1:] |= sq; keep = keep[1:-1, 1:-1]; k = (m > 36) & ~keep; near = np.pad(keep, 1); near = near[:-2, 1:-1] | near[2:, 1:-1] | near[1:-1, :-2] | near[1:-1, 2:]; k |= (m > 0) & (m <= 36) & ~near; g = k & (m > 36); m[k] = 0
    if k.any(): open(f, 'w').write(s.replace(M['mask'], base64.b64encode(m.tobytes()).decode()))
    print(f'ch{n}:{int(g.sum())}', end=' ')
print()
