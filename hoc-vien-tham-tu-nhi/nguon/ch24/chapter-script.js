// Chương 24 · Quái Vật Nghiện Màn Hình. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 24, id: 'thamtu-ch24', v: 1, icon: '📖',
  cast: ["nhim","xu"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Màn hình sáng mãi", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Sáng thứ Bảy, Cốm sang Đảo Nghỉ Ngơi rủ Nhím ra chơi bóng.
        { goc: "t1.l2", do: [] },   // Dẫn truyện: Nhím nằm trên nệm, mắt dán vào máy chơi game cầm tay.
        { goc: "t1.l3", do: [] },   // Cốm: Nhím ơi, ra bãi cỏ chơi bóng với tớ đi!
        { goc: "t1.l4", do: [] },   // Nhím: Đợi tí! Tớ đang chơi dở mà.
        { goc: "t1.l5", do: [] },   // Xù: Hì hì… Nhím chơi từ sáng sớm rồi đấy.
        { goc: "t1.l6", do: [] },   // Sao Ước: Có quái vật nào giữ Nhím trong màn hình à?
        { goc: "t1.l7", do: [] },   // Cốm: Vụ án mới: Quái Vật Màn Hình ở đâu?
      ] },
    { zone: "a", light: 'day', title: "Cái ngáp", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Nhím dụi mắt, ngáp liền ba cái.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Manh mối chỉ là gợi ý thôi nhé! Hỏi Nhím xem nào.
        { goc: "t2.l3", do: [] },   // Cốm: Nhím, cậu buồn ngủ à?
        { goc: "t2.l4", do: [] },   // Nhím: Tối qua tớ chơi game trên giường, mãi mới ngủ được.
        { goc: "t2.l5", do: [] },   // Xù: Hì hì… Tớ cũng ngáp nè, vì tớ vừa ngủ trưa dậy.
        { goc: "t2.l6", do: [] },   // Cốm: Chơi máy sát giờ đi ngủ thì khó ngủ đấy, Nhím.
        { goc: "t2.l7", do: [] },   // Sao Ước: Quái Vật Màn Hình lấy mất giấc ngủ rồi!
      ] },
    { zone: "b", light: 'day', title: "Thêm năm phút", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Cốm: Mình tắt máy, ra ngoài chơi nhé?
        { goc: "t3.l2", do: [] },   // Nhím: Thêm năm phút nữa thôi!
        { goc: "t3.l3", do: [] },   // Dẫn truyện: Năm phút trôi qua. Rồi thêm năm phút nữa.
        { goc: "t3.l4", do: [] },   // Dẫn truyện: Quả bóng của Cốm lăn tới chân Nhím. Nhím chẳng nhìn thấy.
        { goc: "t3.l5", do: [] },   // Sao Ước: Nhím không thấy bọn mình luôn kìa.
        { goc: "t3.l6", do: [] },   // Xù: Hì hì… Cả buổi sáng Nhím chưa đứng dậy lần nào.
        { goc: "t3.l7", do: [] },   // Cốm: Mình không giật máy của bạn. Mình nói nhẹ nhàng thôi.
      ] },
    { zone: "b", light: 'day', title: "Dừng lại khó lắm", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Cốm: Nhím ơi, mắt cậu mỏi rồi. Mình nghỉ máy nhé.
        { goc: "t4.l2", do: [] },   // Nhím: Cậu đừng làm phiền! Tớ sắp qua màn rồi!
        { goc: "t4.l3", do: [] },   // Dẫn truyện: Nhím nói to, rồi im lặng. Nhím lại dụi mắt.
        { goc: "t4.l4", do: [] },   // Nhím: Tớ xin lỗi Cốm. Tớ cáu vì không muốn dừng.
        { goc: "t4.l5", do: [] },   // Cốm: Không sao đâu. Dừng lại khó lắm, tớ hiểu mà.
        { goc: "t4.l6", do: [] },   // Kính Lúp: Manh mối đây: chơi lâu quá, không hẹn giờ, đó là Quái Vật Màn Hình!
        { goc: "t4.l7", do: [] },   // Cốm: Ở nhà, ba mẹ và tớ cùng hẹn giờ chơi máy.
      ] },
    { zone: "c", light: 'day', title: "Ra ngoài chơi", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Nhím: Về nhà, tớ sẽ cùng ba mẹ hẹn giờ. Tối thì cất máy trước giờ ngủ.
        { goc: "t5.l2", do: [] },   // Dẫn truyện: Nhím tắt máy, đặt lên kệ sách cạnh đèn vàng.
        { goc: "t5.l3", do: [] },   // Dẫn truyện: Cả nhóm chạy ra bãi cỏ, chuyền bóng cười vang.
        { goc: "t5.l4", do: [] },   // Kính Lúp: Hẹn giờ cùng ba mẹ, ra ngoài chơi. Vụ án giải xong rồi!
        { goc: "t5.l5", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Hẹn giờ màn hình cùng ba mẹ.
        { goc: "t5.l6", do: [] },   // Dẫn truyện: Trang sổ sáng lên. Thêm ba vụ án nữa đã xong!
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Rồi trang sổ bay về phía Phố Đảo Đồng Hồ.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Vụ án Quái Vật Màn Hình!
      ] },
  ],
};
