// Chương 30 · Lễ Trao Huy Hiệu Thám Tử Vàng. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 30, id: 'thamtu-ch30', v: 1, icon: '📖',
  cast: ["lichnho","me","may","ti","bong","bap","en","khoai","ba"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Lễ trao huy hiệu", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Chiều Chủ nhật, Ba Mẹ đưa Cốm tới bậc đá Ngũ Hành Sơn.
        { goc: "t1.l2", do: [] },   // Lịch Nhỏ: Chào thám tử nhí! Hôm nay là Lễ trao Huy hiệu Thám Tử Vàng.
        { goc: "t1.l3", do: [] },   // Lịch Nhỏ: Vụ án cuối cùng: thám tử đã học được những gì?
        { goc: "t1.l4", do: [] },   // Dẫn truyện: Cốm mở Sổ Thám Tử. Trang nào cũng có một câu Cốm tự ghi.
        { goc: "t1.l5", do: [] },   // Sao Ước: Nhiều vụ án quá! Cậu nhớ hết không?
        { goc: "t1.l6", do: [] },   // Lịch Nhỏ: Cậu hãy chọn năm lời hứa an toàn, rồi đọc thật to nhé.
        { goc: "t1.l7", do: [] },   // Cốm: Vụ án cuối cùng bắt đầu!
      ] },
    { zone: "a", light: 'day', title: "Lời hứa một, hai", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Dẫn truyện: Các bạn chạy tới, ai cũng muốn giúp Cốm.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Tớ soi Sổ rồi! Nói thật, hít sâu, khen bạn… Manh mối nhiều lắm!
        { goc: "t2.l3", do: [] },   // Mây: Hôm ở cổng trường, tụi mình không đi theo chú lạ đấy.
        { goc: "t2.l4", do: [] },   // Cốm: Lời hứa thứ nhất: Không đi theo người lạ, không nhận quà.
        { goc: "t2.l5", do: [] },   // Tí: Còn hôm qua đường, Ba Cốm dắt tụi mình ở vạch trắng.
        { goc: "t2.l6", do: [] },   // Cốm: Lời hứa thứ hai: Qua đường ở vạch trắng, nắm tay người lớn.
        { goc: "t2.l7", do: [] },   // Bông: Tớ ghi vào Sổ Manh Mối rồi. Còn ba lời hứa nữa!
      ] },
    { zone: "b", light: 'day', title: "Lời hứa ba, bốn", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Bắp: Có lần tớ rủ Tí ra chỗ nước sâu. Giờ tớ biết rồi.
        { goc: "t3.l2", do: [] },   // Cốm: Lời hứa thứ ba: Chỉ chơi gần nước khi có người lớn.
        { goc: "t3.l3", do: [] },   // Én: Còn hôm chảo bốc khói ở quán mì, cậu làm gì?
        { goc: "t3.l4", do: [] },   // Cốm: Lời hứa thứ tư: Thấy khói lửa, ra ngoài và báo người lớn.
        { goc: "t3.l5", do: [] },   // Khoai: Cốm giỏi quá! Còn một lời hứa nữa thôi.
        { goc: "t3.l6", do: [] },   // Sao Ước: Lời hứa thứ năm là gì nhỉ?
        { goc: "t3.l7", do: [] },   // Dẫn truyện: Cốm lật Sổ. Điều nào cũng quan trọng, Cốm không biết chọn điều nào.
      ] },
    { zone: "b", light: 'day', title: "Lời hứa thứ năm", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Cốm: Mẹ ơi, nhiều điều quá. Con sợ chọn sai ạ.
        { goc: "t4.l2", do: [] },   // Mẹ: Không sao đâu con. Điều nào trong Sổ cũng đúng cả.
        { goc: "t4.l3", do: [] },   // Mẹ: Con nghĩ xem, khi gặp chuyện khó, điều gì giúp con?
        { goc: "t4.l4", do: [] },   // Dẫn truyện: Cốm nhớ lại: lúc bị lạc, gặp người lạ, bạn đau bụng… lần nào cũng có người lớn giúp.
        { goc: "t4.l5", do: [] },   // Cốm: Lời hứa thứ năm: Gặp chuyện sợ hay khó chịu, con kể ba mẹ ngay.
        { goc: "t4.l6", do: [] },   // Ba: Ba mẹ luôn lắng nghe con. Con kể thì không bao giờ bị mắng.
        { goc: "t4.l7", do: [] },   // Kính Lúp: Năm lời hứa đủ rồi! Vụ án cuối cùng giải xong!
      ] },
    { zone: "c", light: 'day', title: "Thám Tử Vàng", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Lịch Nhỏ: Thám tử Cốm ơi, mời cậu nhận Huy hiệu Thám Tử Vàng!
        { goc: "t5.l2", do: [] },   // Dẫn truyện: Huy hiệu ngôi sao vàng sáng lấp lánh trên áo Cốm.
        { goc: "t5.l3", do: [] },   // Mẹ: Mẹ tự hào về con lắm.
        { goc: "t5.l4", do: [] },   // Ba: Ba mẹ sẽ cùng con giữ năm lời hứa.
        { goc: "t5.l5", do: [] },   // Cốm: Tớ ghi trang cuối Sổ Thám Tử: Tớ giữ năm lời hứa an toàn.
        { goc: "t5.l6", do: [] },   // Dẫn truyện: Sổ Thám Tử gập lại, sáng vàng rực rỡ.
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Học Viện Thám Tử Nhí chúc mừng Thám Tử Vàng. Hẹn gặp lại!
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử đủ 30 vụ án! Chúc mừng Thám Tử Vàng!
      ] },
  ],
};
