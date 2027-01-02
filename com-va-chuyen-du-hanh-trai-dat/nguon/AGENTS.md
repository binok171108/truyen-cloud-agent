# Lối vào cho mọi agent (Codex, Gemini, Antigravity, Claude, Cursor…)

Repo này làm truyện 3D tương tác cho game Cốm's world. **Mọi agent đi đúng một đường dưới đây.** Xong nghĩa là lệnh kiểm in `ĐẠT` và ghi biên bản, không phải là tự viết "đã đạt" vào báo cáo.

Boss (02/01/2027): "sao nó đọc xong làm theo kiểu của nó chứng tỏ pipeline ràng buộc chưa ổn". "Nền nó cũng có tình trạng lặp lại nền cho nhiều chương hoặc nó chỉ tô màu lại để thành nền mới còn hình dáng khung cảnh y chang".

`REPO` là thư mục clone repo này. `NN` là số chương hai chữ số. Bộ khung luôn ở `/home/user/book`, công cụ ghi cứng đường dẫn đó.

## Cấm
1. Không tự viết bộ chạy, trang HTML, CSS, khung hình, lệnh kiểm riêng. Trong `chNN/` chỉ viết `chapter-script.js` và các file dựng hình trong `src/`: `world.py`, `props.py`, `pages.py` (truyện mới), `cast.py`, `animals.py` (khi chương có người, con vật riêng).
2. Không tự viết hàm cây, hoa, bụi, đá, hay nặn lại đồ kho đã có. Lấy ở [kho chung](huong-dan/kho/KHO.md).
3. Không chép cảnh của chương khác rồi tô màu lại. Máy so hình dáng khung cảnh, bỏ qua màu.
4. Không sửa công cụ, file khóa, biên bản để được `ĐẠT`. Lệnh kiểm phát hiện và dừng. Lệnh báo oan thì làm theo mục "Khi lệnh kiểm sai".
5. Không ghi "PASS", "đã kiểm" cho lệnh chưa chạy. Máy thiếu Blender hay Chromium thì ghi **CHƯA KIỂM** và dừng ở đó.
6. Không sửa `truyen-cu/`, không sửa truyện của agent khác, không đẩy ép, không dùng nhân vật của hãng khác.
7. **Repo này công khai, ai cũng xem và tải được.** Không đẩy ảnh người thật của gia đình, email, mật khẩu, khóa, mã đăng nhập, file riêng. Lỡ đẩy thì xóa file không đủ vì lịch sử còn giữ: báo chủ repo ngay, đổi khóa đó.

## Bảy bước, không nhảy bước
Bất cứ lúc nào quên mình đang ở đâu: `cd /home/user/book && node tools/kiem-chuong.mjs`. Lệnh in ra việc kế tiếp.

**1. Lấy bản mới, chọn việc.** `git -C REPO pull`. Chuyển truyện trong `truyen-cu/`: đọc [CHUYEN-TRUYEN-CU.md](huong-dan/CHUYEN-TRUYEN-CU.md). Truyện mới: đọc [LAM-TRUYEN-MOI.md](huong-dan/LAM-TRUYEN-MOI.md). Hai file đó nói phải làm nội dung gì, file này nói làm theo thứ tự nào.

**2. Tạo bộ khung bằng lệnh, không chép tay.**
```bash
python3 -I REPO/huong-dan/cong-cu/tao-bo-khung.py REPO 02-le-hoi-viet-nam /home/user/book          # truyện cũ
python3 -I REPO/huong-dan/cong-cu/tao-truyen-moi.py REPO thoitiet "Tên truyện" 30 /home/user/book   # truyện mới
cd /home/user/book && chmod +x tools/*.sh tools/qa/*.sh && tools/cai-may.sh
```
Bằng chứng: có `quy-trinh.json`, và `node tools/kiem-chuong.mjs` in tên truyện.

**3. Điền bảng bối cảnh của CẢ truyện trước khi dựng hình.** File `loi/BANG-BOI-CANH.json` đã có sẵn khung trống: mỗi chương ba khu, mỗi khu một nơi, một kiểu mặt bằng, một vật chủ đạo không chương nào trùng, và từng trò ghi rõ **vật nào đổi, đổi ra sao**. Trở lại nơi cũ chỉ khi lời truyện buộc, phải khai lý do và góc nhìn, bố trí khác gì.
```bash
node tools/kiem-chuong.mjs bang          # phải in: BẢNG BỐI CẢNH: đạt, được dựng hình
```

Truyện mới: xong bảng thì ghi `PLAN.md`, tên chương ở `tools/meta.mjs`, bạn cố định ở `FRIENDS` trong `shared/setup.js` (LAM-TRUYEN-MOI.md mục 7, 8).

**4. Làm một chương mẫu, rồi mới làm các chương sau.** Mở `MOT-CHUONG.md` trong bộ khung và làm theo. Nhìn theo một chương đạt thật:

| | Truyện cũ (lời khóa) | Truyện mới |
|---|---|---|
| Cách kể, trò chơi, máy quay, nặn đồ | `REPO/kho-bau-chu-nghia/nguon/ch02/` | `REPO/doi-cuu-ho-dong-vat-cua-vet-loa-phong-thanh/nguon/ch02/` |
| Dựng cảnh bằng kho chung | `REPO/huong-dan/chuong-mau/world.py`, ảnh `canh.jpg` | như bên |

Chép cách viết, không chép cảnh.
```bash
tools/build.sh NN world props            # dựng thế giới và đồ, không đặt giới hạn thời gian
(cd chNN/src && bpy311 pages.py)         # chỉ truyện mới: hai ảnh của bảng đoán sai
node tools/mkindex.mjs NN
node tools/kiem-chuong.mjs NN giay       # vài giây, chạy sau mỗi lần sửa
```

**5. Kiểm trọn chương.**
```bash
node tools/kiem-chuong.mjs NN            # mở chương thật: chụp mọi câu, chơi thử, đường đi, chồng nhau, màu, máy quay
```
Lệnh trả mã lỗi khác 0 và in từng lỗi kèm cách sửa. Sửa hết rồi chạy lại.

**6. Nhìn hình và trả lời.** Khi máy đã đạt, lệnh viết câu hỏi vào `chNN/qa/soi-hinh.json`. Mở từng ảnh ghi trong câu hỏi, trả lời thật ở `dap`, thấy xấu thì sửa chương. Máy không thấy được đồ đâm xuyên nhau, người nói bị cắt, món quan trọng nằm sau phụ đề, nên bước này là chỗ duy nhất bắt được. Trả lời cho có là giao hàng hỏng. Rồi:
```bash
node tools/kiem-chuong.mjs NN soi        # phải in: chNN: ĐẠT. Biên bản chNN/qa/bien-ban.json
```
Sửa chương sau đó thì biên bản hết hiệu lực, làm lại bước 5 và 6.

**7. Đóng gói và đẩy.** `node tools/mkbook.mjs 1 2 3` (số các chương đã xong), rồi `node tools/mkpub.mjs /tmp/pub`. Chương thiếu biên bản thì lệnh từ chối đóng gói. Sau đó theo [CHUNG.md](huong-dan/CHUNG.md) mục 7, 8. Đẩy lên repo phải kèm `quy-trinh.json`, `loi/BANG-BOI-CANH.json` và `chNN/qa/bien-ban.json`, `chNN/qa/soi-hinh.json`.

**Sau khi đẩy, GitHub tự kiểm** (mục Actions, lượt "Kiểm truyện", khoảng một phút): chỉ chấm truyện và chương vừa đổi. Truyện không làm từ bộ khung, chương thiếu biên bản hợp lệ là báo đỏ kèm cách sửa. Đỏ thì chưa xong, sửa rồi đẩy lại. Xem trước trên máy mình: `git fetch origin main && node huong-dan/cong-cu/kiem-day.mjs origin/main HEAD`.

**Báo cáo** dán nguyên hai thứ: dòng cuối của `node tools/kiem-chuong.mjs xet`, và những gì máy chưa kiểm được (iPhone thật, cảm giác đẹp xấu).

## Lỗi các agent trước đã mắc, nay lệnh kiểm chặn
| Nhãn | Chuyện đã xảy ra | Làm đúng |
|---|---|---|
| `TRO` | 27 trò kẹt vì ghi `target`, `prompt` thay cho `targets`, `hint`. 115 trên 145 trò bấm xong chỉ lấp lánh, không vật nào đổi | Mỗi trò dời, mở, xoay, đổ đầy một vật thật trong cảnh |
| `DIEN` | 7 đến 9 trên 10 câu nhân vật đứng yên đổi dáng, cả chương 0 đến 4 đồ vật | Mỗi câu có người đi, vật động, hoặc cận cảnh đúng thứ đang nói |
| `DUNG` | 51 trong 64 chương dán cùng một hàng đứng | Xếp chỗ theo việc đang làm ở cảnh đó |
| `NEN` | Nhiều chương cùng một khung cảnh, chỉ khác màu, giống nhau 96 đến 100% | Đổi mặt bằng, số nhà, chiều cao, vật chủ đạo, khoảng trống |
| `KHO`, `VAT` | Mỗi truyện một kiểu cây, kiểu đồ | `dat(W, 'caydao', x, z)`, đồ riêng theo mục 3 của `KHO.md` |
| `CANH` | Phụ đề che chân, biển bị cắt, người nói quay lưng | Xem [THE-GIOI.md](huong-dan/THE-GIOI.md), [TRINH-BAY.md](huong-dan/TRINH-BAY.md) |
| `KHOA` | Sửa công cụ để được đạt | `python3 -I REPO/huong-dan/cong-cu/cap-nhat.py REPO /home/user/book` |

## Khi lệnh kiểm sai
Chương đúng mà bị báo trượt: sửa lệnh ở `REPO/huong-dan/cong-cu/` (hoặc đặt bản sửa của file trong `tools/` vào `REPO/huong-dan/cong-cu/de-len/tools/…`), chạy lại với ba chương đạt có sẵn (`node REPO/huong-dan/cong-cu/kiem-chuong.mjs --o REPO/kho-bau-chu-nghia/nguon --so 02 05 12` phải vẫn đạt), ghi lý do trong commit, rồi chạy `cap-nhat.py`. Không nới ngưỡng cho vừa chương của mình.

## Hai điều hay hiểu nhầm
- Lời Boss mới nhất luôn thắng mọi file. File nào nói khác file này về **thứ tự và cách kiểm** thì theo file này.
- Truyện đã có sẵn trên repo trước 02/01/2027 làm bằng khung cũ, không có `quy-trinh.json`. Sửa nhỏ thì theo lệnh cũ trong `CHUNG.md`. Chấm phần giấy: `node REPO/huong-dan/cong-cu/kiem-chuong.mjs --o REPO/<truyện>/nguon --so NN`.
