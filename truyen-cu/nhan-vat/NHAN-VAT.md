# Nhân vật chính

| Tệp | Tên | Là ai | Cao (m) | Khớp | Tam giác |
|---|---|---|---|---|---|
| com.glb | Cốm | bé gái, nhân vật chính | 0,40 | 9 | 15.070 |
| sao.glb | Sao Ước | ngôi sao nhỏ biết bay, bạn thân của Cốm; chỉ có một khớp gốc | 0,17 | 1 | 1.180 |
| ba.glb | Ba | ba của Cốm | 0,70 | 9 | 9.126 |
| me.glb | Mẹ | mẹ của Cốm | 0,70 | 9 | 11.406 |
| gabby.glb | Gabby | bạn ở Đảo Nhà Gabby | 0,44 | 9 | 14.532 |
| pandy.glb | Pandy | mèo gấu trúc | 0,35 | 10 | 11.016 |
| cakey.glb | Cakey | mèo bánh ngọt | 0,26 | 9 | 11.344 |
| carlita.glb | Carlita | mèo xe hơi | 0,27 | 11 | 13.532 |
| catrat.glb | CatRat | mèo chuột | 0,38 | 11 | 11.140 |
| dj.glb | DJ Catnip | mèo chơi nhạc | 0,34 | 10 | 13.268 |
| babybox.glb | Baby Box | mèo hộp giấy | 0,39 | 9 | 14.892 |
| pillow.glb | Pillow Cat | mèo gối | 0,22 | 10 | 11.382 |
| fairy.glb | Kitty Fairy | mèo tiên, có cánh | 0,30 | 12 | 14.568 |
| doozie.glb | Doozie | bé gái chủ nhà Doozie | 0,42 | 9 | 12.232 |
| doraemon.glb | Doraemon | mèo máy | 0,38 | 10 | 14.446 |
| nobita.glb | Nobita | bạn của Cốm | 0,41 | 9 | 12.496 |
| shizuka.glb | Shizuka | bạn của Cốm | 0,40 | 9 | 14.248 |
| jaian.glb | Jaian | bạn của Cốm | 0,46 | 9 | 11.308 |
| suneo.glb | Suneo | bạn của Cốm | 0,41 | 9 | 11.868 |
| peppa.glb | Peppa | heo con | 0,34 | 10 | 9.804 |
| george.glb | George | em của Peppa | 0,27 | 10 | 10.116 |
| tanaka.glb | Bác Tanaka | chủ quán mì | 0,48 | 9 | 14.280 |
| co.glb | Cô giáo | cô giáo của Cốm | 0,52 | 9 | 13.876 |
| baccu.glb | Bác Cú | giữ sách, có bút chì và quyển sách là khớp riêng | 0,37 | 12 | 14.528 |
| ongrua.glb | Ông Rùa | ông rùa già | 0,35 | 9 | 14.536 |
| besao.glb | Bé Sao | em bé sao | 0,21 | 9 | 6.232 |
| robotbin.glb | Robot Bin | rô bốt, có ăng ten là khớp riêng | 0,36 | 10 | 8.508 |
| deo.glb | Dẻo | gia đình Dẻo: anh cả, thân đen, khăn cam, tay chân dẻo như sợi mì | 0,42 | 9 | 10.032 |
| deo-em.glb | Dẻo em | gia đình Dẻo: em út, đầu to, khăn xanh bạc hà chấm bi, hai sợi tóc lò xo | 0,25 | 9 | 11.484 |
| be-deo.glb | Bé Dẻo | gia đình Dẻo: chị gái, đuôi tóc lò xo buộc nơ, váy xoè hồng | 0,35 | 9 | 11.408 |
| kinhlup.glb | Kính Lúp | đội trưởng của truyện Thám Tử Nhí; không có khớp | 0,29 | không | 3.288 |

## Cách dùng

- Trục Y hướng lên, mặt nhìn về phía +Z, chân ở y = 0. Đây là tỉ lệ sách: Cốm cao 0,40 m. Bộ dựng truyện v9 tự co theo chiều cao khai trong mục cast.
- Bộ khớp chung: root, spine, head, armA (tay bên +X), armB, legA, legB, mouth, eyes. Đây đúng là bộ khớp mà engine/cast-rig.js của truyện Phát Minh dùng, nên các tư thế có sẵn chạy được ngay.
- Màu nằm ở màu đỉnh (COLOR_0), không có ảnh màu. Trong Blender, nối Color Attribute vào Base Color mới thấy màu.
- Ba nhân vật nhà Dẻo: thân dùng màu đỉnh, mặt là một mảnh riêng có ảnh trong suốt. Muốn đổi nét mặt thì thay ảnh bằng tệp trong mat-deo/ (cuoi, noi, cham-mat, vui, ngac-nhien). Khớp mouth và eyes của nhà Dẻo có đủ nhưng không kéo lưới.
- Tay chân nhà Dẻo giãn dài được: phóng to khớp armA, armB, legA, legB theo trục Y.
- Kính Lúp nén kiểu Draco, cần bộ giải nén Draco khi mở.
