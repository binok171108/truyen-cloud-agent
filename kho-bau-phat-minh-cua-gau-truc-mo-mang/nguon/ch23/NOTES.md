# Chương 23 · Hộp sữa giữ tươi thật lâu

**Bối cảnh** (một thế giới liền, lối đất): bàn dã ngoại trên đồng cỏ bò (x −12) → trại sữa và xưởng hộp giấy năm 1944 ở Thụy Điển (x 0) → nhà máy sữa khoảng năm 1961 (x 12) → về đồng cỏ lúc nắng vàng.
**Trò chơi:** kẹp ống giấy thành hộp bốn góc (chạm lần lượt) · đẩy sữa qua hộp nóng rồi hộp mát (thanh kéo) · xếp ba lớp vỏ hộp (kéo theo thứ tự) · tẩy hình sai · mở góc, bóp dẹp, bỏ thùng tái chế (chạm lần lượt) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Dùng chữ "sữa tiệt trùng", không nói "sữa tươi để được nhiều tháng".
- Không đun trong nồi: sữa chạy trong ống kín, nóng vài giây rồi nguội ngay.
- Tách hai mốc: hộp giấy bốn góc (1944) và máy đóng hộp sạch khuẩn (khoảng 1961); hộp giấy đầu tiên vẫn phải để lạnh.
- "Bỏ đúng thùng rác" thành "gấp dẹp, bỏ thùng tái chế".
- Nói "nhóm của ông Rausing", chú Erik Wallenberg là người trong nhóm.

## Tự chọn
- Cô thợ sữa là nhân vật tưởng tượng. Năm "khoảng 1961" không viết lên biển.
- Vỏ hộp thật có tới sáu lớp; bé xếp ba loại chính: nhựa, nhôm, giấy.
- Vỏ hộp vẽ mẫu riêng (đồng cỏ, bò đốm), không nhãn hiệu.
- Máy nóng: lời cô thợ nói rõ chỉ người lớn đứng gần, bé chơi trên mô hình.

## Nguồn
facts/ch23.md (sách sữa và trang lịch sử của hãng bao bì, Wikipedia).

## QA (máy cloud, vẽ bằng phần mềm)
- Chơi thử tự động từ đầu tới cuối: mọi trò chơi xong, hai câu hỏi xong, thẻ kết hiện, không lỗi, không ai đè lên ai. Đã soi ảnh từng câu thoại màn ngang và ba câu màn dọc.
- Bảng màu 4/4 cảnh đạt; world.glb 1771 KB (trần của kit: 1800 KB); nhiều nhất 106 lượt vẽ.
- Cổng QA v9: V9-0, 1, 2, 3, 4 đạt. V9-6 đạt một lần; hai lần chạy khác hụt đúng mục xoay dọc (portraitRot) vì máy bận.
- Chưa kiểm trên iPhone/Safari thật (máy không có WebKit).

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
