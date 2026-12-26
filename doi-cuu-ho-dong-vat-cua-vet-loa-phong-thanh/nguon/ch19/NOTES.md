# Chương 19: Kangaroo
- **Đổi so với thiết kế:** "không biết đi lùi" chỉ còn trong tên chương (có dấu hỏi) và tin sai của Vẹt; câu đính chính là "rất khó đi lùi, chỉ nhích được vài bước ngắn". Đuôi tách rõ hai việc: đi chậm thì chống và đẩy như chân thứ năm, nhảy thì nhấc lên giữ thăng bằng. Sức bật nằm ở gân gót chân. Cú nhảy nói "hơn bảy mét", bé ở túi "gần tám tháng". Chỉ mẹ có túi.
- **Tự chọn:** kangaroo mẹ màu xám xanh (đúng với con cái, nổi trên đất đỏ), bố đỏ cam nghỉ dưới bóng cây; trại nhà vòm mái tôn, cối gió, bồn nước; bệ đá đỏ trước lưng bồn nước vẽ tranh. Dấu đuôi vẽ xanh, dấu chân nặn nổi, lò xo ở gót và khung tròn soi túi là hình minh họa.
- **Dáng chuyển động:** đi chậm, nhảy, nhún, thử lùi được tính theo xương từng khung hình trong chapter-script.js (`['call','kg',tên,kiểu,{…}]`), nên chân không trượt, đuôi chạm đất đúng lúc. Số đo khớp ở src/animals.py và chapter-script.js phải giống nhau.
- **Trò chơi:** kéo cho kangaroo bước chậm và để lại vệt đuôi, chạm ba chỗ chân đáp, giữ cho gân căng rồi thả, kéo từ đi chậm sang nhảy, bấm cho mô hình thử lùi, soi chiếc túi, lau bảng, sửa tít, chọn thói quen, 2 câu đố.
- **An toàn:** đứng sau vạch, không cho ăn, không chen giữa mẹ và con; nó lại gần thì từ từ lùi ra, không chạy.
- **Nguồn:** facts/ch19.md.
- **QA máy cloud:** world.glb 1689 KB, tối đa 91 lệnh vẽ, bảng màu đạt 4/4 cảnh, chơi hết bằng chạm không lỗi, 68 đường đi không chạm vật gì, chạy giữa các khu 0 điểm xuyên. Cổng đạt V9-0, 1, 2, 4, errors=0 httpFails=0 overlaps=0; V9-3 (cần GPU thật) và WebKit chưa chạy được ở đây; chưa thử iPhone thật.
