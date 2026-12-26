# Chương 19 · Bức ảnh phải đợi mấy ngày nắng
**Bối cảnh** (một thế giới liền, lối đá): sân ngắm núi có chòi tròn, suối, cầu đá, thác (x −12,5) → nhà ông Niépce ở Le Gras (x 0) → hiệu chụp chân dung mái kính (x 13) → về sân ngắm núi.
**Trò chơi:** đặt tấm thiếc vào hộp tối (kéo) · cho Mặt Trời đi ngang trời hết ngày này sang ngày khác (thanh kéo) · rửa tấm thiếc cho hình hiện ra (vuốt) · chạm người đang đi trên phố thì họ biến mất (chạm) · cả nhóm đứng im (nút) · tẩy hình sai · xin phép trước khi chụp (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- "Chiếc máy ảnh đầu tiên" → "tấm ảnh chụp bằng máy cổ nhất còn giữ được": hộp tối đã có từ trước, cái mới là giữ được hình.
- Thời gian đợi của ông Niépce: "rất lâu, có lẽ mấy ngày nắng" (sách cũ ghi 8 giờ, nơi giữ ảnh ghi nhiều ngày). Năm: "khoảng hai trăm năm trước".
- "Đứng im một tiếng" là điều Gấu Trúc hiểu sai: chân dung thời đầu chỉ vài phút.
- Người đứng đánh giày: "có lẽ là người đầu tiên được chụp rõ".
- Thêm máy ảnh số đầu tiên năm 1975, ghi một tấm mất hai mươi ba giây.

## Tự chọn
- Phòng làm việc của ông Niépce ở tầng trên; trong truyện hạ xuống sát sân để các bạn vào xem được.
- Cảnh ông Daguerre chụp cả nhóm và Gấu Trúc hắt xì là chuyện tưởng tượng. Khung cảnh trên tấm thiếc, phố Paris và máy ảnh số là hình vẽ minh hoạ, không chép ảnh thật.
- Nhựa đường do ông Niépce tự phết; bé chỉ đặt tấm thiếc và vuốt rửa.

## Nguồn
facts/ch19.md (Harry Ransom Center, Wikipedia, History.com, The Met, IEEE Spectrum).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Riêng nút "Cả nhóm đứng im" (cảnh 3, câu 4) máy chơi thử có ghi SKIPPED_BY_TAP, NO_BUTTON, NOT_DONE, cả ba lần chạy: nút giữ cả nhóm đứng im 5,2 giây nhưng máy chỉ chờ khoảng 1 giây rồi bấm tiếp. Đã thử riêng: chưa bấm nút thì chạm không qua được, bấm rồi đợi hết 5,2 giây thì chạm một cái là sang câu sau. Truyện không sai.
- Đã soi ảnh từng câu thoại màn ngang và ba câu màn dọc.
- Cổng kit: V9-0, 1, 2, 3, 4 đạt (máy quá tải nên phải tăng thời gian chờ chụp ảnh của trình duyệt; không đổi mục kiểm hay ngưỡng nào). V9-6: không đè, không lỗi, nhưng mục xoay dọc (portraitRot) trượt cả ba lần chạy vì cổng chỉ chờ 0,4 giây, còn máy này vẽ một khung hình lâu hơn thế; đo riêng thì ngay khung hình kế tiếp đã đúng 390x844. Nên chạy lại cổng khi máy rảnh. Phần WebKit/iPhone (V9-5) máy cloud không chạy được.
- world.glb 1633 KB; nhiều nhất 126 lượt vẽ một cảnh trong ảnh thử.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
