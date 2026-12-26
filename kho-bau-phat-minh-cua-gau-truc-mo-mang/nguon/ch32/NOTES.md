# Chương 32 · Cây kim nhỏ biết chỉ phương nam

**Bối cảnh** (một thế giới liền, lối ván gỗ, bên biển): Bến Sương trong sương mù (x −13,4) → nhà vườn Mộng Khê của ông Thẩm Quát, có cổng tròn, hồ sen, cầu đá (x 0) → boong thuyền buồm thời Tống giữa đêm mây (x 13,6) → về Bến Sương lúc sương tan.
**Người:** bác thầy xem đất, ông Thẩm Quát, bác lái tàu.
**Trò chơi:** cọ kim vào hòn đá lạ (vuốt) · treo kim vào sợi tơ (kéo) · xoay mũi tàu cho đầu kim đỏ gặp vạch đỏ, tránh đá ngầm (thanh kéo) · tẩy hình sai · tìm ba thứ giúp tìm đường: Mặt Trời, hải đăng, la bàn (chạm) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Ông Thẩm Quát là người **chép lại** (năm 1088), không phải người phát minh. Mẹo cọ kim là của các thầy xem đất, nên trong truyện bác thầy làm mẫu, ông Thẩm Quát chép.
- Không giảng nam châm: chỉ nói "hòn đá lạ".
- Kim có hai đầu, một đầu nam, một đầu bắc: nói cả hai để bé không lẫn với la bàn ngày nay. Câu "kim còn lệch một chút xíu, ông chưa biết vì sao" giữ đúng tinh thần sách của ông.
- Cái thìa chỉ nam: chỉ kể "có người kể", nói luôn là chưa ai tìm thấy chiếc thìa thật. Không vẽ chiếc thìa.
- Nói rõ kim dùng trên đất liền trước, ra biển sau; người đi biển vẫn nhìn sao và Mặt Trời trước.
- Châu Âu khoảng năm 1190: nêu ngắn, không nhắc Marco Polo.
- Bỏ "con cá sắt chỉ nam" cho đỡ dài.

## Tự chọn
- "Mộng Khê" là tên nhà vườn của ông ở Trấn Giang (facts/ch32.md). Cảnh nhà, hồ, cầu, cổng tròn chỉ là hợp lý.
- Thuyền buồm, lầu lái, đèn lồng, cần lái, vạch đỏ trên miệng bát: hợp lý, chưa có nguồn. Bát kim không vẽ vòng 24 hướng vì vòng ấy là đời sau.
- Bác thầy xem đất và bác lái tàu là nhân vật tưởng tượng. Ông Chu Úc chỉ được nhắc tên.
- La bàn trong tay Cốm là kiểu riêng của truyện, không theo hãng nào.
- Hướng nam trong cảnh là quy ước của truyện (bên phải bàn ông Thẩm Quát, phía mũi tàu sau khi xoay).

## Nguồn
facts/ch32.md (IEEE REACH, Maritime Asia, Columbia University, Wikipedia, Royal Museums Greenwich).

## Kiểm tra
- Máy cloud, bản cuối ngày 23/12/2026. Cỡ thế giới 1593 KB, nhiều nhất 115 lượt vẽ trong một khung hình.
- Ảnh từng nhịp: không lỗi. Bảng màu: 4/4 cảnh đạt (độ lạnh 30,0 / 4,3 / 12,1 / −7,2).
- Chơi thử từ đầu tới thẻ kết: mọi hoạt động làm xong, câu đố xong, không lỗi.
- Kiểm vật nhìn xuyên: 22 lượt xem, 0 vật bị mờ; không lỗi.
- WebGPU: 124 mô-đun, 62 đường ống, gpuerr 0, js 0.
- Cổng kit: V9-0, V9-1, V9-2, V9-4 đạt. V9-3 TRƯỢT (WEBGPU_DEVICE_LOST destroyed, máy này chương nào cũng vậy). V9-6 đạt ở lần chạy cuối (lần trước trượt ở mục xoay dọc). V9-5 chưa chạy được vì máy không có WebKit.
- Màn hình dọc 390×844: đã xem các nhịp có hoạt động (trừ tẩy sổ và câu đố), vật cần chạm đều nằm trong khung.
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Bạn bè lên xuống thuyền ở hai bậc gỗ rồi bước qua mạn, không chạy xuyên mạn thuyền.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
