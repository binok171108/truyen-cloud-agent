# Lời viết lại: loi/moi/NN.txt -> loi/loi-moi.json, kèm soát toán. Bản khóa cũ (loi/khoa-loi.json) không đụng tới; xóa NN.txt rồi chạy lại là về lời cũ.
import re, json, glob, os, sys
TEN = {'ke':'Dẫn truyện','com':'Cốm','sao':'Sao Ước','deo':'Dẻo','deoem':'Dẻo em','bedeo':'Bé Dẻo','nep':'Nếp','khoai':'Khoai','na':'Na','ngo':'Ngô','en':'Én','dau':'Đậu','ot':'Ớt','mo':'Mơ','mit':'Mít','op':'DJ Ộp','tien':'Cô Tiên','ongrua':'Ông Rùa','besao':'Bé Sao','bin':'Robot Bin','tanaka':'Bác Tanaka','ba':'Ba','me':'Mẹ','du':'Bé Dư'}
D = {'một':1,'mốt':1,'hai':2,'ba':3,'bốn':4,'tư':4,'năm':5,'lăm':5,'sáu':6,'bảy':7,'tám':8,'chín':9}
def so(t):   # "hai mươi bảy" -> 27
    w = t.lower().split()
    if w == ['một','trăm']: return 100
    if w[0] == 'mười': return 10 + (D[w[1]] if len(w) > 1 else 0)
    if len(w) > 1 and w[1] == 'mươi': return D[w[0]]*10 + (D[w[2]] if len(w) > 2 else 0)
    return D[w[0]]
S = r'(?:một trăm|(?:hai|ba|bốn|năm|sáu|bảy|tám|chín) mươi(?: (?:mốt|hai|ba|tư|bốn|lăm|sáu|bảy|tám|chín))?|mười(?: (?:một|hai|ba|bốn|lăm|sáu|bảy|tám|chín))?|một|hai|ba|bốn|năm|sáu|bảy|tám|chín)'
out, loi = {}, []
for f in sorted(glob.glob('loi/moi/[0-9][0-9].txt')):
    n = f[-6:-4]; C = {'moi': True, 'ten': None, 'dung': [], 'bo': {}, 'chu': {}}; K = lambda m, s: loi.append(f'{n} {m}: {s}')
    for dong in open(f, encoding='utf-8'):
        dong = dong.strip()
        if not dong or dong[0] == '#': continue
        p = [x.strip() for x in dong.split(' | ')]; m = p[0]
        if m == 'ten': C['ten'] = p[1]; continue
        if re.match(r'q\d+$', m):
            lc = [x.strip() for x in p[2].split(' / ')]; C['dung'].append(0); C['chu'][f'{m}.cauHoi'] = ['ke','Dẫn truyện',p[1]]
            for i, x in enumerate(lc): C['chu'][f'{m}.lc{i+1}'] = ['ke','Dẫn truyện',x]
            C['chu'][f'{m}.goiY'] = ['ke','Dẫn truyện',p[3]]; C['chu'][f'{m}.khen'] = ['ke','Dẫn truyện',p[4]]
            if len(set(lc)) != len(lc): K(m, 'lựa chọn trùng')
            if len(p) > 5: C['bo'][f'{m}.hinh'] = json.loads(p[5])
            g = re.search(r'(\d+) ([:×]) (\d+) = \?', p[1])
            if g: a, b = int(g[1]), int(g[3]); v = a/b if g[2] == ':' else a*b; 0 if str(int(v)) == lc[0] and v == int(v) else K(m, f'đáp án sai {lc[0]}')
            continue
        if p[1] not in TEN: K(m, 'vai lạ ' + p[1])
        C['chu'][m] = [p[1], TEN.get(p[1], '?'), p[2]]
        if len(p) > 3: C['bo'][f'{m}.phepTinh'] = p[3]
        if len(p[2].split()) > 26: K(m, f'dài {len(p[2].split())} chữ')
    for k, t in C['bo'].items():
        if not k.endswith('phepTinh'): continue
        g = re.match(r'^(\d+|\?) ([:×+]) (\d+|\?) = (\d+|\?)$', t)
        if not g: K(k, 'phép lạ ' + t); continue
        if '?' not in t:
            a, o, b, c = int(g[1]), g[2], int(g[3]), int(g[4])
            if (a != b*c) if o == ':' else (a*b != c) if o == '×' else (a+b != c): K(k, 'SAI TOÁN ' + t)
        chu = C['chu'][k[:-9]][2].lower(); g2 = re.search(rf'({S}) chia (?:cho )?({S}) bằng ({S})', chu)
        if g2 and '?' not in t and [so(g2[i]) for i in (1,2,3)] != [int(g[1]), int(g[3]), int(g[4])]: K(k, f'chữ và phép lệch: {t}')
    for m, (v, _, t) in C['chu'].items():
        for g in re.finditer(rf'({S}) chia (?:cho )?({S}) bằng ({S})', t.lower()):
            a, b, c = so(g[1]), so(g[2]), so(g[3])
            if a != b*c: K(m, f'SAI TOÁN trong lời: {g[0]}')
        if re.search(r'\d', t) and not m.startswith('q'): K(m, 'chữ số trong lời, giọng đọc không đọc được')
    out[f'cd{n}'] = C; L = [t for k, (v, _, t) in C['chu'].items() if not k.startswith('q')]; print(n, len(L), 'câu,', len(C['chu']), 'chuỗi, trung bình', round(sum(len(t.split()) for t in L)/len(L), 1), 'chữ,', sum(k.endswith('phepTinh') for k in C['bo']), 'phép')
json.dump(out, open('loi/loi-moi.json', 'w'), ensure_ascii=False, indent=1); print(len(loi), 'lỗi'); [print(' -', x) for x in loi]; sys.exit(bool(loi))
