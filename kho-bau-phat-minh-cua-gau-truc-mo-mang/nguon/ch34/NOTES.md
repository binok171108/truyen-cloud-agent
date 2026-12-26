# Chương 34 · Mũi tiêm nhỏ, lá chắn lớn

**Bối cảnh** (một thế giới liền, lối đất, đồng cỏ hoa vàng): trạm y tế xã có cây to, xích đu, cây rơm (x −12,5) → trang trại Berkeley năm 1796: bò Blossom, nhà nhỏ mái rạ của bác sĩ Jenner (x 0) → quảng trường bản đồ thế giới, ngày vui năm 1980 (x 12,5) → về trạm y tế.
**Trò chơi:** vuốt ve cô bò (chạm) · đưa tấm hình mầm bệnh cho ba chú lính gác nhận mặt (kéo) · chạm từng vùng đất trên bản đồ cho vắc xin tới (chạm) · tẩy hình sai · hít sâu thở ra, thổi đám mây nhói bay đi (thanh kéo) · 2 câu hỏi.

## Sửa so với bảng thiết kế và điều cần nói khéo
- Không có cảnh kim đâm, không ống tiêm, không máu, không mặt người ốm. Lúc tiêm chỉ có đám mây nhói bay đi, sau đó là miếng băng ngôi sao.
- Gấu Trúc sợ tiêm: các bạn nghe bạn ấy nói, không ai cười. Cô y tá nói thật "nhói một chút rồi hết nhanh".
- James không được kể là "dũng cảm xung phong". Doozie nói thẳng: không thấy sách nào ghi James có được hỏi ý hay không, ngày nay phải thử nhiều bước và phải xin phép trước.
- Có câu cho người đi trước: Trung Quốc, Ấn Độ, châu Phi đã có cách phòng từ lâu (còn nguy hiểm), và bác nông dân Jesty.
- Không kể chuyện cô vắt sữa mách Jenner. Chỉ nói "người làng hay kể".
- Không hứa tiêm là không bao giờ ốm; lời dặn cuối có "hỏi bác sĩ khi lo lắng".

## Tự chọn
- Năm người lớn nhỏ: cô y tá, Jenner, Sarah, James, cô cán bộ y tế (cô y tá và cô cán bộ là nhân vật tưởng tượng). Nhiều hơn mức 2–4 người một chút vì truyện có ba nơi.
- Chú lính gác và mầm bệnh là hình tượng trưng. Màu lông bò Blossom, "thùng giữ mát" là chi tiết hợp lý, không có nguồn riêng trong tờ sự thật.
- Bản đồ thế giới vẽ rất gọn, chỉ để chơi, không có đường biên giới hay tên nước.

## Nguồn
facts/ch34.md (PMC, WHO, CDC, Wellcome Collection, Jenner Institute, Historic England).

## Kiểm tra (máy cloud, vẽ bằng phần mềm)
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi.
- Bảng màu 4/4 màn đạt. world.glb 1684 KB, nhiều nhất 127 lượt vẽ một khung hình. Solid: không có gì trong suốt nhầm.
- WebGPU: 0 lỗi GPU, 0 lỗi JS.
- Cổng v9: V9-0, 1, 2, 4 đạt, 0 đè nhau. V9-3 trượt vì máy này mất thiết bị WebGPU (chương nào cũng vậy); V9-5 cần WebKit; V9-6 chỉ trượt portraitRot.
- Đã xem ảnh từng câu ở màn hình ngang và các trò chơi ở màn hình dọc (390x844). Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Chỗ đứng của ông Jenner ở cảnh 2 lùi khỏi món đồ sát bên.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
