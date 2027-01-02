# Kế hoạch làm lại truyện 09: Cốm và Học Viện Thám Tử Nhí

Nguồn: `truyen-cu/09-tham-tu-nhi/` (không sửa chữ gốc). Dựng theo đúng kiến trúc `kho-bau-chu-nghia` (Story Kit v9, Blender `bpy`, 3 khu liền mạch mỗi chương, lời khóa qua `tools/kiem-loi.mjs`).

## 1. Tóm tắt
- **30 chương**, mỗi chương **5 trang** tương ứng 5 cảnh trong một thế giới 3D liền mạch (khu `a`, `b`, `c` cách nhau 11–13 m, nhân vật chạy/bay mượt sang khu mới).
- **1.913 chuỗi lời khóa** (1.055 câu chính, 450 câu khi chạm `loiKhiCham`, 63 câu hỏi kèm 189 lựa chọn + 63 gợi ý + 63 lời khen, 30 câu kết).
- **311 chuỗi có tên nhân vật/địa điểm hãng khác**, đổi theo bảng 11 bạn mới của `kho-bau-chu-nghia` + **4 bạn mới thay nhóm Doozie (Phương án 1: `Doozie → Bông`, `Pixie Pup → Mít`, `Puggie Paws → Xù`, `Cream Pup → Kem`, `Phòng Mèo Gối → Phòng Gối Ôm`)**. Giữ nguyên tính cách, cốt truyện, bài học và đáp án. Riêng chương 1 có đúng 2 chuỗi đổi (`tn01.t2.l1`, `tn01.t2.l7`).
- **Làm xong và soát kỹ chương 1 (`ch01` — Lời Nói Dối Về Bình Nước) làm mẫu** trước khi làm các chương 2–30.
- Không làm lại giọng đọc (chỉ xuất `tts/manifest.json` + `tts/tts-lines.csv` kèm mã gốc `goc`), không làm phần thưởng/nhiệm vụ (để trống `map`, `minigame`, `reward` trong `book-index.json`).

## 2. Nhân vật
- **Nhóm chính có sẵn (3):** `com` (Cốm, 0,82 m — giữ nguyên mẫu cũ), `sao` (Sao Ước, 0,42 m, bay), **`kinhlup` (Đội trưởng Kính Lúp, 0,62 m, bay — mẫu v2 mới nặn bằng Blender `tools/blender/cast_tn.py`)**.
- **Tái sử dụng từ `kho-bau-chu-nghia/nhan-vat/` (15 vai phụ):** `ti`, `may`, `bap`, `nhim`, `en`, `khoai`, `nep`, `dau`, `na`, `ngo`, `lichnho`, `bin`, `ba`, `me`, `tanaka`.
- **Gia đình Dẻo (mẫu gốc, không nặn lại, 2):** `deo` (ch.20), `deoem` (ch.11, 20).
- **Nặn mới bằng `tools/blender/cast_tn_extra.py` (8):** `bong` (0,84 m — 11 chương), `mit` (0,74 m — ch.23), `xu` (0,80 m — ch.24), `kem` (0,78 m — ch.26), `nhanvien` (1,22 m — ch.4), `loa` (1,26 m — ch.15), `cogiao` (1,24 m — ch.28), `nguoila` (1,26 m — ch.28).

| Vai cũ | Bạn mới | Tệp | Chương |
|---|---|---|---|
| Nobita | Tí | `ti.glb` | 1 2 5 6 10 16 17 19 25 30 |
| Shizuka | Mây | `may.glb` | 1 6 10 12 23 25 28 29 30 |
| Jaian | Bắp | `bap.glb` | 2 10 17 29 30 |
| Suneo | Nhím | `nhim.glb` | 6 10 12 21 22 24 |
| Doraemon | Lịch Nhỏ | `lichnho.glb` | 1 30 |
| Gabby | Én | `en.glb` | 8 13 15 27 30 |
| Pandy | Khoai | `khoai.glb` | 7 13 27 30 |
| Cakey | Nếp | `nep.glb` | 14 26 27 |
| Carlita | Đậu | `dau.glb` | 5 21 |
| Peppa | Na | `na.glb` | 9 |
| George | Ngô | `ngo.glb` | 4 9 |

Tên địa điểm đi theo: `Phố Đảo Doraemon` → `Phố Đảo Đồng Hồ`, `Trường học Nobita` → `Trường học của Tí`, `nhà Gabby` → `nhà Én`, `nhà Nobita` → `nhà Tí`, `phòng Suneo` → `phòng Nhím`.

## 3. Đồ vật dùng chung
- `sothamtu.glb`: Sổ Thám Tử bìa tím viền vàng có huy hiệu kính lúp, hai vệt chữ vàng `viet1`, `viet2` sáng dần khi ghi vụ án.
- `trangbay.glb`: trang sổ phát sáng biết vỗ cánh (`canhT`, `canhP`) bay sang vụ án tiếp theo ở cuối mỗi chương.
- `chim.glb`: đàn chim nhỏ bay xa (lấy lại từ bộ dựng chung).

## 4. Kế hoạch 30 chương

| Ch | Tên | Khu A | Khu B | Khu C | Việc tương tác gợi ý | Lời buộc / an toàn |
|---|---|---|---|---|---|---|
| 1 | Lời Nói Dối Về Bình Nước | Nhà Cốm buổi sáng (`bannha`, cặp, bình nước, tuýp kem) | Sân Trường Học Viện Thám Tử Nhí (gốc cây to, 3 manh mối, gốc cây nhỏ) | Góc ăn uống & bàn học buổi tối nhà Cốm (bình lọc, cốc, khăn, Sổ Thám Tử) | kéo bình nước cài cặp · chạm soi 3 manh mối · vuốt xoa kem dưỡng | không nói da khô do ít uống nước; trang sổ bay về sân bóng chày |
| 2 | Vụ Án Cơn Giận Bùng Nổ | Sân bóng chày, băng ghế, mũ bẹp | Dấu giày to sau hàng rào | Góc hòa giải, Sổ Thám Tử | lần theo 3 dấu giày · chạm mây giận đếm 1–10 · kéo mũ trả Bắp | Mây Giận đỏ cam phồng to rồi nhỏ dần |
| 3 | Vụ Án Chiếc Áo Mưa | Cổng nhà Én, cặp sách | Con đường mưa phùn | Hiên nhà Cốm ấm áp | kéo áo mưa vào cặp · chạm tìm ô/áo mưa · chọn câu hỏi "Vì sao ạ?" | cơn mưa nhẹ, không sấm sét đáng sợ |
| 4 | Lạc Đường Trong Siêu Thị | Lối đi sữa & bóng khủng long | Quầy thu ngân, cô thu ngân | Lối ra gặp Mẹ | chạm đứng yên nhìn quanh · chọn người mặc đồng phục · ghép số điện thoại giả định | không tự chạy ra bãi xe |
| 5 | Vụ Án Chai Nước Lạ | Sân chơi, chai nước không nhãn | Vườn cây có quả đỏ lạ | Bếp nhà Cốm với bình nước lọc | chọn KHÔNG uống · chạm phân loại đồ an toàn · kéo bình nước lọc | nước lạ/quả lạ tuyệt đối không nếm |
| 6 | Chiếc Bút Mất Tích | Bàn vẽ trong lớp | Tờ tranh vẽ dở & chấm mực xanh | Góc xin lỗi dưới tán cây | kéo đồ tìm bình tĩnh · chạm soi chấm mực xanh · ghép bút trả lại | không vội đổ lỗi cho bạn |
| 7 | Bóng Ma Trong Phòng Tối | Phòng ngủ tắt đèn mờ | Góc ghế chất đồ tạo bóng | Bật đèn ngủ nhỏ ấm áp | chạm bật đèn cùng Ba · kéo áo/ghế để soi bóng thật · chọn cách hết sợ | không hù dọa, ánh sáng dịu ấm |
| 8 | Quy Tắc Đồ Bơi An Toàn | Phòng Cốm, đồ bơi phơi gọn | Bảng minh họa đồ bơi lịch sự | Phòng khách kể Ba Mẹ | kéo đồ bơi che vùng riêng tư · chọn câu "Không!" · chạm người lớn tin cậy | nhẹ nhàng, chuẩn mực, an toàn |
| 9 | Cơn Bão Ghen Tị | Bãi cỏ nhặt trứng gỗ/màu | Góc Mây Ghen tím | Băng ghế hai chị em Na & Ngô | chạm tìm quả trứng · chạm làm dịu Mây Ghen · chọn lời nói thật cảm xúc | không giận dỗi, nói ra điều mình mong |
| 10 | Bị Trêu Chọc Ở Sân Chơi | Sân chơi cầu trượt Chủ nhật | Băng ghế chỗ Tí buồn | Góc gặp Ba & chơi chung | chạm bóng lời trêu · chọn câu "Dừng lại" · xếp lượt chơi công bằng | không đánh trả, kể với người lớn |
| 11 | Quái Vật Trì Hoãn | Góc đọc Nhà sách nhỏ | Bàn xếp hình & bài tập | Góc nộp bài hoàn thành | kéo chia bài thành 4 việc nhỏ · hoàn thành từng ô · mở truyện chơi | xong việc rồi mới chơi |
| 12 | Lời Hứa Bị Bỏ Quên | Góc đọc Nhà sách lớn | Kẹp sách cá heo | Phòng Nhím cạnh nhà sách | tìm kẹp sách cá heo · kéo sách trả bạn · chọn lời xin lỗi giữ hứa | giữ đúng lời hứa |
| 13 | Khi Bạn Bè Cãi Nhau | Phòng khách nhà Én, tháp gỗ đổ | Góc lắng nghe từng bạn | Bàn xếp tháp mới vững chắc | chạm từng bạn để nghe · chọn cách kết hợp ý · kéo xếp lại tháp | không thiên vị |
| 14 | Nỗi Sợ Thuyết Trình | Phòng nhạc nhà Én | Bếp nhà Nếp, 3 thẻ hình | Sân khấu nhỏ kể chuyện | kéo 3 thẻ đúng thứ tự · chạm tập thở đều · cổ vũ Nếp kể | bình tĩnh khi quên câu |
| 15 | Chiếc Thang Máy Đột Ngột Dừng | Sảnh thang máy mở | Bên trong thang máy sáng dịu | Cửa mở an toàn gặp chú trực | chạm nút chuông vàng · nói vào loa · chọn KHÔNG cạy cửa/nhảy | không tối đen hay gây hoảng sợ |
| 16 | Khói Bốc Lên Từ Bếp | Quán mì Bác Tanaka | Vỉa hè an toàn bên ngoài | Góc chờ chú cứu hỏa | chọn KHÔNG tự dập lửa · dẫn ra vỉa hè · chọn bỏ lại truyện tranh | không chạm lửa, người lớn gọi 114 |
| 17 | Lời Mời Rủ Rê Nguy Hiểm | Bờ hồ thả thuyền giấy | Biển báo nước sâu | Bàn Ba gấp thuyền giấy mới | chọn "Không" dũng cảm · gọi người lớn · gấp/kéo thuyền mới | không xuống nước sâu |
| 18 | Lời Cảm Ơn Thầm Lặng | Bến thuyền sạch bong | Vệt bánh xe nhỏ dẫn tới Bin | Bàn vẽ thiệp cảm ơn | lần theo vệt bánh xe · chạm lau cùng Bin · kéo dán thiệp tặng Bin | trân trọng việc âm thầm |
| 19 | Khi Bé Bị Điểm Kém | Sườn núi chiều, tảng đá | Kính Lúp soi bài kiểm tra | Trước cửa nhà Tí | tìm tờ giấy dưới đá · chạm soi lỗi bài · chọn dũng cảm đưa ba mẹ | học từ lỗi sai |
| 20 | Cuộc Chiến Giành Đồ Chơi | Đảo Trò Chơi, xe đồ chơi | Đồng hồ cát cạnh đường đua | Bàn chơi chung vui vẻ | vuốt lật đồng hồ cát · xếp lượt chơi · chọn chia sẻ đường đua | hết lượt thì đổi |
| 21 | Tin Đồn Thất Thiệt | Khu tốc độ nhà Én | Đường đua nhỏ có xe kẹt | Góc làm quen Đậu | chọn kiểm chứng trước · đẩy giúp xe kẹt · xin lỗi vì tin đồn | không lan truyền lời đồn |
| 22 | Tai Nạn Điện Trong Nhà | Bếp nhà Cốm, robot đứng im | Góc ổ điện sát chân tường | Bàn thử robot chạy lại | chọn KHÔNG chạm ổ điện · gọi Mẹ kiểm tra · Mẹ cắm lại an toàn | điện chỉ do người lớn xử lý |
| 23 | Nỗi Buồn Chia Xa | Vườn Cún chiều vàng | Quả bóng của Bơ & Mây Buồn | Bàn vẽ thiệp tặng bạn | chạm ngồi nghe bạn · chọn lời an ủi · kéo trang trí thiệp | khóc cũng được |
| 24 | Quái Vật Nghiện Màn Hình | Phòng khách Đảo Nghỉ Ngơi | Góc ghế sofa & đồng hồ | Sân bóng ngoài trời | chạm tắt màn hình đúng giờ · đếm cơn ngáp · kéo bóng ra sân chơi | nghỉ mắt, vận động |
| 25 | An Toàn Giao Thông Cổng Trường | Vỉa hè Phố Đảo Đồng Hồ | Vạch trắng & đèn giao thông | Cổng trường an toàn | chọn chờ đèn xanh · chạm vạch trắng · nắm tay Ba sang đường | luôn đi cùng người lớn |
| 26 | Bí Mật Của Bạn Thân | Bếp bánh Đảo Ngon Miệng | Góc ghế cạnh Mẹ | Hiên nghỉ ấm áp | phân loại 2 loại bí mật · chọn kể ngay bí mật đau/nguy hiểm · giữ bí mật vui | bí mật làm bạn buồn/đau thì kể ngay |
| 27 | Học Cách Khen Ngợi | Phòng thủ công nhà Én | Thuyền giấy & bức tranh | Góc triển lãm 2 chiếc thuyền | chạm nếp gấp thẳng · chọn khen trước góp ý sau · gửi lời xin lỗi | nói dịu dàng, cụ thể |
| 28 | Hai Vụ Án Người Lạ | Cổng trường chiều thứ Sáu | Phòng cô giáo | Cửa nhà Cốm có chuông cửa | chọn KHÔNG đi/KHÔNG nhận quà · kể cô giáo · hỏi Ba trước khi mở cửa | người lạ thân thiện vẫn phải hỏi người lớn |
| 29 | Đại Hội Siêu Anh Hùng Cảm Xúc | Bãi cát có lâu đài | 3 đám mây cảm xúc | Bục huy hiệu nhỏ | kéo cách làm dịu đúng 3 mây (Giận/Sợ/Buồn) · chạm cổ vũ bạn | tổng ôn cảm xúc |
| 30 | Lễ Trao Huy Hiệu Thám Tử Vàng | Sân lễ Học Viện Thám Tử Nhí | Bảng 5 lời hứa an toàn | Bục trao huy hiệu & Sổ Thám Tử | chọn đủ 5 lời hứa an toàn · trả lời 5 câu hỏi · trao Huy Hiệu Thám Tử Vàng | tổng kết đủ 30 vụ án |

## 5. Nối giọng và kiểm định
- Mọi câu mang mã gốc `goc` (`tn01.t1.l1`, `tn01.t1.c1`, `tn01.q1.cauHoi`, `tn01.ket`), được khóa trong `loi/khoa-loi.json`.
- `tools/kiem-loi.mjs` so từng ký tự lời mới với bảng khóa; thoát mã 1 nếu lệch chữ, sai vai, thiếu, thừa, lặp hoặc sai thứ tự.
- `tts/manifest.json` và `tts/tts-lines.csv` xuất sẵn từ `tools/tts.mjs`; khi game có mp3 chỉ cần nghe sự kiện `line` (lấy `goc`) hoặc chép vào `tts/audio/chNN/<id>.mp3` rồi chạy `node tts/cap-nhat-tieng.mjs`.
