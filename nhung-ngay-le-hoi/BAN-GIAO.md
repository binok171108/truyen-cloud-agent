# Bàn giao: Cốm và Những Ngày Lễ Hội (`lehoi`, 24 chương)
Ghi ngày 02/01/2027, lúc dừng việc.

## Đang ở đâu
- Xong: **chương 5**. Chơi trọn 7 trò ở màn ngang và màn dọc trên máy cloud, lời khớp từng chữ. Số đo ở `nguon/ch05/NOTES.md`.
- Chưa làm: 23 chương còn lại. Kế hoạch từng chương ở `nguon/loi/KE-HOACH.md` và `BOI-CANH.md`.
- Chưa có góp ý của chủ truyện về chương 5. Chưa thử trên iPhone thật.
- Link xem thử riêng tư không ghi ở đây vì repo công khai.

## Khung cũ
`nguon/` dựng ngày 31/12/2026, trước quy trình trong `AGENTS.md`. Chưa có `quy-trinh.json`, `loi/BANG-BOI-CANH.json` và biên bản kiểm, nên lệnh kiểm mới và phần tự kiểm trên GitHub có thể báo đỏ. Chương 5 chưa chạy lệnh kiểm mới.

## Làm tiếp
1. Theo `AGENTS.md`. Tạo khung mới: `python3 -I REPO/huong-dan/cong-cu/tao-bo-khung.py REPO 02-le-hoi-viet-nam /home/user/book`.
2. Chép từ `nguon/` sang: `loi/doi-vai.json`, `loi/doi-ten.json`, `loi/KE-HOACH.md`, `loi/BOI-CANH.md`, `trinh-bay.json`, `shared/cover.webp`, cả `ch05/`. Rồi chạy `node tools/loi.mjs`. Đây là cách đề nghị, chưa chạy thử.
3. Điền `loi/BANG-BOI-CANH.json` theo `KE-HOACH.md`, kiểm lại chương 5 bằng lệnh mới.
4. Thêm vai `co` (Cô giáo) vào `BAN` trong `shared/setup.js` và `NGUOI` trong `shared/tay.js` trước chương có cô giáo. Khung mới chỉ có `covi`.
5. Mỗi chương một phiên mới, mỗi ngày lễ một nơi và một bộ trò riêng, không tô lại màu cảnh cũ.

## Lưu ý
- Lời giữ nguyên từng chữ, trừ 38 chuỗi trong `loi/doi-ten.json`. 24 chuỗi trong đó sẽ khác tiếng đang có trong game. Chương 5 không có chuỗi nào đổi.
- Cảnh Bác Hồ, Lăng, hang đá, Quốc kỳ: theo `huong-dan/CHUYEN-TRUYEN-CU.md` mục 7, không dựng chân dung người thật.
- Truyện làm lại không làm phần thưởng.
- Bỏ khỏi `nguon/` cho nhẹ: tệp trung gian khi dựng mô hình, ảnh kiểm, bản chép `huong-dan/` (có ở gốc repo).
