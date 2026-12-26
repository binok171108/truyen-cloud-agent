# Chương 26 · Cây cầu biết quay, cây cầu phun lửa

**Bối cảnh** (một thế giới liền, đường dạo lát gạch dọc bờ sông Hàn): công viên có chòi chơi (x −13) → cầu Sông Hàn ban đêm (x 0) → cầu Rồng ban đêm (x 13) → về công viên. Bờ bên kia là phố sáng đèn, xa xa là núi.
**Hai cây cầu là đạo cụ lớn, chuyển động thật:** nhịp dây văng dài hơn 7 mét (đơn vị của truyện) quay tròn 90 độ trên mâm xoay của trụ giữa sông, hai đầu cầu đứng yên, rào chắn hạ xuống, xe dừng; rồng thép vàng dài 9 mét có đầu nặn riêng, phun hai đợt lửa rồi phun nước.
**Trò chơi:** thả ba đồng xu vào thùng góp xây cầu (chạm) · quay nhịp cầu 90 độ (thanh kéo) · đưa tàu qua chỗ trống (kéo) · bấm nút lửa rồi nút nước (chạm theo thứ tự) · tẩy hình sai · xoay cây cầu gỗ của Cốm cho thuyền giấy qua (chạm) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- "Quay để tàu lớn qua lại" → có cảnh tàu đi qua, nhưng Doozie nói rõ "giờ chủ yếu để mọi người ngắm".
- Lịch phun lửa: chỉ nói "những tối cuối tuần và dịp lễ, lịch có thể thay đổi, nhờ người lớn xem lại". Không ghi giờ, vì thành phố đang xem xét thêm tối.
- Giờ quay cầu: chỉ nói "đêm khuya".
- Lửa do người lớn trong đội kỹ thuật điều khiển; bé chỉ bấm nút báo hiệu.
- Màn 3 có 4 câu (cả chương 19 câu) để màn phun lửa có thời gian.

## Tự chọn
- Bác Năm lái đò, cô kỹ thuật là nhân vật tưởng tượng. Hai cầu ở ngoài đời cách xa nhau hơn; ở đây kéo gần lại để đi bộ được.
- Tháp cầu và đầu rồng là mẫu nặn riêng theo dáng chung, không chép chi tiết trang trí thật.
- Chi tiết rào chắn, thùng góp tiền chỉ là hợp lý.

## Nguồn
facts/ch26.md (VnExpress, Wikipedia "Hàn River Bridge" và "Dragon Bridge", Tuổi Trẻ, visitdanang.travel).

## Kiểm tra
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi.
- Cổng v9: V9-0, 1, 2, 3, 4 đạt. V9-6: chạy bản gốc chỉ trượt portraitRot (xoay máy, chờ có 0,4 giây); chờ 4 giây thì đạt.
- Bảng màu 4/4 màn đạt. world.glb 1498 KB, nhiều nhất 99 lượt vẽ một khung hình.
- Đã xem ảnh từng câu ở màn hình ngang và các trò chơi ở màn hình dọc (390x844).
- Màn 4 dùng ánh trăng sáng hơn màn 2 và 3 một chút (moods.trang) để cuốn sổ vẫn rõ khi cảnh tối đi lúc tẩy.
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
