# Chương 39 · Lá thư chạy trên mạng lưới máy tính

**Bối cảnh** (một thế giới liền, lối ván gỗ, nhiệt đới): bưu cục nhỏ dưới giàn hoa giấy (x −12,5) → hai phòng máy ở hai thành phố, đêm tháng mười năm 1969, nối nhau bằng một sợi dây dài (x 0) → trạm Internet ven biển năm 1997 và "biển cắt đôi" (x 12,5) → về bưu cục.
**Trò chơi:** gõ chữ L rồi chữ O (chạm) · kéo tàu thả cáp qua biển (thanh kéo) · cắt bức tranh thành bốn gói có số (chạm) · chuyền gói số ba đi đường vòng khi dây bị vướng neo (chạm theo thứ tự) · ghép bốn gói vào khung (kéo theo thứ tự) · tẩy hình sai · người lạ hỏi thì làm gì (chọn) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Không cho gõ chữ G: các nguồn kể hơi khác nhau về lúc máy hỏng, nên truyện chỉ nói "hai chữ tới nơi rồi máy hỏng", "một lát sau" thì gửi được.
- Thêm trò kéo tàu thả cáp, vì "thư chạy dưới đáy biển" là ý chính sửa câu sai trong sổ.
- Không phong ai là "cha đẻ": nói "ba nhà khoa học cùng nghĩ ra mẹo cắt gói", "nhiều người cùng góp sức". Ông Tim Berners-Lee chỉ gắn với trang web, không gắn với Internet.
- Không kể chuyện bom hạt nhân (tin đồn sai).

## Tự chọn
- Cô Hiền, chú Bình, bạn Na là nhân vật tưởng tượng. Hai phòng máy đặt cạnh nhau cho bé thấy cả hai đầu dây; biển nhỏ ghi "Rất xa".
- Máy tính, máy điện báo, tàu thả cáp là dáng riêng của truyện, không nhãn hiệu.
- "Biển cắt đôi" là mô hình; hai đường cáp vẽ to hơn thật rất nhiều.
- Ban đêm được chỉnh ấm hơn (đèn trong phòng) để nhìn rõ mặt.

## Nguồn
facts/ch39.md (UCLA, ICANN, Internet Society, CERN, ITU, Nhân Dân, UNICEF Việt Nam).

## Kiểm tra
- Chơi hết chương bằng máy: mọi trò xong, 2 câu hỏi xong, có thẻ kết, không lỗi. Không có vật nào trong suốt nhầm (23 lần nhìn).
- Cổng v9: V9-0, 1, 2, 4 đạt. V9-3 trượt trên máy cloud (WEBGPU_DEVICE_LOST destroyed, chương nào cũng vậy); chạy WebGPU riêng: 0 lỗi. V9-6 chỉ trượt portraitRot (0 chồng lấn, 0 lỗi); một lần chạy trước đó portraitRot đạt. V9-5 cần WebKit nên chưa chạy được.
- Bảng màu 4/4 màn đạt. world.glb 1745 KB, nhiều nhất 125 lượt vẽ.
- Đã xem các trò chơi ở màn hình dọc (390x844).
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`). Dây cáp chạy ra từ bờ trái theo con tàu, trước đây nó phình ra từ giữa đảo.
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
