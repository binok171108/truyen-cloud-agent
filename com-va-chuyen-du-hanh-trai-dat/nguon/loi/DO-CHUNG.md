# Đồ và động tác chung (`shared/traidat.js`)
Mẫu dùng thật: `ch03/chapter-script.js`. Nạp: `import { doChung, bongDat, bongMo, bongThu, congMo, congDong, kimQuay, maySang, ghiVo, catVo, banDo, khungChan } from '../shared/traidat.js?v=3';`

- `props: { ...doChung({ mtg: [x,0,z], zone: 'a', yaw: 16, vo: true }), … }` khai máy thời gian `mtg`, bong bóng `bong`, cổng `cong`, bản đồ `bando`, vở `vo`, bút `but`. Bỏ `mtg` nếu chương không có máy; `vo: false` nếu không ai ghi vở. Máy rộng 2,44 m: chừa bán kính 1,3 m, đừng cho ai xuất hiện cách tâm máy dưới 1,6 m.
- Bong bóng: `bongDat(x, z, [1.72,1.30,1.12])` trong `setup` mọi cảnh ở quá khứ (cả nhóm đứng trong bong bóng); `bongMo` phồng lên; `leave: bongThu(CO)` ở cảnh SAU để thu lại trước khi chạy. Vật bay tới thì nảy ra khỏi vỏ (xem `calls.nay` ở ch03).
- Cổng: `congMo(x, z, yaw)`, rồi `congDong()`. Cho từng bạn hiện ở miệng cổng, cách nhau từ 0,45 m, rồi `walk` ra lần lượt.
- `kimQuay(vòng, ms)` kim đồng hồ quay · `maySang()` máy sáng, sẵn sàng đi · `ghiVo([nhìn x,z])`, `catVo()` Tí ghi vở.
- Câu kết: `banDo(n, [x,y,z], { k: .95, yaw: -6 })`: bản đồ mở, n-1 ô đã đi, hình dán `tem` bay vào ô thứ n. Chương nào cũng phải nặn prop `tem` riêng (tròn, bán kính .058, xem ch03) và khai `tem: { zone, at: [x,1.4,0], hidden: true }`. Đặt bản đồ lệch hẳn một bên, đừng che mặt ai.
- `khungChan(x, dist, { pitch, yaw, za, zt })`: khung cận mà chân người vẫn nằm trên phụ đề. Dùng cho mọi câu nói thường; chỉ khung nhìn đồ vật mới tự ghi tay. Cầm dist 2,7 tới 4,2.
- Prop ghi `thoang: true` thì người đi xuyên được (bong bóng, cổng sáng). Đừng ghi cho đồ thật.
- `cast: []`: Cốm, Sao Ước, Lịch Nhỏ, Tí đã có sẵn ở mọi chương. Ghi lại id là thành hai bạn giống nhau trong hình.
- `slider` nhận `settleMs` và `xem: '…'`: bé kéo xong, cảnh diễn hết rồi mới báo Xong.
- Khói lớn đừng dùng hạt `smoke`, `steam` phóng to (thành đĩa tròn mờ): nặn cụm khói bằng đất sét như prop `khoi` ở ch03.
- Quá khứ không cây cỏ: `theme='desert'` và ghi đè màu (theme khác làm mặt đất khuất nắng ngả xanh lá); `path=None`, `density=0`, `flowers={}`, `leaf`, `grass` cùng tông đất.
- Trời: tầng 1 đến 3 trong `sky` phải xanh lam hoặc tím lam (lam hơn đỏ ít nhất 12), hồng cam để ở tầng 4, 5.
- Ảnh bìa: `node tools/qa/bia-canh.mjs NN sXbY /tmp/biaNN.jpg 960 520 '{"target":[…],"yaw":0,"pitch":2,"dist":5,"fov":44,"up":0}'` rồi lưu `chNN/textures/poster.webp`. Chọn câu có đủ mặt bạn và vật chính của chương, đừng dùng cảnh mở đầu còn trống.
- Đổi file chung (`shared/*.js`) thì tăng số `?v=` ở chỗ nạp. Chạy `tools/build.sh` thì đừng đặt `LD_LIBRARY_PATH`.
- **Vũ trụ** (mẫu `ch02`): `theme='desert'`, `path=None`, `density=0`, đất thả xuống `ground=lambda x,z,y: -60.0`, thay `W._terrain` bằng tấm nhỏ dưới sâu (phải còn `Terrain_World`); lối đi là `W.deck` ở y 0; phông là vòm lưới màu đỉnh kiểu `glow`, sao là hình thoi nhỏ nhiều lớp; mood tự khai `stars: 0, orb: 0`, `glow` từ 0,8; `calls.vutru` đẩy sương ra xa. Xem `ch02/src/world.py` dòng 1–12, `ch02/chapter-script.js` dòng 33–70.
- **Mặt nước dâng, rút** (mẫu `ch05`): ghi đè vị trí của mặt nước `Water` ngay trong `calls` của chương; suối là nhiều khúc mọc nối nhau.
- **Dưới biển** (mẫu `ch06`, ghi đầu `ch06/src/world.py`): theme `reef`, `path=None`, `density=0`, `W.sea(-60,60)` trùm cả các khu dưới nước; trần nước là lưới `glow` ở y 5,5 lật mặt xuống; gợn cát bằng dải lưới thấp; nắng lung linh là prop `luoi` (nút `glassyGon`) hai lớp trôi ngược nhau (`calls.nang`); đá xa màu `xa` để sương mờ; `moods` tăng `rays` 0,6–0,8, tint sáng; bong bóng `bubbles` với `co` 2,2–3,4.
- GLB nén ghi cỡ và vị trí vào từng nút: `calls` tự đổi cỡ hay chỗ của nút thì nhân, cộng với giá trị gốc (`__rest`, xem hàm `co` ở ch06), không thì vật phình to, lệch chỗ.
