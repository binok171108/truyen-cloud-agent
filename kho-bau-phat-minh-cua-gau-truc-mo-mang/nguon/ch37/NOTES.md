# Chương 37 · Giọng nói chạy trên sợi dây

**Bối cảnh** (một thế giới liền, lối gạch đỏ): vườn có hai ngôi nhà cây nối nhau bằng cầu dây, hai chiếc lon trên hai trụ gỗ (x −13) → căn gác xưởng hai phòng của ông Bell và anh Watson ở Boston năm 1876, phố gạch đỏ lên đèn (x 0) → phòng tổng đài năm 1878, cột điện thoại đầy dây, tiệm bánh có máy điện thoại ngoài hiên (x 13) → về nhà cây.
**Trò chơi:** nối hai cuộn dây vào máy nói và máy nghe (kéo thả) · nói nhỏ tới nói to, kim nhấp nhô, sóng trên bảng cao dần (thanh kéo) · cho câu nói đầu tiên chạy sang phòng bên (nút bấm) · trực tổng đài: chạm đèn sáng rồi chạm đúng ô, hai cuộc một lúc (chạm theo thứ tự) · tẩy hình sai · có cháy gọi số nào (chọn) · 2 câu hỏi.

## SỐ KHẨN CẤP: chỗ duy nhất phải sửa
Đầu file `chapter-script.js` có `SO` (chữ trên nút) và `CAU_SO` (câu Doozie nói). Đó là một câu riêng: màn 4, câu 4 (`phatminh-ch37-s4-b4`). Đổi số thì sửa hai dòng ấy và thu lại giọng đúng một câu. Tháng 12 năm 2026: 111, 113, 114, 115 vẫn chạy; ba số sau sẽ gộp dần vào 113.

## Sửa so với bảng thiết kế
- "Gọi số nào" ở màn 4 (thói quen tốt), không phải màn 3.
- Thêm nút bấm cho câu gọi ngày 10 tháng 3 năm 1876.
- Kể công bằng: "Ông Reis, ông Meucci, ông Gray cũng tìm cách gửi tiếng nói qua dây. Ông Bell được cấp bằng, và máy của ông nói rõ tiếng."
- Không kể chuyện đổ axit; chỉ gọi là "cốc nước". Không nói câu đầu tiên là "A lô".
- Nơi có hai mươi mốt khách là New Haven, còn cô Emma Nutt làm ở Boston, nên lời kể nói "có nơi", không ghép hai chuyện làm một.

## Tự chọn
- Đèn báo, hình trên từng ô của bảng cắm dây, máy điện thoại treo tường, điện thoại đồ chơi: dáng riêng của truyện, hợp lý với thời đó.
- Áo quần, râu tóc: hợp lý, không theo ảnh chân dung. Hình sai trong sổ: bầy kiến che ô đi trên dây.

## Nguồn
facts/ch37.md (Smithsonian, Thư viện Quốc hội Mỹ, Museums Victoria, National Park Service, The Henry Ford, thuvienphapluat.vn, cafef.vn, tuoitre.vn).

## Kiểm tra
- Chơi hết chương bằng máy: kéo cuộn dây, thanh kéo tiếng nói, nút gọi anh Watson, chạm đèn và ô cắm, tẩy sổ, chọn số gọi cứu hỏa, 2 câu hỏi, thẻ kết đều xong, không lỗi, không phải chạm bỏ qua trò nào.
- WebGPU trên máy cloud: 0 lỗi GPU, 0 lỗi JS. Không có vật nhìn xuyên (24 góc nhìn).
- Bảng màu 4/4 màn đạt. world.glb 1625 KB, nhiều nhất 134 lượt vẽ một khung hình.
- Cổng v9: V9-0, 1, 2, 4 đạt. V9-3 trượt vì máy này mất thiết bị WebGPU (WEBGPU_DEVICE_LOST). V9-6 lúc đạt lúc chỉ trượt portraitRot (xoay máy); lần chạy cuối trượt. V9-5 không chạy được vì máy không có WebKit.
- Đã xem ảnh từng câu ở màn hình ngang và ảnh các trò chơi ở màn hình dọc (390x844).
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
