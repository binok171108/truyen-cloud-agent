# Kế hoạch làm lại truyện 10: Cốm và Kho Báu Chữ Nghĩa

Bản 1, ngày 26/12/2026. Nguồn: `truyen-cu/10-kho-bau-chu-nghia/` trên repo (commit cd9cad8). Mới là kế hoạch: chưa dựng gì, chưa đẩy gì lên repo, chưa sửa `truyen-cu/`.

## 1. Tóm tắt

- Dựng lại toàn bộ phần hình của 30 chương bằng bộ dựng truyện phát minh: thế giới 3D liền mạch, đồ vật và nhân vật nặn bằng Blender, trò chơi chạm và kéo thật.
- Giữ nguyên từng chữ của 1.846 trong 1.927 chuỗi lời. 81 chuỗi còn lại có tên nhân vật của hãng khác, đề xuất đổi tên (mục 4), trong đó 63 câu có giọng nên phải đọc lại.
- Repo không kèm mã giọng hay tệp tiếng. Cần game xuất một bảng để nối giọng cũ vào đúng câu (mục 3).
- Làm chương 1 làm mẫu trước, Boss ưng rồi mới làm 29 chương sau.

## 2. Truyện cũ đang có gì

| Mục | Số |
|---|---|
| Chương · trang | 30 · mỗi chương 5 trang |
| Câu dẫn và thoại chính | 933 (câu dài nhất 17 chữ, vừa phụ đề của bộ mới) |
| Lời khi bé chạm đồ vật | 352 |
| Lời của trò chơi (mở đầu, khi sai, gợi ý, khi xong) | 252, thuộc 63 trò |
| Câu hỏi cuối chương | 60 câu hỏi, kèm gợi ý, lời khen, 180 lựa chọn; 30 câu kết |
| Trò chơi | ghép chữ 31 · chọn 14 · kéo 11 · xếp thứ tự 4 · chạm đủ số 2 · chà 1 |
| Phần thưởng, bản đồ | phần thưởng đã có trong game, truyện làm lại không thiết kế hay sinh ảnh phần thưởng (Boss 26/12/2026); mã để trống như hai bộ trước |

Khuôn của mọi chương: trang 1 và 2 hạt giống rơi, bạn gặp chuyện · trang 3 bé làm việc chính · trang 4 áp dụng vào đời sống · trang 5 ghép câu thành ngữ, đặt hạt vào Cuốn Sách Cổ, Cây Thành Ngữ thêm một lá, trang sách bay sang chương sau.

Chín truyện cũ còn lại (252 chương cả mười truyện) dùng gần cùng một khuôn dữ liệu, nên công cụ khóa lời và cách nối giọng dùng lại được. Khác: truyện 6 và 7 không có lời chạm và câu kết; truyện 3 và 5 có phim; truyện 4 có nguồn Kinh Thánh từng trang; chỉ truyện 10 ghi sẵn trò chơi. Truyện 3, 5, 8, 9 có nhiều câu gọi tên nhân vật của hãng khác nhất (354, 184, 352, 241 câu chính), riêng truyện 4 không có câu nào.

## 3. Giữ giọng đọc

**Giữ từng ký tự:** chữ, dấu câu, viết hoa, vai nói và thứ tự câu chính. Kể cả chỗ chữ chưa chuẩn (mục 7).

**Chỗ còn thiếu:** dữ liệu cũ không ghi mã câu hay tên tệp mp3. Cần Boss hoặc Claude Code trên máy Boss xuất từ game một bảng CSV: chương, vai, chữ, mã giọng, đường dẫn tệp. Có bảng của 1 chương là biết quy tắc, có đủ 30 chương thì nối tự động hết. Bảng cũng cho biết câu hỏi, gợi ý, lời khen và câu kết có giọng hay không.

**Cách nối:**
1. Mỗi chuỗi có mã vị trí cố định, ví dụ `cn01.t2.l3` (chương 1, trang 2, câu 3), `.c1` lời chạm, `.v1.wrong` lời khi sai. Đã lập xong: `khoa-loi.json`, `khoa-loi.csv` (cột cuối để điền mã giọng của game).
2. Ghép với bảng của game theo chương + vai + chữ. Nhiều câu lặp y chữ (ví dụ "Chữ này chưa đúng. Thử chữ khác!" 31 lần), nên câu trùng ghép thêm theo thứ tự trong chương.
3. Truyện mới báo cho game sự kiện `line` như truyện phát minh, thêm mã giọng cũ. Game tự phát, không cần đọc lại.

**Kiểm tự động:** `cong-cu/kiem-loi.mjs` so từng ký tự lời của truyện mới với bảng khóa, dừng khi sai chữ, sai vai, thiếu, thừa, lặp hay lệch thứ tự. Đã thử: bản đúng 1.927 câu báo 0 lỗi, bản cố ý làm hỏng bị bắt đủ cả 6 kiểu. Bước đóng gói phải chạy qua cổng này.

## 4. Nhân vật

Boss dặn làm đẹp lại hết, dùng model mới của truyện phát minh.

**Dùng được ngay (3):** Cốm, Doozie, Sao Ước, bản v2 trong `shared/models/cast/v2`.

**Vẽ lại đẹp hơn từ nhân vật sẵn có của Cốm's world (5):** Bác Cú (29 chương, giữ khớp bút chì và quyển sách), Ba, Mẹ (6 chương mỗi người), Bác Tanaka (ch.4), Robot Bin (ch.7).

**Chưa từng có model, tạo mới (5):** Bút Lông Thần (30 chương, bay, có mặt và ngòi mực), Bé Mọt Giấy (4 chương), Bà cụ (ch.2), Pixie Pup (ch.26), Puggie Paws (ch.27). Hai bạn cún dựng từ bộ cún của truyện phát minh, dáng và màu riêng.

**Vai không nói, tạo mới:** ếch (1), kiến (6, 18), khỉ con (15), đàn gà con (25), nghé (28), cô tìm ví (24), vài khách mua bánh (14).

**Thay bằng bạn mới của riêng Cốm's world (11):** các vai này đang là nhân vật của hãng khác, nên mình không dựng lại hay làm đẹp chúng. Mỗi vai thành một bạn mới, có tên, dáng và màu riêng. Lời, giọng và tính cách trong truyện giữ nguyên.

| Vai cũ | Bạn mới (đề xuất) | Hình dáng | Chương |
|---|---|---|---|
| Nobita | Tí | sóc nâu hạt dẻ, đuôi xù, yếm xanh lá | 2 3 8 17 21 22 24 29 30 |
| Shizuka | Mây | rái cá lông xanh xám, khăn vàng, đeo sổ vẽ | 4 5 7 8 13 17 21 22 |
| Jaian | Bắp | gấu mật ong to tròn, khăn cổ đỏ gạch | 4 9 16 28 |
| Suneo | Nhím | nhím con, áo gi-lê tím | 4 13 |
| Doraemon | Lịch Nhỏ | quyển lịch bàn biết nói, chân gỗ, hợp chuyện xếp việc theo ngày | 3 |
| Gabby | Én | chim én khéo tay, túi vải đựng giấy gấp | 8 11 20 23 29 30 |
| Pandy | Khoai | chuột đồng má phính, mũ lá | 6 11 20 |
| Cakey | Nếp | thỏ trắng làm bánh, tạp dề hồng đào | 11 14 27 |
| Carlita | Đậu | rùa con mai xanh ngọc, hợp câu "Mình đi chậm thôi" | 9 14 |
| Peppa | Na | vịt con vàng, nơ xanh biển | 10 15 19 25 |
| George | Ngô | em út của Na, vịt con đội nửa vỏ trứng | 6 10 15 25 |

Tên địa điểm đi theo: trang trại của Na, nhà Én, sân trường của Tí, Đảo Đồng Hồ.

**Giá phải trả:** 81 chuỗi có tên cũ, ở 26 chương: 58 câu chính, 5 lời trò chơi và 18 chuỗi câu hỏi. Mười tám chuỗi câu hỏi chỉ đổi chữ nếu game không đọc chúng. Danh sách kèm câu đề xuất: `cau-can-doc-lai.csv`. Mọi câu khác của các vai này không nhắc tên nên giọng cũ dùng tiếp.

**Chưa rõ:** Doozie, Pixie Pup, Puggie Paws có phải tên của riêng game không. Doozie làm theo lời Boss. Nếu hai tên cún là của hãng khác thì đổi thêm.

## 5. Giữ gì, dựng mới gì, dùng lại gì

| Phần | Cách làm |
|---|---|
| Lời, vai, thứ tự, câu hỏi, đáp án | giữ nguyên, có cổng kiểm |
| Cảnh | dựng mới; 5 trang thành 5 cảnh trên một lối đi: khu A trang 1 đến 3, khu B trang 4, khu C trang 5 |
| Chuyển cảnh | nhân vật chạy sang khu mới, máy quay lướt theo; không cắt cảnh |
| Trò chơi | giữ ý và số món như lời cũ nói, làm lại thành kéo, chạm, chà trên đồ thật trong cảnh |
| Bộ dựng | bản phatminh mới nhất: WebGPU cho Safari, `nav.js`, `nav-walk.js`, `crowd.js`, công cụ kiểm |
| Kho dùng lại | nhà, bàn ghế, cây, đèn, thảm, đồ trang trí, thú nhỏ quanh sân, bộ dựng người và cún; đồ rời đúng nghĩa như diều, vở, bút, giỏ thì chỉnh màu rồi dùng |
| Bỏ | Gấu Trúc Mơ Màng, cuốn sổ sai và bước tẩy sổ, vì thuộc riêng truyện phát minh |

**Phần bộ dựng phải thêm:**
1. Mã câu theo `chunghia`, mỗi câu mang mã gốc. Bộ hiện tại ghi cứng `phatminh` ở phần tạo mã và phần tiếng.
2. Chạm đồ vật thì nói (352 lời). Bộ mới chưa có.
3. Bốn lời của trò chơi: mở đầu, khi sai, gợi ý, khi xong. Bộ mới chỉ có lời khi xong.
4. Trò kéo thẻ chữ vào ô trống (1, 2 hoặc 3 ô) và trò xếp thứ tự.
5. Chọn đúng nhiều món ngay trong cảnh 3D. Hiện chỉ chọn bằng nút chữ.
6. Bộ Sách Cổ + Cây Thành Ngữ dùng chung: số lá bằng số chương, cây mọc lên từ trang sách, mỗi chương đặt ở một góc khác.
7. Sau khi ghép câu, bé kéo hạt vào sách, vì lời cũ nói "Giờ kéo hạt vào sách".

## 6. Kế hoạch từng chương

Trò chính đặt sau câu thứ 2 của trang 3. Riêng chương 24, 26, 27, 30 đặt sau câu 1, vì câu 2 đã nói ra đáp án. Chương 28 chọn lời trước câu 1, đặt cỏ sau câu 2. Con số trong cột "Lời buộc" phải đúng y, vì giọng đọc nói ra.

| Ch | Khu A (trang 1 đến 3) | Khu B (trang 4) | Việc chính | Lời buộc cảnh |
|---|---|---|---|---|
| 1 | Phòng Cốm buổi tối, cửa sổ mở, rồi giếng làng cũ có thành rêu | bờ giếng nhìn ra trời rộng | kéo ếch theo thành giếng | gáy sách rách, 30 hạt bay; mây trắng, đàn chim |
| 2 | sân trường, bà cụ bên tảng đá; bàn học góc sân | bậc thềm dưới tán cây | chà sắt | đúng 12 nhát; sắt nhỏ và nhọn dần |
| 3 | hồ sao ước, bờ đá | góc học buổi tối, cặp sách | xếp 3 việc vào 3 ngày | nước chỉ tới mắt cá chân, rồi rút, đá khô |
| 4 | sân quán mì, khúc gỗ và cái cày | bàn tre cạnh quán | chạm 2 trong 4 bong bóng ý kiến | cày dài ra, ngắn lại, méo, rồi thẳng |
| 5 | làng đá Ngũ Hành Sơn, vườn gốm, đường mòn | hiên nhà, kể cho Mẹ | chạm 5 vật | bình vẽ sóng nước, rổ nan tre, sàng đầy |
| 6 | gốc cây lớn, bánh bông lan, tổ kiến | góc phòng bừa đồ chơi | chạm 5 bạn kiến | bánh lăn về phía tổ |
| 7 | giếng đá Đảo Khởi Đầu | nhà Cốm: bữa cơm, rồi Ba chở đi học | kéo 3 món: ly nước, hoa, khăn | đổi buổi ngay trong trang 4 |
| 8 | nhà sách nhỏ, khung toán lớn | bàn gấp thuyền giấy | kéo 2 mảnh vào khung | 3 và 4 quả táo, số 7 hiện |
| 9 | sườn núi sau trường, lò nung | bãi nghỉ, bàn học ngoài trời | hơ 3 thỏi, chọn 1 | 2 thỏi xỉn đen; không ai chạm lửa |
| 10 | giếng làng trang trại, hố nông | bàn hộp bánh | ghép cành với dây, móc gàu | cái hố phải nông, an toàn |
| 11 | phòng thủ công, đèn dầu, lọ mực | sân nhặt rác | chạm 3 trong 5 khung tranh | đọc sách, giúp bạn, nhặt rác, chạy nhảy, nằm dài |
| 12 | bếp có rổ xoài, cây ngoài cửa sổ | mâm cơm | kéo quả xoài to hồng tới Ba | cây trĩu quả thấy được qua cửa sổ |
| 13 | quầy nhà sách lớn | lối đi giữa kệ sách | gõ 2 hộp, chọn hộp chắc | hộp đỏ bóng mẻ góc nhỏ |
| 14 | hai quầy bánh đối diện | giữa quảng trường | chọn câu dịu 3 lượt | khách vắng, rồi đông cả hai quầy |
| 15 | cây to công viên, khỉ, cành táo | sân chơi, hộp đồ chơi | xếp 3 bước | ăn chuối, bỏ vỏ, rồi hái táo |
| 16 | đồng hoa, cây sung | phòng ngủ buổi sáng | chọn 1 trong 3 cách | quả mọc ở thân; Ba giữ thang, bậc thấp |
| 17 | bãi cỏ cuối sân bóng | băng ghế, Bác Cú | chạm 2 chỗ sai trên diều | diều hồng; đuôi dài ra, dây thẳng lại |
| 18 | Đảo Nghỉ Ngơi, chân bàn, chum gạo | bàn học từ mới | kéo 5 hạt gạo | chum đầy dần theo ngày |
| 19 | vườn rau, luống đất trống | bếp nhặt rau với Mẹ | xếp 5 việc | rau lớn, rồi nồi canh bốc khói |
| 20 | Phòng Cốm ban ngày, vali | tủ quần áo | kéo 5 món vào 5 ô | áo gấp trước; nắp đóng êm |
| 21 | sân trường sau mưa, xe quà | cổng trường | kéo 4 món tốt, để lại 1 | xe đồ chơi gãy bánh ở lại |
| 22 | kệ đồ chơi gỗ siêu thị, thảm | bàn dò bài | xếp 6 khối | sai thì lắc rồi nảy về, tháp không đổ |
| 23 | đường đi gần thác Bà Nà, lan can | chòi nghỉ | chạm 2 điều chưa kể | cầu vồng và rêu; đứng sau lan can |
| 24 | phố có ghế đá | tiệm bánh góc phố | chọn 1 trong 3 cách | ví nâu đóng kín; cô chạy tới |
| 25 | hàng rào trang trại, trời sắp tối | sân kho, bóng đèn | chạm 3 lỗ hở | ván tự lắp; gà con ngủ yên |
| 26 | Vườn Cún, cổng gỗ tròn | hiên có giỏ dép cao | kéo khúc gặm | hình xương; đuôi vẫy |
| 27 | quầy bánh Đảo Ngon Miệng, hộp nơ hồng | bàn tiệc nhỏ | chọn 1 trong 3 cách | nơ buộc lại, hộp nằm trên quầy |
| 28 | cầu gỗ qua kênh, bó cỏ | bờ cỏ bên kia | chọn 1 trong 3 lời, rồi kéo cỏ | Nghé đi từng bước qua cầu |
| 29 | sân đá đỉnh núi, 5 bức tranh | mép sân nhìn ra mây | nối 5 cặp | nhắc 5 chương đã đọc |
| 30 | Phòng Cốm đêm cuối, bảng vàng | góc đọc sách với Ba | ghép 3 chữ Trạng Nguyên Nhí | khu C là Hội Thơ đèn lồng đỏ, 30 lá sáng |

## 7. Chỗ lời cũ trói tay

- **Nơi chốn lặp:** lời gọi tên sân trường (2, 21), Phòng Cốm (1, 20, 30), giếng (1, 7, 10), công viên (6, 15), nhà sách (8, 13), trang trại (10, 25), Đảo Ngon Miệng (14, 27), nhà Én (11, 12, 19), núi sau trường (9, 29). Không đổi tên được, nên mỗi lần là một góc, mùa và giờ khác, không dùng lại khung hình.
- **Chỗ chữ chưa chuẩn, để nguyên vì giữ giọng:** "Lá thứ bốn" (ch.4, thường nói "thứ tư"), "thẳng thớn" (ch.4, thường viết "thẳng thớm"), "Cầu gỗ" viết hoa giữa câu (ch.27), "toả" và "lóa" chưa thống nhất kiểu đặt dấu (ch.11, 13).
- **Chuyện hơi vênh:** ch.12 cây xoài Ba trồng lại ở cạnh nhà bạn. Dựng thành hai nhà chung một mảnh vườn là khớp lời.
- **Đếm:** số hạt đã về và còn lại đúng ở cả 29 chương đầu.

## 8. Thứ tự làm

1. Dựng bản riêng của bộ dựng, thêm 7 phần ở mục 5, gắn cổng kiểm lời.
2. Dàn nhân vật chung: ảnh đứng cạnh nhau của 24 vai để Boss xem một lần. Chương 1 cần trước Bác Cú, Bút Lông Thần, Bé Mọt Giấy, ếch.
3. Chương 1 trọn vẹn làm mẫu, gửi link xem thử.
4. Chương 2 đến 30 theo thứ tự, vẫn một link, chương chưa xong thì mờ.
5. Mỗi chương qua đủ: kiểm lời, chụp mọi câu, chơi thử, chống xuyên tường (`walks`, `runs`), chống lồng nhau (`pairs`), xoay trượt (`drive`), bảng màu. Có lỗi thì tự sửa rồi mới báo.
6. Đóng gói, đẩy lên repo, so khớp.

Hai bộ trước, 36 và 41 chương, mỗi bộ mất khoảng nửa ngày tới một ngày. Bộ này có ít chương hơn nhưng nhiều nhân vật mới hơn, nên đoán cũng cỡ đó sau khi Boss duyệt mẫu.

## 9. Trên repo

Thư mục riêng ở gốc repo, ngang hàng hai truyện mới, `truyen-cu/` không đụng tới:

```
kho-bau-chu-nghia/
  README.md
  game/chunghia/      mục lục, 30 chương, book-index.json, tts/
  nguon/              để sửa
  nhan-vat/           model nhân vật mới + NHAN-VAT.md
```

**File model nhân vật:**
- `truyen-cu/nhan-vat/` có 31 GLB cũ, để nguyên. Bản mới nằm ở `kho-bau-chu-nghia/nhan-vat/`, giữ tên tệp `com.glb`, `doozie.glb`, `sao.glb`, `baccu.glb`, `ba.glb`, `me.glb`..., các truyện cũ sau lấy từ đây.
- Cốm và Doozie: tên khớp, vị trí khớp trùng bản cũ, cao gần bằng (0,41 và 0,42 m), đều không có hoạt ảnh sẵn, nên tư thế cũ chạy được.
- Sao Ước bản mới có đủ tên khớp, bản cũ chỉ có một khớp gốc. Thay được.
- Khác cần nhớ: bản cũ tô màu bằng màu đỉnh, bản mới có ảnh màu WebP và nén số nguyên, nên trình đọc GLB phải hỗ trợ `KHR_mesh_quantization` và `EXT_texture_webp`. Game đang dùng bản cũ ở đâu thì thử ở đó trước.
- Hai truyện mới đã dùng Cốm và Doozie v2 trong `nguon/shared/models/cast/v2` (Sao Ước v2 chỉ có ở truyện phát minh). Trong `nguon/models/cast` của mỗi truyện còn Cốm, Doozie và Sao bản kit cũ, phần chương không tải tới. Đây là bản đi kèm kit, đề xuất để yên.

## 10. Rủi ro

- **Chưa có bảng giọng của game:** vẫn dựng được hình, chỉ chưa thử được tiếng. Cần có trước khi gắn vào game.
- **Nhịp giọng:** chưa biết độ dài từng tệp, nên cảnh chờ hết tiếng mới sang câu, không đặt giờ cứng.
- **Chương đông vai** (ch.4 có 7 bạn, chưa kể Bút Lông Thần): giữ mỗi bạn khoảng 7 đến 11 nghìn tam giác và cho người không nói đứng xa.
- **iPhone thật:** máy cloud không thử được, Boss cần mở chương mẫu trên máy.

## 11. Boss quyết

1. **Dàn bạn mới và 81 chuỗi đổi tên.** Đề xuất: đồng ý, đọc lại 63 câu có giọng.
2. **Bảng giọng từ game.** Đề xuất: nhờ Claude Code trên máy Boss xuất CSV như mục 3, cả 30 chương một lần.
3. **Làm chương 1 làm mẫu.** Đề xuất: làm ngay. Chương này chỉ vướng một câu có tên cũ (câu cuối).

Còn lại mình tự chọn như trên, Boss không cần trả lời.
