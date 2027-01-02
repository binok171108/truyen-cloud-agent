// Chương 29 · Đại Hội Siêu Anh Hùng Cảm Xúc. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 29, id: 'thamtu-ch29', v: 1, icon: '📖',
  cast: ["bong","bap","may"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Lâu đài cát", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Sáng sớm Chủ nhật, cả đội ra Bãi Mỹ Khê. Mẹ Cốm ngồi trên cát khô gần đó, trông các bạn.
        { goc: "t1.l2", do: [] },   // Bông: Hôm nay là Đại Hội Siêu Anh Hùng Cảm Xúc! Mình xây lâu đài trước nhé.
        { goc: "t1.l3", do: [] },   // Dẫn truyện: Bông cắm chiếc vỏ sò hồng lên đỉnh tháp. Lâu đài đẹp quá!
        { goc: "t1.l4", do: [] },   // Dẫn truyện: Ào! Một con sóng to tràn lên. Tháp lâu đài đổ, vỏ sò biến mất.
        { goc: "t1.l5", do: [] },   // Dẫn truyện: Bắp giậm chân. Mây lùi lại, run run. Bông mếu máo.
        { goc: "t1.l6", do: [] },   // Dẫn truyện: Ba đám mây bay lên: Mây Giận, Mây Sợ, Mây Buồn!
        { goc: "t1.l7", do: [] },   // Cốm: Vụ án mới: làm sao để mây dịu đi?
      ] },
    { zone: "a", light: 'day', title: "Ba đám mây", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Mây Giận đỏ, Mây Sợ tím, Mây Buồn xanh.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Mây không xấu đâu. Mây chỉ cho biết bạn đang thấy gì. Manh mối chỉ là gợi ý thôi nhé!
        { goc: "t2.l3", do: [] },   // Bông: Mình hỏi nhau nhé. Cậu thấy thế nào?
        { goc: "t2.l4", do: [] },   // Bắp: Tớ giận! Tớ xây mãi mà sóng làm đổ hết.
        { goc: "t2.l5", do: [] },   // Mây: Tớ sợ sóng to lắm.
        { goc: "t2.l6", do: [] },   // Bông: Còn tớ buồn. Vỏ sò hồng của tớ mất rồi.
        { goc: "t2.l7", do: [] },   // Sao Ước: Ba bạn đều có mây. Mình làm gì đây?
      ] },
    { zone: "b", light: 'day', title: "Chọn cách làm dịu", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Cốm: Giận, sợ, buồn đều bình thường. Mình chọn cách làm dịu nhé!
        { goc: "t3.l2", do: [] },   // Bắp: Tớ nhớ rồi: hít thật sâu, đếm đến mười.
        { goc: "t3.l3", do: [] },   // Dẫn truyện: Bắp hít vào, thở ra, đếm một, hai… đến mười. Mây Giận nhỏ dần.
        { goc: "t3.l4", do: [] },   // Mây: Sóng to làm tớ sợ. Tớ lùi lên cát khô, ngồi cạnh cô nhé.
        { goc: "t3.l5", do: [] },   // Dẫn truyện: Mây ngồi cạnh mẹ Cốm, thở thật chậm. Mây Sợ nhỏ dần.
        { goc: "t3.l6", do: [] },   // Sao Ước: Hai mây nhỏ rồi! Còn Mây Buồn của Bông.
        { goc: "t3.l7", do: [] },   // Bông: Tớ vẫn buồn lắm…
      ] },
    { zone: "b", light: 'day', title: "Mây Buồn, Mây Ghen", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Dẫn truyện: Bông khóc. Mây Buồn càng lúc càng to.
        { goc: "t4.l2", do: [] },   // Bắp: Đừng khóc nữa! Có cái vỏ sò thôi mà.
        { goc: "t4.l3", do: [] },   // Cốm: Buồn thì khóc cũng được. Tớ ngồi cạnh cậu nhé.
        { goc: "t4.l4", do: [] },   // Dẫn truyện: Cốm và Mây ôm Bông, lắng nghe Bông kể về vỏ sò. Mây Buồn nhỏ dần.
        { goc: "t4.l5", do: [] },   // Kính Lúp: Tớ soi thấy rồi! Một mép hồng nhô lên trong cát.
        { goc: "t4.l6", do: [] },   // Dẫn truyện: Bông reo lên. Cốm cũng muốn có vỏ sò đẹp thế, Mây Ghen bay lên.
        { goc: "t4.l7", do: [] },   // Cốm: Tớ thấy ghen khi vỏ sò đẹp không phải của tớ.
      ] },
    { zone: "c", light: 'day', title: "Siêu anh hùng cảm xúc", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Bông: Cảm ơn cậu đã nói thật. Mình cắm vỏ sò lên lâu đài chung nhé!
        { goc: "t5.l2", do: [] },   // Dẫn truyện: Cả đội xây lại lâu đài, xa mép nước hơn. Mây Ghen nhỏ dần.
        { goc: "t5.l3", do: [] },   // Dẫn truyện: Mây Buồn và Mây Ghen tan thành mưa bụi lấp lánh.
        { goc: "t5.l4", do: [] },   // Kính Lúp: Cảm xúc nào cũng bình thường. Chọn cách làm dịu, các cậu là siêu anh hùng!
        { goc: "t5.l5", do: [] },   // Mây: Đại Hội vui quá!
        { goc: "t5.l6", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Cảm xúc nào cũng được, mình chọn cách làm dịu.
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Trang sổ sáng lên, rồi bay về phía Ngũ Hành Sơn.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Đại Hội Siêu Anh Hùng Cảm Xúc!
      ] },
  ],
};
