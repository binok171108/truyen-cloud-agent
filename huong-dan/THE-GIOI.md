# Thế giới nằm ngang, các bạn chạy qua lại
Cập nhật 28/12/2026. Boss dặn 22/12 (ý): chuyển cảnh phải lướt nhẹ nhàng, các nhân vật chạy sang khu mới, không cắt cảnh, không dịch chuyển tức thì.

Xem `THE-GIOI.jpg` trước: mặt bằng thật của một chương và một lần chạy theo thời gian. Số đo lấy từ 141 chương đã xong.

## 1. Hình dung
Mỗi chương là **một** thế giới 3D dài theo chiều ngang (trục x), như một con phố. Ba khu a, b, c đứng cạnh nhau trên cùng một lối đi. Máy quay đứng phía trước, nhìn vào. Sang cảnh mới thì máy lướt ngang, các bạn chạy theo lối đi sang khu đó, ánh sáng đổi dần trên đường.

Không làm mỗi cảnh một thế giới riêng. Không tối màn hình rồi hiện cảnh khác. Không để ai biến mất chỗ này, hiện ra chỗ kia.

## 2. Số đo
| Mục | Mức |
|---|---|
| Số khu | 3 (cả 141 chương). Cần khu d thì được, nhưng `world.glb` vẫn phải dưới 1.780 KB |
| Tâm ba khu | `zones=dict(a=-12, b=0, c=12)` hoặc `±12.5`. Hai khu kề nhau cách 11 đến 13 m |
| Cảnh vật hai đầu | kéo dài tới x khoảng ±25, để máy không thấy mép thế giới |
| Lối đi | chạy suốt từ a tới c, giữa lối ở z ≈ 0,58, rộng 1,4 m |
| Chỗ đứng khi mở cảnh | z từ −1,2 tới 0,45. Sâu nhất −3, gần nhất 0,7. Hai bạn cách nhau từ 0,62 m |
| Máy quay | cách 6 m, tâm nhìn lệch khỏi tâm khu không quá 2 m |
| Sang khu kế bên (12 m) | 4,0 giây nếu không ghi gì; truyện mới nhất dùng **5,2 tới 5,4 giây**, dịu hơn |
| Chạy thẳng c về a (25 m) | 5,6 giây, tối đa 6,2. Xa hơn 26 m thì đừng chạy về, kể tiếp tại chỗ |
| Đổi góc trong cùng một khu | 1,5 tới 2,6 giây |
| Tốc độ chạy | thường 2,7 tới 4 m mỗi giây. Kit tự tính theo quãng đường và thời gian |

## 3. Đường đi trong chương
| Kiểu | Thứ tự khu | Dùng khi | Đã dùng |
|---|---|---|---|
| Đi rồi quay về | a → b → c → **a** | truyện mới: mở đầu ở nhà, đi tìm hiểu, về sửa điều đoán sai | 111 chương của `GAU`, `BEP`, `VET` |
| Đi một chiều | a → a → a → b → c | truyện cũ có trang đầu và trang cuối ở hai nơi khác nhau | 29 chương của `KBCN` |
| Qua lại | a → b → a, hoặc a → b → c → b → a | lời cũ quay về nơi đã tới | được, chưa chương nào làm: thử kỹ ở cửa 2 và 3 |

- Quay về khu cũ thì **đổi ánh sáng** (sáng sang hoàng hôn, đêm) và đổi một vài đồ, để bé thấy thời gian đã trôi.
- Truyện cũ 4 đến 7 trang: mỗi trang một cảnh, các trang cùng nơi chốn gộp vào một khu. Đọc lời trước, lời nói đang ở đâu thì đứng ở đó.
- Đi b tới a thì các bạn chạy sang trái. Kit tự quay mặt và cho người gần đích chạy trước, không phải viết hai kiểu.

## 4. Dựng thế giới (`src/world.py`)
Mẫu trọn vẹn, có ảnh: [chuong-mau/world.py](chuong-mau/world.py), [canh.jpg](chuong-mau/canh.jpg). Cây và đồ lấy ở [kho](kho/KHO.md).
```python
W = World('/home/user/book/ch05', zones=dict(a=-12, b=0, c=12), theme='spring', seed=<số riêng>, path='brick')
W.zone('a'); …      # x trong khu tính từ tâm khu: 0 là giữa, −3 là mép trái
W.zone('b'); …
W.zone('c'); …
W.zone('all', 0); W.mountains('soft')      # lớp xa chung cho cả ba khu
W.finish(bake='nobake' not in sys.argv)
```
1. **Mỗi khu một dáng riêng.** Nhìn bóng thôi cũng phân biệt được: nhà mái cao, cây to, vòm tròn. Từ 25 món mỗi khu.
2. **Đủ bốn lớp:** gần (lối đi, hoa, chậu) · giữa (nhà mở mặt trước, bàn, đồ bé chạm) · sau (nhà khác, hàng rào, cây) · xa (đồi, núi, trời).
3. **Đoạn nối giữa hai khu (khoảng 5 m) không được trống.** Máy quay lướt qua đó mỗi lần đổi cảnh. Đặt cây, bụi, hàng rào, ghế, xe ở sau lối.
4. **Lối chạy luôn trống:** không đặt gì đặc ở z từ 0,3 tới 1,0 giữa ba khu. 140 trên 141 chương giữ đúng luật này. Biển, chậu, xe để ở z dưới −0,2.
5. **Không có tường chắn ngang.** Nhà mở mặt trước về phía máy, vách hông không vươn ra lối.
6. Ba khu cùng cây cỏ và lối đi để thành một nơi liền nhau. Muốn khác hẳn (trên bờ xuống biển) thì đổi nền từng đoạn bằng `W.sea(x0, x1, sand=(…))` và đặt một cổng ở chỗ đi qua. Mẫu: `VET` ch03, ch06.

## 5. Viết cảnh (`chapter-script.js`)
```js
const A = -12, B = 0, C = 12;            // x thế giới = tâm khu + x trong khu
{ id: 's2', title: '…', zone: 'b', light: 'day', travelMs: 5300,
  camera: { target: [B + 0.2, 1.08, -0.5], yaw: 0, pitch: 6, dist: 6.0, fov: 41 },
  startActors: { com: { x: B - 1.6, z: 0.2, yaw: 20 }, ti: { x: B - 0.7, z: -0.1, yaw: 10 } },
  carry: ['ro'], beats: [ … ] }
```
Chỉ cần ghi `zone` và chỗ đứng mới. Kit (`shared/choreo.js`) tự lo phần chạy:

| Lúc | Kit làm gì |
|---|---|
| 0% | máy bắt đầu lướt, ánh sáng đổi dần. Người gần đích chạy trước, người sau cách 0,14 giây |
| 0% | đồ đang cầm thu lại, trừ món ghi trong `carry` |
| 30% | đồ của khu mới vào chỗ (`setup`) |
| 55% | khu cũ trả về như lúc đầu; ai không có trong `startActors` của cảnh mới thì ẩn đi |
| khoảng 82% | các bạn tới gần chỗ, đi bộ chậm vào vị trí rồi quay mặt |
| 100% + 0,15 giây | máy dừng, câu đầu tiên mới được nói |

- Người có mặt ở cả hai cảnh thì **chạy**. Người chỉ có ở cảnh mới thì **đã đứng sẵn** ở đó trước khi máy tới.
- Người ở lại khu cũ: họ ẩn ở mốc 55%, lúc còn có thể trong khung hình. Cho họ đứng xa phía khu mới, hoặc dùng `['leave', id, [x,z]]` để đi khuất. `leave` của một cảnh chạy lúc **vào** cảnh đó.
- Chạy ngắn trong cùng khu: `['walk', id, [x,z], quay mặt, tốc độ]`, tốc độ thường 1,5. Người mới tới giữa cảnh: `['enter', id, [x,z], quay mặt]`.
- Không đặt `poseOnArrive` là một dáng cúi hay ngồi ở cuối đường chạy dài: để `idle` rồi đổi dáng ở câu sau.

## 6. Lỗi hay gặp
| Hiện tượng | Vì sao | Cách làm |
|---|---|---|
| Chạy xuyên nhà, bàn | vật mới chưa khai chắn, hoặc chỗ đứng sát tường | `W.block`, chỗ đứng cách tường 0,3 m, chừa 0,6 m sau bàn. `build.sh` chạy `solidmap` |
| Hai bạn đi xuyên nhau | đổi chỗ trái với phải khi sang khu mới | giữ nguyên thứ tự trái phải giữa hai cảnh; cách nhau 0,62 m |
| Có người hiện ra đột ngột | quên ghi ở `startActors` của cảnh trước | ghi đủ ở cả hai cảnh, hoặc dùng `enter` |
| Chạy như bay | quãng dài mà `travelMs` ngắn | 12 m: 5,2 giây trở lên. 25 m: 5,6 giây |
| Khoảng trống xám khi máy lướt | đoạn nối chưa dựng | thêm cây, hàng rào, đồi |
| Đồ khu cũ còn thấy ở khu mới | đồ khai sai `zone`, hoặc hai khu gần hơn 11 m | khai đúng `zone`, giữ khoảng cách |

## 7. Kiểm
```bash
node tools/qa/walks.mjs NN        # trên giấy: mọi đường chạy có chạm tường, bàn, cây không
node tools/qa/runs.mjs NN         # chạy thật, kèm một ảnh giữa mỗi lần đổi cảnh ở /tmp/runs/chNN
node tools/qa/pairs.mjs NN        # không ai xuyên ai, không ai nhảy cóc
node tools/qa/pairs.mjs NN fast   # bé bấm nhanh
```
Đạt khi không có dòng nào báo `THROUGH`, `INSIDE`, nhảy cóc; và bạn **đã nhìn ảnh giữa đường chạy**: đoạn nối đầy đặn, các bạn đang chạy, không ai đứng trong tường.
