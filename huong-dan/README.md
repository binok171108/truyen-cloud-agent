# Hướng dẫn làm truyện 3D cho Cốm's world
**Bắt đầu từ [AGENTS.md](../AGENTS.md) ở gốc repo**, rồi chọn một trong hai file việc, rồi đọc tiếp theo thứ tự ghi ở đầu file đó.

| Việc | Đọc trước |
|---|---|
| Chuyển một truyện cũ trong `truyen-cu/` sang kiểu 3D mới | [CHUYEN-TRUYEN-CU.md](CHUYEN-TRUYEN-CU.md) |
| Làm một truyện mới từ đầu | [LAM-TRUYEN-MOI.md](LAM-TRUYEN-MOI.md) |

**Mới 02/01/2027:** kho cây cối, đồ vật dùng chung ([KHO.md](kho/KHO.md)), chương mẫu dựng cảnh ([world.py](chuong-mau/world.py), [ảnh](chuong-mau/canh.jpg)), bảng bối cảnh cả truyện phải điền trước khi dựng, và lệnh `tools/kiem-chuong.mjs` có sẵn trong mọi bộ khung mới.

**Mới 29/12:** Ba, Mẹ của Cốm đổi sang mẫu mới, dùng cho mọi truyện. File và cách thay ở mục "Ba, Mẹ mới" trong [MODEL.md](MODEL.md), [ảnh](BA-ME-MOI.jpg).

**Mới 28/12:** Cốm đổi sang mẫu mặc hanbok, dùng cho mọi truyện. File và cách thay ở đầu [MODEL.md](MODEL.md), [ảnh](COM-MOI.jpg).

| File dùng chung | Nói về |
|---|---|
| [kho/KHO.md](kho/KHO.md), [ảnh cây](kho/anh/cay-va-do.jpg), [ảnh đồ](kho/anh/do-vat.jpg) | cây, hoa, đá, đồ vật dùng chung cho mọi truyện, kiểu dáng phải giữ |
| [CHUNG.md](CHUNG.md) | ba cửa kiểm bắt buộc, lỗi đã gặp, máy, đóng gói, GitHub, chia việc |
| [BANG-MAU.md](BANG-MAU.md), [ảnh](BANG-MAU.jpg) | màu tươi mà dịu, không đậm quá, và lệnh kiểm |
| [BANG-MAU-CO-THE.md](BANG-MAU-CO-THE.md), [ảnh](BANG-MAU-CO-THE.jpg) | màu từng bộ phận cơ thể người, cho truyện Biệt Đội Tí Hon |
| [THE-GIOI.md](THE-GIOI.md), [ảnh](THE-GIOI.jpg) | thế giới nằm ngang, các bạn chạy qua lại giữa ba khu |
| [TRINH-BAY.md](TRINH-BAY.md), [ảnh](TRINH-BAY.jpg) | mục lục, phụ đề, nút, khung hình giống nhau ở mọi truyện |
| [MODEL.md](MODEL.md), [ảnh](MODEL-DUNG-LAI.jpg) | nhân vật, đồ vật dùng lại được, cái nào làm mới |
| [LINK-XEM-THU.md](LINK-XEM-THU.md) | xong chương đầu là có link xem thử cho Boss |
| `cong-cu/` | lệnh tạo khung, lệnh kiểm, `cap-nhat.py` lấy lại công cụ bản đúng |
| `tham-khao/` | truyện và đồ đang có trong game, để không làm trùng |

Kho trang phục Nexxi cho phần thưởng truyện mới nằm ở [tham-khao/kho-trang-phuc-nexxi](../tham-khao/kho-trang-phuc-nexxi/SO-DA-DUNG.md) của repo. Truyện cũ làm lại thì không cần. Dùng mẫu nào ghi ngay vào sổ trong repo, để hai agent không lấy trùng.
