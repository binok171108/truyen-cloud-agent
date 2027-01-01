# Cốm và Biệt Đội Tí Hon

Mở bản chơi trong `game/cothe` qua HTTP. Xem `README-TICH-HOP.md` để tích hợp. Bản này đọc bằng chữ, chưa có giọng thu và chưa nối phần thưởng vào game chính.

## Nguồn

Cả 30 chương dùng Cốm mặc hanbok cao 0,95 m, lấy từ `huong-dan/nhan-vat/com-hanbok` trên nhánh `main`. Chương 27 dùng Ba và Mẹ từ `huong-dan/nhan-vat/ba-me`. Tệp `shared/tay.js` đi cùng ba mẫu này. Mã Blender của nhân vật mới nằm ở `tools/blender`, từng cảnh có nguồn tại `chNN/src`. Chương 1 có kịch bản riêng. Lệnh `node tools/voyage.mjs` ghi lại kịch bản chương 2 đến 30. Lưu các chỉnh sửa riêng trước khi chạy.

## Kiểm tra từ thư mục nguon

```bash
node tools/kiem-loi.mjs loi/khoa-loi.json . loi/loi-moi.json
node tools/qa/walks.mjs
node tools/qa/doc-het.mjs {01..30}
node tools/mkpub.mjs ../game/cothe game
node tools/qa/nang-chuong.mjs ../game/cothe
node tools/qa/sokhop.mjs ../game/cothe .
```

`doc-het.mjs` chạy từng chương đến thẻ kết trên Chromium bằng đồng hồ mô phỏng. Bài thử chạm chuyển lời, dùng nút Giúp bé cho các trò có trợ giúp và chọn đáp án câu hỏi. Mã theo dõi tay và khoảng cách giữa các nhân vật nằm trong `quan-sat.mjs`, dùng chung với `tay-soat.mjs` và `pairs.mjs`. Bài thử riêng của chương 4 nhấn trực tiếp vào lá. Chưa chơi thủ công từng trò hoặc thử trên iPhone thật.

## Bản kể mới

`loi/loi-moi.json` lưu toàn bộ thay đổi so với bảng gốc. Chạy `node tools/loi.mjs`, `node tools/voyage.mjs` và `node tools/tts.mjs` theo thứ tự trước khi đóng gói lại. Đối chiếu riêng lần sửa này với bản chơi trước tại `loi/bien-tau.csv`.

Dựng lại học cụ với `blender -b -t 2 --python-exit-code 1 -P tools/blender/anatomy.py` từ thư mục nguồn. Để dựng riêng năm đĩa, thêm `-- namVi`. Dùng Blender 4.3 có NumPy và SciPy. Chương 3 dùng năm đĩa, chương 25 chuyển từ diaThieu sang dia ở cảnh 4. Xe đẩy của quán ăn dùng Blender metaball, dựng bằng `blender -b -t 2 --python-exit-code 1 -P tools/blender/food_cart.py`.

## Chuyến đi qua ba điểm dừng

- `tools/blender/expedition.py` tạo các GLB mới bằng metaball trong Blender. Chạy từ nguồn bằng `blender -b -t 2 --python-exit-code 1 -P tools/blender/expedition.py`.
- `tools/voyage.mjs` định vị các đoàn nhân vật, thay đổi đạo cụ qua từng lượt, điều khiển tương tác, đường đi và góc máy. Chương 1 giữ kịch bản riêng.
- `shared/atlas.js` chỉ tạo bóng tiếp xúc dưới chân nhân vật. `shared/stage.js` điều khiển chuyển động dòng máu, nhung mao, túi khí và các phương tiện. `shared/choreo.js` thực hiện lệnh lên thuyền.
- `node tools/qa/travel.mjs 02 03 10` để xem các cảnh mẫu trong Chromium. Ảnh có trong `/tmp/travel`. `tools/qa/thu.mjs` thử thao tác thật nếu truyền tham số `02 844x390 tro`. Ở máy cloud có thể cần `node --import ./tools/qa/pwpatch.mjs` trước tên tệp thử.

## Kiểm tra đường đi trong cùng một thế giới

Chương 1 dùng thế giới riêng đã có. Chương 2 đến 30 dùng chung mã dựng trong `tools/blender/places.py`. Mỗi chương xuất một địa hình riêng với tâm ba khu ở −12, 0 và 12 m. Đường đi, cổng và các bờ nằm cố định. Địa hình, sàn, nhà cửa, cây cối và núi xa được xuất cùng nhau trong `models/world.glb`. Mỗi chương có bản đồ ánh sáng do Cycles dựng và dùng các vật liệu lát sàn, mái ngói, gỗ trong `shared/tex`. Không đổi nền theo tọa độ máy quay. Lượt về từ C tới A chạy qua B. Riêng chương 4 đi từ A đến ngã ba ở B, giữ nguyên hai ống trong các cảnh 2, 3 và 4 rồi đi tiếp đến chỗ dã ngoại ở C.

Từ thư mục nguồn, dựng lại các thế giới và kiểm tra trên Chromium bằng Bash.

```bash
blender -b -t 2 --python-exit-code 1 -P tools/blender/all_worlds.py
node tools/voyage.mjs
node tools/qa/crossing.mjs {01..30}
SHOTS=/tmp/duong-di COUNT=6 PATHS=14 node tools/qa/crossing.mjs 02 09
```

Bài thử bắt đầu ở câu cuối của mỗi cảnh, bước sang câu đầu của cảnh sau rồi lấy mẫu mỗi 40 ms theo đồng hồ mô phỏng. Bài thử báo lỗi khi nền bị tắt, có nhiều địa hình, máy quay nhảy quá 0,75 m trong một bước hoặc tâm Cốm ra ngoài chiều ngang khung hình. Lệnh cuối lưu thêm bảy ảnh mỗi lượt đi và về để xem bố cục, vật che khuất và mối nối giữa các khu. Vẫn cần xem ảnh để đánh giá nội dung có đúng chương hay không.


## Dựng bối cảnh

Cách dựng tham khảo khu cắm trại và bưu cục trong Kho Báu Phát Minh. `opening` dựng khu sinh hoạt của Minh. `route` và `later_route` chọn địa điểm theo diễn biến từng chương. Ví dụ, ở chương 3 thuyền ghé bến Năm Vị trước khi đến quán Nhai Kỹ. Ở chương 9 bồn dẫn vào trạm bơm qua hai nhánh ống. Một số địa điểm dùng chung kết cấu như quầy hàng, cổng thành và góc ăn ngoài trời.

Dựng riêng chương 2 từ thư mục nguồn bằng `blender -b -t 2 --python-exit-code 1 -P ch02/src/world.py`. Để dựng một nhóm chương, dùng `blender -b -t 2 --python-exit-code 1 -P tools/blender/all_worlds.py -- 3 9 22`.

Chụp ba khu của từng chương bằng Chromium và lưu ảnh sạch từ WebGL. Dãy số trong VIEW đếm từ 0. Có thể thêm 2 để chụp góc nhìn thứ hai của khu B.

```bash
node tools/qa/bia.mjs
SHOTS=/tmp/canh POSTERS=1 VIEW=auto node tools/qa/crossing.mjs {01..30}
bash tools/qa/posters.sh {01..30}
node tools/qa/gallery.mjs /tmp/canh /tmp/canh.html
node tools/qa/sets.mjs 02 03 09
node tools/qa/thu.mjs 03 844x390 tro
```

`sets.mjs` lưu cả giao diện trò chơi vào `/tmp/booksets`. Với chương 3, đối chiếu vị trí đĩa với chỗ phát sáng và thử chạm lần lượt cả năm món. Biển hiệu, cửa và dây cờ cần được nhìn ở cả góc rộng và lúc chạy qua.

## Nắp thanh quản ở chương 4

Kích thước miệng ống, phiến lá, tâm xoay và góc mở nằm trong `ch04/src/junction.json`. Blender và kịch bản cùng đọc tệp này. Dựng lại và kiểm tra cả lần bé chạm lá ở cảnh 2 lẫn lần Minh nuốt ở cảnh 4 bằng các lệnh sau.

```bash
blender -b -t 2 --python-exit-code 1 -P tools/blender/leaf_lid.py
blender -b -t 2 --python-exit-code 1 -P ch04/src/world.py
node tools/voyage.mjs
node tools/qa/nap-la.mjs
```

Ảnh kiểm tra nằm trong `/tmp/nap-la`. Khi lá khép, viền xanh vẫn lộ quanh lá, miệng ống cam còn mở và miếng bánh trượt vào đó. Khi bánh đi qua, lá mở trở lại.
