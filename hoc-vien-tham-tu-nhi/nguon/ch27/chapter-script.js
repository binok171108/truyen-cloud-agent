// Chương 27 · Học Cách Khen Ngợi. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 27, id: 'thamtu-ch27', v: 1, icon: '📖',
  cast: ["khoai","nep","en"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Chiếc thuyền giấy", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Sáng Chủ nhật, Nếp đã khoẻ, sang Phòng thủ công nhà Én chơi cùng các bạn.
        { goc: "t1.l2", do: [] },   // Dẫn truyện: Khoai gấp xong một chiếc thuyền giấy nhỏ, có ngôi sao vàng ở mạn.
        { goc: "t1.l3", do: [] },   // Khoai: Các cậu xem này, thuyền của tớ đấy!
        { goc: "t1.l4", do: [] },   // Nếp: Thuyền gì mà bé tí. Chẳng đẹp gì cả.
        { goc: "t1.l5", do: [] },   // Dẫn truyện: Khoai đặt thuyền xuống, cúi đầu, không gấp nữa.
        { goc: "t1.l6", do: [] },   // Sao Ước: Khoai buồn rồi. Chuyện gì vừa xảy ra thế?
        { goc: "t1.l7", do: [] },   // Cốm: Vụ án mới: vì sao Khoai không muốn gấp nữa?
      ] },
    { zone: "a", light: 'day', title: "Nếp gấp thẳng tắp", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Nếp gấp thẳng tắp, ngôi sao tô rất cẩn thận.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Manh mối chỉ là gợi ý thôi nhé! Hỏi các bạn xem nào.
        { goc: "t2.l3", do: [] },   // Cốm: Khoai, cậu thấy thế nào?
        { goc: "t2.l4", do: [] },   // Khoai: Tớ gấp mãi mới xong. Nghe bạn chê, tớ buồn lắm.
        { goc: "t2.l5", do: [] },   // Nếp: Tớ chỉ muốn thuyền to hơn thôi mà. Tớ không định làm Khoai buồn.
        { goc: "t2.l6", do: [] },   // Én: À, Nếp muốn góp ý, nhưng nói chưa khéo.
        { goc: "t2.l7", do: [] },   // Sao Ước: Góp ý thế nào cho khéo nhỉ?
      ] },
    { zone: "b", light: 'day', title: "Khen trước, góp ý sau", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Én: Hôm qua tớ vẽ tranh. Khoai khen màu trời của tớ đẹp quá.
        { goc: "t3.l2", do: [] },   // Én: Rồi Khoai bảo: mình thử vẽ thêm ông mặt trời nhé? Tớ vui, vẽ thêm ngay.
        { goc: "t3.l3", do: [] },   // Sao Ước: À! Khen trước, góp ý nhẹ sau!
        { goc: "t3.l4", do: [] },   // Kính Lúp: Khen thật lòng, nói rõ bạn làm tốt điều gì nhé.
        { goc: "t3.l5", do: [] },   // Cốm: Khen cả cố gắng của bạn nữa. Khoai gấp mãi mới xong mà.
        { goc: "t3.l6", do: [] },   // Nếp: Nhưng tớ không biết nói thế nào…
        { goc: "t3.l7", do: [] },   // Cốm: Cậu nhìn kỹ thuyền xem, Khoai làm tốt điều gì?
      ] },
    { zone: "b", light: 'day', title: "Lời xin lỗi", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Dẫn truyện: Nếp ngượng đỏ mặt, đứng im một lúc.
        { goc: "t4.l2", do: [] },   // Nếp: Khoai ơi, tớ xin lỗi. Lúc nãy tớ nói làm cậu buồn.
        { goc: "t4.l3", do: [] },   // Nếp: Nếp gấp của cậu thẳng tắp. Ngôi sao vàng xinh ghê!
        { goc: "t4.l4", do: [] },   // Khoai: Thật hả? Cảm ơn Nếp nhé.
        { goc: "t4.l5", do: [] },   // Dẫn truyện: Khoai ngẩng lên, mỉm cười, cầm thuyền lên.
        { goc: "t4.l6", do: [] },   // Kính Lúp: Manh mối đây: lời khen cụ thể làm bạn vui!
        { goc: "t4.l7", do: [] },   // Én: Giờ Nếp góp ý nhẹ nhàng được rồi đấy.
      ] },
    { zone: "c", light: 'day', title: "Hai chiếc thuyền", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Nếp: Mình gấp thêm một chiếc to hơn, cho thuyền có bạn nhé?
        { goc: "t5.l2", do: [] },   // Khoai: Hay quá! Cậu gấp cùng tớ nhé.
        { goc: "t5.l3", do: [] },   // Dẫn truyện: Hai bạn cùng gấp. Chiếc thuyền to đứng cạnh chiếc thuyền nhỏ.
        { goc: "t5.l4", do: [] },   // Kính Lúp: Khen thật lòng trước, góp ý nhẹ nhàng sau. Vụ án giải xong rồi!
        { goc: "t5.l5", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Khen cụ thể trước, góp ý nhẹ sau.
        { goc: "t5.l6", do: [] },   // Dẫn truyện: Trang sổ sáng lên. Thêm ba vụ án nữa đã xong!
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Rồi trang sổ bay về phía Cổng Trường học của Tí.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Vụ án Chiếc Thuyền Giấy!
      ] },
  ],
};
