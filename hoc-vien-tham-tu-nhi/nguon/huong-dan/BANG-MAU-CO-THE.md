# Bảng màu cơ thể người
Cập nhật 28/12/2026. Boss dặn 28/12: "Bảng màu bổ sung cho các bộ phận cơ thể người như trong truyện biệt đội tý hon luôn". Dùng cho `08-biet-doi-ti-hon` và mọi chuyện đi vào trong người. Đọc `BANG-MAU.md` trước, mọi luật ở đó vẫn giữ.

Xem `BANG-MAU-CO-THE.jpg`. Các mã dưới đây chọn theo lời truyện và bảng màu chung, **chưa dựng thử trong cảnh thật**. Chương mẫu phải qua `mau.py` và `pal.py`; mã nào trượt thì chỉnh ngay trong file này rồi mới giao các chương sau.

## 1. Sáu luật
1. **Thành trong nhạt, đồ và bạn nhỏ mới đậm.** Vách, sàn, vòm dùng cột "mảng lớn". Đậm nhất trong khung là tàu, hạt, bạn nhỏ và chỗ bé phải chạm.
2. **Mỗi bộ phận một màu chính riêng.** Đừng để 30 chương cùng một màu hồng: dạ dày ngả đào cam, gan nâu đỏ, phổi hồng phấn, xương trắng ngà, não hồng kem, ruột già be nâu.
3. **Luôn thấy màu lam.** Lệnh `pal.py` đòi ít nhất 12% dải trên cùng của khung hình có màu ngả lam, và vùng tối không được ngả nâu. Hồng kín khung hình là trượt. Vì vậy dựng bộ phận như **khu vườn không mái**: thành cao khoảng 2 m, phía trên hở ra vòm sáng lam nhạt `#bfe0ee`, lớp xa ngả tím `#c4c8ec`. Tàu Hạt Đậu xanh, bóng ôxi xanh cũng giúp.
4. **Máu là dòng san hô nhạt có hồng cầu tròn trôi như bánh rán.** Không đỏ sẫm, không bắn, không nhỏ giọt, không vết cắt hở. Chỗ trầy da chỉ là vệt hồng.
5. **Bóng đổ ngả mận, ngả tím**, không nâu đen. Khe sâu nhất là `#c25864` hoặc `#b8607c`.
6. **Đúng vị trí thật, vẽ dễ thương.** Tim hơi lệch trái, gan bên phải, hai thận sau lưng. Bên trái, bên phải là của **người được khám**, nên khi nhìn thẳng vào họ thì ngược lại.

## 2. Màu từng bộ phận
Màu in đậm ở cột cuối là **lời đã khóa nói thẳng**: hình phải đúng y như thế.

| Bộ phận | Mảng lớn | Bóng, nếp | Điểm nhấn | Chương | Lời đã khóa nói |
|---|---|---|---|---|---|
| Răng, lợi | men `#fdf8ec`, lợi `#f8c4c0` | `#f3ead6`, `#f0a0a4` | Sâu Răng `#a98ad6`, bọt `#fffaf0` | 02 | men **trắng** bóng, Sâu Răng **tím** |
| Miệng, lưỡi | `#fbd6cc`, lưỡi `#ffc0b8` | `#f4b4ac`, `#e87c8c` | nụ vị giác `#ffd86a`, nước bọt `#cfeaf0` | 03 | lưỡi **hồng**, nước bọt trong |
| Thực quản, khí quản | `#fad2c2` | `#f2b0a0`, `#e09488` | sụn khí quản `#eef0e6` | 04 | |
| Dạ dày | `#fbc8b0` | `#f0a088`, `#d8846e` | nước chua `#f2e08c`, lớp nhầy `#fdeedd` | 05 | |
| Ruột non | `#fdd8c4`, lông nhung `#f9c0b4` | `#f6b098` | hạt `#ffc84a` `#a87850` `#f69a4c` `#94cc62` | 06 | hạt **vàng, nâu, cam, xanh**; Bé Lợi Khuẩn **kem hồng**, hai râu (`#fbd8cc`) |
| Ruột già | `#f0c8b0` | `#dda48e` | đoàn tàu `#a87850`, chất xơ `#94cc62` | 07 | tàu **nâu**, sợi xơ **xanh** |
| Gan, túi mật | `#d8937c` | `#b8705c` | túi mật `#7cb464`, hạt `#ffc84a` `#a07cc8` | 08 | gan **nâu đỏ nhạt**, túi mật **xanh lá**, hạt bổ **vàng**, hạt hại **tím** |
| Tim | ngăn `#fbd0c8`, thành `#f29a9a` | `#e4707a`, khe `#c25864` | van `#fff0dc` | 09 | bốn ngăn, có cửa van |
| Dòng máu | `#f8b4a8` | `#ee8a80` | hồng cầu `#e4604c` lõm `#cc5044`, ôxi `#7cc4e8` | 10 | hồng cầu **đỏ** như bánh rán, bóng ôxi **xanh** |
| Mạch máu | động mạch `#f08a7c`, tĩnh mạch `#9c7cb0` | `#c25864` | van `#fff0dc` | 09, 10 | |
| Phổi | `#fbd2d0`, `#f6aeb4` | `#e88c98` | nhánh `#f9dccb`, khí `#dff1f2`, bụi `#a8a4ac` | 11 | chùm bóng **hồng** như chùm nho, bụi **xám** |
| Vết trầy, tiểu cầu | da `#f8cdb8` | hồng `#f0a0a4` | tiểu cầu `#f0b03c`, vảy `#c49a74` | 12 | tiểu cầu **vàng nghệ**, vảy **nâu nhạt** |
| Đội bảo vệ | bạch cầu `#fffaf0` | `#d8dcea` | vi khuẩn lạ `#8a9c5a` | 13 | bạch cầu **trắng sữa** như bánh bao, vi khuẩn **xanh rêu** |
| Xương, sụn | `#fbf3e0`, sụn `#dfeaf0` | `#e8dcc0` | tủy xương `#f4a48c` | 14, 20 | xương **trắng ngà** |
| Cơ, gân | sợi `#f8b4ac`, gân `#f8efe0` | `#ee8c8c`, khe `#d86c74` | | 15 | sợi dây **hồng** xếp bó |
| Thận, hồ nước tiểu | `#e0a08c`, hồ `#fbeaa0` | `#c8806c` | thiếu nước `#e0b040`, nước mát `#bfe4ee`, muối `#fffaf0` | 16 | thận **hồng nâu**; hồ từ **vàng sẫm** sang **vàng nhạt** |
| Mắt | trong veo `#dff1f2`, lòng trắng `#fffaf0` | `#cfe0ea` | mống `#8a5a44`, con ngươi `#2f2836`, màn chiếu `#f6b890` | 17 | phòng **trong veo**, ô cửa tròn **đen** |
| Tai | `#f6cdb4`, màng nhĩ `#fdeedd` | `#e0a890` | ốc tai `#f2b8a8` | 18 | màng như mặt trống |
| Mũi | `#f6beb0` | `#e0988c` | lông mũi `#96725a`, nhầy `#d8ecd0` | 19 | |
| Tủy sống, dây thần kinh | xương `#fbf3e0`, dây `#ffe9b8` | `#e8c890` | tia sáng `#ffd86a` | 20 | sợi cáp mềm **sáng lấp lánh** |
| Não | `#fbdcd4` | `#f6bcbc`, `#d8949c` | tia `#ffd86a` | 21 | vòm rộng lấp lánh |
| Da, tia tin | `#fbe0cc`, lớp mỡ `#ffe7ac` | `#f8cdb8` | tia Nóng `#f69a4c`, tia Mát `#7cc4e8` | 23 | tia Nóng **cam**, tia Mát **xanh** |
| Giấc ngủ | vòm `#5a68a8` xuống `#a4b0de` | `#4a5690` | sao `#ffeaa0`, ánh màn hình `#7cc4e8` | 24 | sao **vàng**, ánh màn hình **xanh** |
| Cúm, sốt | phòng ấm `#fbd8b8` | `#f8b878` | virus `#7cb8a0`, mồ hôi `#cdeaf4` | 27, 28 | virus **tròn xanh**, gai mềm |

- **Lời nói "tối om", "hơi tối"** (chương 01, 11, 17): tô lam tím dịu như đêm (`#5a68a8` xuống `#a4b0de`) rồi Sao Ước soi vùng sáng ấm `#ffe9b8`. Không để đen.
- **Tàu Hạt Đậu:** thân `#4a9478`, viền `#94cc62`, cửa kính `#dff1f2`, xuất hiện ở mọi chương nên giữ đúng một màu. Đèn thu nhỏ **xanh**, đèn phóng to **cam**, theo lời.
- **Máu ít ôxi** tô mận `#b8607c`, không tô xanh lam: máu thật không bao giờ xanh. Tĩnh mạch tô tím `#9c7cb0` chỉ để phân biệt, giống hình trong sách.
- Số chương lấy từ `truyen-cu/08-biet-doi-ti-hon/doc/ctNN.md`. Trước khi dựng, đọc lại đúng chương đó: lời khóa thắng bảng này.

## 3. Dựng một khu trong cơ thể
Vẫn là thế giới nằm ngang như `THE-GIOI.md`: mỗi khu là một đoạn đường trong người, Tàu Hạt Đậu và các bạn chạy từ khu này sang khu kế bên.

- **Sàn:** `W.sea(x0, x1, sand=(màu chính, màu sáng, màu bóng))` bỏ cỏ, lối đá và cây ở đoạn đó, tô nền theo ba màu bạn đưa. Vd phổi: `('#fbd2d0', '#fde4e0', '#f6aeb4')`. Chương nằm trọn trong cơ thể thì phủ cả ba khu và hai đầu. Khung cho truyện cũ không đội bong bóng khí lên đầu các bạn; khung truyện mới (`VET`) thì có, tắt bằng `dry: true`.
- **Trời:** dùng `light` có sẵn rồi chỉnh màu ở đầu kịch bản: `moods: { day: { sky: ['#8cc4e4', '#a8d4ea', '#c4e2f0', '#dcecf2', '#fbeee6'], fog: '#ece0ea' } }`. Từ đỉnh xuống chân: lam nhạt rồi kem hồng. Đây là gợi ý, thử ở chương mẫu.
- **Vách:** vòm cong hoặc nếp gấp cao khoảng 2 m ở sau lối. Không dựng ống kín bốn phía: máy quay ở ngoài nhìn vào sẽ bị che, và mất màu lam.
- **Mở và đóng chương ở ngoài** (phòng khám, sân chơi) khi lời cho phép, để bé thấy bộ phận đó nằm ở đâu trên người.
- **Bề mặt mềm, bo tròn, hơi bóng.** Không vẽ mạch máu li ti, không ướt nhầy, không gân đỏ.

## 4. Hai mẫu đã có trong kho
| Mẫu | Ở đâu | Dùng thế nào |
|---|---|---|
| Miệng và lưỡi người khổng lồ | `BEP/nguon/ch35`, `src/world.py` khu c, đạo cụ `luoi` | hợp ngay, vòm miệng hở ra trời |
| Quả tim khổng lồ | `VET/nguon/ch11`, đạo cụ `timvoi` | là tim cá voi, màu đậm vì đứng giữa nước xanh. Làm tim người thì nặn lại theo bảng trên |

## 5. Kiểm
```bash
python3 tools/qa/mau.py NN      # quá đậm, quá tối, bạc màu
python3 tools/qa/pal.py /tmp/shots/chNN/*.png   # cột sky từ 12, cool từ -20
```
- `sky` thấp: hạ vách xuống, mở vòm lam rộng hơn. `cool` thấp: bóng đang nâu, đổi sang mận, tím, thêm đồ xanh.
- Nhìn tấm ghép cả chương: che chữ đi, bé có nhận ra đang ở bộ phận nào không? Có chỗ nào giống vết thương không? Có thì sửa, dù số đo đã qua.
