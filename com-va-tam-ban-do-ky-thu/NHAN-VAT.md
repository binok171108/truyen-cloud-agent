# Nhân vật của Cốm và Tấm Bản Đồ Kỳ Thú

Đây là tỉ lệ của bộ dựng truyện, khác Cốm trong game. Các mẫu cũ trong `truyen-cu/nhan-vat/` giữ nguyên.

Trong nguồn nằm ở `nguon/shared/models/cast/v2/`. Tên và chiều cao đặt ở `nguon/shared/setup.js`.

| Tệp | Tên | Là ai | Chương | Cao trong truyện (m) | Tam giác | KB |
|---|---|---|---|---|---|---|
| com.glb | Cốm | bé gái, nhân vật chính | 1 đến 10 | 0,95 | 14.125 | 614 |
| sao.glb | Sao Ước | ngôi sao nhỏ biết bay, mang bản đồ tới | 1 đến 10 | 0,42 | 2.150 | 86 |
| ba.glb | Ba | ba của Cốm | 1 7 10 | 1,28 | 16.061 | 551 |
| me.glb | Mẹ | mẹ của Cốm | 1 3 6 8 10 | 1,24 | 13.478 | 504 |
| en.glb | Én | chim én khéo tay | 2 4 7 10 | 0,86 | 5.558 | 220 |
| nep.glb | Nếp | thỏ trắng làm bánh | 2 | 0,98 | 6.388 | 229 |
| khoai.glb | Khoai | chuột đồng làm thám tử, mũ lá | 2 10 | 0,86 | 7.573 | 279 |
| ot.glb | Ớt | tắc kè hoa tinh nghịch, nơ đỏ san hô | 2 7 10 | 0,88 | 7.313 | 267 |
| mo.glb | Mơ | con lười hay ngủ, áo ngủ oải hương | 3 | 0,86 | 7.682 | 298 |
| mit.glb | Mít | hải ly khéo tay, yếm xanh ngọc | 3 | 0,8 | 8.054 | 306 |
| tien.glb | Cô Tiên | tiên gió, cánh chuồn chuồn | 3 | 1,05 | 8.331 | 330 |
| op.glb | DJ Ộp | ếch xanh ngọc, tai nghe cam | 3 | 0,84 | 7.780 | 295 |
| dau.glb | Đậu | rùa con lái xe đua đỏ | 4 8 10 | 0,82 | 6.052 | 242 |
| ti.glb | Tí | sóc nâu, kính tròn ở chương 6 | 5 6 10 | 0,88 | 7.149 | 274 |
| lichnho.glb | Lịch Nhỏ | cuốn lịch nhỏ biết đi | 5 10 | 0,78 | 4.040 | 167 |
| may.glb | Mây | bạn nhỏ màu xanh lam, khăn vàng | 5 | 0,86 | 6.156 | 236 |
| bap.glb | Bắp | gấu vàng quàng khăn | 5 | 0,98 | 5.861 | 224 |
| nhim.glb | Nhím | nhím áo tím | 5 | 0,8 | 6.324 | 292 |
| covi.glb | Cô giáo | cô giáo trường làng | 5 | 1,24 | 8.703 | 314 |
| tanaka.glb | Bác Tanaka | bác chủ quán ramen | 6 | 1,2 | 8.398 | 329 |
| na.glb | Na | vịt con vàng, nơ xanh | 7 | 0,87 | 6.217 | 244 |
| ngo.glb | Ngô | em của Na, đội nửa vỏ trứng | 7 10 | 0,66 | 5.321 | 195 |
| ongrua.glb | Ông Rùa | rùa già nói chậm, lái Thuyền Cầu Vồng | 9 | 0,92 | 7.689 | 319 |
| besao.glb | Bé Sao | sao con mũ ngủ, giúp Robot Bin | 9 | 0,52 | 7.024 | 246 |
| bin.glb | Robot Bin | rô bốt ở Xưởng Tí Hon | 9 10 | 0,86 | 5.576 | 233 |
| baccu.glb | Bác Cú | cú già đội mũ xanh, người vẽ tấm bản đồ | 10 | 0,98 | 7.177 | 299 |

## Dùng chung với truyện khác
Không nặn mẫu mới. Mọi tệp giống hệt từng byte bản trong `kho-bau-chu-nghia/nhan-vat/` hoặc `deo-va-bang-chia/nhan-vat/`, nên một bạn ở các truyện có cùng dáng và cùng tên. `com ba me tien` cần đi kèm `nguon/shared/tay.js` thì tay mới gập được khuỷu.

## Đồ đi cùng nhân vật
Nằm ở `nguon/shared/models/props/`, dựng bằng `nguon/tools/blender/props_com.py`: tấm bản đồ (`bando`), lông chim (`longchim`), la bàn (`laban`), thìa vàng (`thiavang`), đèn sao (`densao`), đôi mắt Bác Cú trong bóng tối (`matcu`), bóng chim đeo kính (`chimcu`), khủng long đồ chơi (`khunglong`), hải đăng tí hon (`haidang`), xe của Đậu (`xedau`).

## Cách dùng
- Trục Y hướng lên, mặt nhìn về phía +Z, chân ở y = 0. Mẫu đã nén, đừng nén lần nữa.
- Các bạn dùng chung bộ khớp: root, spine, head, armA, armB, legA, legB, mouth, eyes.
- Nhân vật thay cho nhân vật của hãng khác trong truyện cũ: bảng đổi tên ở `DA-SUA-SO-VOI-BAN-CU.md`.
