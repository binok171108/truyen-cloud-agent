# Đã đổi gì so với truyện cũ

Truyện này làm lại từ truyện 10 trong `truyen-cu/10-kho-bau-chu-nghia`. Truyện cũ giữ nguyên, không sửa.

## Giữ nguyên
- 1.846 trong 1.927 chuỗi lời giữ đúng từng ký tự, kể cả vai nói, thứ tự câu, câu hỏi và đáp án. Máy so từng ký tự: 0 lỗi (`tools/kiem-loi.mjs` trong bản nguồn).

## Làm mới
- Toàn bộ hình: mỗi chương là một thế giới 3D liền mạch, nhân vật chạy sang khu mới, trò chơi chạm, kéo, vuốt trên đồ vật trong cảnh.
- Ba và Mẹ của Cốm vẽ lại (2026-12-27): Ba tóc cắt sát, kính gọng mảnh, áo thun vàng; Mẹ tóc nâu dài gợn sóng, áo thun đen. Mặt có khối thật (má, mũi, cằm) và bóng mềm như Cốm; tay ôm đúng đồ đang cầm, reo mừng không che mắt. Tên file, khớp xương, cỡ và lời giữ nguyên.
- Tay của Cốm, Ba, Mẹ và cô mất ví làm lại (2026-12-28): có khuỷu, cổ tay, bàn tay đủ ngón; đứng thì buông tự nhiên, đi thì đánh tay, chỉ, vẫy, vỗ, cầm đồ đều gập đúng khớp, chuyển dáng mượt (`shared/tay.js`). Khuôn mặt, tóc, quần áo giữ nguyên.
- Vài chương thêm một việc nhỏ ở trang 4 (gấp thuyền, dọn đồ chơi, nhặt lá úa…). Phần thêm chỉ có chữ hướng dẫn, không có câu đọc.
- Chương 14: ba thẻ nói cộc lốc có chữ mới trên hình, vì lời cũ không ghi. Chương 29: năm thành ngữ trên thẻ lấy từ chương 1, 12, 17, 18, 21.

## Đổi tên 11 bạn
Mười một vai của truyện cũ là nhân vật của hãng khác, nên thay bằng bạn mới của riêng Cốm's world.

| Vai cũ | Bạn mới |
|---|---|
| Nobita | Tí |
| Shizuka | Mây |
| Jaian | Bắp |
| Suneo | Nhím |
| Doraemon | Lịch Nhỏ |
| Gabby | Én |
| Pandy | Khoai |
| Cakey | Nếp |
| Carlita | Đậu |
| Peppa | Na |
| George | Ngô |

## Các chuỗi đã đổi chữ
81 chuỗi có tên cũ, trong đó 63 câu có giọng đọc. Cột mã là mã gốc `goc`.

| Mã | Chữ mới |
|---|---|
| `cn01.t5.l7` | Trang sách bay tới trường học của Tí. |
| `cn02.t1.l1` | Hạt thứ hai rơi xuống sân trường của Tí. |
| `cn02.t2.l1` | Tí ngồi ở bàn học, chống cằm thở dài. |
| `cn02.q2.cauHoi` | Tí hứa làm gì mỗi ngày? |
| `cn02.q2.goiY` | Chữ Tí xấu, nên làm gì? |
| `cn03.t1.l2` | Tí nằm đọc truyện tranh trên bờ đá. |
| `cn03.t1.l3` | Tí ơi, ba ngày nữa cậu thi đó! |
| `cn03.t1.l6` | Mình giúp Tí nhé! |
| `cn03.t3.l2` | Cốm xếp việc vào đúng ngày giúp Tí nhé! |
| `cn03.t5.v1.hint` | Tí cuống, nước tới chân thì sao? |
| `cn03.q1.goiY` | Lịch Nhỏ bảo bắt đầu từ lúc nào? |
| `cn04.t2.l1` | Nhím chạy tới, nhìn cái cày rồi chê. |
| `cn05.t1.l2` | Hôm nay Ba dẫn Cốm và Mây đi chơi xa. |
| `cn06.t1.l2` | Khoai ngồi picnic. Chiếc bánh bông lan thơm phức. |
| `cn08.t1.l2` | Tí cắn bút, nhìn một bài toán khó. |
| `cn08.t1.l6` | Mình ghép đáp án giúp Tí nhé! |
| `cn08.t2.l3` | Mây và Tí mỗi người giữ một mảnh. |
| `cn08.t4.l1` | Én ơi, tớ chưa hiểu cách gấp thuyền. |
| `cn08.t5.v1.hint` | Mây và Tí cùng làm gì? |
| `cn08.q1.goiY` | Cốm hỏi Én điều gì? |
| `cn09.t1.l2` | Cốm, Bắp và Đậu leo dốc cỏ cùng nhau. |
| `cn09.t4.l6` | Bắp giỏi lắm! |
| `cn09.t5.l7` | Trang sách bay tới giếng làng ở trang trại của Na. |
| `cn09.q2.goiY` | Bắp làm lại bài thế nào? |
| `cn10.t1.l1` | Hạt thứ mười rơi xuống giếng làng ở trang trại của Na. |
| `cn10.t1.l2` | Ngô làm rơi cái gàu xuống hố nông bên giếng. |
| `cn10.t5.l7` | Trang sách bay tới phòng thủ công nhà Én. |
| `cn10.q2.goiY` | Na bảo nghĩ mấy cách? |
| `cn11.t1.l1` | Hạt thứ mười một rơi xuống bàn trong phòng thủ công nhà Én. |
| `cn11.t4.l1` | Khoai ơi, mình cùng nhặt rác nhé? |
| `cn11.t4.l2` | Ừ! Tớ rủ Nếp nữa. |
| `cn11.t5.l7` | Trang sách bay tới bếp nhà Én. |
| `cn11.q2.goiY` | Cốm rủ Khoai việc gì? |
| `cn12.t1.l1` | Hạt thứ mười hai rơi xuống rổ xoài trong bếp nhà Én. |
| `cn13.t4.l1` | Hôm nay Nhím nhặt giúp tớ cây bút. |
| `cn13.q2.cauHoi` | Cốm khen Nhím vì sao? |
| `cn13.q2.goiY` | Nhím đã làm việc gì? |
| `cn14.t1.l2` | Quầy của Đậu và quầy của Nếp nằm đối diện nhau. |
| `cn14.t1.l4` | Khách xếp hàng trước quầy Nếp, quầy Đậu thì vắng. |
| `cn14.t2.l3` | Nếp nói thêm ạ, cảm ơn, xin lỗi, ai cũng cười. |
| `cn14.t2.l6` | Cốm giúp Đậu chọn câu dịu nhé! |
| `cn14.t3.l1` | Ba lần Đậu nói. Mỗi lần có hai thẻ câu. |
| `cn14.t3.l3` | Đậu nói dịu dàng. Khách quay lại đông vui. |
| `cn14.q1.goiY` | Nếp nói thêm gì? |
| `cn14.q2.goiY` | Nếp dặn nói gì? |
| `cn15.q2.goiY` | Na dặn Ngô điều gì? |
| `cn16.t1.l5` | Bắp há miệng chờ lâu rồi kìa! |
| `cn16.t3.l2` | Chọn cách đúng cho Bắp nhé! |
| `cn16.t5.v1.hint` | Bắp nằm há miệng chờ quả gì? |
| `cn17.t1.l2` | Tí thả diều hồng. Diều bay lên một chút rồi rơi xuống cỏ. |
| `cn17.t1.l6` | Mình xem diều giúp Tí nhé! |
| `cn17.t2.l6` | Cốm tìm giúp Tí nhé! |
| `cn17.q1.cauHoi` | Diều rơi rồi, Tí nên làm gì? |
| `cn17.q1.goiY` | Mây khuyên gì? |
| `cn18.t5.l7` | Trang sách bay tới vườn nhà Én. |
| `cn19.t1.l1` | Hạt thứ mười chín rơi xuống vườn rau nhà Én. |
| `cn19.t1.l2` | Na ngồi cạnh luống đất trống, tay ôm bụng. |
| `cn19.t2.l1` | Na nhìn bình tưới, nhìn hạt rau, rồi gãi đầu. |
| `cn19.t3.l6` | Cốm và Na giỏi quá! |
| `cn20.t1.l2` | Én và Khoai sắp đi chơi xa. Hai bạn nhét đồ vào vali. |
| `cn20.t5.l7` | Trang sách bay tới sân trường của Tí. |
| `cn20.q2.goiY` | Én nói gì về áo? |
| `cn21.t1.l1` | Hạt thứ hai mươi mốt rơi xuống sân trường của Tí. |
| `cn22.t1.l2` | Tí xếp tháp thật nhanh. Rầm! Khối gỗ lăn xuống thảm. |
| `cn22.t3.l6` | Chậm mà chắc đó, Tí! |
| `cn22.q1.goiY` | Mây xếp thế nào? |
| `cn22.q2.cauHoi` | Làm bài xong, Tí nên làm gì? |
| `cn23.t1.l3` | Én tả vậy nhưng cháu chưa hình dung được ạ. |
| `cn23.t2.l4` | Chữ nào cậu tìm thấy, tớ viết chữ đó! Tìm điều Én chưa nói nhé! |
| `cn23.t2.l5` | Én chưa kể hết đâu! |
| `cn23.t3.l1` | Lời Én tả có thác, có nước. Nhưng còn hai điều chưa kể. |
| `cn23.t3.v1.start` | Chạm vào hai điều Én chưa kể! |
| `cn23.t3.v1.wrong` | Điều này Én đã kể rồi. Thử lại! |
| `cn23.t5.l7` | Trang sách bay tới phố Đảo Đồng Hồ, cạnh ghế đá. |
| `cn24.t1.l1` | Hạt thứ hai mươi bốn rơi xuống ghế đá trên phố Đảo Đồng Hồ. |
| `cn24.t1.l3` | Mẹ không mua thêm được, Tí à. |
| `cn24.t5.l7` | Trang sách bay tới trang trại của Na, bên hàng rào gỗ. |
| `cn27.t5.l7` | Trang sách bay tới Cầu gỗ bên kênh Đảo Đồng Hồ. |
| `cn28.t1.l4` | Bắp càng kéo, Nghé càng đứng yên, mắt nhìn bãi cỏ bên kia. |
| `cn28.t3.l6` | Lạt mềm buộc chặt đó, Bắp! |
| `cn29.q2.goiY` | Tí nói sai chỗ nào? |

## Cốm mới, mặc hanbok (28/12/2026)
- Cốm đổi sang mẫu mặc hanbok ở cả 30 chương: `shared/models/cast/v2/com.glb`, `shared/tay.js`, cao 0,95 m (`shared/setup.js`). Lời truyện giữ nguyên, không câu nào nhắc áo quần cũ của Cốm.
- Bút Lông Thần, Sao Ước bay tránh đầu Cốm ở chương 2, 5, 10, 16, 24, 28. Chương 10 cảnh 3: Cốm buông tay rồi cây sào mới dựng lại.
- Ảnh bìa truyện và 30 ảnh bìa chương chụp lại.

## Ba, Mẹ mới (29/12/2026)
- Ba, Mẹ của Cốm đổi sang mẫu mới ở 8 chương 5, 7, 12, 16, 19, 23, 24, 30: `shared/models/cast/v2/ba.glb`, `me.glb`. Chiều cao, chỗ đứng, động tác và lời truyện giữ nguyên; không câu nào nhắc tóc hay áo cũ.
- Ảnh bìa chương 5, 12, 16, 23, 24 chụp lại.
