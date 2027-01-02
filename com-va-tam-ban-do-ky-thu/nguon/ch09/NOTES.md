# Chương 9 · Robot Bin bị lạc lệnh
- Bối cảnh: bến cảng đá có quầy vé mái sọc, nhà thuyền, cột cờ hiệu (a, x −21) · biển giữa a và b (thuyền đứng ở x −5,2) · Xưởng Tí Hon mái là vỏ thuyền úp, sàn kẻ ô (b, x 8) · Mũi Hải Đăng lúc hoàng hôn (c, x 22,2).
- Mặt biển do `chapter-script.js` vẽ (`bien`, `song`), thay mặt nước phẳng của phần chung: lưới theo máy quay, từng lớp sóng chạy vào bờ, gần to xa nhỏ, màu ngọc dịu. Thuyền nổi, chúi, lắc theo đúng sóng đó; quanh thuyền mặt nước được dìm xuống để không tràn vào lòng.
- Thuyền Cầu Vồng: bảy ván mạn bảy màu, buồm bảy dải. Ghế Cốm hạ dưới sàn 10 cm nên mạn che tới hông. Chỗ ngồi: `GC`, `GR`, `GS`. Sao Ước bám mũi thuyền bằng `calls.saolen`, không dùng `ngoi` của phần chung (bạn bay bị đặt lệch).
- Cốm mặc áo phao cam nhạt, Ông Rùa đeo phao cổ vàng; lên đảo thì áo treo ở cọc cầu.
- Sàn ô .74 m. Bin đứng ô đầu nhìn vào trong là hướng Bắc. Sai: rẽ phải, tiến 2, cộp vào thùng. Đúng: tiến 2, rẽ phải, nhặt sao trên kệ bên phải ô thứ hai. Lệnh chạy ở `LENH_SAI`, `LENH_DUNG`; thẻ nào đang chạy thì thẻ đó nảy lên trên bảng.
- Trò: kéo áo phao mặc cho Cốm (s1b6) · chạm gọi ba cá chuồn (s2b3) · kéo hai thẻ sai thứ tự (s3b7) · kéo ba thẻ đúng thứ tự (s4b5) · bấm nút cho Bin chạy (s4b6) · xoay ngọn hải đăng hai vòng (s5b3) · đố vui.
- Tự chọn: lông chim ở xưởng rơi từ trên xuống tay Bin cho bé thấy rõ; Cốm cầm la bàn ở câu "Như la bàn"; biển Bắc, Đông treo trong xưởng. Bé Sao đứng trên bục để không bị phụ đề che.
- Ảnh bìa: chụp trên thuyền, không phải khung trang 1. Chụp lại: `node ch09/src/anh-bia.mjs && bpy311 tools/poster.py 09` (đừng chạy `tools/qa/poster.mjs 09`).
