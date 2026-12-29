# Nhân vật của Cốm và Kho Báu Chữ Nghĩa

Mẫu mới, nặn bằng Blender, dùng trong truyện làm lại. Đây là tỉ lệ của bộ dựng truyện, khác Cốm trong game. Các mẫu cũ trong `truyen-cu/nhan-vat/` giữ nguyên.

| Tệp | Tên | Là ai | Chương | Cao trong truyện (m) | Tam giác | KB |
|---|---|---|---|---|---|---|
| ba.glb | Ba | ba của Cốm: tóc cắt sát, kính tròn gọng mảnh, áo thun vàng in ngôi sao | 5 7 12 16 23 30 | 1.28 | 16.061 | 551 |
| baccu.glb | Bác Cú | giữ Cuốn Sách Cổ | 1 đến 30 | 0.98 | 7.177 | 299 |
| bacu.glb | Bà cụ | bà cụ mài sắt | 2 | 1.16 | 8.021 | 306 |
| bap.glb | Bắp | gấu mật ong, khăn cổ đỏ gạch | 4 9 14 16 28 | 0.98 | 5.861 | 224 |
| bin.glb | Robot Bin | rô bốt lau giếng | 7 | 0.86 | 5.576 | 233 |
| butlong.glb | Bút Lông Thần | bút lông biết bay, có mặt và ngòi mực | 1 đến 30 | 0.66 | 3.450 | 177 |
| com.glb | Cốm | bé gái mặc hanbok, nhân vật chính | 1 đến 30 | 0.95 | 14.125 | 614 |
| covi.glb | Cô mất ví | không có lời | 24 | 1.24 | 8.703 | 314 |
| dau.glb | Đậu | rùa con mai xanh ngọc | 9 14 | 0.82 | 6.052 | 242 |
| doozie.glb | Doozie | bé gái chủ nhà Doozie | 18 26 | 0.86 | 9.665 | 395 |
| en.glb | Én | chim én khéo tay | 8 11 12 20 21 23 29 30 | 0.86 | 5.558 | 220 |
| khach1.glb | Khách mua bánh | không có lời | 14 | 1.3 | 8.092 | 311 |
| khach2.glb | Bé khách | không có lời | 14 | 0.84 | 6.682 | 269 |
| khoai.glb | Khoai | chuột đồng má phính, mũ lá | 6 11 20 | 0.86 | 7.573 | 279 |
| lichnho.glb | Lịch Nhỏ | quyển lịch bàn biết nói | 3 | 0.78 | 4.040 | 167 |
| may.glb | Mây | rái cá xanh xám, khăn vàng | 4 5 7 8 13 14 17 21 22 30 | 0.86 | 6.156 | 236 |
| me.glb | Mẹ | mẹ của Cốm: tóc nâu buộc sau, áo sơ mi xanh, quần ngắn kem | 5 7 12 16 19 24 30 | 1.24 | 13.478 | 504 |
| mot.glb | Bé Mọt Giấy | mọt sách nhỏ | 1 15 29 30 | 0.36 | 4.197 | 174 |
| na.glb | Na | vịt con vàng, nơ xanh biển | 10 14 15 19 21 25 30 | 0.87 | 6.217 | 244 |
| nep.glb | Nếp | thỏ trắng làm bánh | 11 14 27 | 0.98 | 6.388 | 229 |
| ngo.glb | Ngô | em của Na, đội nửa vỏ trứng | 6 10 15 25 | 0.66 | 5.321 | 195 |
| nhim.glb | Nhím | nhím con, áo gi-lê tím | 4 13 | 0.8 | 6.324 | 292 |
| pixie.glb | Pixie Pup | cún con | 26 | 0.68 | 5.809 | 241 |
| puggie.glb | Puggie Paws | cún mặt xệ | 27 | 0.72 | 5.314 | 224 |
| sao.glb | Sao Ước | ngôi sao nhỏ biết bay | 1 đến 30 | 0.42 | 2.150 | 86 |
| tanaka.glb | Bác Tanaka | chủ quán mì | 4 | 1.2 | 8.398 | 329 |
| ti.glb | Tí | sóc nâu hạt dẻ, đuôi xù, yếm xanh lá | 2 3 8 17 21 22 24 29 30 | 0.88 | 7.149 | 274 |
| chim.glb | Chim bay xa | một khối, không khớp | 1 |  | 420 | 7 |
| gacon.glb | Gà con | có khớp đầu, cánh, chân | 25 |  | 1.404 | 57 |
| khi.glb | Khỉ con | có khớp mắt, miệng, tay, đuôi | 15 |  | 4.402 | 175 |
| kien.glb | Kiến | có khớp đầu, thân, chân, râu | 6 18 |  | 1.234 | 55 |
| nghe.glb | Nghé | có khớp mắt, miệng, tai, đuôi, bốn chân | 28 |  | 5.219 | 223 |

## Cách dùng
- Trục Y hướng lên, mặt nhìn về phía +Z, chân ở y = 0.
- Người và bạn thú dùng chung bộ khớp: root, spine, head, armA, armB, legA, legB, mouth, eyes. Các tư thế trong `engine/cast-rig.js` chạy được ngay.
- Cốm, Ba, Mẹ, cô mất ví (`com ba me covi`) có thêm khớp tay: tayA khA baA ngA cuA và bên B (cánh tay, khuỷu, bàn tay, ngón trỏ, ba ngón kia). Phải đi cùng `shared/tay.js`; thiếu file này thì cánh tay thẳng đơ như que.
- Năm con vật cuối bảng có khớp riêng, ghi ở cột "Là ai".
- Mười một bạn Tí, Mây, Bắp, Nhím, Én, Khoai, Nếp, Đậu, Na, Ngô, Lịch Nhỏ thay cho nhân vật của hãng khác trong truyện cũ.
