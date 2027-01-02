# Kho cây cối, đồ vật dùng chung

Boss (02/01/2027): "Cả cách làm cây cối object nữa các agent khác giao mỗi thằng làm 1 kiểu". Từ nay mọi truyện lấy cây, hoa, đá, đồ ở đây. Dùng lại cây và đồ thì được, **lặp lại bố cục cảnh thì không** (xem `AGENTS.md` bước 3).

## 1. Cây, hoa, đá, đồ đứng yên trong cảnh
![cây và đá](anh/cay-va-do.jpg)

Trong `chNN/src/world.py`:
```python
from kho import *                                 # thay cho worldlib, lite, deco, wild, kitchen
W = World('/home/user/book/chNN', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=117, path=…)
mo(W)                                             # bắt buộc, thay cho track(W); small(W, 1.0)
W.zone('a'); dat(W, 'caydao', 2.4, -3.2, 1.1)     # tên, x trong khu, z, cỡ. Tự đứng đúng mặt đất
dat(W, 'khomhoa', -1.2, .9, mau='#ffc840')
W.mark('thapdongho', W.x0, 1.6, -2.4)             # đánh dấu vật chủ đạo đã ghi trong bảng bối cảnh
W.zone('all', 0); rung(W, ('caytron', 'bachduong'), 1.0); W.mountains('soft'); W.finish(bake='nobake' not in sys.argv)
```
Nhà, phòng, hàng rào, biển hiệu vẫn gọi `W.house`, `W.room`, `W.fence`, `W.sign`… (danh sách ở `GUIDE.md`).

<!-- bang1 -->
| Nhóm | Tên dùng trong `dat(W, …)` |
|---|---|
| cây | `caytron` cây tán tròn, dùng nhiều nhất; `bachduong` bạch dương thân trắng; `thong` thông nhiều tầng, truyện mùa đông tự phủ tuyết; `thongtuyet` thông phủ tuyết dày; `tracba` trắc bá dáng ngọn nến; `dua` dừa, cọ; `chuoi` chuối; `tre` khóm tre; `lieu` liễu rủ; `caydao` đào nở hoa hồng; `caymai` mai vàng; `caytao` cây sai quả, mau=(đậm, nhạt) để đổi thành cam, đào, hồng; `chanhchau` cây chanh, quất trong chậu đất; `keophi` keo châu Phi tán dẹt; `baobab` bao báp; `caygo` cây gỗ rừng già có bạnh rễ; `duoc` đước rễ vòm; `khuynhdiep` khuynh diệp, bạch đàn |
| bụi và hoa | `bui` bụi lá, fl=màu hoa; `buihong` bụi hoa hồng; `duongxi` dương xỉ; `lato` khóm lá to xứ nóng; `chuoihoa` chuối hoa đỏ; `khomhoa` khóm hoa sát đất, mau=màu hoa; `chauhoa` chậu hoa, col=màu chậu, fl=màu hoa; `sen` sen trên mặt nước, y=mực nước; `lau` lau sậy ven nước; `cocao` khóm cỏ cao; `nam` khóm nấm, mau=màu mũ; `oaihuong` luống oải hương dài=m; `lua` ruộng lúa chín dài=m, sau=m; `luongrau` luống rau có ván dài=m |
| đá, gỗ | `da` hòn đá tròn; `dongda` đống đá cuội to; `khucgo` khúc gỗ mục có rêu, nấm; `dongcui` chồng củi; `vomda` vòm đá; `thacnuoc` thác nhỏ |
| đồ ngoài trời | `ghedai` ghế băng công viên; `dencot` đèn cột; `denda` đèn đá; `thunggo` thùng gỗ vuông; `thungtron` thùng tròn; `giomay` giỏ mây, fill=màu quả; `chumsanh` chum sành; `bomnuoc` bơm tay và chậu gỗ; `sapcho` sạp chợ mái sọc; `xedap` xe đạp; `cauda` cầu đá nhỏ dài=m; `choimat` chòi tròn mái nhọn; `coixaygio` cối xay gió; `cotco` cột cờ hai màu; `leu` lều trại; `chuongga` chuồng gà |
| đồ trong nhà | `ghecon` ghế đẩu; `ghetua` ghế tựa; `bepga` bếp lò có ống khói; `tubep` tủ bếp có bồn rửa; `tulanh` tủ lạnh bo tròn; `logach` lò gạch vòm |
| thú đứng yên | `bosua` bò sữa; `cuu` cừu; `ngua` ngựa; `gamai` gà mái |
| nước và biển | `thungchai` thuyền thúng, y=mực nước; `thuyenca` thuyền đánh cá; `phaotieu` phao tiêu; `sanho` san hô cành; `sanhonao` san hô não; `quatbien` quạt biển; `rongbien` rong bẹ cao; `haiquy` hải quỳ; `saobien` sao biển |
| băng tuyết | `bangtroi` tảng băng trôi dẹt; `nuibang` núi băng; `dongtuyet` gò tuyết hay gò cát, col=màu |
<!-- /bang1 -->

## 2. Đồ cầm, kéo, chạm được
![đồ vật](anh/do-vat.jpg)

Chép file rồi khai trong `props` của kịch bản, không nặn lại: `cp huong-dan/kho/do-vat/gio.glb chNN/models/props/`

<!-- bang2 -->
`balo` ba lô xanh, `bando` bản đồ kho báu, `banhmilat` lát bánh mì, `batcom` bát cơm, `binhnuoc` bình rót nước, `binhtuoi` bình tưới cây, `bong` quả bóng sọc, `bua` cái búa, `butchi` bút chì, `ongbut` ống bút màu, `ca` con cá, `cam` quả cam, `tao` quả táo, `chuoi` nải chuối, `chan` túi ngủ, chăn cuộn, `chau` chậu rửa, `chongchong` chong chóng cắm chậu, `xo` xô, cốc trơn, `khomco` khóm cỏ hoa trắng, `cup` cúp vàng, `denbao` đèn bão xách tay, `denlong` đèn lồng đỏ, `dia` cái đĩa, `dieu` con diều, `gaubong` gấu bông, `ghesoc` ghế tựa sọc, `gio` giỏ mây hai quai, `gioquai` giỏ xách một quai, `hoacuc` bông cúc vàng, `keo` cái kéo, `khan` chồng khăn, `khay` cái khay, `laban` la bàn, `lo` hũ trắng nơ xanh, `loxanh` lọ xanh nút bần, `huhoa` hũ kẹo in hoa, `mayanh` máy ảnh, `murom` mũ rơm, `nen` nến trên đế, `ongnhom` ống nhòm, `hopqua` hộp quà thắt nơ, `ro` rổ tre, `sach` quyển sách đỏ, `sao` ngôi sao vàng, `bangghi` bảng kẹp giấy và bút, `thang` cái thang, `thiago` thìa gỗ, `trong` cái trống, `tuigiay` túi giấy đựng bánh, `thungrac` thùng rác tái chế, `dongho` đồng hồ đứng, `to` hũ kẹo màu, `xetai` xe tải đồ chơi, `thungnuoc` thùng gỗ đai xanh, `xocat` xô và xẻng chơi cát.
<!-- /bang2 -->

## 3. Phải tự nặn thêm món riêng của chương
Món riêng làm nên chương thì cứ nặn, bằng `claylib` (`src/props.py`). Giữ đúng kiểu, máy đo được:

| Điểm | Mức | Vì sao |
|---|---|---|
| Khối | đất nặn tròn, to, ít chi tiết; cạnh luôn bo, `box(…, r)` có r từ 8% bề rộng | cạnh gắt dưới 28% ở mọi truyện đạt, trên 30% là trượt |
| Tam giác | 600 đến 2.600 một món, tối đa 13.000 | nặng máy |
| Màu | 2 đến 4 màu một món, lấy mã trong `BANG-MAU.md`, không đen tuyền, không màu nguyên chất | gắt trên 8% bề mặt là trượt |
| Chuyển màu | `grad` hoặc `spots` nhẹ, sáng ở trên, không dán ảnh | cùng một ánh sáng |
| Tán cây | nhiều cụm tròn chồng nhau, nhạt ở đỉnh, đậm ở gốc | không dùng một quả cầu đơn, không dùng hình chóp nhọn |
| Cỡ | theo Cốm cao 0,95: cây 2,5 đến 3,5, nhà cao hơn 2, ghế 0,35, đồ cầm 0,15 đến 0,3 | |

Tên món trùng tên trong kho mà truyện cần dáng khác thật: ghi vào `tuLam` của chương trong bảng bối cảnh, kèm lý do.

## 4. Thêm vào kho
Cây hay đồ sẽ dùng ở nhiều chương: thêm hàm vào `kho.py` (một dòng trong `DANH_MUC`) hoặc thả file vào `do-vat/` và ghi tên trong `do-vat/ten.json`, chạy `python3 -I huong-dan/kho/viet-danh-muc.py`, rồi đẩy lên repo. Đừng để bản riêng trong truyện.
