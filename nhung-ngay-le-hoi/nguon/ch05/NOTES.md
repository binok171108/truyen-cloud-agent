# ch05 Rằm tháng Giêng (chương mẫu, 31/12/2026)
- Cảnh: a gian thờ và sân cúc; b phố cổ Hội An, quầy đèn lồng; c Chùa Cầu, bến sông Hoài, thuyền mắt. Ánh sáng: chiều, chạng vạng, đêm trăng.
- Trò: kéo hoa quả lên bàn thờ (t1.l7, strict false), tắt 3 đèn điện (t2.l8), kéo xòe đèn lụa (t3.l3), chọn sen hồng (t3.l8), thả hoa đăng (t4.l2), dẫn đèn ra giữa dòng (t4.l3), thắp lại nến (t4.l6). Cuối: vẽ sổ, 3 câu đố.
- Đo: world 1742 KB, draws 58 đến 85 theo cửa kit, gói 2,6 MB. Lời 80 câu 0 lỗi; walks 37/0; pairs calm, fast 0 inside 0 jumps; runs, poke 0 spots; nho 0; tay-soat sạch; quay nhay 0, khung nhay 0; xuyen 0; màu 5 cảnh ok; thu 844x390, 844x340, 390x844 xong cả 7 trò; booktap ALL OK.
- Pairs calm, poke, nho chạy trước lần dời bàn hoa quả (cảnh 1) và dời hoa đăng; pairs fast, runs, tay-soat, walks, quay, thu, play chạy lại sau đó.
- Cửa kit: V9-3, V9-5, V9-7 và V9-6 (màn dọc) bỏ qua theo CHUNG.md mục 10. Chưa thử iPhone thật.
- Bài học: trò kéo nhiều món thì giãn đích ≥ .32 m và để `strict: false`, vì ngón tay đi ngang đích khác là món bị trả về; màn dọc cần dist đủ để mọi vòng nằm trong khung; cột, biển màu lam ngọc giúp qua mục `cool`; build world phải bỏ LD_LIBRARY_PATH=/tmp.
