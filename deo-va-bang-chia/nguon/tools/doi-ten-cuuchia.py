# Lập loi/doi-vai.json, loi/doi-ten.json và loi/cau-doi-ten.csv: chỉ thay tên bạn của hãng khác, tiếng kêu và hai câu nói về loài. Chạy lại được, rồi `node tools/loi.mjs`.
import json, re, csv, sys
VAI = {'pandy': ('khoai', 'Khoai'), 'cakey': ('nep', 'Nếp'), 'carlita': ('dau', 'Đậu'), 'peppa': ('na', 'Na'), 'george': ('ngo', 'Ngô'), 'gabby': ('en', 'Én'),
       'catrat': ('ot', 'Ớt'), 'pillow': ('mo', 'Mơ'), 'babybox': ('mit', 'Mít'), 'dj': ('op', 'DJ Ộp'), 'robotbin': ('bin', 'Robot Bin')}
CHU = [('DJ Catnip', 'DJ Ộp'), ('Baby Box', 'Mít'), ('Catrat', 'Ớt'), ('Pillow', 'Mơ'), ('Pandy', 'Khoai'), ('Cakey', 'Nếp'), ('Carlita', 'Đậu'), ('Peppa', 'Na'), ('George', 'Ngô'), ('Gabby', 'Én'), ('Ụt ịt', 'Cạp cạp')]
RIENG = {'cd10.t3.l2': 'Bíp bíp! Tớ là Đậu, lái xe tự hành, ngủ dưới khoang này. Ba động cơ hạ cánh đang đói nhiên liệu!',
         'cd15.t4.l20': 'Đừng sợ! Tớ bé tí mà… chuột đồng thôi! Xin lỗi, tớ lạc đường.', 'cd15.t5.l8': 'Gấu to, gấu bé hay chuột đồng, ai cũng bằng nhau!'}
K = json.load(open('loi/khoa-loi.json')); doi = {}
for k in K:
    t = RIENG.get(k['ma'], k['chu'])
    if k['ma'] not in RIENG:
        for a, b in CHU: t = t.replace(a, b)
    if t != k['chu']: doi[k['ma']] = t
json.dump(VAI, open('loi/doi-vai.json', 'w'), ensure_ascii=False, indent=1); json.dump(doi, open('loi/doi-ten.json', 'w'), ensure_ascii=False, indent=1)
B = {k['ma']: k for k in K}
with open('loi/cau-doi-ten.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(['Mã câu', 'Chương', 'Người nói cũ', 'Người nói mới', 'Lời cũ', 'Lời mới'])
    for m, t in doi.items(): k = B[m]; w.writerow([m, int(m[2:4]), k.get('ten') or 'Dẫn truyện', VAI.get(k['vai'], (0, k.get('ten') or 'Dẫn truyện'))[1], k['chu'], t])
print(len(doi), 'câu đổi ở', len({m[:4] for m in doi}), 'chương'); import collections; print(collections.Counter(m[:4] for m in doi)); print('loại:', collections.Counter(B[m]['loai'] for m in doi))
