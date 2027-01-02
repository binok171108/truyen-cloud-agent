"""Generate locked text tables in loi/ from ../../truyen-cu/09-tham-tu-nhi (read-only)."""
import csv, glob, hashlib, json, os, pathlib, re, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
OLD = ROOT.parent.parent / 'truyen-cu' / '09-tham-tu-nhi'
LOI = ROOT / 'loi'
(LOI / 'cu').mkdir(parents=True, exist_ok=True)

NAME_MAP = {
    'Nobita': 'Tí',
    'Shizuka': 'Mây',
    'Jaian': 'Bắp',
    'Suneo': 'Nhím',
    'Doraemon': 'Lịch Nhỏ',
    'Gabby': 'Én',
    'Pandy': 'Khoai',
    'Cakey': 'Nếp',
    'Carlita': 'Đậu',
    'Peppa': 'Na',
    'George': 'Ngô',
    'Doozie': 'Bông',
    'Pixie Pup': 'Mít',
    'Puggie Paws': 'Xù',
    'Cream Pup': 'Kem',
    'Phòng Mèo Gối': 'Phòng Gối Ôm',
}
PAT = re.compile(r'\b(' + '|'.join(re.escape(k) for k in sorted(NAME_MAP, key=len, reverse=True)) + r')\b')

DOI_VAI = {
    'nobita': ['ti', 'Tí'],
    'shizuka': ['may', 'Mây'],
    'jaian': ['bap', 'Bắp'],
    'suneo': ['nhim', 'Nhím'],
    'doraemon': ['lichnho', 'Lịch Nhỏ'],
    'gabby': ['en', 'Én'],
    'pandy': ['khoai', 'Khoai'],
    'cakey': ['nep', 'Nếp'],
    'carlita': ['dau', 'Đậu'],
    'peppa': ['na', 'Na'],
    'george': ['ngo', 'Ngô'],
    'robotbin': ['bin', 'Robot Bin'],
    'doozie': ['bong', 'Bông'],
    'pixiepup': ['mit', 'Mít'],
    'puggie': ['xu', 'Xù'],
    'creampup': ['kem', 'Kem'],
}

def replace_names(s: str) -> str:
    s2 = s.replace('Đảo Doraemon', 'Đảo Đồng Hồ')
    s2 = s2.replace('Trường học Nobita', 'Trường học của Tí')
    s2 = s2.replace('Phòng Mèo Gối', 'Phòng Gối Ôm')
    s2 = s2.replace('Pixie Pup', 'Mít')
    s2 = s2.replace('Puggie Paws', 'Xù')
    s2 = s2.replace('Cream Pup', 'Kem')
    s2 = PAT.sub(lambda m: NAME_MAP[m.group(1)], s2)
    return s2

def h16(s: str) -> str:
    return hashlib.sha256(s.encode('utf-8')).hexdigest()[:16]

khoa = []
doi_ten = {}
doc_lai = []
muc_luc_cu = {}

files = sorted(glob.glob(str(OLD / 'du-lieu' / 'tn*.json')))
assert len(files) == 30, f"Expected 30 json files, got {len(files)}"

for fp in files:
    d = json.load(open(fp, encoding='utf-8'))
    ch = d['chuong']
    shutil.copy2(OLD / 'doc' / f'{ch}.md', LOI / 'cu' / f'{ch}.md')

    def add(ma, loai, vai, ten, chu):
        has_ip = bool(PAT.search(chu))
        khoa.append({
            'ma': ma,
            'chuong': ch,
            'loai': loai,
            'vai': vai,
            'ten': ten,
            'chu': chu,
            'bam': h16(chu),
            'coTenHang': has_ip,
        })
        if has_ip:
            moi = replace_names(chu)
            doi_ten[ma] = moi
            doc_lai.append({
                'ma': ma,
                'chuong': ch,
                'loai': loai,
                'vai': DOI_VAI.get(vai, [vai, ten])[1],
                'cu': chu,
                'moi': moi,
                'co_giong': 'co' if loai in ('chinh', 'cham') else 'kiem_tra',
            })

    nois = []
    for t in d['trang']:
        tr = t['trang']
        nois.append(replace_names(t['noi']))
        for i, l in enumerate(t['loi'], 1):
            add(f'{ch}.t{tr}.l{i}', 'chinh', l.get('ai', 'ke'), l.get('ten', 'Dẫn truyện'), l['loi'])
        for i, c in enumerate(t.get('loiKhiCham', []), 1):
            add(f'{ch}.t{tr}.c{i}', 'cham', c.get('ai', 'ke'), c.get('ten', 'Dẫn truyện'), c['loi'])

    dung = []
    for qi, q in enumerate(d['cauHoi'], 1):
        add(f'{ch}.q{qi}.cauHoi', 'hoi', 'ke', 'Dẫn truyện', q['cauHoi'])
        lcs = q['luaChon']
        assert len(lcs) == 3, f"{ch}.q{qi} has {len(lcs)} options"
        for li, lc in enumerate(lcs, 1):
            add(f'{ch}.q{qi}.lc{li}', 'hoi', 'ke', 'Dẫn truyện', lc)
        add(f'{ch}.q{qi}.goiY', 'hoi', 'ke', 'Dẫn truyện', q['goiY'])
        add(f'{ch}.q{qi}.khen', 'hoi', 'ke', 'Dẫn truyện', q['khen'])
        # Support either integer index `dung` or exact string match
        ans = q.get('dung', q.get('dapAn'))
        if isinstance(ans, int):
            dung.append(ans)
        else:
            dung.append(lcs.index(ans))

    if d.get('cauKet'):
        add(f'{ch}.ket', 'ket', 'ke', 'Dẫn truyện', d['cauKet'])

    muc_luc_cu[ch] = {
        'so': d['so'],
        'ten': replace_names(d['ten']),
        'noi': nois,
        'dung': dung,
    }

(LOI / 'doi-vai.json').write_text(json.dumps(DOI_VAI, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(LOI / 'khoa-loi.json').write_text(json.dumps(khoa, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(LOI / 'doi-ten.json').write_text(json.dumps(doi_ten, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(LOI / 'muc-luc-cu.json').write_text(json.dumps(muc_luc_cu, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

with open(LOI / 'cau-can-doc-lai.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['ma', 'chuong', 'loai', 'vai', 'cu', 'moi', 'co_giong'])
    w.writeheader()
    w.writerows(doc_lai)

print(f'KHOA_LOI={len(khoa)} DOI_TEN={len(doi_ten)} CHUONG={len(muc_luc_cu)}')
tn01_doi = {k: v for k, v in doi_ten.items() if k.startswith('tn01.')}
print('TN01_DOI:', json.dumps(tn01_doi, ensure_ascii=False))
tn01_cnt = sum(1 for x in khoa if x['chuong'] == 'tn01')
print('TN01_TOTAL:', tn01_cnt, 'TN30_DUNG:', muc_luc_cu['tn30']['dung'])
# Sanity check: no leftover IP names anywhere in doi_ten values or muc_luc_cu
LEFTOVER_PAT = re.compile(r'Nobita|Shizuka|Jaian|Suneo|Doraemon|Peppa|George|Gabby|Pandy|Cakey|Carlita|Doozie|Pixie|Puggie|Cream Pup|Mèo Gối|Cat[Rr]at|Pillow|Baby Box|Catnip|Fairy', re.I)
leftover = [k for k, v in doi_ten.items() if LEFTOVER_PAT.search(v)]
leftover_kl = [x['ma'] for x in khoa if LEFTOVER_PAT.search(doi_ten.get(x['ma'], x['chu']))]
leftover_ml = [ch for ch, info in muc_luc_cu.items() if LEFTOVER_PAT.search(info['ten']) or any(LEFTOVER_PAT.search(n) for n in info['noi'])]
assert not leftover and not leftover_kl and not leftover_ml, f"Leftover IP names: doi={leftover} kl={leftover_kl} ml={leftover_ml}"
print('NO_LEFTOVER_IP_NAMES')
