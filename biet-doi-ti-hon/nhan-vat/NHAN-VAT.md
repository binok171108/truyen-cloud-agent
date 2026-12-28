# Nhân vật mới của Cốm và Biệt Đội Tí Hon

Các mẫu nặn bằng metaball trong Blender. Mỗi GLB có khung chín khớp và ảnh WebP nhúng trong tệp. Chạy các lệnh sau từ thư mục `nguon` để xuất lại GLB, trường metaball còn chỉnh được và bản đã gắn khớp.

```bash
blender -b -t 2 --python-exit-code 1 -P tools/blender/minh.py -- ../nhan-vat
blender -b -t 2 --python-exit-code 1 -P tools/blender/vi_sinh.py -- ../nhan-vat
```

| Tên | Mã | Cao trong truyện | Lần đầu xuất hiện | Mô tả |
|---|---|---|---|---|
| Minh | minh | 0,91 m | 01 | Tóc xoăn, má có tàn nhang, áo xanh ngọc thêu lá |
| Sâu Răng | sauranh | 0,39 m | 02 | Tím nhạt, hai răng nhỏ, viền lượn |
| Bé Lợi Khuẩn | loikhuan | 0,34 m | 06 | Màu kem hồng, hai râu và mầm lá trên trán |

## Các bạn đồng hành

Dựng bằng `tools/blender/ban_nho.py` trong thư mục nguồn.

- Giấy (`giay.glb`) ở ct08. Hải ly màu quế, đuôi dẹt, gấp hộp và phân loại.
- Nút (`nut.glb`) ở ct13. Ếch xanh cốm, ngón chân tròn, mê trò chơi.
- Sáo (`saochim.glb`) ở ct18. Chim sáo tím than có mào vàng, dẫn hội diễn.
- Lúa (`lua.glb`) ở ct19. Chuột túi lông vàng lúa, tạp dề màu mận, làm bánh.
- Trà (`tra.glb`) ở ct23. Hải cẩu màu bạc hà, hai vây ôm khay trà.
- Bông (`bong.glb`) ở ct24. Bướm đêm màu oải hương, râu lông vũ, canh giấc ngủ.
- Kem (`kem.glb`) ở ct25. Chim cánh cụt xanh lam, yếm đào, làm kem.
- Bọt (`bot.glb`) ở ct26. Cá ngựa màu san hô, đuôi cuộn, thổi bọt xà phòng.
- Gió (`gio.glb`) ở ct28. Sóc bay màu hạt dẻ, màng cánh kem, ở cùng đàn cún. Giữ lời so sánh cách làm mát của cún và người..
- Đốm (`dom.glb`) ở ct29. Đom đóm màu ngọc bích, đuôi vàng, rắc bụi tiên. Chỉ đổi vai vì không có câu gọi tên..
