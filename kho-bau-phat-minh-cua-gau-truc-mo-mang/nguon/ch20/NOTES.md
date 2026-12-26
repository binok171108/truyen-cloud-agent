# Chương 20 · Chiếc máy biết nói lại
**Bối cảnh** (một thế giới liền mùa đông, lối ván gỗ): sân khấu nhỏ có đèn dây trong tuyết (x −12,5) → xưởng Menlo Park cuối năm 1877 (x 0) → tòa báo ở New York lúc chạng vạng (x 13) → về sân khấu.
**Trò chơi:** quấn giấy thiếc quanh ống trụ (kéo) · quay tay quay để ghi tiếng (vuốt) · nghe máy nói lại (nút) · quay chậm, quay nhanh (thanh kéo) · mời từng bạn nói vào máy (chạm) · tẩy hình sai · chọn lời nói ấm áp (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- "Máy hát đĩa" → máy có ống trụ quấn giấy thiếc.
- "Câu đầu tiên được ghi âm" → "câu đầu tiên máy của chú Edison nói lại được"; kể thêm ông Scott năm 1860 ghi được tiếng hát thành nét vẽ nhưng chưa phát lại được.
- Chú Edison NÓI câu đồng dao về chú cừu con, không hát.
- Chỉ nói "cuối năm 1877", không nêu ngày; có nhắc lần thử mùa hè trên giấy sáp nghe méo.
- Không dùng nhà của nhân vật khác; bối cảnh ngày nay là sân khấu tuyết của nhóm.

## Tự chọn
- Câu đồng dao kể bằng tiếng Việt: "Mary có một chú cừu con, lông trắng như tuyết".
- Bong bóng nốt nhạc và chú cừu trên bàn là hình tưởng tượng để bé "thấy" tiếng nói. Cô nhà báo là nhân vật tưởng tượng.

## Nguồn
facts/ch20.md (Library of Congress, ASME, National Park Service, NPR, Smithsonian, Rutgers Edison Papers).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và ba câu màn dọc.
- Cổng kit: V9-0, 1, 2, 3, 4 đạt (máy quá tải nên phải tăng thời gian chờ chụp ảnh của trình duyệt; không đổi mục kiểm hay ngưỡng nào). V9-6: không đè, không lỗi, nhưng mục xoay dọc (portraitRot) trượt cả ba lần chạy vì cổng chỉ chờ 0,4 giây, còn máy này vẽ một khung hình lâu hơn thế; đo riêng thì ngay khung hình kế tiếp đã đúng 390x844. Nên chạy lại cổng khi máy rảnh. Phần WebKit/iPhone (V9-5) máy cloud không chạy được.
- world.glb 1627 KB; nhiều nhất 121 lượt vẽ một cảnh trong ảnh thử.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Chú Edison, chú Kruesi và cô nhà báo đứng tránh trục máy hát, để tay quay không quét ngang mặt.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
