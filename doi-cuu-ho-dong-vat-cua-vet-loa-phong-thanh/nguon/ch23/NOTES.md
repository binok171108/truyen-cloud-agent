# Chương 23: Chuồn chuồn bốn cánh, bốn cần lái
- **Đổi so với thiết kế:** cánh vỗ lên xuống, không quay tròn; "bốn cần gạt" nói rõ là ví dụ cho dễ hiểu; "nhìn gần khắp vòng" thêm "trừ sau lưng"; đồ bỏ không đọng nước thì úp lại, ao sen thì giữ vì chuồn chuồn con sống ở đó và ăn lăng quăng; muốn ra ao hay lên cầu thì đi cùng người lớn.
- **Tự chọn:** chuồn chuồn ớt đực (đỏ cả thân lẫn mắt), phóng to cho bé dễ thấy; ô kính nhìn xuyên nước cạnh cầu tre để xem chuồn chuồn con leo cọng sen và lột vỏ; sân lá sen khổng lồ, phông là chiếc quạt giấy; cánh khổng lồ chấm bốn màu như nhà khoa học đánh dấu cánh, trùng màu với cơ và cần gạt (vị trí cơ vẽ đơn giản hóa).
- **Mẫu 3D:** cánh gồm hai lớp gắn vào khớp tA tB sA sB: màng nhìn xuyên (`glassy…`) và gân lưới đục (`gan…`), ghép thẳng vào GLB bằng hàm `gan_vao` trong src/animals.py.
- **Trò chơi:** chạm cọc đếm lần đậu, kéo quay chậm, kéo cho bạn nhỏ leo ra khỏi nước, chạm bốn cần gạt, vuốt cho bốn cánh cùng nhịp cất cánh, kéo dựng người bay lùi, lau bảng, sửa tít, kéo đồ đọng nước lên kệ úp, chọn giữ ao, 2 câu đố.
- **Nguồn:** facts/ch23.md.
- **QA máy cloud:** world.glb 1678 KB, tối đa 110 lệnh vẽ, bảng màu đạt 4/4 cảnh, chơi hết bằng chạm không lỗi, 56 đường đi không chạm vật gì, chạy giữa các khu 0 điểm xuyên. Cổng đạt V9-0, 1, 2, 4; V9-3 (cần GPU thật) và WebKit chưa chạy được ở đây; chưa thử iPhone thật.
