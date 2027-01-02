// Chương 23 · Nỗi Buồn Chia Xa. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 23, id: 'thamtu-ch23', v: 1, icon: '📖',
  cast: ["mit","may"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Chiều ở Vườn Cún", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Chiều thứ Tư, Cốm sang Vườn Cún nhà Bông chơi.
        { goc: "t1.l2", do: [] },   // Dẫn truyện: Trên ghế dài dây leo hồng, Mây ngồi một mình, cúi đầu.
        { goc: "t1.l3", do: [] },   // Dẫn truyện: Một đám mây nhỏ màu xanh bay lơ lửng trên đầu Mây.
        { goc: "t1.l4", do: [] },   // Mít: Bụi tiên ơi! Mây Buồn xuất hiện rồi kìa!
        { goc: "t1.l5", do: [] },   // Sao Ước: Vì sao Mây lại buồn thế nhỉ?
        { goc: "t1.l6", do: [] },   // Cốm: Vụ án mới: điều gì làm Mây buồn?
        { goc: "t1.l7", do: [] },   // Mít: Mình nhẹ nhàng lại gần thôi nhé.
      ] },
    { zone: "a", light: 'day', title: "Quả bóng của Bơ", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Mây đang ôm một quả bóng nhỏ in dấu chân cún.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Manh mối chỉ là gợi ý thôi nhé! Muốn biết thì phải hỏi bạn.
        { goc: "t2.l3", do: [] },   // Cốm: Mây ơi, tớ ngồi cạnh cậu được không?
        { goc: "t2.l4", do: [] },   // Mây: Ừ, cậu ngồi đi.
        { goc: "t2.l5", do: [] },   // Sao Ước: Cậu thấy thế nào? Kể cho tụi tớ nghe nhé.
        { goc: "t2.l6", do: [] },   // Mây: Bơ, cún nhà tớ, bị ốm. Bơ phải ở lại phòng khám vài ngày.
        { goc: "t2.l7", do: [] },   // Mây: Đây là quả bóng Bơ thích nhất. Tớ nhớ Bơ lắm.
      ] },
    { zone: "b", light: 'day', title: "Ngồi nghe bạn", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Cốm: Thôi đừng buồn nữa, mình đi chơi cầu trượt đi!
        { goc: "t3.l2", do: [] },   // Mây: Tớ chưa muốn chơi đâu…
        { goc: "t3.l3", do: [] },   // Mít: Bụi tiên ơi, khoan đã! Bạn đang buồn, mình ngồi nghe bạn trước.
        { goc: "t3.l4", do: [] },   // Dẫn truyện: Cốm ngồi yên, nhìn Mây và lắng nghe.
        { goc: "t3.l5", do: [] },   // Mây: Bác sĩ thú y đang chăm Bơ. Mẹ bảo Bơ sẽ khoẻ dần.
        { goc: "t3.l6", do: [] },   // Cốm: Xa Bơ, cậu buồn là đúng rồi. Tớ ở đây với cậu.
        { goc: "t3.l7", do: [] },   // Dẫn truyện: Mây Buồn nhỏ lại một chút.
      ] },
    { zone: "b", light: 'day', title: "Khóc cũng được", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Dẫn truyện: Bỗng Mây bật khóc.
        { goc: "t4.l2", do: [] },   // Mây: Tớ khóc thế này, có xấu không?
        { goc: "t4.l3", do: [] },   // Cốm: Không đâu. Buồn thì khóc cũng được mà.
        { goc: "t4.l4", do: [] },   // Kính Lúp: Ai cũng có lúc buồn. Buồn là bình thường.
        { goc: "t4.l5", do: [] },   // Cốm: Tớ ôm cậu một cái nhé?
        { goc: "t4.l6", do: [] },   // Mây: Ừ. Cảm ơn Cốm.
        { goc: "t4.l7", do: [] },   // Dẫn truyện: Cốm ôm Mây thật nhẹ. Mít nép vào bên cạnh.
      ] },
    { zone: "c", light: 'day', title: "Thiệp tặng Bơ", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Mít: Bụi tiên ơi! Mình vẽ thiệp tặng Bơ đi!
        { goc: "t5.l2", do: [] },   // Dẫn truyện: Ba bạn vẽ chú cún Bơ và một trái tim thật to.
        { goc: "t5.l3", do: [] },   // Mây: Chiều nay mẹ đưa tớ đi thăm Bơ. Tớ sẽ mang thiệp này.
        { goc: "t5.l4", do: [] },   // Dẫn truyện: Mây Buồn rơi một cơn mưa bụi lấp lánh rồi tan mất.
        { goc: "t5.l5", do: [] },   // Kính Lúp: Ngồi cạnh, lắng nghe, hỏi rồi mới ôm. Vụ án giải xong rồi!
        { goc: "t5.l6", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Bạn buồn thì ngồi cạnh, lắng nghe.
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Trang sổ sáng lên, rồi bay về phía Đảo Nghỉ Ngơi.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Vụ án Mây Buồn!
      ] },
  ],
};
