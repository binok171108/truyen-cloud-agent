# Vẹt Loa · Chương 9 · Pet Vẹt Loa Phóng Thanh

**Ý chính:** bản thu nhỏ của nhân vật chính: vẹt đỏ cánh ba màu, mũ nhà báo, ống nhòm gỗ và loa giấy. Bấm nút thì vẹt hô tin, soi lại rồi giơ dấu đúng.

## Hình dáng và kích thước
- Cỡ tính theo Cốm trong game (cao 1,93; 1 đơn vị = 1 mét). Cao 0,80.
- Thân tròn đỏ, đầu to, mảng mặt trắng quanh mắt có ba vạch lông mảnh, mỏ khoằm xám đậm.
- Cánh vai đỏ, giữa vàng, chót xanh lam, năm phiến lông bo tròn. Đuôi dài cùng ba màu.
- Bụng dưới có dải vàng gợn sóng rồi tới phần xanh lá.
- Mũ lưỡi trai xanh da trời viền trắng, vành đỏ, đội hơi lệch, thẻ trắng chữ "TIN", sau mũ cài ba lông vũ vàng, xanh lá, xanh lam. Ống nhòm gỗ viền vàng đeo trước ngực bằng dây da.
- Cánh phải cầm loa giấy sọc cam và kem, vành vàng.

## Màu và chất liệu
| Phần | Màu | Chất liệu |
|---|---|---|
| Lông đỏ | #E63A32, chỗ tối #B3222B | đất nặn mờ |
| Lông vàng, xanh | #FFC72E, #2476D2 | đất nặn mờ |
| Mặt | #FFF8F0 | mờ |
| Mỏ | #5D5864, nửa dưới #3F3A45 | bóng nhẹ |
| Bụng dưới | #FFC72E, #1F9D6A | đất nặn mờ |
| Mũ | #3D9FDC, đường may #2A78B4, vành #E2483C | vải bông |
| Lông cài mũ | #FFC72E, #27A567, #2F7FDC | mờ |
| Ống nhòm, dây | #C98F55, #6B432A | gỗ, da |
| Loa | #FFF4DC, sọc #F0592F, vành #FFC72E | giấy bìa |

## Lúc bình thường
- Bay ngang vai Cốm, vỗ cánh từng nhịp, ống nhòm đung đưa.
- Chờ lâu: đậu xuống, đưa ống nhòm lên ngó quanh.

## Nút hiệu ứng "Loa loa loa!" (khoảng 4,5 giây)
1. **Hít hơi (0 đến 0,6 giây):** Nhắm mắt, phồng ngực lấy hơi.
2. **Phát tin (0,6 đến 1,8 giây):** Hô vào loa giấy, sóng âm vàng toả ra.
3. **Kiểm lại (1,8 đến 3,0 giây):** Đưa ống nhòm lên nhìn cho kỹ.
4. **Tin đúng! (3,0 đến 4,5 giây):** Giơ bảng dấu đúng, sao vàng bay ra.

## Gắn với chương 9
- Chương 9 là mốc chín bản tin đã được sửa đúng.
- Nút hiệu ứng kể lại thói quen của cả truyện: nói ra, kiểm lại rồi mới chốt tin.

## Lưu ý khi dựng 3D
- Mũ, ống nhòm, loa và bảng dấu đúng là các khối riêng gắn vào xương đầu, ngực, cánh.
- Loa là hình nón rỗng, khi đưa vào AI dễ bị bịt miệng, cần khoét lại.
- Màu và phục trang khớp mô hình nhân vật Vẹt trong truyện (book/shared/models/cast/v2/vet.glb).
- Khác đồ đang có: Vẹt Con Thuộc Bài là vẹt xanh lá nhỏ, không đội mũ, không cầm đồ; Chim Sẻ Đưa Thư nâu, đeo túi.

## Ảnh trong thư mục
- `du-10-goc`: trước, trước trái, trái, sau trái, sau, sau phải, phải, trước phải, trên, dưới. Nền trong suốt, chụp thẳng không méo phối cảnh, cùng một cỡ. Đây là bộ ảnh đưa vào AI. Công cụ nhận 4 góc thì dùng 01, 03, 05, 07. Trái và phải là bên của con vật.
- `tong-hop-10-goc`: bảng xem nhanh. `co-theo-com-game`: cỡ có thước đo theo Cốm trong game.
- `hieu-ung-1` đến `4`: bốn bước của nút hiệu ứng, `hieu-ung` là bảng gộp. Ảnh hiệu ứng để xem động tác, không đưa vào AI tạo model.
