# Làm một truyện 3D mới từ đầu
Cập nhật 28/12/2026. Người đọc: agent chưa biết gì về dự án, có repo `binok171108/truyen-cloud-agent` (công khai, ai cũng xem được).

**Chưa đọc [AGENTS.md](../AGENTS.md) ở gốc repo thì đọc trước.** Thứ tự bảy bước, bảng bối cảnh, lệnh kiểm `node tools/kiem-chuong.mjs` và những điều cấm nằm ở đó. File này chỉ nói thêm nội dung phải làm; chỗ nào khác nhau về thứ tự hay cách kiểm thì theo `AGENTS.md`.

**Đọc theo thứ tự:** file này → `CHUNG.md` (cùng thư mục: ba cửa bắt buộc, bảng lỗi, máy, đóng gói, GitHub, chia việc) → `BANG-MAU.md` → `THE-GIOI.md` (ba khu nằm ngang, chạy qua lại) → `TRINH-BAY.md` → `MODEL.md` → `LINK-XEM-THU.md` → `MOT-CHUONG.md` trong khung vừa tạo (`GUIDE.md`, `AGENT.md` chỉ để tra). Viết tắt `KBCN`, `VET`, `BEP`, `GAU`, `REPO`, `CC`, `NN` giải thích ở đầu `CHUNG.md`.

Bé đọc 5 đến 8 tuổi, một mình, trên iPhone cầm ngang. Mẫu nhìn theo: `VET` (mới nhất, dùng làm khung), `BEP`, `GAU`.

**Màu và cách trình bày phải giống các truyện đã xong.** Màu tươi mà dịu, không đậm quá: `BANG-MAU.md`. Mục lục, phụ đề, nút, câu đố, ảnh bìa: `TRINH-BAY.md`; khung đã cài sẵn, chỉ đổi tên, ảnh bìa, năm màu trong `trinh-bay.json`.

## 1. Ba cửa và bảng lỗi
Ba cửa bắt buộc cho từng chương ở `CHUNG.md` mục 1: chỉ tải model có trong chương · không đi xuyên tường, nhà, bàn · nhân vật không chồng lên nhau. Chưa qua thì chưa được báo xong. Bảng lỗi đã gặp ở `CHUNG.md` mục 2, đọc trước khi dựng.

## 2. Làm ra cái gì
Một thư mục riêng ở gốc repo, giống `VET/`: `README.md`, `game/<mã>/`, `nguon/`, `thiet-ke-phan-thuong/`. Ba truyện đã làm có 41, 36, 36 chương, mỗi chương bản xem thử trung bình 4 MB trở xuống.

**Xong khi:** đủ chương, mỗi chương qua ba cửa; mỗi chương có `facts/chNN.md` kèm nguồn; phần thưởng đủ ảnh; bản game và bản xem thử mở được mọi chương; đã lên GitHub và so khớp.

## 3. Khi nào hỏi Boss, khi nào làm luôn
Lời Boss, kèm ngày. Lời mới nhất của Boss cho truyện bạn đang làm luôn thắng.

| Ngày | Truyện | Boss dặn |
|---|---|---|
| 20/12 | `GAU` | Duyệt kịch bản và bảng đồ vật trước, rồi mới làm hình |
| 23/12 | `GAU` | "Làm luôn hết 30 chương đi nhé. Ko cần hỏi duyệt nữa." |
| 25/12 | `BEP` | "Làm tiếp truyện này. Cần thiết cho phép chỉnh sửa nội dung lại cho hợp lý nhé. Lên thiết kế phần thưởng và sinh ảnh phần thưởng như truyện phát minh luôn nhé", "xem luôn có bổ sung thêm vài chương ko" |
| 26/12 | `VET` | "Làm tiếp bôn truyện này", rồi "Có thể thêm chương nếu ok nhé" |
| 26/12 | chung | "Có lỗi gì fix luôn ko phải làm xong rồi mới báo có lỗi cần fix hỏi có cần fix ko là ko đc nhé" |

- **Làm luôn, không hỏi:** sửa lỗi; sửa sự thật sai trong bản thiết kế; chọn bối cảnh, trò chơi, đồ vật; thứ tự làm chương. Ghi lại vào `DA-SUA-SO-VOI-THIET-KE.md`.
- **Hỏi trước:** đổi chủ đề hay nhân vật chính Boss đã chọn; dùng nhân vật hãng khác; bất cứ thứ gì tốn tiền hoặc đăng công khai.
- **Chưa rõ, Boss chưa nói:** cả ba truyện trên Boss đều đưa sẵn bản thiết kế. Chưa có lần nào bắt đầu chỉ từ một ý tưởng. Khi đó hãy gửi Boss một lần: bảng chương, dàn nhân vật, một chương mẫu viết đủ lời, 10 phần thưởng. Boss gật thì làm tới hết.

## 4. Từ ý tưởng tới bản thiết kế
Boss đưa sẵn thì đọc và soát. Chưa có thì viết `<mã>-design.md` gồm: tên, mã truyện, điều bé học, câu chuyện xuyên suốt, dàn nhân vật, bảng chương, một chương mẫu đủ lời, các kiểu việc bé làm, 10 phần thưởng.

**Không trùng truyện đang có.** Tra đủ ba nơi:
1. `tham-khao/truyen-dang-co.md` cạnh file này: 10 truyện trong game, từng chương dạy gì. File dài 133 KB, dùng `grep -n "từ khóa"`, đừng đọc cả.
2. `truyen-cu/*/MUC-LUC.md` trên repo.
3. Tên chương ba truyện mới: `grep -hoE '"title": ?"[^"]*"' REPO/*/nguon/book-index.json`.

Chỉ trùng một câu nhắc qua thì được. Trùng bài học chính thì đổi chương. Nếu cả chủ đề đã bị dạy nhiều (vd thời tiết: truyện `visao` đã có vòng tuần hoàn nước, cầu vồng, gió, sấm), hãy nói với Boss trước và đề xuất góc khác, vd nghề dự báo và dụng cụ đo.

Tên và id nhân vật mới cũng không được trùng: tra `KBCN/nhan-vat/NHAN-VAT.md`, `shared/setup.js` của bốn truyện và `tham-khao/danh-sach-com.md` (vd Mây đã là bạn rái cá, game đã có pet Mây Mưa).

**Bảng chương tốt:**
- Mỗi chương một điều lạ, bé kể lại được bằng một câu.
- Có câu chuyện nhỏ chạy qua nhiều chương và chương cuối gom lại (Đại hội kiểm lâm nhí, Đại tiệc khoa học).
- Có thể thêm chương khi có ý hay, chương cuối vẫn là chương tổng kết. `BEP` và `VET` thêm từ 30 lên 36.
- Hai chương kề nhau khác nơi chốn, khác màu, khác trò chơi.

**Soát sự thật trước khi viết lời.** Cần tra được web. Mẫu lời giao việc: `BEP/nguon/facts/BRIEF.md` (bỏ các đường dẫn `/mnt`). Mỗi chương một file `facts/chNN.md`, mẫu `VET/nguon/facts/ch02.md`: Đúng · Cần nói khéo · Sửa so với bản thiết kế · Quan sát thật · Cho mô hình · Hình dáng và nơi sống, mỗi ý kèm nguồn.
- Ý chính có ít nhất một nguồn chắc (bách khoa, bảo tàng, đại học, cơ quan khoa học). Chưa có nguồn thì không nói như sự thật.
- Cẩn thận với "duy nhất", "đầu tiên", "lớn nhất". Bản thiết kế của `VET` phải sửa ở gần như mọi chương, vd chim ruồi chỉ sống ở châu Mỹ chứ không ở Sơn Trà.
- An toàn: lửa, dao, điện, thuốc, nước sâu do người lớn làm, và lời nói rõ điều đó. Không chạm, không cho thú hoang ăn. Không cảnh sợ, không máu me.

## 5. Nhân vật
- Cốm luôn có, dùng Cốm mới mặc hanbok (`MODEL.md`, mục đầu). Thêm một nhân vật mới mở đầu mỗi chương bằng một lời đoán sai vui, tự nhận ra mình sai, không ai chế giễu. Các truyện trước: Gấu Trúc Mơ Màng, Nồi Lốc Cốc, Vẹt Loa Phóng Thanh. Đừng dùng lại họ làm vai chính.
- Thêm một bạn cẩn thận hay hỏi lại "đã nhìn kỹ chưa?".
- Mỗi chương một người lớn giỏi nghề, tên riêng, không trùng giữa các chương.
- Mượn được: các bạn ở `KBCN/nhan-vat/` và người lớn ở ba truyện (`MODEL.md`).
- **Kiểu dáng:** đất nặn mềm, đầu to, mặt có chiều sâu, cùng bộ khớp với Cốm mới (`MODEL.md`). Đặt cạnh Cốm và Vẹt phải thấy cùng một bộ.
- **Không giống nhân vật của hãng nào.** Tự kiểm: nêu tên ba nhân vật nổi tiếng cùng loài, nếu dáng, màu, trang phục nhắc tới ai thì đổi.
- **Không dùng Doozie và các bạn cún của nhà Doozie** trong truyện mới. Ba truyện đã xong có Doozie theo lời Boss, sau đó mới thấy là nhân vật của hãng khác, đang chờ Boss quyết.

## 6. Khung một chương
4 cảnh, mỗi cảnh 5 đến 6 câu, cả chương 21 đến 24 câu. Mỗi câu tối đa 34 chữ, văn nói, đúng chính tả, không ký hiệu mà giọng đọc không đọc được.

| Cảnh | Khu | Chuyện gì |
|---|---|---|
| 1 | a | Chuyện lạ xảy ra. Nhân vật vui đoán sai và viết, vẽ điều sai lên bảng |
| 2 | b | Đi xem tận nơi hoặc làm thử. Bé làm 2 việc |
| 3 | c | Mô hình khổng lồ cho thấy vì sao. Bé làm 2 đến 3 việc trên mô hình. Nhân vật vui tự thấy mình sai |
| 4 | a, ánh sáng khác | Tẩy hình sai, nói lại cho đúng, một thói quen tốt, 2 câu đố, câu cuối hé chương sau |

Ba khu nằm ngang trên một lối đi, các bạn chạy a → b → c rồi về a: `THE-GIOI.md`.

Trò chơi: ít nhất 3 kiểu khác nhau, chưa kể tẩy, chọn, câu đố. Việc bé làm phải giống việc thật (khuấy bơ thì vuốt vòng, soi tim thì kéo kính). Kiểu có sẵn: `spin hold swipe slider drag tap button pick soi tin erase quiz`, cách viết ở `GUIDE.md` và đầu `shared/interact.js`. Truyện khác nhau nên có một trò riêng làm dấu ấn; bảng đoán sai và cách đính chính cũng nên đổi, đừng chép nguyên Bảng Tin của `VET`.

**Ví dụ thật:**

| Chương | Đoán sai | Sự thật | Bé làm gì |
|---|---|---|---|
| `GAU` ch01, que kem | Gấu Bắc Cực mở tiệm làm ra kem que | một cậu bé 11 tuổi để quên ly nước ngoài hiên đêm đông năm 1905 | kéo nhiệt kế xuống, ủ ấm ly rồi rút que, tẩy hình sai |
| `BEP` ch10, bơ | có con bò tí hon trong hũ | giọt béo va nhau, rách áo, dính thành bơ | lắc hũ kem (`swipe`), nhảy đúng nhịp (`hold`), gom giọt béo (`drag`) |
| `VET` ch02, tắc kè hoa | nuốt nhầm hộp màu vẽ | tinh thể dưới da khít lại thì xanh, giãn ra thì vàng cam | kéo cho tinh thể giãn hay khít (`slider`) |

Đọc đủ `VET/nguon/ch02/` (kịch bản, `src/`, `NOTES.md`) một lần trước khi viết chương đầu.

## 7. Bối cảnh không lặp
Trước khi điền kế hoạch, đọc cột nơi chốn của `GAU/nguon/PLAN.md`, `BEP/nguon/PLAN.md`, `VET/nguon/PLAN.md` và `KBCN/nguon/loi/BOI-CANH.md`. Đã dùng nhiều: vườn cà rốt, hiên nhà gỗ, tiệm bánh, bờ biển có dù sọc, phố cổ, đồng lúa mì.

**Điền `loi/BANG-BOI-CANH.json` cho cả truyện trước, chạy `node tools/kiem-chuong.mjs bang` tới khi in `đạt`.** Tô màu lại một khung cảnh cũ vẫn là lặp: máy so hình dáng, bỏ qua màu.

Rồi viết `PLAN.md`, mỗi chương một dòng, theo đúng các cột của `VET/nguon/PLAN.md`: nơi chốn và kiểu cây cỏ, lối đi · khu a · khu b · khu c (mô hình khổng lồ, khung khác nhau mỗi chương) · ánh sáng bốn cảnh · người lớn · đoán sai và sự thật · bé làm gì · hé chương sau. Bỏ phần Xe Tin, thay bằng nơi đội của bạn xuất phát.

## 8. Các bước

| Bước | Làm | Đạt khi |
|---|---|---|
| 1. Thiết kế | Mục 4, 5 | Không trùng, mỗi chương một ý, Boss đã đưa hoặc đã gật |
| 2. Khung | Lệnh dưới | In đúng mã, số chương |
| 3. Sự thật | `facts/chNN.md`, mỗi subagent 4 đến 6 chương | Ý nào cũng có nguồn |
| 4. Kế hoạch | `loi/BANG-BOI-CANH.json`, `PLAN.md`, tên chương ở `tools/meta.mjs` | `kiem-chuong.mjs bang` in `đạt` |
| 5. Nhân vật và đồ chung | Nặn dàn chính, thay phần riêng của `VET` | Đứng cạnh Cốm thấy cùng bộ, thử đủ tư thế |
| 6. Chương 1 mẫu | Một subagent, `MOT-CHUONG.md` | Lệnh kiểm in `ĐẠT`, bạn đã xem tấm ghép và ưng. **Tạo link xem thử ngay** (`LINK-XEM-THU.md`), gửi Boss |
| 7. Các chương còn lại | Mỗi chương một subagent, tối đa 4 cùng lúc. Sau mỗi đợt ghi bài học vào `AGENT.md` | Ba cửa qua từng chương. **Cập nhật đúng link xem thử**: điều phối đăng, subagent không đăng |
| 8. Phần thưởng | Mục 9, chạy song song được | Đủ 10 món, đủ góc ảnh |
| 9. Đóng gói cả bộ | `CHUNG.md` mục 7 | Mọi lệnh 0 lỗi |
| 10. GitHub | `CHUNG.md` mục 8 | So khớp |

**Bước 2, tạo khung:**
```bash
python3 -I CC/tao-truyen-moi.py REPO thoitiet "Trạm Thời Tiết Của Mây Lơ Đãng" 30 /home/user/book
cd /home/user/book && chmod +x tools/*.sh tools/qa/*.sh && tools/cai-may.sh
```
Mã truyện là chữ thường không dấu, chưa truyện nào dùng (lệnh tự chặn mã trùng). Khung đã tự đổi mã, tên, số chương, dòng tải sẵn, và lấy các bản kiểm mới nhất. Lệnh in danh sách file còn phần riêng của `VET`, thay ở bước 5:
- `shared/setup.js`: `FRIENDS` mới chỉ có Cốm. Thêm bạn cố định, model ở `shared/models/cast/v2/<id>.glb`.
- **Bảng Tin** (đồ `gia`, `kinh`, `khan`): `shared/stage.js` luôn dựng nó trong mọi chương, cần điểm `gia` trong `world.py` và hai ảnh `textures/kinh-mo.webp`, `kinh-ro.webp` do `tools/bangtin.py` vẽ. Trò `erase`, `tin` chạy trên bảng này. **Cách chắc nhất: giữ bảng và ba tên đó, nặn lại hình dáng** cho hợp truyện (bản đồ thời tiết, cánh cửa, tủ kính) ở `shared/models/props/{gia,kinh,khan}.glb`. Gỡ hẳn thì phải sửa cả `stage.js`, `choreo.js`, `engine/book-steps.js`.
- `shared/choreo.js`: lệnh `loa`, `xu` và ống nhòm chỉ dành cho Vẹt. Không gọi tới thì để yên.
- Đồ chung `nhom` (ống nhòm khổng lồ), `thiep` (bưu thiếp): đừng gọi, hoặc nặn món riêng thay.
- `GUIDE.md`, `AGENT.md`, `LOOK.md`: khung đã ghi chú ở đầu file. Viết lại phần Cast, "The frame of every chapter", Xe Tin cho đúng truyện mới, vì subagent sẽ làm theo. Phần chuẩn hình và bài học giữ nguyên.
- `README-TICH-HOP.md`: thay bảng phần thưởng.
- Truyện không về con vật: mô hình khổng lồ (giọt nước, đám mây) nặn trong `src/props.py` bằng `claylib.py`, bỏ `src/animals.py`. Xem `BEP/nguon/ch04/src/props.py`.
- Hiệu ứng chung thiếu thì thêm trước khi giao chương. `shared/emitters.js` đã có mưa, tuyết, hơi nước, khói. Chưa có chớp, tiếng sấm, tiếng mưa. Tránh chớp sáng mạnh.

**Một chương:** lệnh dựng và kiểm ở `CHUNG.md` mục 6. Thêm:
```bash
node tools/autodress.mjs NN write     # rải chậu hoa, thú nhỏ vào chỗ trống; xem lại bằng mắt, bỏ cây không hợp nơi chốn
tools/qa/playall.sh NN                # chơi cả chương bằng chạm, hình ở /tmp/play_NN.jpg
```
Xong chương thì viết `chNN/NOTES.md`: đã sửa gì so với thiết kế, số đo, chỗ chưa ưng.

## 9. Phần thưởng (chỉ truyện mới)
10 món (ba truyện trước đều là 4 trang phục và 6 pet, thú cưỡi, vật cưỡi), rải đều các chương, mỗi món gắn với bài học của chương tặng nó. Mẫu: `VET/thiet-ke-phan-thuong/DANH-SACH-PHAN-THUONG.md`.

**Chỉ ba loại:** trang phục trọn bộ · pet · thú cưỡi hoặc vật cưỡi. Lời Boss:
- 24/12: không có phụ kiện lẻ (kính, khăn), không có phòng để trang trí. Xem danh sách đồ đang có, đừng trùng → `tham-khao/danh-sach-com.md` cạnh file này (54 trang phục, 22 pet, 9 thú cưỡi, 7 vật cưỡi), và phần thưởng của `GAU`, `BEP`, `VET`.
- 24/12: pet nào cũng phải có nút hiệu ứng làm một việc đặc biệt, vd Tôm Phồng "Phồng gấp ba".
- 24/12: "model cốm trong game khác trong truyện". Cỡ pet, vật cưỡi theo Cốm trong game (cao khoảng 1,93 m).
- 25/12: "Mấy vây này ko cần lớp trong tốn tam giác ko cần thiết". Trang phục một lớp.
- 26/12: "Trang phục ko tạo [3D], trang phục sau có pipeline may rập riêng". Pet và thú cưỡi cũng dừng ở thiết kế và ảnh, trừ khi Boss bảo dựng.
- 27/12: "Các phần thưởng trang phục truyện mới sau này cứ lấy lần lượt từ kho này. Lưu ý truyện cũ làm lại ko làm phần thưởng do đã có rồi nhé".

**Trang phục, lấy từ kho Nexxi của Boss:**
1. Kho có 157 mẫu, mỗi món ba góc `front side back`, kèm sổ `SO-DA-DUNG.md`. Ở `REPO/tham-khao/kho-trang-phuc-nexxi/`, xem nhanh bằng `xem-nhanh-1.jpg`, `xem-nhanh-2.jpg`.
2. Lấy số nhỏ nhất còn trống ở cột "trọn bộ". Luôn xem sổ, ngày 27/12 số đầu còn trống là 001.
3. Nhìn hình in trên áo. Có nhân vật hay nhãn của hãng khác thì bỏ qua, ghi lý do vào sổ.
4. Sổ trên nhánh main của repo là sổ chính. `git pull` trước khi chọn; chọn xong ghi mã truyện, số chương vào sổ, commit và đẩy ngay, **trước khi làm ảnh**, để hai agent không lấy trùng. Đẩy bị từ chối thì kéo về, xem lại sổ, mẫu đã có người lấy thì chọn số kế tiếp.
5. Dùng nguyên ảnh trong kho. Không vẽ lại, không thêm giày mũ, không mặc lên người Cốm.
6. Món không hợp bài học thì đổi chương nhận, hoặc đặt tên theo nét có thật của bộ đồ (sọc đỏ trắng thành Đầm Cá Hề).

**Pet và thú cưỡi:** nặn bằng Blender cùng kiểu truyện, chụp 10 góc thẳng, nền trơn, cỡ so với Cốm, và bốn bước của nút hiệu ứng. Mẫu bộ ảnh: `VET/thiet-ke-phan-thuong/ch09-pet-vet-loa-phong-thanh/`.

Id trong game để trống, ghi "cần kiểm local".

## 10. Danh sách kiểm cuối
- [ ] Không chương nào trùng bài học chính với 10 truyện cũ và 3 truyện mới.
- [ ] Mỗi chương có `facts/chNN.md` kèm nguồn, lời khớp với nó.
- [ ] `node tools/kiem-chuong.mjs xet` in `NHẬN` đủ số chương. Số đo ghi trong `NOTES.md`.
- [ ] Màu: `mau.py` ra `ok` ở mọi chương. Trình bày: `node tools/qa/trinh-bay.mjs` ra `0 lỗi` cho cả truyện.
- [ ] Link xem thử là một link duy nhất, mở đủ chương, chỉ Boss mở được, đã ghi trong `BAN-GIAO.md`.
- [ ] `nang-chuong`, `sokhop`: 0 lỗi. `booktap`: ALL OK. Bản xem thử không quá 512 file.
- [ ] Hai chương kề nhau nhìn khác hẳn nhau khi đặt hai tấm ghép cạnh nhau.
- [ ] Không còn tên, model, bảng tin của `VET`: `grep -rnE "dongvatla|cunkl|'vet|Vẹt|Động Vật|doozie|Xe Tin" shared tools ch* *.md index.html`, mỗi dòng còn lại phải giải thích được.
- [ ] Không nhân vật, logo, kiểu dáng của hãng nào, kể cả Doozie.
- [ ] 10 phần thưởng đủ ảnh, không trùng, sổ Nexxi đã ghi.
- [ ] `README.md`, `README-TICH-HOP.md`, `DANH-SACH-CHUONG.md`, `DA-SUA-SO-VOI-THIET-KE.md` đúng truyện này.
- [ ] GitHub đã so khớp, chỉ thêm thư mục của truyện mình.
- [ ] Báo cáo nói rõ những gì chưa kiểm được (`CHUNG.md` mục 10).
