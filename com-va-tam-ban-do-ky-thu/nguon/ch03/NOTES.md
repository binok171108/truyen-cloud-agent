# Chương 3 · Mơ sợ bóng tối
- Ba nơi: phòng Mơ tròn như ruột gối (x 0), phòng thủ công của Mít (x 12), vườn trăng nhìn sâu bên trái (x -12).
- Trò: vuốt miết giấy gấp đôi, chạm gấp năm cánh sao, vuốt rắc hạt sáng vào đèn ngủ, gõ nhịp đàn ru, kéo ngôi sao lại gần đèn cho bóng to dần.
- Bóng sao tính thật mỗi khung hình từ tâm đèn, ngôi sao và vách: sao gần đèn thì bóng to; to rồi giữ nguyên tới hết chương.
- Căn phòng sáng dần cùng truyện: đêm trăng, hạt sáng, tiếng đàn, bóng sao.
- `poke.mjs` đếm 25 chỗ, tất cả là chăn (`chan/ngoi`, `chan/nam`) phủ lên người Mơ khi ngồi hoặc nằm trên giường. Cố ý, không phải lỗi.
- Sang trang 5 Mơ vẫn ngồi trên giường: `leave` gọi `ngoiyen`, cất Mơ khỏi danh sách đi bộ rồi đặt lại lên giường ngay khung hình đó.
- `shared/crowd.js` quên gọi `giaDinhDeo` mỗi khung hình nên `dang`, `lac`, `nhun` không chạy: nối tạm trong `dung()`, phần chung sửa rồi thì tự thôi.
