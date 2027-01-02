"""Viết lại danh-muc.json và hai bảng tên trong KHO.md từ kho.py và do-vat/ten.json. Chạy sau khi thêm cây hay đồ:  python3 -I viet-danh-muc.py"""
import re, json, os
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/kho.py', encoding='utf-8').read()
cay = {a: {'nhom': b, 'ten': c, 'cao': float(d)} for a, b, c, d in re.findall(r"'(\w+)': \('([^']+)', '([^']+)', ([\d.]+),", s)}
vat = json.load(open(H + '/do-vat/ten.json', encoding='utf-8')); thieu = [k for k in vat if not os.path.exists(f'{H}/do-vat/{k}.glb')]; assert not thieu, thieu
json.dump({'cay': cay, 'doVat': {k: {'ten': v} for k, v in vat.items()}}, open(H + '/danh-muc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
nhom = {}; [nhom.setdefault(v['nhom'], []).append(f"`{k}` {v['ten']}") for k, v in cay.items()]
b1 = '\n'.join(['| Nhóm | Tên dùng trong `dat(W, …)` |', '|---|---|'] + [f"| {n} | {'; '.join(l)} |" for n, l in nhom.items()]); b2 = ', '.join(f'`{k}` {v}' for k, v in vat.items()) + '.'
t = open(H + '/KHO.md', encoding='utf-8').read(); t = re.sub(r'(<!-- bang1 -->\n).*?(\n?<!-- /bang1 -->)', lambda m: m[1] + b1 + "\n" + m[2].strip(), t, flags=re.S); t = re.sub(r'(<!-- bang2 -->\n).*?(\n?<!-- /bang2 -->)', lambda m: m[1] + b2 + "\n" + m[2].strip(), t, flags=re.S); open(H + '/KHO.md', 'w', encoding='utf-8').write(t); print(len(cay), 'cây và đồ dựng sẵn,', len(vat), 'đồ cầm được')
