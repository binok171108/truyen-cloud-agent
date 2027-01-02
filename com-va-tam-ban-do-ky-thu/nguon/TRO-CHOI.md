# Năm trò mới và tay nghề chung
Mã: `shared/tro-moi.js`, `shared/tay-nghe.js`. Bộ kiểm tự chơi được cả năm trò bằng tay (`tools/kiem.sh NN du`, `tools/qa/drive.mjs NN`).

## Chung cho cả năm trò (như `tap`, `drag`)
- Đặt trong `interactive` của câu. `goc: 't3.v1'` lấy lời start, wrong, hint, done; không có thì `hint: '…'`.
- `focus` khung máy quay lúc chơi · `onDone: [lệnh]` khi xong · `next: { type, … }` nối bước nữa, trò nào cũng nối được · `settleMs` nghỉ trước khi báo xong · `size` cỡ vòng chạm (px).
- Có sẵn: nút "✨ Giúp bé", tiếng tách, tùng, keng, dọn sạch khi rời câu, trạng thái cuối tự đặt lại khi bé nhảy qua câu.
- **Kết quả nào phải còn lại thì ghi trong `do` của từng món hoặc `onDone`.** `each`, `eachNac`, `onHung`… chỉ chạy lúc bé chơi, không chạy khi nhảy qua.
- Danh sách theo lượt (`eachVong`, `eachNhom`): `[[lệnh], [lệnh]]` là lượt nào cũng chạy cả danh sách; `[[[lệnh]], [[lệnh]]]` là lượt 1, lượt 2…
- Vật chơi phải nằm trong khoảng trống giữa bảng trò (cách mép trên 60 px) và khung phụ đề; bộ kiểm in `PAD_OUT` nếu lệch.

## hung: đẩy rổ hứng đồ rơi
```js
interactive: { type: 'hung', goc: 't2.v1', ro: 'ro', tai: [2.6, .1, .1], x: [1.3, 3.9], khieng: ['deo', 'bedeo'], focus: …,
  o: [[-.1,.12,0], [.1,.12,0], [0,.12,-.1]],                                  // chỗ nằm trong rổ, tính từ gốc rổ, theo thứ tự hứng được
  roi: [{ prop: 'tr1', tu: [1.6, 1.8, -.8] }, { prop: 'tr2', tu: [3.2, 1.8, -.8], do: [['call','dem']] }, { prop: 'tr3', tu: [2.4, 1.8, -.8] }],
  each: [['emit','star','ro',{ n: 4 }]] }
```
- `tai` chỗ rổ đứng lúc đầu và lúc xong · `x` khoảng rổ chạy · `tu` điểm rơi (x tự ép vào khoảng `x`). Đồ đang nằm sẵn đúng `tu` thì lung lay rồi rơi; đồ ẩn thì tự hiện ra ở `tu`.
- `mieng` .26 miệng rổ cao bao nhiêu so với gốc rổ · `rong` .42 hứng lệch được bao nhiêu mét · `roiMs` 1700 · `nhip` 2600 giữa hai món · `cungLuc` 1 món trên không · `ban` .07 bán kính món.
- `khieng` một hay hai bạn chạy theo rổ (`khiengD` cách hai bên, bỏ trống thì tự đo rổ, `khiengZ`): đừng để ai đứng trên đường chạy. `each`, `truot: [lệnh]`, `onHung(n, api)`.
- Trượt thì món nảy, lăn ra mép rồi rơi lại lượt sau; trượt 3 lần thì tự dễ hơn.

## quay: xoay tròn
```js
interactive: { type: 'quay', prop: 'banxoay', vong: 4, nac: 8, eachVong: [['call','rai']], onDone: … }     // quay đủ 4 vòng
interactive: { type: 'quay', prop: 'khoa/so', truc: 'z', nac: 10, tu: 0, dich: 6, saiDo: [['rung','khoa',500]] }   // dừng đúng nấc 6
```
- `prop` vật xoay (cả món hoặc một nút, tâm xoay là gốc của nút) · `truc` 'y' mặt bàn, 'z' mặt số nhìn thẳng, 'x' tay quay bên hông. Xoay cùng chiều ngón tay; mặt quay lưng lại máy quay thì `mat: -1`. `at` tâm vòng chạm nếu khác `prop`.
- `nac` số nấc · `dich` nấc đúng hoặc `[3, 8]` · `tu` nấc lúc đầu (nấc tăng theo chiều kim đồng hồ) · `chieu` 1 hoặc -1: chỉ tính một chiều (`vong`).
- `onNac(i, api)`, `eachNac`, `onVong(n, api)`, `drive: […]` như `swipe`. Đủ vòng thì vật trở về đúng thế ban đầu. Đồ nằm trên bàn xoay: `['attach', món, 'banxoay', [x,y,z]]`.

## nhip: gõ theo nhóm
```js
interactive: { type: 'nhip', at: { at: 'trong', d: [0,.3,0] }, vat: 'trong', so: 12, nhom: 3, eachNhom: [[['call','tu',1]], [['call','tu',2]], [['call','tu',3]], [['call','tu',4]]] }
```
- `so` tối đa 24, chia hết cho `nhom`. Nhanh chậm tùy bé. `vat` món nhún theo tay (bỏ trống thì lấy `at`). `each` mỗi cái gõ, `onGo(n, api)`.

## denpin: rọi đèn trong tối
```js
interactive: { type: 'denpin', dich: [{ at: 'mat1', do: [['call','chop','mat1',1]] }, { at: 'bui', d: [0,.4,0], do: […] }, { at: 'choi', sai: true, do: […] }], onDone: [['light','day',900]] }
```
- `at` prop, nút, người hay điểm · `loe: [lệnh]` khi ánh sáng vừa chạm · `sai: true` nhầm. `r` 92 bán kính sáng (px) · `toi` .74 độ tối · `giuMs` 400. Tìm thấy rồi thì chỗ đó sáng luôn. `onThay(n, api)`.
- Cảnh nên sáng vừa (`day`, `golden`): lớp tối đã phủ lên, dùng `night` nữa thì tối quá.

## noi: nối dây thành cặp
```js
interactive: { type: 'noi', cap: [{ tu: { chu: '20 : 4' }, den: { chu: '5' }, do: […] }, { tu: { prop: 'the1' }, den: { chu: '3', at: [2, 1.3, 0] } }], thuTu: [1, 0] }
```
- Thẻ chữ (`chu`) không ghi `at` thì tự xếp: cầm ngang hai hàng trên dưới, cầm dọc hai cột; tới 5 cặp. Hàng dưới nằm sát phụ đề, nên lùi máy quay cho mặt người ở giữa. Thẻ 3D: `prop` (`d` nhích tâm).
- `thuTu` thứ tự của bên `den` (tự xáo sẵn) · `dap: '5'` ở nhiều cặp thì thẻ cùng đáp án nối lẫn nhau được · `saiDo`, `onNoi(n, api)`. Bé kéo dây, hoặc chạm thẻ này rồi chạm thẻ kia.

## Tay nghề chung: `['call', 'tên', …]`, khỏi khai trong `calls` (khai trùng tên thì bản của chương thắng)
- `gan` `['call','gan','no','deo','head',[0,.2,.1],[0,0,0],1]` gắn đồ vào khớp (head, spine, armA, armB, legA…), mét, tính từ khớp.
- `doi` `['call','doi','mu','ti',{ co: 1, cao: 0 }]` đội mũ, nón của chương lên đầu. Gọi lại ở `setup` mỗi cảnh.
- `phong` `['call','phong','deo',.8,600]` bụng phồng 0 đến 1 (cần `bung: { at: […], hidden: true }` trong `props`); bạn không đen thì `{ mau: '#…' }`.
- `lac` `['call','lac','deo',{ deg: 10, hz: 2, ms: 2000, tho: .1 }]` nghiêng ngả, thở phập phồng quanh dáng nền `s`, `r`, `y`.
- `lan` `['call','lan','deoem',1600,2]` lộn vòng như bóng, đặt cạnh `walk` cùng thời gian.
- `nhay` `['call','nhay','deo',[x,z],[nhìn x,z],620,.42,[lệnh khi đáp]]` nhảy phốc lên bục, qua khay.
- `tung` `['call','tung','banh1',[[x,y,z],[x,y,z]],{ ms: 760, cao: .4 }]` nảy mãi qua các điểm tới khi có lệnh khác.
- `an` `['call','an','banh1','deoem',{ no: .4, then: [lệnh] }]` bay cong vào miệng, `no` là bụng phồng thêm.
- `tan` `['call','tan',['bi1','bi2'],'tui',[[x,z],[x,z]],{ nem: .5 }]` bắn ra, rơi, lăn về chỗ; nhận cả nút `'bi/b1'`.
- `gom` `['call','gom',['bi1','bi2'],{ at: 'ro', d: [0,.2,0] }]` từng món bay vào một chỗ rồi ẩn.
- `om` `['call','om','deo',2400,{ tay: 'armB' }]` một tay vòng qua vai bạn, thêm `['gian','deo',{ tay: 2.4 }]` cho dài; `0` là buông.
- `keu` `['call','keu','chuong']` nhún nhảy, sáng nhấp nháy gọi bé; mỗi lúc một vật; `['call','keu',0]` là thôi.
- `chop` `['call','chop','mat1',1]` hai con mắt hiện ra rồi chớp mãi (`mat1: { model: 'matdu', at: […], hidden: true }`); `0` là tắt.
- Trong mã của chương: `import { TAY_NGHE as T } from '../shared/tay-nghe.js?v=1'; T.gan(ctx, 'no', 'deo', 'head', [0,.2,0])`.

## Riêng truyện Tấm Bản Đồ (mã: `shared/xe.js`, cuối `shared/tay-nghe.js`)
- **Xe, thuyền, giỏ bay chở bạn đi:** `['call','ngoi','xedau',{ dau:'lai', com:'sau' }]` · `['call','xe','xedau',[[x,z],[x,y,z],…],ms,{ yaw, deu:true, bang:true }]` chạy êm qua các điểm, dốc thì chúi mũi (`bang` = luôn nằm ngang: thuyền, khinh khí cầu), bánh `b1…b4` tự lăn · `['call','xuong','dau',[x,z],mặt]`. Đồ khác của chương (thuyền, giỏ) dùng y như vậy, ghế ghi thẳng `{ com:[x,y,z,xoay] }` mét tính từ gốc vật. Trong `drive` của `slider`, `swipe`, `quay`: `['xe','xedau',[[x,y,z],…]]` ngón tay kéo tới đâu xe chạy tới đó. Sang khu mới bằng xe: `startActors: { dau: { x, z, yaw, xe:'xedau' }, com: { x, z, xe:'xedau' } }`. Gọi `ngoi` lại ở `setup` của cảnh nếu cảnh bắt đầu trên xe mà không dùng `xe:` trong startActors.
- **Tấm bản đồ:** `['call','bando', NN]` Cốm mở bản đồ trước ngực (các nơi của chương trước đã vẽ sẵn, ô chương NN còn trống), `['call','ve', NN]` nét mực tự vẽ nơi mới, lấp lánh. `['call','bando', NN, 'com', { moi: 1 }]` đã có cả nơi mới. Nhận `NN` là số, 11 là ô giữa có cả nhóm. Cất đi: `['drop','com']` rồi `['hide','bando']`.
