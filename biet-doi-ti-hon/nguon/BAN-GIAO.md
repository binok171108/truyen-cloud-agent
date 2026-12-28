# Cốm và Biệt Đội Tí Hon

Mở bản chơi trong `game/cothe` qua HTTP. Xem `README-TICH-HOP.md` để tích hợp. Bản này đọc bằng chữ, chưa có giọng thu và chưa nối phần thưởng vào game chính.

## Nguồn

Giữ nguyên Cốm từ bản mẫu. Mã Blender của nhân vật mới nằm ở `tools/blender`, từng cảnh có nguồn tại `chNN/src`. Chương 1 có kịch bản riêng. Lệnh `node tools/voyage.mjs` ghi lại kịch bản chương 2 đến 30. Lưu các chỉnh sửa riêng trước khi chạy.

## Kiểm tra từ thư mục nguon

```bash
node tools/kiem-loi.mjs loi/khoa-loi.json . loi/loi-moi.json
node tools/qa/walks.mjs
node tools/mkpub.mjs ../game/cothe game
node tools/qa/nang-chuong.mjs ../game/cothe
node tools/qa/sokhop.mjs ../game/cothe .
```

Kiểm tra tự động trên Chromium gồm diễn tiến cảnh và đường đi. Thử mở, bấm chuyển lời và về mục lục trên một số chương. Chưa chơi thủ công từng trò hoặc thử trên iPhone thật.

## Bản kể mới

`loi/loi-moi.json` lưu toàn bộ thay đổi so với bảng gốc. Chạy `node tools/loi.mjs`, `node tools/voyage.mjs` và `node tools/tts.mjs` theo thứ tự trước khi đóng gói lại. Đối chiếu riêng lần sửa này với bản chơi trước tại `loi/bien-tau.csv`.

Dựng lại học cụ với `blender -b -t 2 --python-exit-code 1 -P tools/blender/anatomy.py` từ thư mục nguồn. Để dựng riêng năm đĩa, thêm `-- namVi`. Dùng Blender 4.3 có NumPy và SciPy. Chương 3 dùng năm đĩa, chương 25 chuyển từ diaThieu sang dia ở cảnh 4. Phông vẽ theo từng khu vực do `shared/atlas.js` tạo.
