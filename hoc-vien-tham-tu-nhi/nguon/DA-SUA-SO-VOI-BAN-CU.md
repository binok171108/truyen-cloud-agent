# Đã đổi gì so với truyện cũ

Truyện này làm lại từ truyện 09 trong `truyen-cu/09-tham-tu-nhi`. Truyện cũ giữ nguyên, không sửa.

## Tình trạng hiện tại
- **21/30 chương hoàn chỉnh (`ch01–ch21`)** đã dựng 3D, nướng bóng, kiểm đủ cổng QA và đóng gói.
- **9/30 chương còn lại (`ch22–ch30`)** đã khóa lời và có bộ khung `chapter-script.js` sẵn, dừng tại đây theo yêu cầu ngày 02/01/2027 (không bắt đầu `ch22–ch30`).

## Giữ nguyên
- 1.602 trong 1.913 chuỗi lời (tính trên cả 30 chương đã khóa) giữ đúng từng ký tự. kể cả vai nói. thứ tự câu. câu hỏi và đáp án.
- Toàn bộ 30 chương đã qua máy so từng ký tự `tools/kiem-loi.mjs`: **1913 câu đã so, 0 lỗi**.

## Lưu ý lời khóa cần Boss duyệt sau (không tự sửa)
- `ch03` có 2 câu thuộc phần lời khóa vẫn nhắc "áo cam" cũ của Cốm, trong khi model chuẩn mới nhất `com.glb` mặc hanbok:
  - `tn03.t1.l1`: `"Sáng nay trời nắng đẹp. Cốm tự chọn chiếc áo cam mình thích nhất."`
  - `tn03.t1.c3`: `"Áo cam của Cốm đẹp quá!"`

## Làm mới
- Toàn bộ hình các chương `ch01–ch21`: mỗi chương là một thế giới 3D liền mạch 3 khu (`a`, `b`, `c`), nhân vật chạy/bay mượt sang khu mới, trò chơi chạm, kéo, vuốt trên đồ vật thật trong cảnh.
- **Nhân vật chính bản chuẩn mới nhất** (theo `huong-dan/MODEL.md`, lấy từ `origin/main` `499dc0b`): `com.glb` hanbok (`0,95 m`, `628.860 B`), `ba.glb` (`1,28 m`, `564.620 B`), `me.glb` (`1,24 m`, `516.292 B`), đi kèm `shared/tay.js` (19 khớp tay) và `shared/nguoilon.js`.
- **9 mẫu mới nặn riêng bằng Blender**: Đội trưởng Kính Lúp (`kinhlup.glb`, `tools/blender/cast_tn.py`), cùng 8 mẫu phụ (`bong`, `mit`, `xu`, `kem`, `nhanvien`, `loa`, `cogiao`, `nguoila` từ `tools/blender/cast_tn_extra.py`).
- **Sổ Thám Tử** (`sothamtu.glb`) và **Trang bay** (`trangbay.glb`): mẫu dùng chung mới nặn (`tools/blender/props_chung.py`).
- **Gia đình Dẻo** (`deo.glb`, `deoem.glb`): giữ nguyên mẫu gốc không nặn lại, điều khiển qua `shared/deo.js`.
- **15 bạn/vai phụ dùng lại** từ `kho-bau-chu-nghia/nhan-vat/`: `ti`, `may`, `bap`, `nhim`, `en`, `khoai`, `nep`, `dau`, `na`, `ngo`, `lichnho`, `bin`, `tanaka` (cùng `sao.glb`).

## Đổi tên 15 vai hãng khác (11 bạn cũ + 4 bạn cún mới theo Phương án 1)
Toàn bộ 15 vai có tên hãng khác được thay bằng dàn nhân vật riêng của Cốm's world (không còn sót tên hãng khác trong `ch*/loi.js`, `ch*/chapter-script.js`, `index.html`).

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
| Doozie | Bông |
| Pixie Pup | Mít |
| Puggie Paws | Xù |
| Cream Pup | Kem |

Tên địa điểm đi theo: `Phố Đảo Doraemon` → `Phố Đảo Đồng Hồ`, `Trường học Nobita` → `Trường học của Tí`, `nhà Gabby` → `nhà Én`, `nhà Nobita` → `nhà Tí`, `phòng Suneo` → `phòng Nhím`, `Phòng Mèo Gối` / `Pillow Cat` → `Phòng Gối Ôm`.

## Các chuỗi đã đổi chữ
311 chuỗi có tên cũ trên 30 chương (đã áp dụng Phương án 1). Cột mã là mã gốc `goc`.

| Mã | Chữ mới |
|---|---|
| `tn01.t2.l1` | Ở trường, Lịch Nhỏ chờ Cốm và Mây dưới gốc cây to. |
| `tn01.t2.l7` | Hay quá! Mình thử nhé, Mây! |
| `tn02.t1.l2` | Trận đấu vừa xong. Tí ngồi một mình ở băng ghế, mặt buồn thiu. |
| `tn02.t1.l3` | Cốm ơi, tớ đánh trượt bóng. Bắp hét thật to, ném mũ xuống đất rồi bỏ đi. |
| `tn02.t1.l4` | Dưới chân băng ghế, chiếc mũ bóng chày của Bắp nằm bẹp dí. |
| `tn02.t1.l5` | Chào các bạn! Tớ là Bông, trợ lý thám tử mới của Học Viện! |
| `tn02.t1.l6` | Chào Bông! Vụ án mới đây: Bắp đi đâu rồi nhỉ? |
| `tn02.t1.l7` | Cốm ơi, mình đi tìm Bắp thôi! |
| `tn02.t1.c1` | Mũ của Bắp bị bẹp rồi. |
| `tn02.t2.l3` | Dấu sâu và xa nhau. Chắc Bắp đã chạy rất nhanh! |
| `tn02.t2.l7` | Cả nhóm nhẹ nhàng đi theo Bông. |
| `tn02.t3.l1` | Sau hàng rào, Bắp ngồi bó gối. Mặt Bắp đỏ bừng, hai tay nắm chặt. |
| `tn02.t3.l2` | Bên cạnh Bắp có một đám mây đỏ cam, phồng lên thật to. |
| `tn02.t3.l5` | Bắp ơi, cậu thấy thế nào? Cậu kể tớ nghe được không? |
| `tn02.t3.l7` | Bắp vừa nói to, Mây Giận lại phồng thêm một chút. |
| `tn02.t4.l1` | Bắp ơi, lúc giận, người cậu thấy thế nào? |
| `tn02.t5.l1` | Bắp nhặt chiếc mũ lên, phủi sạch, rồi đi tìm Tí. |
| `tn02.t5.l2` | Tí ơi, tớ xin lỗi vì đã hét. Tớ thấy giận khi đội mình thua. |
| `tn02.t5.l3` | Không sao đâu Bắp. Mai mình cùng tập đánh bóng nhé! |
| `tn02.t5.l7` | Trang sổ vừa ghi sáng lên, rồi bay vụt về phía cổng nhà Én. |
| `tn02.q1.goiY` | Bắp đã làm gì cùng các bạn? |
| `tn02.q2.goiY` | Bắp nói gì với Tí? |
| `tn04.t1.l1` | Chủ nhật, mẹ đưa Cốm và bạn Ngô đi siêu thị mua sữa. |
| `tn04.t1.l5` | Ngô chạy theo quả bóng. Cốm vội chạy theo bạn. |
| `tn04.t1.l6` | Ngô ơi, đợi tớ với! |
| `tn04.t2.l1` | Ở quầy đồ chơi, Ngô ôm quả bóng khủng long, cười tít mắt. |
| `tn04.t2.l6` | Vụ án mới: tìm mẹ! Ngô ơi, mình đứng yên, nhìn quanh nhé. |
| `tn04.t5.l1` | Cốm ơi, Ngô ơi! Mẹ lo quá. Các con đứng yên rồi nhờ cô thu ngân, làm đúng lắm! |
| `tn04.t5.l2` | Mẹ ơi, con xin lỗi. Con chạy theo Ngô mà chưa nói với mẹ ạ. |
| `tn04.q1.goiY` | Cốm và Ngô đã làm gì? |
| `tn04.q2.goiY` | Ngô hứa học thuộc gì? |
| `tn05.t1.l1` | Chiều chủ nhật, Cốm, Tí và Đậu chơi đuổi bắt trên bãi cỏ Công viên 1. |
| `tn05.t1.l6` | Khoan đã, Tí! Chai này của ai? Vụ án mới đây! |
| `tn05.t3.l1` | Trên đường đi, Tí thấy một bụi cây có những quả đỏ mọng. |
| `tn06.t1.l1` | Giờ ra chơi ở góc sân trường, Nhím lục tung cặp sách. |
| `tn06.t1.l3` | Hôm qua Tí khen bút đẹp. Chắc Tí lấy rồi! |
| `tn06.t1.l5` | Tí cúi đầu, mắt đỏ hoe. |
| `tn06.t1.l6` | Khoan đã, Nhím! Chưa có bằng chứng thì chưa nói bạn lấy được. |
| `tn06.t2.l1` | Lúc nãy, Nhím ngồi vẽ ở ghế đá góc sân này đấy. |
| `tn06.t2.l5` | Tớ ghi vào Sổ Manh Mối: Nhím vẽ ở ghế đá, bằng bút xanh. |
| `tn06.t2.l6` | Vậy mình tìm quanh chỗ Nhím ngồi vẽ trước đã. |
| `tn06.t3.l1` | Nhím vội vàng lật tung mọi thứ. Sách vở rơi lung tung khắp ghế. |
| `tn06.t3.l2` | Nhím ơi, tìm vội càng khó thấy. Mình tìm bình tĩnh, từng chỗ một nhé. |
| `tn06.t3.l4` | Không thấy đâu cả! Chắc chắn Tí giấu rồi! |
| `tn06.t3.l5` | Nhím ơi, lúc vẽ xong, cậu làm gì tiếp? |
| `tn06.t3.c2` | Áo khoác của Nhím đây. |
| `tn06.t4.l1` | Tí ngồi một mình ở góc sân, buồn thiu. |
| `tn06.t4.l2` | Tí ơi, cậu thấy thế nào? |
| `tn06.t4.l4` | Tí ơi, mình cùng tìm sự thật nhé. Đừng buồn quá. |
| `tn06.t4.l6` | Bông nhìn kỹ. Từ túi áo khoác của Nhím, thò ra một đầu bút có ngôi sao xanh! |
| `tn06.t4.l7` | Tìm thấy rồi! Có lẽ Nhím cất bút vào túi áo lúc vội chạy đi. |
| `tn06.t5.l1` | Vào lớp, các bạn đưa Nhím xem túi áo khoác. |
| `tn06.t5.l3` | Tí ơi, tớ xin lỗi. Tớ nói cậu lấy bút khi chưa có bằng chứng. |
| `tn06.t5.l9` | Trang sổ vừa ghi sáng lên, rồi bay vụt về phía nhà Én. |
| `tn06.q1.goiY` | Cốm nói gì với Nhím? |
| `tn06.q2.goiY` | Nhím hứa cất bút vào đâu? |
| `tn07.t1.l1` | Tối thứ Bảy, Khoai ngủ lại nhà Cốm. Hai bạn trải nệm ở Phòng Gối Ôm. |
| `tn07.t1.l6` | Một đám mây tím nhỏ phồng lên trên đầu Khoai. Đó là Mây Sợ. |
| `tn07.t1.l7` | Khoai ơi, có tụi tớ ở đây mà. |
| `tn07.t2.l7` | Mây Sợ vẫn phồng to, run run trên đầu Khoai. |
| `tn07.t3.l4` | Bác biết cháu đang sợ. Ai cũng có lúc sợ tối, Khoai ạ. |
| `tn07.t3.l6` | Khoai nắm chặt tay Ba Cốm. Cốm đứng sát bên. |
| `tn07.t4.l2` | Trên ghế có chiếc chăn trắng Khoai vắt lên lúc tối. |
| `tn08.t1.l1` | Chiều nay Cốm và Én đi học bơi. Tối về, mẹ phơi đồ bơi trong Phòng Cốm. |
| `tn08.t4.l1` | Hai bạn tập nói. Én nói to. Cốm nói nhỏ xíu. |
| `tn08.t5.l5` | Trang sổ sáng lên, rồi bay vụt về phía Trang trại Na. |
| `tn09.t1.l1` | Sáng Chủ nhật, Cốm sang trang trại Na nhặt trứng gà cùng Na và em Ngô. |
| `tn09.t1.l3` | Ngô giỏi quá! Quả trứng to thật đấy. |
| `tn09.t1.l4` | Hoan hô Ngô! |
| `tn09.t1.l6` | Na quay lưng đi. Một đám mây xanh lá phồng lên trên đầu bạn. Đó là Mây Ghen. |
| `tn09.t1.l7` | Ơ, Na sao thế nhỉ? |
| `tn09.t2.l1` | Bông vừa tới. Na ngồi một mình cạnh chuồng gà, má phồng lên. |
| `tn09.t2.l2` | Vụ án mới: vì sao Na giận dỗi? |
| `tn09.t2.l3` | Tớ soi rồi! Giỏ của Na cũng đầy trứng. Na nhặt nhiều lắm. |
| `tn09.t2.l4` | Manh mối chỉ là gợi ý thôi nhé! Phải hỏi Na mới biết. |
| `tn09.t3.l1` | Na ơi, cậu thấy thế nào? |
| `tn09.t3.l2` | Kệ tớ! Ngô lúc nào cũng được khen. |
| `tn09.t3.l3` | Na ơi, cậu thử nói thế này nhé: Tớ thấy… khi… |
| `tn09.t3.l5` | Tớ thấy… buồn, khi mọi người chỉ khen Ngô. |
| `tn09.t4.l1` | Chị Na ơi, chị giận em à? |
| `tn09.t4.l3` | Na ơi, giỏ của cậu đầy trứng. Cậu nhặt nhẹ tay, không quả nào vỡ! |
| `tn09.t4.l5` | Thật à? Chị vui quá, Ngô ạ! |
| `tn09.t5.l1` | Na ôm Ngô thật chặt. Hai chị em cười tít mắt. |
| `tn09.t5.c2` | Chị Na giỏi nhất! |
| `tn09.q1.goiY` | Na đã nói thế nào? |
| `tn09.q2.lc1` | Na nói ra cảm xúc |
| `tn09.q2.lc2` | Na quay lưng đi |
| `tn09.q2.lc3` | Ngô khóc |
| `tn09.q2.goiY` | Mây nhỏ đi lúc Na làm gì? |
| `tn10.t1.l2` | Nhím và Bắp đang chơi chuyền bóng cạnh xích đu. |
| `tn10.t1.l5` | Bọn tớ đủ người rồi. Tí ra chỗ khác đi! |
| `tn10.t1.l6` | Hai bạn cười ha ha. Tí đứng lặng một mình, cúi đầu. |
| `tn10.t1.l7` | Cốm ơi, Tí trông buồn quá. |
| `tn10.t2.l1` | Cốm và Mây chạy lại chỗ Tí. |
| `tn10.t2.l2` | Tớ soi rồi! Trên kính của Tí có mấy giọt nước nhỏ. |
| `tn10.t2.l4` | Tí ơi, cậu thấy thế nào? |
| `tn10.t3.l1` | Nhím chạy tới, đẩy đẩy cặp kính tưởng tượng, nhại dáng Tí. |
| `tn10.t3.l3` | Tí ơi, cậu nói thật rõ: Dừng lại. Rồi mình đi chỗ khác. |
| `tn10.t3.l4` | Nhím, dừng lại. Tớ không thích bị trêu như thế. |
| `tn10.t4.l1` | Cốm ơi, sang chơi với bọn tớ đi. Đừng chơi với Tí! |
| `tn10.t4.l2` | Cốm thích chơi bóng lắm. Nhưng Cốm nhìn sang Tí. |
| `tn10.t4.l5` | Cốm và Tí tới ghế đá. Ba gấp báo lại, chăm chú nghe. |
| `tn10.t4.l7` | Bắp này, cháu thử nghĩ xem: bị bỏ ra ngoài, Tí thấy thế nào? |
| `tn10.t5.l1` | Nhím và Bắp đi tới chỗ Tí. |
| `tn10.q1.goiY` | Tí đã nói gì? |
| `tn12.t1.l1` | Chiều thứ Bảy, Cốm và Mây đọc truyện ở Nhà sách lớn. |
| `tn12.t1.l2` | Nhím mượn cuốn Cá Heo Nhỏ của tớ từ tuần trước. |
| `tn12.t1.l3` | Nhím hứa thứ Năm trả. Hôm nay thứ Bảy rồi mà chưa thấy đâu. |
| `tn12.t1.l4` | Vừa lúc đó, Nhím bước vào, tay cầm một cuốn truyện mới. |
| `tn12.t2.l2` | Tớ soi rồi! Trong truyện mới của Nhím có một cái kẹp sách hình cá heo. |
| `tn12.t2.l4` | Manh mối chỉ là gợi ý thôi nhé! Mình hỏi Nhím đã. |
| `tn12.t2.l5` | Nhím ơi, kẹp sách này ở đâu ra thế? |
| `tn12.t2.l7` | Thì ra Nhím không giữ luôn. Nhím quên mất lời hứa! |
| `tn12.t3.l5` | Mây, tớ xin lỗi vì đã quên lời hứa. |
| `tn12.t3.l7` | Mây cúi đầu. Mây đã chờ lâu lắm rồi. |
| `tn12.t4.l3` | Ba bạn sang phòng Nhím, ngay cạnh Nhà sách lớn. |
| `tn12.t4.l4` | Cuốn Cá Heo Nhỏ nằm dưới chồng đồ chơi trên bàn của Nhím. |
| `tn12.t5.l1` | Về lại Nhà sách lớn, Nhím trả cuốn Cá Heo Nhỏ, kèm cả kẹp sách. |
| `tn12.t5.l7` | Trang sổ sáng lên, rồi bay khẽ sang phòng khách nhà Én. |
| `tn12.q1.goiY` | Nhím đã làm gì? |
| `tn12.q2.goiY` | Nhím dán gì lên cặp? |
| `tn13.t1.l1` | Sáng thứ Bảy, Cốm sang nhà Én chơi. Ở Phòng khách, Én và Khoai đang xếp một tháp khối thật cao. |
| `tn13.t1.l3` | Én đặt khối cuối cùng lên đỉnh. Tháp lắc lư… rồi đổ ụp xuống thảm. |
| `tn13.t1.l4` | Tại Én đấy! Cậu xếp cao quá! |
| `tn13.t1.l5` | Không phải! Tại Khoai chạm vào tháp! |
| `tn13.t2.l1` | Bông chạy vào, tay cầm Sổ Manh Mối. |
| `tn13.t2.l3` | Én ơi, cậu thấy thế nào? |
| `tn13.t2.l5` | Khoai định nói chen vào. Cốm khẽ giơ tay: chờ Én nói xong đã. |
| `tn13.t2.l6` | Én muốn tháp thật cao, đúng không? |
| `tn13.t3.l1` | Khoai ơi, còn cậu thấy thế nào? |
| `tn13.t3.l2` | Tớ cũng buồn. Tớ bảo đặt khối to ở dưới cho chắc, mà Én không nghe. |
| `tn13.t3.l3` | Khoai muốn tháp thật chắc, đúng không? |
| `tn13.t4.l1` | Vậy là Khoai đúng, tớ sai à? Thôi, tớ không chơi nữa! |
| `tn13.t4.l2` | Én khoanh tay, quay mặt đi. Khoai cũng cúi mặt, im lặng. |
| `tn13.t4.l4` | Én muốn tháp cao. Khoai muốn tháp chắc. Mình làm tháp vừa cao vừa chắc nhé? |
| `tn13.t4.l5` | Ừ nhỉ… Khoai ơi, tớ xin lỗi vì đã không nghe cậu. |
| `tn13.t5.l1` | Khoai đặt những khối to ở dưới. Én xếp những khối nhỏ lên trên. |
| `tn13.t5.l2` | Tháp mới cao gần bằng Én mà vẫn đứng thật vững. |
| `tn13.q2.goiY` | Bông hay hỏi gì? |
| `tn14.t1.l1` | Chiều Chủ nhật, Phòng nhạc nhà Én có Buổi Kể Chuyện. Mỗi bạn kể một điều mình biết. |
| `tn14.t1.l2` | Sắp đến lượt Nếp kể cách làm bánh cupcake rồi! |
| `tn14.t1.l3` | Nhưng chỗ của Nếp cạnh micro trống trơn. |
| `tn14.t1.l4` | Nếp đâu rồi nhỉ? Lúc nãy bạn ấy còn ở đây mà. |
| `tn14.t1.c1` | Micro đang chờ Nếp. |
| `tn14.t2.l1` | Trong Bếp, Nếp ngồi thu lu ở góc tủ, ôm chặt ba tấm thẻ hình. |
| `tn14.t2.l2` | Nếp ơi, cậu thấy thế nào? |
| `tn14.t3.l3` | Nếp tập một lần với Cốm, một lần với Bông, rồi một lần với Sao Ước. |
| `tn14.t3.l5` | Nếp hít vào, thở ra. Tay bớt run rồi. |
| `tn14.t4.l1` | Nếp đứng cạnh micro. Cốm, Bông và các bạn ngồi nghe, chăm chú. |
| `tn14.t4.l3` | Bỗng Nếp đứng im. Nếp quên mất bước tiếp theo. |
| `tn14.t4.l4` | Ôi, Nếp quên rồi! Làm sao bây giờ? |
| `tn14.t4.l5` | Nếp hít vào thật chậm, rồi nhìn tấm thẻ hình thứ hai. |
| `tn14.t4.l7` | Không ai cười cả. Các bạn còn gật đầu cổ vũ Nếp. |
| `tn14.t4.c3` | Cố lên, Nếp! |
| `tn14.t5.l7` | Trang sổ sáng lên, rồi bay vụt về phía Nhà Bông. |
| `tn14.t5.c3` | Nếp can đảm ghê! |
| `tn14.q1.goiY` | Nếp tập với ai? |
| `tn14.q2.goiY` | Nếp đã làm gì? |
| `tn15.t1.l1` | Chiều thứ Tư, Bông mời Cốm và Én sang Nhà Bông chơi. |
| `tn15.t1.l3` | Bông bấm nút hình nốt nhạc. Thang máy đi lên êm êm. |
| `tn15.t2.l2` | Manh mối chỉ là gợi ý thôi nhé! Bông ơi, đúng nút này không? |
| `tn15.t2.l4` | Bông bấm nút chuông. Reng reng! Đèn nhỏ cạnh loa sáng lên. |
| `tn15.t3.l3` | Én ơi, cậu thấy thế nào? |
| `tn15.t4.l5` | Én gật đầu. Ba bạn lại đứng yên, kiên nhẫn chờ. |
| `tn16.t1.l1` | Trưa thứ Bảy, Cốm và Tí đến Quán mì Bác Tanaka. |
| `tn16.t2.l3` | Không đâu, Tí. Khói, lửa là việc của người lớn. Mình không tự dập. |
| `tn16.t3.l6` | Tí ơi, cậu thấy thế nào? |
| `tn16.t4.l3` | Đừng, Tí! Đã ra ngoài rồi thì không quay vào lấy đồ. |
| `tn17.t1.l1` | Chiều Chủ nhật, Cốm, Tí và Bắp thả thuyền giấy ở Hồ sao ước. |
| `tn17.t3.l1` | Cậu nhát thế! Tí, cậu đi với tớ chứ? |
| `tn17.t3.l3` | Nói không với chỗ nguy hiểm là dũng cảm đấy, Tí. |
| `tn17.t3.l5` | Cốm và Tí lùi lại, đứng trên bãi cỏ, xa mép hồ. |
| `tn17.t3.l6` | Bắp ơi, để tớ gọi Ba tớ. Ba sẽ giúp mình. |
| `tn17.t4.l2` | Đừng, Bắp! Không bao giờ xuống nước một mình. |
| `tn17.t4.l4` | Tí chạy tới ghế đá. Ba Cốm đứng dậy, đi nhanh ra bờ hồ. |
| `tn17.t4.l5` | Bắp ơi, đứng yên trên bờ nhé! Bác đến rồi đây. |
| `tn17.t4.l6` | Bắp dừng lại ngay trên bãi cỏ, rồi thở phào. |
| `tn18.t1.l1` | Một sáng sớm, Cốm và Bông đi thuyền tới bến Đảo Khởi Đầu. |
| `tn18.t2.l3` | Một cơn gió thổi qua. Tờ giấy gói bánh của Bông bay khỏi tay. |
| `tn18.t2.l5` | Bông nhặt tờ giấy, cầm trong tay, đi tìm thùng rác. |
| `tn18.t2.l7` | Bông mở nắp, bỏ giấy vào thùng, rồi đậy nắp lại. |
| `tn18.q1.lc2` | Bông |
| `tn19.t1.l2` | Ơ, kia là Tí! Sao cậu ấy ngồi một mình cạnh tảng đá? |
| `tn19.t1.l3` | Tí ngồi bó gối, mặt buồn thiu. |
| `tn19.t1.l5` | Tí ơi, cậu có chuyện gì buồn à? |
| `tn19.t2.l1` | Tí thở dài, rút tờ giấy ra khỏi tảng đá. |
| `tn19.t4.l1` | Các bạn tới hiên nhà Tí. Tí đứng lại trước cửa. |
| `tn19.t4.l7` | Tí cầm bài kiểm tra, hít một hơi thật sâu, rồi đi vào nhà. |
| `tn19.t5.l1` | Một lúc sau, Tí chạy ra, mắt sáng lấp lánh. |
| `tn19.t5.l7` | Trang sổ sáng lên, rồi bay về phía Đảo Trò Chơi nhà Bông. |
| `tn19.q1.goiY` | Tí đã kể với ai? |
| `tn20.t1.l1` | Sáng Chủ nhật, Cốm sang Đảo Trò Chơi nhà Bông chơi. |
| `tn20.t3.l6` | Bông lật đồng hồ cát. Dẻo em lên xe khủng long, chạy vòng vòng. |
| `tn20.t4.l6` | Dẻo em tự xuống xe, đưa xe cho anh. Bông lật đồng hồ cát lần nữa. |
| `tn20.t5.l7` | Trang sổ sáng lên, rồi bay về phía Khu tốc độ nhà Én. |
| `tn20.q1.goiY` | Bông mang gì ra? |
| `tn21.t1.l1` | Chiều thứ Bảy, Cốm và Nhím mang xe đua đồ chơi tới Khu tốc độ. |
| `tn21.t1.l2` | Gần cọc tiêu, Đậu đang chơi một mình. Đậu mới đến Khu tốc độ. |
| `tn21.t1.l3` | Cốm này, nghe nói Đậu chơi xấu. Đua là đẩy xe bạn khác! |
| `tn21.t2.l6` | Mình ra làm quen Đậu đi. Tự gặp mới biết bạn thế nào. |
| `tn21.t3.l1` | Chào Đậu! Tớ là Cốm, đây là Nhím. Bọn tớ chơi cùng được không? |
| `tn21.t3.l3` | Ba bạn cho xe chạy trên đường đua. Đậu chỉ các bạn cách lấy đà. |
| `tn21.t3.l4` | Ơ, Đậu đua giỏi mà vui tính ghê. |
| `tn21.t3.l5` | Bỗng xe của Nhím lật nghiêng, kẹt ở khúc cua. |
| `tn21.t3.l6` | Đậu chạy tới, khẽ đẩy xe của Nhím về lại đường đua. |
| `tn21.t3.c3` | Đậu vui tính ghê. |
| `tn21.t4.l1` | Manh mối đây! Đậu đẩy xe là để giúp bạn. |
| `tn21.t4.l2` | Có lẽ bạn kia đứng xa, thấy Đậu đẩy xe nên tưởng là chơi xấu. |
| `tn21.t4.l3` | Ôi… tớ suýt nữa rủ cả nhóm không chơi với Đậu. |
| `tn21.t4.l5` | Đậu ơi, tớ xin lỗi. Tớ đã tin lời nghe nói về cậu. |
| `tn21.t5.l7` | Rồi trang sổ bay về phía Bếp nhà Én. |
| `tn21.q2.goiY` | Cốm chào Đậu thế nào? |
| `tn22.t1.l1` | Sáng Chủ nhật, Nhím mang robot đồ chơi sang bếp nhà Cốm. |
| `tn22.t2.l4` | Nhím cầm dây sạc, chạy tới ổ điện cạnh bồn rửa. |
| `tn22.t2.l5` | Ối! Tớ soi thấy tay Nhím còn ướt nhẹp! |
| `tn22.t2.l6` | Dừng lại, Nhím! Tay ướt không được chạm vào ổ điện. |
| `tn22.t3.l5` | Nhím lấy khăn lau khô hai tay. |
| `tn22.t4.l1` | Mẹ cắm sạc cho robot. Nhím thấy một ổ điện trống sát chân tường. |
| `tn22.t5.l7` | Rồi trang sổ bay về phía Vườn Cún nhà Bông. |
| `tn23.t1.l1` | Chiều thứ Tư, Cốm sang Vườn Cún nhà Bông chơi. |
| `tn23.t1.l2` | Trên ghế dài dây leo hồng, Mây ngồi một mình, cúi đầu. |
| `tn23.t1.l3` | Một đám mây nhỏ màu xanh bay lơ lửng trên đầu Mây. |
| `tn23.t1.l5` | Vì sao Mây lại buồn thế nhỉ? |
| `tn23.t1.l6` | Vụ án mới: điều gì làm Mây buồn? |
| `tn23.t1.c3` | Mây cúi đầu buồn. |
| `tn23.t2.l1` | Tớ soi rồi! Mây đang ôm một quả bóng nhỏ in dấu chân cún. |
| `tn23.t2.l3` | Mây ơi, tớ ngồi cạnh cậu được không? |
| `tn23.t3.l4` | Cốm ngồi yên, nhìn Mây và lắng nghe. |
| `tn23.t4.l1` | Bỗng Mây bật khóc. |
| `tn23.t4.l7` | Cốm ôm Mây thật nhẹ. Mít nép vào bên cạnh. |
| `tn23.q1.goiY` | Mít nói gì? |
| `tn23.q2.goiY` | Cốm hỏi Mây gì? |
| `tn24.t1.l1` | Sáng thứ Bảy, Cốm sang Đảo Nghỉ Ngơi rủ Nhím ra chơi bóng. |
| `tn24.t1.l2` | Nhím nằm trên nệm, mắt dán vào máy chơi game cầm tay. |
| `tn24.t1.l3` | Nhím ơi, ra bãi cỏ chơi bóng với tớ đi! |
| `tn24.t1.l5` | Hì hì… Nhím chơi từ sáng sớm rồi đấy. |
| `tn24.t1.l6` | Có quái vật nào giữ Nhím trong màn hình à? |
| `tn24.t2.l1` | Tớ soi rồi! Nhím dụi mắt, ngáp liền ba cái. |
| `tn24.t2.l2` | Manh mối chỉ là gợi ý thôi nhé! Hỏi Nhím xem nào. |
| `tn24.t2.l3` | Nhím, cậu buồn ngủ à? |
| `tn24.t2.l6` | Chơi máy sát giờ đi ngủ thì khó ngủ đấy, Nhím. |
| `tn24.t3.l4` | Quả bóng của Cốm lăn tới chân Nhím. Nhím chẳng nhìn thấy. |
| `tn24.t3.l5` | Nhím không thấy bọn mình luôn kìa. |
| `tn24.t3.l6` | Hì hì… Cả buổi sáng Nhím chưa đứng dậy lần nào. |
| `tn24.t4.l1` | Nhím ơi, mắt cậu mỏi rồi. Mình nghỉ máy nhé. |
| `tn24.t4.l3` | Nhím nói to, rồi im lặng. Nhím lại dụi mắt. |
| `tn24.t5.l2` | Nhím tắt máy, đặt lên kệ sách cạnh đèn vàng. |
| `tn24.t5.l7` | Rồi trang sổ bay về phía Phố Đảo Đồng Hồ. |
| `tn24.q2.goiY` | Vì sao Nhím khó ngủ? |
| `tn25.t1.l1` | Sáng thứ Hai, Ba dắt Cốm, Mây và Tí đi học trên vỉa hè Phố Đảo Đồng Hồ. |
| `tn25.t1.l4` | Tí, cháu đứng lại trên vỉa hè chờ cả nhóm nhé. |
| `tn25.t1.l5` | Đường đông xe lắm, Tí ơi. |
| `tn25.t4.l3` | Tí ơi, nắm tay tớ. Mình chờ đèn xanh đã. |
| `tn25.t4.l5` | Tí thở ra một hơi, rồi đứng yên chờ. |
| `tn25.q2.goiY` | Tí chờ đến khi nào? |
| `tn26.t1.l1` | Chiều thứ Ba, Mẹ đưa Cốm và Nếp sang Đảo Ngon Miệng làm bánh với Kem. |
| `tn26.t1.l2` | Mình làm bánh cupcake tặng Bông. Suỵt, bí mật bất ngờ nhé! |
| `tn26.t1.l3` | Hay quá! Bông sẽ vui lắm đây. |
| `tn26.t1.l4` | Ai cũng xúm vào trang trí bánh. Riêng Nếp ngồi im một góc. |
| `tn26.t1.l5` | Nếp thích làm bánh nhất mà. Sao hôm nay lạ thế? |
| `tn26.t1.l7` | Vụ án mới: vì sao Nếp ngồi im? |
| `tn26.t2.l1` | Tớ soi rồi! Nếp ôm bụng, thỉnh thoảng lại nhăn mặt. |
| `tn26.t2.l2` | Manh mối chỉ là gợi ý thôi nhé! Hỏi Nếp xem nào. |
| `tn26.t2.l3` | Nếp, cậu thấy thế nào? |
| `tn26.t2.c1` | Nếp ôm bụng! |
| `tn26.t3.l1` | Bánh tặng Bông là bí mật vui. Mai tặng xong, ai cũng cười. |
| `tn26.t3.l2` | Kem phủ khăn lên khay bánh, giữ bất ngờ cho Bông. |
| `tn26.t3.l4` | Nếp đau bụng từ sáng. Đây không phải bí mật vui. |
| `tn26.t4.l1` | Mẹ ơi, Nếp đau bụng từ sáng mà không dám nói ạ. |
| `tn26.t4.l3` | Mẹ ngồi xuống cạnh Nếp, nói thật nhẹ nhàng. |
| `tn26.t5.l1` | Mẹ cho Nếp ngồi nghỉ chỗ mát, rồi gọi điện cho mẹ Nếp. |
| `tn26.t5.l4` | Còn bí mật bánh tặng Bông, mình vẫn giữ nhé! |
| `tn26.t5.l7` | Rồi trang sổ bay về phía Phòng thủ công nhà Én. |
| `tn26.t5.c1` | Mai tặng Bông nhé! |
| `tn26.q1.goiY` | Kem giữ bí mật gì? |
| `tn26.ket` | Sổ Thám Tử có thêm: Vụ án Bí Mật Của Nếp! |
| `tn27.t1.l1` | Sáng Chủ nhật, Nếp đã khoẻ, sang Phòng thủ công nhà Én chơi cùng các bạn. |
| `tn27.t1.l2` | Khoai gấp xong một chiếc thuyền giấy nhỏ, có ngôi sao vàng ở mạn. |
| `tn27.t1.l5` | Khoai đặt thuyền xuống, cúi đầu, không gấp nữa. |
| `tn27.t1.l6` | Khoai buồn rồi. Chuyện gì vừa xảy ra thế? |
| `tn27.t1.l7` | Vụ án mới: vì sao Khoai không muốn gấp nữa? |
| `tn27.t1.c3` | Khoai sao thế? |
| `tn27.t2.l3` | Khoai, cậu thấy thế nào? |
| `tn27.t2.l5` | Tớ chỉ muốn thuyền to hơn thôi mà. Tớ không định làm Khoai buồn. |
| `tn27.t2.l6` | À, Nếp muốn góp ý, nhưng nói chưa khéo. |
| `tn27.t3.l1` | Hôm qua tớ vẽ tranh. Khoai khen màu trời của tớ đẹp quá. |
| `tn27.t3.l2` | Rồi Khoai bảo: mình thử vẽ thêm ông mặt trời nhé? Tớ vui, vẽ thêm ngay. |
| `tn27.t3.l5` | Khen cả cố gắng của bạn nữa. Khoai gấp mãi mới xong mà. |
| `tn27.t3.l7` | Cậu nhìn kỹ thuyền xem, Khoai làm tốt điều gì? |
| `tn27.t3.c1` | Khoai khen tranh tớ! |
| `tn27.t4.l1` | Nếp ngượng đỏ mặt, đứng im một lúc. |
| `tn27.t4.l2` | Khoai ơi, tớ xin lỗi. Lúc nãy tớ nói làm cậu buồn. |
| `tn27.t4.l4` | Thật hả? Cảm ơn Nếp nhé. |
| `tn27.t4.l5` | Khoai ngẩng lên, mỉm cười, cầm thuyền lên. |
| `tn27.t4.l7` | Giờ Nếp góp ý nhẹ nhàng được rồi đấy. |
| `tn27.t4.c2` | Cảm ơn Nếp! |
| `tn27.t5.l7` | Rồi trang sổ bay về phía Cổng Trường học của Tí. |
| `tn27.q1.goiY` | Nếp khen nếp gấp thế nào? |
| `tn27.q2.goiY` | Khoai góp ý tranh Én thế nào? |
| `tn28.t1.l1` | Chiều thứ Sáu tan học, Cốm và Mây đứng ở cổng trường chờ mẹ Cốm. |
| `tn28.q1.goiY` | Cốm và Mây đã làm gì? |
| `tn29.t1.l3` | Bông cắm chiếc vỏ sò hồng lên đỉnh tháp. Lâu đài đẹp quá! |
| `tn29.t1.l5` | Bắp giậm chân. Mây lùi lại, run run. Bông mếu máo. |
| `tn29.t3.l3` | Bắp hít vào, thở ra, đếm một, hai… đến mười. Mây Giận nhỏ dần. |
| `tn29.t3.l5` | Mây ngồi cạnh mẹ Cốm, thở thật chậm. Mây Sợ nhỏ dần. |
| `tn29.t3.l6` | Hai mây nhỏ rồi! Còn Mây Buồn của Bông. |
| `tn29.t4.l1` | Bông khóc. Mây Buồn càng lúc càng to. |
| `tn29.t4.l4` | Cốm và Mây ôm Bông, lắng nghe Bông kể về vỏ sò. Mây Buồn nhỏ dần. |
| `tn29.t4.l6` | Bông reo lên. Cốm cũng muốn có vỏ sò đẹp thế, Mây Ghen bay lên. |
| `tn29.q2.goiY` | Mây đã làm gì? |
| `tn30.t3.l1` | Có lần tớ rủ Tí ra chỗ nước sâu. Giờ tớ biết rồi. |
