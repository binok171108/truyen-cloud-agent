# Chương 31 · Những nét vạch biết nói trên đất sét

**Bối cảnh** (một thế giới liền, lối cát, bên sông xanh): Chòi Thư Từ với chuồng bồ câu và thùng thư (x −13) → kho lúa của ngôi đền ở Uruk, hơn năm nghìn năm trước (x 0) → mỏ đá ngọc lam trên cao nguyên Sinai, khoảng bốn nghìn năm trước (x 13) → về Chòi Thư Từ.
**Người:** bác giữ kho, cô ghi sổ, anh thợ mỏ.
**Trò chơi:** thả viên nón, viên trứng vào quả cầu đất để đếm hàng (kéo) · ấn que sậy thành nét nêm (vuốt) · đọc sổ kho "ba mươi ba hũ dầu" (chọn) · xoay cái đầu bò thành chữ A (thanh kéo) · tẩy hình sai · thêm dấu cho mẩu tin "nhớ mang ba lá thư" (chạm) · 2 câu hỏi.

## Sửa so với bảng thiết kế
- Khu thứ ba là mỏ ngọc lam Sinai thay cho bến sông: chuyện đầu bò thành chữ A xảy ra ở đó, và khung cảnh khác hẳn chương 7 (xóm gốm, bến sông) và chương 5 (kho sách tre, xưởng giấy).
- Không có lò gốm, bàn xoay, kệ bình gốm. Kho Uruk có cột khảm nón đất nhiều màu, dải tranh con bò, kệ tấm đất, kho lúa mái vòm, đền bậc thang phía xa.
- Câu đố "ba vòng tròn, ba nét nêm, một hình hũ" là ví dụ thật (facts/ch31.md).
- "Viên đất đếm sinh ra chữ": nói "có nhà nghiên cứu cho rằng".
- Chữ Quốc ngữ: "nhiều người cùng làm ra, có cả những người Việt mà sách ít ghi tên". Không nêu một tên riêng, không kể chuyện truyền đạo.
- "Ai làm ra bảng chữ cái đầu tiên": nói chưa rõ. Nêu bốn nơi tự nghĩ ra chữ.

## Tự chọn
- Bác giữ kho, cô ghi sổ, anh thợ mỏ là nhân vật tưởng tượng.
- "a-lép", "bết" là cách đọc gần đúng cho dễ thu tiếng (alep, bêt).
- Nét nêm trên tấm đất ở câu 4 cảnh 2 chỉ là hình minh hoạ bông lúa, không phải chữ hình nêm chép đúng. Chữ trên bia đá và bệ tượng cũng chỉ là nét gợi ý.
- Cột khảm, đền bậc thang, chà là, lều, lừa thồ: hợp lý, không có trong facts.
- Tiệm và thùng thư không mang dấu hiệu của bưu điện nào.

## Nguồn
facts/ch31.md (University of Texas, The Met, Discover, Smithsonian, Penn Museum, VietNamNet).

## Kiểm tra
- Máy cloud, bản cuối ngày 23/12/2026. Cỡ thế giới 1666 KB, nhiều nhất 105 lượt vẽ trong một khung hình.
- Ảnh từng nhịp: không lỗi. Bảng màu: 4/4 cảnh đạt (độ lạnh 39,9 / 16,1 / 12,8 / −17,3; cảnh 4 gần ngưỡng −20).
- Chơi thử từ đầu tới thẻ kết: mọi hoạt động làm xong, câu đố xong, không lỗi.
- Kiểm vật nhìn xuyên: 23 lượt xem, 0 vật bị mờ; không lỗi.
- WebGPU: 106 mô-đun, 53 đường ống, gpuerr 0, js 0.
- Cổng kit: V9-0, V9-1, V9-2, V9-4 đạt. V9-3 TRƯỢT (WEBGPU_DEVICE_LOST destroyed, máy này chương nào cũng vậy). V9-6 TRƯỢT chỉ ở mục xoay dọc (portraitRot=false), không ai chồng lên đồ vật (overlaps=0). V9-5 chưa chạy được vì máy không có WebKit.
- Màn hình dọc 390×844: đã xem các nhịp có hoạt động (trừ tẩy sổ và câu đố), vật cần chạm đều nằm trong khung.
- Chưa thử trên iPhone hay Safari thật.

## Sửa 26/12/2026: không ai chạy xuyên nhà
Mọi bước đi, chạy tự tìm đường vòng quanh tường, bàn ghế, cây, mặt nước và đồ đặt trên sàn (`shared/nav-walk.js`).
Lần hai cùng ngày: các bạn không lồng vào nhau lúc xuất phát, lúc chạy và lúc dừng (`shared/crowd.js`, kiểm bằng `tools/qa/pairs.mjs`).
