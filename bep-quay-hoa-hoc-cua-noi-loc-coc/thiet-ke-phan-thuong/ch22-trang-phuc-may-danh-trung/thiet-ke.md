# Bếp Quậy · Chương 22 · Bộ Mây Đánh Trứng

**Ý chính:** bộ kate màu kem gồm áo bí và váy bí, hai khối phồng tròn chồng lên nhau như lòng trắng trứng đánh bông, cổ sen thật to viền bèo.

## Bộ mẫu Nexxi
**Mẫu 057:** [Set Váy Bí Kate Hàn Bé Gái NEXXI – Áo Cổ Sen Viền Bèo Đính Nơ, Váy Bí Có Chip Form Xinh](https://nexxi.vn/san-pham/set-vay-bi-kate-han-be-gai-nexxi-ao-co-sen-vien-beo-dinh-no-vay-bi-co-chip-form-xinh/), xem ngày 26/12/2026.

Giữ theo mẫu:
- Cổ sen lớn phủ vai, viền bèo xếp nếp.
- Áo sát nách phồng ở gấu, nẹp trước có bốn cúc.
- Váy bí nhún eo, gấu phồng tròn.
- Cả bộ một màu.

Đổi so với mẫu:
- Dùng màu kem, là một trong các màu shop đang bán, thay cho đỏ đô.
- Cúc đổi sang vàng nhạt như lòng đỏ. Thêm bờm nơ trắng.

## Các phần may
1. **Áo bí:** kate kem nhún từ dưới cổ, gấu phồng.
2. **Cổ sen:** hai cánh rộng 10 cm, bèo 6 cm.
3. **Nẹp và cúc:** nẹp rộng 3 cm, bốn cúc.
4. **Váy bí:** một mảnh vải, nhún trên và dưới.
5. **Bờm:** nơ trắng to, hạt vàng.
6. **Tất, giày:** tất trắng cao dưới gối, giày búp bê kem.

## Màu và chất liệu
| Phần | Màu | Chất liệu |
|---|---|---|
| Áo, váy | #FDF8EE | kate mềm |
| Cổ, bèo, nẹp | #FFFAF0 | kate |
| Cúc | #F3DFAE | xà cừ vàng |
| Giày | #F4E6C8 | da bóng |

## Một lớp, không có lớp trong
- Chỉ may phần nhìn thấy, không váy lót, không áo lót.
- Áo và váy đều là một mặt vải. Cạp váy khâu liền vào mép trong gấu áo, không chạy lên trong áo.
- Mặt trong để vật liệu hai mặt, không dựng thêm lớp vải.

## Gắn với chương 22
- Lòng trắng trứng ôm bọt khí nên phồng thành mây, cúc vàng là lòng đỏ.

## Số đo theo Cốm trong game
- Cao 1,93 · vai 1,46 · eo 1,18 (nửa rộng 0,155) · hông 0,90 (nửa rộng 0,20) · gối 0,54.
- Gấu áo ở khoảng 1,05, gấu váy ở khoảng 0,64.
- Khác đồ đang có trong game: không kim tuyến, không lông như Váy kim tuyến, Váy Giáng sinh; không vàng kim như Ca sĩ K-pop.

## Dùng ảnh để tạo model 3D
- `chi-quan-ao`: hình nộm đã ẩn, chỉ còn bộ đồ, nền trong suốt, 10 góc. Đây là bộ ảnh chính để đưa vào AI. Công cụ nhận 4 góc thì dùng `01-truoc`, `03-ben-trai`, `05-sau`, `07-ben-phai`.
- `mu` (bờm nơ) và `giay` (tất, giày): tạo thành model riêng rồi ghép, AI sẽ ra khối gọn hơn là gộp cả bộ.
- `hinh-nom`: trọn bộ mặc trên hình nộm trơn, 9 góc, để xem phom, tỉ lệ và cách phối.
- Mọi góc chụp thẳng, không méo phối cảnh, cùng một cỡ trong mỗi thư mục, sáng đều. Trái và phải là bên của bé.
- `tong-hop`: bảng xem nhanh. `ban-cu`: các bản trước, giữ để so.
- Model AI tạo ra vẫn phải chỉnh lại: rút tam giác, bỏ mặt trong, khớp với thân Cốm, gắn xương.
