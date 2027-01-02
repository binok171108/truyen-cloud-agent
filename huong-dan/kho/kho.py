"""Kho cây cối, đồ vật dùng chung cho MỌI truyện. Thay cho worldlib, lite, deco, wild, kitchen trong src/world.py:
    from kho import *
    W = World(...); mo(W)                  # mo() thay cho track(W); small(W, 1.0)
    W.zone('a'); dat(W, 'caydao', 2.4, -3.2, 1.1); dat(W, 'ghedai', -1.5, -1.8)
dat(W, tên, x, z, cỡ=1.0, **riêng) đứng đúng mặt đất, tự dọn cỏ và chắn đường. Tên và ảnh: huong-dan/kho/KHO.md. Nhà, phòng, cửa, hàng rào, biển: gọi W.house, W.room, W.fence, W.sign… như cũ.
Không viết hàm cây, hoa, bụi, đá riêng trong chương. Cây dựng ngoài kho bị ghi vào world.json (kho.tuChe) và kiem-chuong.mjs báo trượt.
Thiếu cây gì thật sự: thêm vào file này, dựng lại ảnh kho, đẩy lên repo cho mọi truyện cùng dùng."""
import os, re, sys, json, math, random
import worldlib, lite, deco, wild, kitchen
from worldlib import *
from wild import *
from lite import shr, pt, cyp, palm, bam, brl, reeds, forest_dry, stool, hangpot, wbasket, bike, lampL, vaseL, clockL, cushion, bloom, dots, climb, line, bulbline, jug, drape, skyline, cone_hat, basketboat, fishboat, sailship, buoy, lifering, track, report
_small = lite.small
def _dat(W, x, z): return W.h(W.x0 + x, z)

# ── cây chưa có trong các thư viện cũ
def _hoa(W, x, z, s, mau, la=None, k=26, seed=3):      # cây nở hoa kín cành, vài lá non: đào, mai, anh đào
    y = _dat(W, x, z); r = random.Random(int(seed * 97 + x * 13)); b = lambda P, n: mix('#6a4c54', '#b08a78', ss(n[:, 0] * .5 + n[:, 2] * .5, -.5, .8)); n0 = (x, y - .06, z); g = (x + .10 * s, y + .78 * s, z); D = [(-.62, 1.55, .05, .44), (.66, 1.60, -.05, .46), (.05, 2.02, 0, .52), (-.24, 1.30, .30, .30), (.38, 1.22, .28, .28)]
    W.add([cap(n0, g, .13 * s, .09 * s)] + [cap(g, (x + a * s * .9, y + (h - .18) * s, z + c * s), .065 * s, .03 * s) for a, h, c, _ in D], b, 'wood', res=.4, bake=False)
    for a, h, c, q in D:      # mỗi cụm là năm khối nhỏ cho tán xốp, rồi rắc hoa lên mặt trước
        W.add([ell((x + (a + math.cos(t) * q * .55) * s, y + (h + math.sin(t) * q * .40) * s, z + (c + .12 * math.cos(2 * t) * q) * s), q * .60 * s, q * .50 * s, q * .60 * s) for t in (.3, 1.55, 2.8, 4.1, 5.4)], lambda P, n: mix(mix(mau, '#8a4a70', .20), mix(mau, '#ffffff', .50), ss(n[:, 1] * .7 + n[:, 2] * .3 + nz3(P, 9) * .7, -.5, .9)), 'foliage', res=.26, bake=False)
        for m, d in ((mix_hex(mau, '#ffffff', .62), 0), (mix_hex(mau, '#c03a6a' if mau != '#ffc840' else '#e08a20', .25), 1)): bloom(W, [(x + (a + math.cos(t) * q * e) * s, y + (h + math.sin(t) * q * e * .78) * s, z + (c + q * .66 * math.sqrt(max(.05, 1 - e * e * .9))) * s) for t, e in [(r.uniform(0, 6.28), math.sqrt(r.random()) * .95) for _ in range(k // 5 + 1)]], (.046 - .008 * d) * s + .008, m)
    if la: W.add([ell((x + (a + math.cos(t) * q) * s, y + (h + math.sin(t) * q * .7) * s, z + (c + q * .5) * s), .06 * s, .025 * s, .035 * s, (0, 0, math.degrees(t))) for a, h, c, q in D for t in (.6, 2.4)], la, 'foliage', res=.25, bake=False)
    W.clear(x - .25, x + .25, z - .25, z + .25); W.block(x, z, .2 * s)
def mix_hex(a, b, t): A, B_ = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]; return '#%02x%02x%02x' % tuple(round(p + (q - p) * t) for p, q in zip(A, B_))
def _lieu(W, x, z, s=1.0, side=-1, seed=2):      # liễu rủ (mẫu: Kho Báu Chữ Nghĩa chương 3)
    y = _dat(W, x, z); r = np.random.default_rng(seed); B_ = [(side * .55, 2.15, .0, .62), (-side * .45, 2.2, -.1, .60), (.05, 2.5, -.05, .66), (side * 1.05, 2.0, .05, .42), (-side * .95, 2.0, 0, .40)]
    W.add([cap((x, y - .1, z), (x + side * .10 * s, y + 1.1 * s, z), .19 * s, .14 * s), cap((x + side * .10 * s, y + 1.05 * s, z), (x + side * .55 * s, y + 1.95 * s, z + .05), .13 * s, .07 * s), cap((x + side * .08 * s, y + 1.1 * s, z), (x - side * .45 * s, y + 1.95 * s, z - .1), .11 * s, .06 * s)], lambda P, n: mix('#7c6474', '#b89880', ss(n[:, 0] * -.5 + n[:, 2] * .5, -.3, .8)), 'wood', res=.5)
    W.add([ell((x + a * s, y + b * s, z + c * s), q * s, q * .62 * s, q * .75 * s) for a, b, c, q in B_], lambda P, n: mix('#3c8c74', '#b4dc74', ss(n[:, 1] * .7 + n[:, 2] * .3 + nz3(P, 4) * .5, -.5, .9)), 'foliage', res=.45, bake=False); V_, F_ = [], []
    for k in range(46):
        a, b, c, q = B_[k % 5]; u = r.uniform(-1, 1); X, Z = x + (a + u * q * .95) * s, z + (c + r.uniform(-.2, .75) * q) * s; Y = y + (b - .25 * q) * s; L = r.uniform(.75, 1.35) * s * (1.0 - .25 * abs(u)); g = r.uniform(-.08, .08)
        for i in range(7): t = i / 7; t2 = t + .17; w = .034 * s * (1 - .45 * t); sx = 1 if i % 2 else -1; m0 = (X + g * t * t, Y - L * t, Z); p = len(V_); V_ += [m0, (m0[0] + sx * w * 1.9, m0[1] - .045 * s, Z + .012), (X + g * t2 * t2 + sx * w * .3, Y - L * t2, Z), (m0[0] - w * .35, m0[1] - .06 * s, Z)]; F_ += [(p, p + 1, p + 2, p + 3)]
    W._two(V_, F_, lambda P, n: mix('#4a9c70', '#c0e27c', ss(nz3(P, 5) + (P[:, 1] - y - 1.0) * .4, -.6, .9))); W.block(x, z, .24 * s); W.clear(x - .3, x + .3, z - .3, z + .3)
def _qua(W, x, z, s=1.0, mau=('#c82c3c', '#ff7a5c'), n=11, r0=.085):      # cây tán tròn sai quả (mẫu: Bếp Quậy chương 9)
    W.tree(x, z, s); y = _dat(W, x, z); r = random.Random(int(x * 31)); P_ = []
    for k in range(n): a = math.pi * (k + .5) / n + r.uniform(-.1, .1); e = r.uniform(-.55, .62); P_.append((x + .08 * s - math.cos(a) * 1.10 * s * math.cos(e), y + 2.08 * s + math.sin(e) * .92 * s, z + math.sin(a) * 1.10 * s * math.cos(e)))
    W.add([ell(p, r0 * s, r0 * .94 * s, r0 * s) for p in P_], lambda P, n: mix(mau[0], mau[1], ss(n[:, 1] * .7 - n[:, 0] * .3 + n[:, 2] * .2, -.3, .95)), 'foliage', res=.21, bake=False)
def _nam(W, x, z, s=1.0, mau='#e8604c'):
    y = _dat(W, x, z)
    for dx, dz, q in ((0, 0, 1), (.15, .07, .62), (-.13, .08, .5)): h = .24 * q * s; W.add([cap((x + dx * s, y - .02, z + dz * s), (x + dx * s, y + h * .8, z + dz * s), .035 * q * s, .028 * q * s)], '#fff4e2', res=.35); W.add([ell((x + dx * s, y + h * .86, z + dz * s), .125 * q * s, .085 * q * s, .125 * q * s)], lambda P, n: mix(mau, mix_hex(mau, '#ffffff', .35), ss(n[:, 1], 0, 1)), res=.5); dots(W, [(x + (dx + a * q) * s, y + h * .86 + b * q * s, z + (dz + .105 * q) * s) for a, b in ((-.05, .035), (.045, .045), (0, .0))], .014 * q * s, '#fff8ea')
def _khom(W, x, z, s=1.0, mau='#f29eb6', n=9):      # khóm hoa nhỏ sát đất
    y = _dat(W, x, z); r = random.Random(int(x * 17 + z * 5)); P_ = [(x + r.uniform(-.32, .32) * s, y + r.uniform(.14, .30) * s, z + r.uniform(-.14, .14) * s) for _ in range(n)]; blades(W, x, z, 12, .24 * s, .32 * s, '#4f9a50', '#b8dc70', .016, .3); bloom(W, P_, .045 * s + .008, mau)

def _v(f, **m):      # gọi hàm cũ kiểu (W, x, z, s, …)
    return lambda W, x, z, s, k: f(W, x, z, **{**m, 's': s, **k})
def _n(f, cot='r', goc=1.0, **m):      # hàm đo bằng bán kính, bề rộng…
    return lambda W, x, z, s, k: f(W, x, z, **{**m, cot: goc * s, **k})
def _w(ten, **m): return lambda W, x, z, s, k: getattr(W, ten)(x, z, **{**m, **k})
_cay = lambda kieu: (lambda W, x, z, s, k: W.tree(x, z, s, kieu, **k))
def _dia(f): return lambda W, x, z, s, k: f(W, x, k.pop('y', _dat(W, x, z) + .02), z, s=s, **k)

# tên: (nhóm, tên tiếng Việt, cao chừng mấy mét khi cỡ = 1, cách dựng, dấu hiệu nhận ra khi chương tự chế)
DANH_MUC = {
 'caytron': ('cây', 'cây tán tròn, dùng nhiều nhất', 2.9, _cay('round')), 'bachduong': ('cây', 'bạch dương thân trắng', 2.9, _cay('birch')), 'thong': ('cây', 'thông nhiều tầng, truyện mùa đông tự phủ tuyết', 3.6, _cay('pine')), 'thongtuyet': ('cây', 'thông phủ tuyết dày', 2.6, _v(deco.snowpine)), 'tracba': ('cây', 'trắc bá dáng ngọn nến', 3.0, _v(cyp)),
 'dua': ('cây', 'dừa, cọ', 3.2, _v(palm)), 'chuoi': ('cây', 'chuối', 1.7, _cay('banana')), 'tre': ('cây', 'khóm tre', 3.3, _v(bam)), 'lieu': ('cây', 'liễu rủ', 3.0, _v(_lieu)),
 'caydao': ('cây', 'đào nở hoa hồng', 2.5, lambda W, x, z, s, k: _hoa(W, x, z, s, k.pop('mau', '#f28ab0'), '#8cc060', **k)), 'caymai': ('cây', 'mai vàng', 2.5, lambda W, x, z, s, k: _hoa(W, x, z, s, k.pop('mau', '#ffc840'), '#7cb454', **k)), 'caytao': ('cây', 'cây sai quả, mau=(đậm, nhạt) để đổi thành cam, đào, hồng', 2.9, _v(_qua)), 'chanhchau': ('cây', 'cây chanh, quất trong chậu đất', 1.2, _v(deco.lemon)),
 'keophi': ('cây', 'keo châu Phi tán dẹt', 2.9, _v(wild.acacia)), 'baobab': ('cây', 'bao báp', 3.4, _v(wild.baobab)), 'caygo': ('cây', 'cây gỗ rừng già có bạnh rễ', 3.4, _v(wild.caygo)), 'duoc': ('cây', 'đước rễ vòm', 2.0, _v(wild.duoc)), 'khuynhdiep': ('cây', 'khuynh diệp, bạch đàn', 3.0, _v(wild.bachdan)),
 'bui': ('bụi và hoa', 'bụi lá, fl=màu hoa', .5, lambda W, x, z, s, k: shr(W, x, z, .42 * s, **k)), 'buihong': ('bụi và hoa', 'bụi hoa hồng', .6, lambda W, x, z, s, k: deco.rosebush(W, x, z, .42 * s, **k)), 'duongxi': ('bụi và hoa', 'dương xỉ', .5, lambda W, x, z, s, k: wild.duongxi(W, x, z, .5 * s, **k)), 'lato': ('bụi và hoa', 'khóm lá to xứ nóng', .8, lambda W, x, z, s, k: wild.lato(W, x, z, .7 * s, **k)), 'chuoihoa': ('bụi và hoa', 'chuối hoa đỏ', 1.0, lambda W, x, z, s, k: wild.chuoihoa(W, x, z, .9 * s, **k)),
 'khomhoa': ('bụi và hoa', 'khóm hoa sát đất, mau=màu hoa', .3, _v(_khom)), 'chauhoa': ('bụi và hoa', 'chậu hoa, col=màu chậu, fl=màu hoa', .6, lambda W, x, z, s, k: pt(W, x, z, .2 * s, .3 * s, **{'fl': '#f29eb6', **k})), 'sen': ('bụi và hoa', 'sen trên mặt nước, y=mực nước', .6, _dia(wild.senta)), 'lau': ('bụi và hoa', 'lau sậy ven nước', .7, lambda W, x, z, s, k: reeds(W, x, z, h=.7 * s, **k)), 'cocao': ('bụi và hoa', 'khóm cỏ cao', .6, lambda W, x, z, s, k: wild.coto(W, x, z, .6 * s, **k)), 'nam': ('bụi và hoa', 'khóm nấm, mau=màu mũ', .3, _v(_nam)),
 'oaihuong': ('bụi và hoa', 'luống oải hương dài=m', .35, lambda W, x, z, s, k: (lambda d: deco.lavrow(W, x - d / 2, x + d / 2, z, h=.34 * s, **k))(k.pop('dai', 1.6))), 'lua': ('bụi và hoa', 'ruộng lúa chín dài=m, sau=m', .6, lambda W, x, z, s, k: (lambda d, q: deco.wheat(W, x - d / 2, x + d / 2, z - q / 2, z + q / 2, h=.62 * s, **k))(k.pop('dai', 1.8), k.pop('sau', .9))), 'luongrau': ('bụi và hoa', 'luống rau có ván dài=m', .3, lambda W, x, z, s, k: (lambda d: deco.bed(W, x - d / 2, x + d / 2, z, **k))(k.pop('dai', 1.5))),
 'da': ('đá, gỗ', 'hòn đá tròn', .35, lambda W, x, z, s, k: W.rock(x, z, .3 * s, **k)), 'dongda': ('đá, gỗ', 'đống đá cuội to', .6, lambda W, x, z, s, k: wild.dacum(W, x, z, .6 * s, **k)), 'khucgo': ('đá, gỗ', 'khúc gỗ mục có rêu, nấm', .35, lambda W, x, z, s, k: wild.khuc(W, x, z, L=1.4 * s, **k)), 'dongcui': ('đá, gỗ', 'chồng củi', .4, lambda W, x, z, s, k: deco.logs(W, x, z, .9 * s, **k)), 'vomda': ('đá, gỗ', 'vòm đá', 1.7, lambda W, x, z, s, k: wild.vomda(W, x, z, 2.2 * s, 1.7 * s, **k)), 'thacnuoc': ('đá, gỗ', 'thác nhỏ', 2.2, lambda W, x, z, s, k: wild.thac(W, x, z, 1.0 * s, 2.2 * s, **k)),
 'ghedai': ('đồ ngoài trời', 'ghế băng công viên', .8, _w('bench')), 'dencot': ('đồ ngoài trời', 'đèn cột', 2.3, _w('lamp')), 'denda': ('đồ ngoài trời', 'đèn đá', .9, _v(deco.stonelamp)), 'thunggo': ('đồ ngoài trời', 'thùng gỗ vuông', .4, lambda W, x, z, s, k: W.crate(x, z, .42 * s, **k)), 'thungtron': ('đồ ngoài trời', 'thùng tròn', .6, _w('barrel')), 'giomay': ('đồ ngoài trời', 'giỏ mây, fill=màu quả', .22, lambda W, x, z, s, k: wbasket(W, x, z, .17 * s, .2 * s, **k)), 'chumsanh': ('đồ ngoài trời', 'chum sành', .45, lambda W, x, z, s, k: deco.jar(W, x, _dat(W, x, z), z, .2 * s, .42 * s, **k)), 'bomnuoc': ('đồ ngoài trời', 'bơm tay và chậu gỗ', 1.0, lambda W, x, z, s, k: deco.pump(W, x, z, **k)),
 'sapcho': ('đồ ngoài trời', 'sạp chợ mái sọc', 2.0, lambda W, x, z, s, k: kitchen.stall(W, x, z, 1.9 * s, **k)), 'xedap': ('đồ ngoài trời', 'xe đạp', .8, lambda W, x, z, s, k: bike(W, x, _dat(W, x, z), z, s, **k)), 'cauda': ('đồ ngoài trời', 'cầu đá nhỏ dài=m', .6, lambda W, x, z, s, k: (lambda d: deco.archbridge(W, x - d / 2, x + d / 2, z, **k))(k.pop('dai', 2.2 * s))), 'choimat': ('đồ ngoài trời', 'chòi tròn mái nhọn', 2.8, lambda W, x, z, s, k: deco.gazebo(W, x, z, 1.25 * s, **k)), 'coixaygio': ('đồ ngoài trời', 'cối xay gió', 3.4, _v(deco.windmill)), 'cotco': ('đồ ngoài trời', 'cột cờ hai màu', 2.3, lambda W, x, z, s, k: kitchen.flagpole(W, x, z, 2.3 * s, **k)), 'leu': ('đồ ngoài trời', 'lều trại', 1.3, _v(wild.leu)), 'chuongga': ('đồ ngoài trời', 'chuồng gà', 1.6, lambda W, x, z, s, k: kitchen.coop(W, x, z, 1.7 * s, **k)),
 'ghecon': ('đồ trong nhà', 'ghế đẩu', .35, lambda W, x, z, s, k: stool(W, x, z, h=.36 * s, **k)), 'ghetua': ('đồ trong nhà', 'ghế tựa', .9, _w('chair')), 'bepga': ('đồ trong nhà', 'bếp lò có ống khói', 2.2, lambda W, x, z, s, k: deco.stove(W, x, z, **k)), 'tubep': ('đồ trong nhà', 'tủ bếp có bồn rửa', .8, lambda W, x, z, s, k: deco.counter(W, x, z, 1.6 * s, **k)), 'tulanh': ('đồ trong nhà', 'tủ lạnh bo tròn', 1.6, lambda W, x, z, s, k: kitchen.fridge(W, x, z, h=1.62 * s, **k)), 'logach': ('đồ trong nhà', 'lò gạch vòm', 1.5, lambda W, x, z, s, k: kitchen.brickoven(W, x, z, 1.5 * s, **k)),
 'bosua': ('thú đứng yên', 'bò sữa', .8, _v(deco.cow)), 'cuu': ('thú đứng yên', 'cừu', .6, _v(deco.cuu)), 'ngua': ('thú đứng yên', 'ngựa', 1.3, _v(deco.horse)), 'gamai': ('thú đứng yên', 'gà mái', .35, _v(deco.hen)),
 'thungchai': ('nước và biển', 'thuyền thúng, y=mực nước', .4, lambda W, x, z, s, k: basketboat(W, x, z, r=.62 * s, **k)), 'thuyenca': ('nước và biển', 'thuyền đánh cá', 1.5, lambda W, x, z, s, k: fishboat(W, x, z, L=2.4 * s, **k)), 'phaotieu': ('nước và biển', 'phao tiêu', .6, _v(buoy)), 'sanho': ('nước và biển', 'san hô cành', .5, lambda W, x, z, s, k: wild.sung(W, x, z, .5 * s, **k)), 'sanhonao': ('nước và biển', 'san hô não', .35, lambda W, x, z, s, k: wild.nao(W, x, z, .4 * s, **k)), 'quatbien': ('nước và biển', 'quạt biển', .7, lambda W, x, z, s, k: wild.quat(W, x, z, .7 * s, **k)), 'rongbien': ('nước và biển', 'rong bẹ cao', 2.6, lambda W, x, z, s, k: wild.taobe(W, x, z, 2.6 * s, **k)), 'haiquy': ('nước và biển', 'hải quỳ', .35, lambda W, x, z, s, k: wild.haiquy(W, x, z, .4 * s, **k)), 'saobien': ('nước và biển', 'sao biển', .05, lambda W, x, z, s, k: wild.saobien(W, x, z, .12 * s, **k)),
 'bangtroi': ('băng tuyết', 'tảng băng trôi dẹt', .2, lambda W, x, z, s, k: wild.tang(W, x, z, 1.6 * s, .9 * s, **k)), 'nuibang': ('băng tuyết', 'núi băng', 2.0, _v(wild.nuibang)), 'dongtuyet': ('băng tuyết', 'gò tuyết hay gò cát, col=màu', .4, lambda W, x, z, s, k: wild.dun(W, x, z, 1.2 * s, .4 * s, .6 * s, **k)),
}
def dat(W, ten, x, z, co=1.0, **k):
    """đặt một món trong kho. co = cỡ so với cỡ chuẩn (0,6 đến 1,6)"""
    if ten not in DANH_MUC: import difflib; raise SystemExit(f"kho không có '{ten}'. Gần giống: {', '.join(difflib.get_close_matches(ten, DANH_MUC, 5, .3)) or 'không có'}. Xem huong-dan/kho/KHO.md")
    W.__dict__.setdefault('kho', {}); W.kho[ten] = W.kho.get(ten, 0) + 1; q = dict(k)
    while True:
        try: return DANH_MUC[ten][3](W, x, z, co, dict(q))
        except TypeError as e:
            m = re.search(r"unexpected keyword argument '(\w+)'", str(e))
            if not m or m[1] not in q: raise
            q.pop(m[1]); print(f"kho: '{ten}' không có tham số {m[1]}, dùng màu, dáng sẵn có")
def rung(W, loai=('caytron',), day=1.0):      # dải cây xa sau ba khu. loai: caytron, thong, bachduong
    M = dict(caytron='round', thong='pine', bachduong='birch'); forest_dry(W, day, kinds=tuple(M[q] for q in loai))

# ── sổ theo dõi: cây nào không do kho dựng thì ghi lại
_KHOA = {os.path.basename(m.__file__) for m in (worldlib, lite, deco, wild, kitchen)} | {'kho.py'}
_CAY = {'tree', 'bush', 'shrub', 'forest', 'orchard', 'flowerbox', 'window', '_path', '_snowcaps', 'finish'}
_THO = {'add', 'mesh', 'clay', 'box', 'cyl', 'ball', '_two', '_keep', 'keep', '<lambda>', '<listcomp>', '<genexpr>'}
def _diu(c, m=.38, s=.10):      # kéo về xám cùng độ sáng rồi pha trắng; chỉ đụng màu đang rực
    r = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; y = .3 * r[0] + .59 * r[1] + .11 * r[2]; k = m * min(1, max(0, (max(r) - min(r) - 50) / 60)); return '#%02x%02x%02x' % tuple(round((v + (y - v) * k) * (1 - s * k / m) + 255 * s * k / m) for v in r)
def mo(W, nho=1.0):
    track(W); _small(W, nho); W.kho = {}; W.tuChe = {}; k0 = W._keep
    def keep(ob, prof, tex, bake=True, zone=None):
        f = sys._getframe(1); ngoai = None
        while f:      # đi ngược từ chỗ dựng hình ra world.py; gặp hàm cây của thư viện trước thì là cây trong kho
            t, h = os.path.basename(f.f_code.co_filename), f.f_code.co_name
            if t in _KHOA and h not in _THO: break
            if t not in _KHOA: ngoai = f'{t}:{f.f_lineno}'; break
            f = f.f_back
        la = prof == 'foliage'
        if not la and ngoai and len(ob.data.vertices) > 40:      # tô lá mà khai loại khác cũng tính: phần lớn đỉnh là xanh lá
            ca = ob.data.color_attributes.active_color
            if ca: c = np.empty(len(ca.data) * 4); ca.data.foreach_get('color_srgb', c); c = c.reshape(-1, 4); la = float(((c[:, 1] > c[:, 0] * 1.08) & (c[:, 1] > c[:, 2] * 1.25)).mean()) > .7
        if la and ngoai: W.tuChe[ngoai] = W.tuChe.get(ngoai, 0) + sum(len(p.vertices) - 2 for p in ob.data.polygons)
        return k0(ob, prof, tex, bake, zone)
    for k in ('grass', 'ground', 'far'):      # cỏ mặc định của vài chủ đề tươi quá, cả chương bị chấm "đậm quá": làm dịu, trừ khi chương tự ghi theme_over
        if W.theme in worldlib.THEMES and W.T.get(k) == worldlib.THEMES[W.theme].get(k): W.T[k] = [_diu(c) for c in W.T[k]]
    W._keep = keep; j0 = W._json
    def js(lm):
        j0(lm); p = W.out + '/world.json'; J = json.load(open(p, encoding='utf-8')); J['kho'] = dict(dung=W.kho, tuChe=W.tuChe); json.dump(J, open(p, 'w', encoding='utf-8'), ensure_ascii=False)
    W._json = js
