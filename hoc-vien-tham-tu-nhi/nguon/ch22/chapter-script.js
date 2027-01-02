// Chương 22 · Tai Nạn Điện Trong Nhà. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 22, id: 'thamtu-ch22', v: 1, icon: '📖',
  cast: ["nhim","me"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Robot đứng im", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Sáng Chủ nhật, Nhím mang robot đồ chơi sang bếp nhà Cốm.
        { goc: "t1.l2", do: [] },   // Dẫn truyện: Hai bạn vừa ăn táo xong, rửa tay ở bồn rửa bát.
        { goc: "t1.l3", do: [] },   // Nhím: Ơ, robot của tớ đứng im rồi! Bấm mãi không chạy.
        { goc: "t1.l4", do: [] },   // Sao Ước: Robot bị ốm à? Vì sao lại đứng im?
        { goc: "t1.l5", do: [] },   // Cốm: Vụ án mới: vì sao robot không chạy?
        { goc: "t1.l6", do: [] },   // Dẫn truyện: Cốm ngồi lên ghế xanh, nhìn robot thật kỹ.
        { goc: "t1.l7", do: [] },   // Nhím: Cốm ơi, cậu phá án nhanh lên nhé!
      ] },
    { zone: "a", light: 'day', title: "Đèn đỏ nhỏ", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Trên ngực robot có một đèn nhỏ màu đỏ.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Manh mối chỉ là gợi ý thôi nhé! Đèn đỏ nghĩa là gì nhỉ?
        { goc: "t2.l3", do: [] },   // Nhím: À, đèn đỏ là robot hết pin. Phải sạc thôi!
        { goc: "t2.l4", do: [] },   // Dẫn truyện: Nhím cầm dây sạc, chạy tới ổ điện cạnh bồn rửa.
        { goc: "t2.l5", do: [] },   // Kính Lúp: Ối! Tớ soi thấy tay Nhím còn ướt nhẹp!
        { goc: "t2.l6", do: [] },   // Cốm: Dừng lại, Nhím! Tay ướt không được chạm vào ổ điện.
        { goc: "t2.l7", do: [] },   // Nhím: Ơ… vì sao thế?
      ] },
    { zone: "b", light: 'day', title: "Mẹ vào bếp", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Cốm: Mẹ ơi, mẹ vào bếp giúp bọn con với ạ!
        { goc: "t3.l2", do: [] },   // Mẹ: Có chuyện gì thế, Cốm?
        { goc: "t3.l3", do: [] },   // Mẹ: Nước dẫn điện. Tay ướt chạm vào ổ điện thì rất nguy hiểm.
        { goc: "t3.l4", do: [] },   // Mẹ: Các cháu lau thật khô tay. Cắm sạc thì nhờ người lớn nhé.
        { goc: "t3.l5", do: [] },   // Dẫn truyện: Nhím lấy khăn lau khô hai tay.
        { goc: "t3.l6", do: [] },   // Nhím: Cháu cảm ơn bác ạ. Cháu suýt nữa thì chạm vào rồi.
        { goc: "t3.l7", do: [] },   // Sao Ước: Tay ướt thì tránh xa ổ điện!
      ] },
    { zone: "b", light: 'day', title: "Ổ điện sát chân tường", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Dẫn truyện: Mẹ cắm sạc cho robot. Nhím thấy một ổ điện trống sát chân tường.
        { goc: "t4.l2", do: [] },   // Nhím: Lỗ nhỏ xíu! Tớ lấy đũa chọc thử xem trong có gì.
        { goc: "t4.l3", do: [] },   // Cốm: Không được! Không chọc bất cứ vật gì vào ổ điện.
        { goc: "t4.l4", do: [] },   // Mẹ: Cốm nói đúng. Bác lấy nút nhựa che ổ điện trống lại nhé.
        { goc: "t4.l5", do: [] },   // Nhím: Bác ơi, nếu bạn bị điện giật thì cháu kéo bạn ra ạ?
        { goc: "t4.l6", do: [] },   // Mẹ: Không, cháu đừng chạm vào bạn. Cháu chạy đi gọi người lớn ngay.
        { goc: "t4.l7", do: [] },   // Sao Ước: Không chạm vào bạn, gọi người lớn thật nhanh!
      ] },
    { zone: "c", light: 'day', title: "Robot chạy rồi", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Dẫn truyện: Một lúc sau, đèn trên ngực robot chuyển sang màu xanh.
        { goc: "t5.l2", do: [] },   // Nhím: Robot chạy rồi! Cảm ơn Cốm, cảm ơn bác ạ!
        { goc: "t5.l3", do: [] },   // Kính Lúp: Tay khô, nhờ người lớn, không chọc vào ổ. Vụ án giải xong rồi!
        { goc: "t5.l4", do: [] },   // Mẹ: Hai đứa giỏi lắm. Biết dừng lại là an toàn rồi.
        { goc: "t5.l5", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Tay ướt không chạm ổ điện.
        { goc: "t5.l6", do: [] },   // Dẫn truyện: Trang sổ sáng lên lấp lánh.
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Rồi trang sổ bay về phía Vườn Cún nhà Bông.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Vụ án Robot Hết Pin!
      ] },
  ],
};
