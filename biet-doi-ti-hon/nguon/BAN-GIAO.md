# Cốm và Biệt Đội Tí Hon

Mở bản chơi trong `game/cothe` qua HTTP. Xem `README-TICH-HOP.md` để tích hợp. Bản này đọc bằng chữ, chưa có giọng thu và chưa nối phần thưởng vào game chính.

## Nguồn

Giữ nguyên Cốm từ bản mẫu. Mã Blender của nhân vật mới nằm ở `tools/blender`, từng cảnh có nguồn tại `chNN/src`. Chương 1 có kịch bản riêng. Lệnh `node tools/voyage.mjs` ghi lại kịch bản chương 2 đến 30. Lưu các chỉnh sửa riêng trước khi chạy.

## Kiểm tra từ thư mục nguon

```bash
node tools/kiem-loi.mjs loi/khoa-loi.json . loi/doi-ten.json
node tools/qa/walks.mjs
node tools/mkpub.mjs ../game/cothe game
node tools/qa/nang-chuong.mjs ../game/cothe
node tools/qa/sokhop.mjs ../game/cothe .
```

Kiểm tra tự động trên Chromium gồm diễn tiến cảnh và đường đi. Thử mở, bấm chuyển lời và về mục lục trên một số chương. Chưa chơi thủ công từng trò hoặc thử trên iPhone thật.
