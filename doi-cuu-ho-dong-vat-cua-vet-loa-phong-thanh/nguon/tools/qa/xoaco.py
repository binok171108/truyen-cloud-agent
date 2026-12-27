# python3 tools/qa/xoaco.py NN x0 x1 z0 z1 …  — clears the lawn mask of world.json in world boxes; without boxes prints where grass may stand (columns of 2 m, rows of .3 m)
import sys, json, base64, numpy as np
n, *b = sys.argv[1:]; f = f'/home/user/book/ch{n}/world.json'; s = open(f).read(); J = json.loads(s); M = J['meadow']; m = np.frombuffer(base64.b64decode(M['mask']), 'u1').reshape(M['nz'], M['nx']).copy(); X = M['x0'] + np.arange(M['nx'])*M['cs']; Z = M['z0'] + np.arange(M['nz'])*M['cs']
if not b:
    c = np.floor(X/2).astype(int); C = [k for k in sorted(set(c)) if -10 <= k <= 9]; print('z\\x  ' + ''.join(f'{k*2:4d}' for k in C))
    for j in range(M['nz']):
        if -8 < Z[j] < 4: print(f'{Z[j]:5.1f}' + ''.join(f'{int(100*(m[j, c == k] > 40).mean()):4d}' if (m[j, c == k] > 40).any() else '   .' for k in C))
else:
    b = list(map(float, b)); t = 0
    for i in range(0, len(b), 4): k = np.ix_((Z >= b[i+2]) & (Z <= b[i+3]), (X >= b[i]) & (X <= b[i+1])); t += int((m[k] > 0).sum()); m[k] = 0
    open(f, 'w').write(s.replace(M['mask'], base64.b64encode(m.tobytes()).decode())); print('ch' + n, 'xoa', t, 'o')
