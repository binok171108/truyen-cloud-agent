// Chương 28 · Hai Vụ Án Người Lạ. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 28, id: 'thamtu-ch28', v: 1, icon: '📖',
  cast: ["nguoila","may","cogiao","me","ba"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Chú áo khoác xám", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Chiều thứ Sáu tan học, Cốm và Mây đứng ở cổng trường chờ mẹ Cốm.
        { goc: "t1.l2", do: [] },   // Cốm: Sáng nay mẹ dặn rồi: chiều nay mẹ sẽ đón tụi mình.
        { goc: "t1.l3", do: [] },   // Dẫn truyện: Một chú mặc áo khoác xám đi tới, cười rất hiền.
        { goc: "t1.l4", do: [] },   // Chú lạ: Mẹ cháu bận rồi. Chú đón hai cháu nhé.
        { goc: "t1.l5", do: [] },   // Chú lạ: Chú có túi kẹo này, cho hai cháu đấy.
        { goc: "t1.l6", do: [] },   // Sao Ước: Ơ, chú này là ai nhỉ? Cậu có quen không?
        { goc: "t1.l7", do: [] },   // Cốm: Vụ án mới: đi với ai mới an toàn?
      ] },
    { zone: "a", light: 'day', title: "Không đi, không nhận", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Chú cười hiền, áo sạch sẽ.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Nhưng nhìn bề ngoài thì không biết ai an toàn đâu. Manh mối chỉ là gợi ý thôi nhé!
        { goc: "t2.l3", do: [] },   // Mây: Cốm ơi, tớ không quen chú này.
        { goc: "t2.l4", do: [] },   // Cốm: Mẹ không dặn ai khác đón cả. Mẹ dặn chính mẹ đón.
        { goc: "t2.l5", do: [] },   // Cốm: Cháu cảm ơn chú, nhưng cháu không đi ạ. Cháu không nhận kẹo ạ.
        { goc: "t2.l6", do: [] },   // Dẫn truyện: Hai bạn lùi lại, nắm tay nhau, đi vào trong cổng trường.
        { goc: "t2.l7", do: [] },   // Sao Ước: Giờ mình tìm ai đây?
      ] },
    { zone: "b", light: 'day', title: "Kể cô giáo", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Cốm: Cô ơi! Có một chú lạ rủ tụi cháu đi và cho kẹo ạ.
        { goc: "t3.l2", do: [] },   // Cô giáo: Hai con làm đúng rồi: không đi theo, không nhận quà.
        { goc: "t3.l3", do: [] },   // Cô giáo: Hai con kể ngay cho cô là rất giỏi. Cô ở đây với hai con nhé.
        { goc: "t3.l4", do: [] },   // Dẫn truyện: Cô giáo gọi điện cho mẹ Cốm. Chú áo xám đã đi chỗ khác.
        { goc: "t3.l5", do: [] },   // Sao Ước: Mẹ Cốm có bận thật không nhỉ?
        { goc: "t3.l6", do: [] },   // Dẫn truyện: Một lúc sau, mẹ Cốm vội vàng đi tới, vẫy tay.
        { goc: "t3.l7", do: [] },   // Mẹ: Mẹ không nhờ ai cả. Con chỉ đi với người ba mẹ đã dặn trước nhé.
      ] },
    { zone: "b", light: 'day', title: "Chuông cửa reo", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Dẫn truyện: Chiều hôm ấy ở nhà, Ba ra vườn sau tưới cây. Cốm ngồi xếp hình ở phòng khách.
        { goc: "t4.l2", do: [] },   // Dẫn truyện: Kính coong! Chuông cửa reo.
        { goc: "t4.l3", do: [] },   // Dẫn truyện: Ngoài cửa có tiếng một cô: “Cô giao bánh đây. Cháu mở cửa cho cô nhé!”
        { goc: "t4.l4", do: [] },   // Cốm: Có bánh à? Tớ mở cửa nhé…
        { goc: "t4.l5", do: [] },   // Sao Ước: Khoan đã! Cậu có biết cô ấy là ai không?
        { goc: "t4.l6", do: [] },   // Kính Lúp: Kính lúp không nhìn xuyên cửa được. Mình không biết ai ở ngoài.
        { goc: "t4.l7", do: [] },   // Cốm: Mình không mở. Mình đi gọi Ba!
      ] },
    { zone: "c", light: 'day', title: "Hỏi ba trước", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Cốm: Ba ơi! Có người bấm chuông. Con chưa mở cửa ạ.
        { goc: "t5.l2", do: [] },   // Ba: Con gọi ba là đúng rồi. Ba ra xem nhé.
        { goc: "t5.l3", do: [] },   // Dẫn truyện: Ba ra cửa. Hoá ra là cô giao bánh mẹ đã đặt.
        { goc: "t5.l4", do: [] },   // Ba: Cô ấy là người tốt. Nhưng dù là ai, con cũng hỏi ba mẹ trước khi mở cửa nhé.
        { goc: "t5.l5", do: [] },   // Kính Lúp: Gặp người lạ: không đi theo, không nhận quà, không mở cửa. Tìm người lớn mình tin!
        { goc: "t5.l6", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Gặp người lạ, tìm người lớn mình tin.
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Trang sổ sáng lên, rồi bay về phía Bãi Mỹ Khê.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Hai Vụ Án Người Lạ!
      ] },
  ],
};
