// Chương 26 · Bí Mật Của Bạn Thân. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 26, id: 'thamtu-ch26', v: 1, icon: '📖',
  cast: ["kem","nep","me"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Bí mật bánh bất ngờ", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Chiều thứ Ba, Mẹ đưa Cốm và Nếp sang Đảo Ngon Miệng làm bánh với Kem.
        { goc: "t1.l2", do: [] },   // Kem: Mình làm bánh cupcake tặng Bông. Suỵt, bí mật bất ngờ nhé!
        { goc: "t1.l3", do: [] },   // Cốm: Hay quá! Bông sẽ vui lắm đây.
        { goc: "t1.l4", do: [] },   // Dẫn truyện: Ai cũng xúm vào trang trí bánh. Riêng Nếp ngồi im một góc.
        { goc: "t1.l5", do: [] },   // Sao Ước: Nếp thích làm bánh nhất mà. Sao hôm nay lạ thế?
        { goc: "t1.l6", do: [] },   // Nếp: Tớ… tớ chỉ muốn ngồi thôi.
        { goc: "t1.l7", do: [] },   // Cốm: Vụ án mới: vì sao Nếp ngồi im?
      ] },
    { zone: "a", light: 'day', title: "Cái nhăn mặt", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Nếp ôm bụng, thỉnh thoảng lại nhăn mặt.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Manh mối chỉ là gợi ý thôi nhé! Hỏi Nếp xem nào.
        { goc: "t2.l3", do: [] },   // Cốm: Nếp, cậu thấy thế nào?
        { goc: "t2.l4", do: [] },   // Nếp: Bụng tớ đau từ sáng. Cậu giữ bí mật nhé, đừng nói với ai.
        { goc: "t2.l5", do: [] },   // Nếp: Tớ sợ mẹ lo, không cho tớ đi chơi nữa.
        { goc: "t2.l6", do: [] },   // Sao Ước: Bí mật này có nên giữ không nhỉ?
        { goc: "t2.l7", do: [] },   // Cốm: Để tớ nghĩ đã.
      ] },
    { zone: "b", light: 'day', title: "Hai loại bí mật", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Kem: Bánh tặng Bông là bí mật vui. Mai tặng xong, ai cũng cười.
        { goc: "t3.l2", do: [] },   // Dẫn truyện: Kem phủ khăn lên khay bánh, giữ bất ngờ cho Bông.
        { goc: "t3.l3", do: [] },   // Kính Lúp: Còn bí mật làm bạn đau, làm mình lo lắng thì phải kể người lớn.
        { goc: "t3.l4", do: [] },   // Cốm: Nếp đau bụng từ sáng. Đây không phải bí mật vui.
        { goc: "t3.l5", do: [] },   // Sao Ước: Vậy mình báo người lớn ngay!
        { goc: "t3.l6", do: [] },   // Nếp: Nhưng cậu hứa với tớ rồi mà…
        { goc: "t3.l7", do: [] },   // Cốm: Tớ thương cậu, nên tớ phải nói.
      ] },
    { zone: "b", light: 'day', title: "Kể với Mẹ", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Cốm: Mẹ ơi, Nếp đau bụng từ sáng mà không dám nói ạ.
        { goc: "t4.l2", do: [] },   // Mẹ: Cảm ơn con đã kể với mẹ. Kể ra là đúng rồi.
        { goc: "t4.l3", do: [] },   // Dẫn truyện: Mẹ ngồi xuống cạnh Nếp, nói thật nhẹ nhàng.
        { goc: "t4.l4", do: [] },   // Mẹ: Cháu không bị mắng đâu. Cháu đau ở chỗ nào, chỉ bác xem nào?
        { goc: "t4.l5", do: [] },   // Nếp: Đau ở đây ạ. Cháu sợ mẹ cháu lo.
        { goc: "t4.l6", do: [] },   // Mẹ: Mẹ cháu thương cháu, mẹ muốn biết ngay. Bác gọi mẹ cháu tới đón nhé.
        { goc: "t4.l7", do: [] },   // Kính Lúp: Manh mối đây: bạn đau thì báo người lớn ngay!
      ] },
    { zone: "c", light: 'day', title: "Ngồi nghỉ chờ mẹ", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Dẫn truyện: Mẹ cho Nếp ngồi nghỉ chỗ mát, rồi gọi điện cho mẹ Nếp.
        { goc: "t5.l2", do: [] },   // Mẹ: Bác không tự cho cháu uống thuốc. Mẹ cháu sẽ hỏi bác sĩ nhé.
        { goc: "t5.l3", do: [] },   // Nếp: Cảm ơn Cốm. Nói ra rồi, tớ thấy đỡ lo hơn.
        { goc: "t5.l4", do: [] },   // Kem: Còn bí mật bánh tặng Bông, mình vẫn giữ nhé!
        { goc: "t5.l5", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Bạn đau thì báo người lớn ngay.
        { goc: "t5.l6", do: [] },   // Dẫn truyện: Trang sổ sáng lên, lấp lánh.
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Rồi trang sổ bay về phía Phòng thủ công nhà Én.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Vụ án Bí Mật Của Nếp!
      ] },
  ],
};
