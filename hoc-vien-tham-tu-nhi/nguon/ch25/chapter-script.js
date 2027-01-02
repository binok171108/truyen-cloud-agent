// Chương 25 · An Toàn Giao Thông Cổng Trường. Bộ xương tự sinh, còn phải dựng.
export const CHAPTER_SCRIPT = {
  n: 25, id: 'thamtu-ch25', v: 1, icon: '📖',
  cast: ["ti","ba","may"],   // vai trong lời cũ; vai không cần hình (tiếng loa…) thì bỏ, vai của hãng khác thì đổi ở loi/doi-vai.json trước
  props: {}, dress: [],
  scenes: [
    { zone: "a", light: 'day', title: "Cổng trường bên kia đường", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t1.c1", at: 'com' }, { goc: "t1.c2", at: 'com' }, { goc: "t1.c3", at: 'com' }],
      beats: [
        { goc: "t1.l1", do: [] },   // Dẫn truyện: Sáng thứ Hai, Ba dắt Cốm, Mây và Tí đi học trên vỉa hè Phố Đảo Đồng Hồ.
        { goc: "t1.l2", do: [] },   // Dẫn truyện: Cổng trường ở ngay bên kia đường. Xe cộ chạy qua lại.
        { goc: "t1.l3", do: [] },   // Tí: Cổng trường kia rồi! Tớ chạy thẳng qua đây cho nhanh!
        { goc: "t1.l4", do: [] },   // Ba: Tí, cháu đứng lại trên vỉa hè chờ cả nhóm nhé.
        { goc: "t1.l5", do: [] },   // Mây: Đường đông xe lắm, Tí ơi.
        { goc: "t1.l6", do: [] },   // Sao Ước: Đi qua đường ở chỗ nào mới an toàn nhỉ?
        { goc: "t1.l7", do: [] },   // Cốm: Vụ án mới: lối qua đường an toàn ở đâu?
      ] },
    { zone: "a", light: 'day', title: "Vạch trắng", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t2.c1", at: 'com' }, { goc: "t2.c2", at: 'com' }, { goc: "t2.c3", at: 'com' }],
      beats: [
        { goc: "t2.l1", do: [] },   // Kính Lúp: Tớ soi rồi! Phía trước có những vạch trắng kẻ ngang đường.
        { goc: "t2.l2", do: [] },   // Kính Lúp: Manh mối chỉ là gợi ý thôi nhé! Hỏi Ba Cốm xem nào.
        { goc: "t2.l3", do: [] },   // Cốm: Ba ơi, vạch trắng kia để làm gì ạ?
        { goc: "t2.l4", do: [] },   // Ba: Đó là vạch sang đường. Người đi bộ qua đường ở chỗ có vạch trắng hoặc có đèn, con ạ.
        { goc: "t2.l5", do: [] },   // Mây: Cột đèn kia có hình người nhỏ nữa kìa!
        { goc: "t2.l6", do: [] },   // Tí: Vậy mình đi thêm mấy bước tới vạch trắng nhé.
        { goc: "t2.l7", do: [] },   // Sao Ước: Lối qua đường an toàn ở đây rồi!
      ] },
    { zone: "b", light: 'day', title: "Hình người màu đỏ", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t3.c1", at: 'com' }, { goc: "t3.c2", at: 'com' }, { goc: "t3.c3", at: 'com' }],
      beats: [
        { goc: "t3.l1", do: [] },   // Dẫn truyện: Cả nhóm tới chỗ vạch trắng. Đèn hình người đang sáng màu đỏ.
        { goc: "t3.l2", do: [] },   // Tí: Đèn đỏ rồi. Sao mình phải đứng chờ ạ, bác?
        { goc: "t3.l3", do: [] },   // Ba: Đèn đỏ là chưa được đi. Đèn xanh mới được đi, cháu ạ.
        { goc: "t3.l4", do: [] },   // Ba: Qua đường thì các cháu nắm tay bác nhé.
        { goc: "t3.l5", do: [] },   // Mây: Cháu nắm tay bác rồi ạ!
        { goc: "t3.l6", do: [] },   // Cốm: Con nắm tay bên này ạ.
        { goc: "t3.l7", do: [] },   // Sao Ước: Mình đứng trên vỉa hè, chờ đèn xanh.
      ] },
    { zone: "b", light: 'day', title: "Sắp muộn rồi", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t4.c1", at: 'com' }, { goc: "t4.c2", at: 'com' }, { goc: "t4.c3", at: 'com' }],
      beats: [
        { goc: "t4.l1", do: [] },   // Dẫn truyện: Trống trường vang lên: tùng, tùng, tùng.
        { goc: "t4.l2", do: [] },   // Tí: Muộn mất rồi! Đèn vẫn đỏ, mình chạy nhanh qua thôi!
        { goc: "t4.l3", do: [] },   // Mây: Tí ơi, nắm tay tớ. Mình chờ đèn xanh đã.
        { goc: "t4.l4", do: [] },   // Ba: Muộn một chút, bác sẽ nói với cô giáo. Đi an toàn mới là quan trọng nhất.
        { goc: "t4.l5", do: [] },   // Dẫn truyện: Tí thở ra một hơi, rồi đứng yên chờ.
        { goc: "t4.l6", do: [] },   // Kính Lúp: Manh mối đây: đèn đỏ thì đứng chờ, dù đang vội!
        { goc: "t4.l7", do: [] },   // Cốm: Vội mấy cũng không chạy qua đường.
      ] },
    { zone: "c", light: 'day', title: "Đèn xanh rồi", startActors: { com: { x: 0, z: 0, yaw: 0 } },
      cham: [{ goc: "t5.c1", at: 'com' }, { goc: "t5.c2", at: 'com' }, { goc: "t5.c3", at: 'com' }],
      beats: [
        { goc: "t5.l1", do: [] },   // Dẫn truyện: Đèn hình người chuyển sang màu xanh.
        { goc: "t5.l2", do: [] },   // Ba: Các cháu nhìn bên trái, nhìn bên phải xem có xe đang tới không nhé.
        { goc: "t5.l3", do: [] },   // Dẫn truyện: Cả nhóm nắm tay Ba, đi trên vạch trắng sang bên kia đường.
        { goc: "t5.l4", do: [] },   // Kính Lúp: Vạch trắng, đèn xanh, nhìn hai bên, nắm tay người lớn. Vụ án giải xong rồi!
        { goc: "t5.l5", do: [] },   // Cốm: Tớ ghi vào Sổ Thám Tử: Qua đường ở vạch trắng, nắm tay người lớn.
        { goc: "t5.l6", do: [] },   // Dẫn truyện: Trang sổ sáng lên, lấp lánh.
        { goc: "t5.l7", do: [] },   // Dẫn truyện: Rồi trang sổ bay về phía Đảo Ngon Miệng.
        { text: "Mấy câu hỏi nhỏ nào!", do: [], interactive: { type: 'quiz' } },
        { goc: 'ket', do: [] },   // Sổ Thám Tử có thêm: Vụ án Lối Qua Đường!
      ] },
  ],
};
