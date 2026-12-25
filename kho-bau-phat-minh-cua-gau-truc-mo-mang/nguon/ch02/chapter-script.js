// Kho Báu Phát Minh Của Gấu Trúc Mơ Màng — Chương 2: Miếng dán Velcro học từ hạt ké (George de Mestral, 1941)
// Story Kit v9: một thế giới 3D liền nhau. Lời thoại, tương tác, câu hỏi giữ bản đã duyệt 2026-12-21; chỉ sửa một câu:
//   s3-b1 "Tối hôm ấy trong xưởng nhỏ" -> "Chiều tối hôm ấy trong xưởng nhỏ" (cảnh dựng lúc chạng vạng).
// Ba khu trên cùng một lối đi: bến gỗ Đảo Cún X = -9,4 · đồng cỏ núi Jura X = 0 · xưởng ông de Mestral X = 9,4.
// Nguồn: WIPO "The Velcro IP story" https://www.wipo.int/es/web/ip-advantage/w/stories/the-velcro-ip-story
//        Lemelson-MIT "George de Mestral" https://lemelson.mit.edu/resources/george-de-mestral
//
// Lồng tiếng: mỗi câu có `id` cố định (không đổi khi sửa cảnh), `voice` (mã giọng), `speaker` và `text`.
// Câu hỏi ôn tập có id riêng (…-q1, …-q2). Danh sách gọn cho máy đọc: tts-lines.json.

const B = -9.4;  // bến gỗ
const X = 9.4;   // xưởng
const b = (x, z) => [B + x, z];
const w = (x, z) => [X + x, z];

export const CHAPTER_SCRIPT = {
  id: 'phatminh-ch02-v9',
  bookId: 'phatminh',
  title: 'Chương 2: Miếng Dán Velcro Học Từ Hạt Ké Bám Lông Chó',
  palettePreset: 'a-day-out-meadow',
  theme: {
    exposure: 0.96,
    sunColor: '#fff4dc',
    sunIntensity: 1.12,
    sunDir: [-6.0, 9.0, 7.5],
    clearColor: [0.46, 0.79, 0.92],
  },
  cast: [
    { id: 'com', label: 'Cốm', type: 'glb', url: './models/cast/com.glb?v=3', height: 0.82 },
    { id: 'doozie', label: 'Doozie', type: 'glb', url: './models/cast/doozie.glb?v=3', height: 0.86 },
    { id: 'gautruc', label: 'Gấu Trúc Mơ Màng', type: 'glb', url: './models/cast/gautruc.glb?v=3', height: 0.92 },
    { id: 'demestral', label: 'Ông de Mestral', type: 'glb', url: './models/cast/demestral.glb?v=3', height: 1.12 },
    { id: 'cun', label: 'Cún', type: 'glb', url: './models/cast/cun.glb?v=3', height: 0.52 },
    { id: 'sao', label: 'Sao Ước', type: 'glb', url: './models/cast/sao.glb?v=3', height: 0.42, hover: true, yHover: 1.55 },
  ],

  scenes: [
    // ───────── Cảnh 1 — Trang 2 ghi nhầm (bến gỗ Đảo Cún, sáng) ─────────
    {
      id: 's1', title: 'Trang hai và chú nhện thợ may', zone: 'pier', light: 'pier',
      camera: { target: [B - 0.05, 0.76, -0.5], yaw: 2.0, pitch: 9.0, dist: 4.9, fov: 40 },
      startActors: {
        com: { x: B - 0.95, z: 0.1, yaw: 150 },
        doozie: { x: B + 1.45, z: 0.3, yaw: -40 },
        gautruc: { x: B - 3.6, z: 0.35, yaw: 85 },
        sao: { x: B + 1.55, y: 1.45, z: -1.0, yaw: -25 },
      },
      state: { so: 'sai' },
      beats: [
        {
          id: 'phatminh-ch02-s1-b1', voice: 'ke', speaker: 'Dẫn truyện',
          focus: { target: [B - 0.1, 0.72, -0.3], yaw: 6, pitch: 6.5, dist: 3.9, fov: 38, up: 0.075 },
          text: 'Sáng nay trên bến gỗ Đảo Cún, Cốm ngồi xuống ghế buộc dây giày lần thứ ba. Vừa đứng lên, sợi dây lại tuột ra lòng thòng.',
          do: [
            ['interact', 'com', { at: b(-0.62, -0.46), face: 'giay_day', pose: 'bendPull', wait: 700, then: [['state', 'giay_day', 'tuot']], after: 'gasp', afterFace: b(0.2, 1.4) }],
            ['face', 'doozie', 'com'],
          ],
        },
        {
          id: 'phatminh-ch02-s1-b2', voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [B - 0.45, 0.66, -0.1], yaw: -4, pitch: 8, dist: 3.8, fov: 38, up: 0.075 },
          text: 'Oáp... Chào hai bạn! Trang hai cuốn sổ của tôi ghi rõ: miếng dán giày là do một chú nhện thợ may dệt giúp Cốm đấy!',
          do: [
            ['state', 'giay_day', 'tuot'],
            ['walk', 'gautruc', b(-1.4, 0.1), b(-1.0, 2.6), 1.5],
            ['delay', 1700, ['hold', 'gautruc', 'so']],
            ['delay', 1800, ['pose', 'gautruc', 'holdShow', b(-0.95, 2.6), true]],
            ['delay', 700, ['face', 'com', 'gautruc']],
          ],
        },
        {
          id: 'phatminh-ch02-s1-b3', voice: 'com', speaker: 'Cốm',
          focus: { target: [B - 0.72, 0.64, 0.0], yaw: 6, pitch: 8, dist: 3.1, fov: 38, up: 0.075 },
          text: 'Ơ kìa, nhện chỉ giăng tơ bắt muỗi thôi, làm gì biết may giày! Chắc bạn lại ngủ gật rồi mơ lẫn vào sổ đúng không?',
          do: [['hold', 'gautruc', 'so'], ['pose', 'gautruc', 'holdShow', b(-0.95, 2.6)], ['pose', 'com', 'clap', b(-1.0, 0.9), true]],
        },
        {
          id: 'phatminh-ch02-s1-b4', voice: 'doozie', speaker: 'Doozie',
          focus: { target: [B + 0.12, 0.66, -0.2], yaw: -5, pitch: 8, dist: 3.8, fov: 38, up: 0.075 },
          text: 'Để mình lấy cuốn bách khoa vàng trong túi ra xem! Miếng dán giày ra đời nhờ một chú chó và mấy hạt ké nhỏ xíu đấy.',
          do: [['face', 'com', 'doozie']],
          interactive: {
            type: 'action_btn', action: 's1_bach_khoa',
            label: '📖 Doozie lấy bách khoa',
            runningText: '👜 Doozie đang mở túi...',
            doneText: '✅ Mở sách rồi! Chạm màn hình để tiếp tục',
            doneDelayMs: 2600,
            do: [
              ['interact', 'doozie', {
                at: b(1.08, -0.46), face: 'tuivai', pose: 'bendPull', speed: 1.8, wait: 420,
                then: [['state', 'tuivai', 'mo'], ['delay', 420, ['hold', 'doozie', 'bachkhoa']]],
                after: 'holdShow', afterFace: b(0.5, 2.6),
              }],
            ],
          },
        },
        {
          id: 'phatminh-ch02-s1-b5', voice: 'sao', speaker: 'Sao Ước',
          focus: { target: [B - 0.1, 0.80, -0.1], yaw: 2, pitch: 7, dist: 4.1, fov: 38, up: 0.075 },
          text: 'Lấp lánh! Cả nhóm bám theo ánh sao nhé, mình đưa các bạn tới dãy núi Jura ở Thụy Sĩ, vào một sáng mùa hè năm 1941!',
          do: [
            ['state', 'tuivai', 'mo'],
            ['hold', 'doozie', 'bachkhoa'],
            ['pose', 'doozie', 'holdShow', b(0.4, 2.6)],
            ['fly', 'sao', [B + 0.35, 1.5, 0.15], b(0.35, 3.0), 1.4],
            ['delay', 1200, ['fx', [B + 0.35, 1.5, 0.2]]],
            ['delay', 1300, ['pose', 'com', 'cheer', b(0, 3)]],
            ['delay', 1400, ['pose', 'gautruc', 'cheer', b(-0.9, 3)]],
          ],
        },
      ],
    },

    // ───────── Cảnh 2 — Hạt ké bám lông chó (núi Jura, sáng hè 1941) ─────────
    {
      id: 's2', title: 'Hạt ké trên núi Jura', zone: 'jura', light: 'jura', travelMs: 4000,
      camera: { target: [-0.1, 0.74, -0.4], yaw: -2.0, pitch: 8.5, dist: 5.0, fov: 41 },
      startActors: {
        com: { x: -1.0, z: -0.35, yaw: 35 },
        doozie: { x: -1.75, z: 0.2, yaw: 40 },
        gautruc: { x: -2.45, z: -0.15, yaw: 40 },
        demestral: { x: -0.75, z: 0.95, yaw: 85 },
        cun: { x: 0.0, z: 1.0, yaw: 85 },
        sao: { x: -1.6, y: 1.5, z: -0.6, yaw: 20 },
      },
      state: { hatke: 'an' },
      beats: [
        {
          id: 'phatminh-ch02-s2-b1', voice: 'ke', speaker: 'Dẫn truyện',
          focus: { target: [-0.45, 0.68, 0.1], yaw: 4, pitch: 8, dist: 4.4, fov: 38, up: 0.075 },
          text: 'Năm 1941, kỹ sư người Thụy Sĩ George de Mestral dắt chú chó lông xù đi dạo trên núi Jura. Cún chạy tung tăng phía trước.',
          do: [
            ['walk', 'cun', [0.55, 0.45], [1.6, 0.2], 1.7],
            ['walk', 'demestral', [-0.15, 0.4], 'bui_nguubang', 1.2],
            ['delay', 500, ['face', 'com', 'demestral']],
            ['delay', 500, ['face', 'doozie', 'demestral']],
          ],
        },
        {
          id: 'phatminh-ch02-s2-b2', voice: 'com', speaker: 'Cốm',
          focus: { target: [0.1, 0.66, 0.1], yaw: -6, pitch: 8, dist: 3.9, fov: 38, up: 0.075 },
          text: 'Phía trước có một bụi cây lá to, đầy những quả tròn gai tím. Bé bấm nút để cún chạy qua bụi cây xem sao nhé!',
          do: [['pose', 'com', 'pointAt', 'bui_nguubang', true]],
          interactive: {
            type: 'action_btn', action: 's2_cun_chay',
            label: '🐕 Cho cún chạy qua bụi cây',
            runningText: '🌿 Cún đang lao qua bụi ngưu bàng...',
            doneText: '😮 Hạt ké bám đầy lông! Chạm màn hình để tiếp tục',
            doneDelayMs: 4200,
            do: [['call', 'cunQuaBui'], ['delay', 900, ['walk', 'demestral', [0.35, -0.1], 'bui_nguubang', 1.2]], ['delay', 2300, ['state', 'hatke', 'bamQuan']]],
          },
        },
        {
          id: 'phatminh-ch02-s2-b3', voice: 'demestral', speaker: 'Ông de Mestral',
          focus: { target: [0.55, 0.56, 0.2], yaw: 4, pitch: 11, dist: 2.7, fov: 36, up: 0.07 },
          text: 'Ôi, hạt ké bám kín lông cún và cả ống quần của ta rồi! Ta gỡ mãi chúng mới chịu rời ra. Sao chúng bám chắc thế nhỉ?',
          do: [
            ['state', 'hatke', 'bamCun'], ['state', 'hatke', 'bamQuan'],
            ['pose', 'demestral', 'gasp', 'cun', true],
          ],
          interactive: {
            type: 'action_btn', action: 's2_go_hat',
            label: '🤏 Ông gỡ một hạt ké',
            runningText: '🐾 Ông đang cúi gỡ hạt ké khỏi lông cún...',
            doneText: '🔎 Ông cầm hạt ké lên xem! Chạm màn hình để tiếp tục',
            doneDelayMs: 3000,
            do: [
              ['interact', 'demestral', {
                at: [0.28, 0.12], face: 'cun', pose: 'bendPull', speed: 1.4, wait: 900,
                then: [['state', 'hatke', 'goMot'], ['hold', 'demestral', 'hatke']],
                after: 'inspectGlasses', afterFace: [0.6, 3.0],
              }],
            ],
          },
        },
        {
          id: 'phatminh-ch02-s2-b4', voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [-0.2, 0.68, 0.1], yaw: 5, pitch: 7, dist: 3.4, fov: 38, up: 0.075 },
          text: 'Chắc trong mỗi hạt ké có một chú nhện tí hon cầm kim khâu chặt vào lông cún! Hì hì, tôi đoán thế có đúng không?',
          do: [
            ['state', 'hatke', 'bamQuan'],
            ['hold', 'demestral', 'hatke'],
            ['pose', 'demestral', 'inspectGlasses', [0.6, 3.0]],
            ['walk', 'gautruc', [-0.42, 0.5], [0.4, 1.0], 1.4],
            ['walk', 'com', [-1.35, -0.4], 'demestral', 1.4],
            ['delay', 1900, ['pose', 'gautruc', 'gasp', [0.2, 1.6], true]],
            ['face', 'doozie', [-0.4, 0.5]],
          ],
        },
        {
          id: 'phatminh-ch02-s2-b5', voice: 'demestral', speaker: 'Ông de Mestral',
          focus: { target: [-0.05, 0.78, 0.1], yaw: -4, pitch: 7, dist: 3.9, fov: 38, up: 0.075 },
          text: 'Không phải nhện đâu! Ta sẽ mang hạt ké này về xưởng, đặt dưới kính hiển vi để nhìn thật kỹ bí mật của nó.',
          do: [
            ['hold', 'demestral', 'hatke'],
            ['pose', 'demestral', 'holdShow', [-0.4, 1.9], true],
            ['delay', 1200, ['fly', 'sao', [1.0, 1.6, -0.1], [1.0, 3], 1.4]],
            ['delay', 2900, ['fx', [1.0, 1.6, 0]]],
          ],
        },
      ],
    },

    // ───────── Cảnh 3 — Dưới kính hiển vi (xưởng nhỏ, chiều tối 1941) ─────────
    {
      id: 's3', title: 'Hàng trăm chiếc móc nhỏ', zone: 'workshop', light: 'dusk', travelMs: 4200, carry: ['hatke'],
      camera: { target: [X + 0.0, 0.74, -0.8], yaw: 2.0, pitch: 9.0, dist: 4.7, fov: 40 },
      startActors: {
        com: { x: X - 1.25, z: -0.8, yaw: 80 },
        doozie: { x: X - 1.6, z: -0.2, yaw: 65 },
        gautruc: { x: X + 1.18, z: -0.85, yaw: -75 },
        demestral: { x: X + 0.36, z: -1.5, yaw: 0, via: [w(-0.86, -0.5), w(-0.86, -1.5)] },
        cun: { x: X + 1.5, z: -0.05, yaw: -60 },
        sao: { x: X - 1.45, y: 1.45, z: -1.2, yaw: 25 },
      },
      state: { bangvai: 'roi' },
      beats: [
        {
          id: 'phatminh-ch02-s3-b1', voice: 'ke', speaker: 'Dẫn truyện',
          focus: { target: [X - 0.02, 0.88, -0.8], yaw: 2, pitch: 7.5, dist: 4.75, fov: 39, up: 0.075 },
          text: 'Chiều tối hôm ấy trong xưởng nhỏ, ông de Mestral đặt hạt ké lên bàn soi. Bé bấm nút để ông ghé mắt nhìn qua kính hiển vi nhé!',
          do: [
            ['hold', 'demestral', 'hatke'],
            ['pose', 'demestral', 'inspectGlasses', 'kinhhienvi'],
            ['face', 'doozie', 'kinhhienvi'],
          ],
          interactive: {
            type: 'action_btn', action: 's3_soi',
            label: '🔬 Soi hạt ké',
            runningText: '👀 Ông đang chỉnh kính hiển vi...',
            doneText: '✨ Thấy rõ rồi! Chạm màn hình để xem gần',
            doneDelayMs: 2600,
            do: [
              ['hold', 'demestral', 'hatke'],
              ['interact', 'demestral', {
                at: w(0.36, -1.48), face: 'kinhhienvi', pose: 'reachTouch', wait: 600,
                then: [['drop', 'demestral'], ['state', 'hatke', 'duoiKinh'], ['state', 'kinhhienvi', 'denSang']],
                after: 'inspectGlasses',
              }],
              ['face', 'com', 'kinhhienvi'],
              ['face', 'gautruc', 'kinhhienvi'],
            ],
          },
        },
        {
          id: 'phatminh-ch02-s3-b2', voice: 'demestral', speaker: 'Ông de Mestral',
          focus: { target: [X + 0.34, 0.625, -1.0], yaw: -20, pitch: 16, dist: 0.9, fov: 19, up: 0.1 },
          text: 'Nhìn này! Mỗi hạt ké có hàng trăm móc nhỏ li ti, cong như lưỡi câu, móc vào những vòng sợi trên lông cún và vải quần.',
          do: [
            ['drop', 'demestral'],
            ['state', 'hatke', 'duoiKinh'],
            ['state', 'kinhhienvi', 'denSang'],
            ['pose', 'demestral', 'inspectGlasses', 'kinhhienvi', true],
          ],
        },
        {
          id: 'phatminh-ch02-s3-b3', voice: 'demestral', speaker: 'Ông de Mestral',
          focus: { target: [X + 0.0, 0.76, -1.05], yaw: 3, pitch: 15, dist: 2.75, fov: 36, up: 0.09 },
          text: 'Ta sẽ làm một băng vải đầy móc nhỏ và một băng vải đầy vòng sợi. Ép hai băng vào nhau, chúng sẽ dính chặt như hạt ké!',
          do: [['walk', 'demestral', w(-0.12, -1.48), 'bang_vong', 1.2, 'idle']],
          interactive: {
            type: 'action_btn', action: 's3_ep_bang',
            label: '🧵 Ép băng móc vào băng vòng',
            runningText: '🤲 Ông đang ép hai băng vải...',
            doneText: '🎉 Dính chặt, kéo ra kêu rẹt! Chạm màn hình để tiếp tục',
            doneDelayMs: 5600,
            do: [
              ['interact', 'demestral', {
                at: w(-0.12, -1.48), face: 'bang_vong', pose: 'reachTouch', speed: 1.4, wait: 300,
                then: [
                  ['hold', 'demestral', 'bang_moc'],
                  ['delay', 900, ['drop', 'demestral']],
                  ['delay', 900, ['state', 'bangvai', 'dinh']],
                  ['delay', 3300, ['state', 'bangvai', 'tach']],
                  ['delay', 4300, ['hold', 'demestral', 'bang_moc']],
                  ['delay', 4400, ['pose', 'demestral', 'holdShow', w(-0.1, 2)]],
                ],
              }],
              ['face', 'doozie', 'bang_vong'],
            ],
          },
        },
        {
          id: 'phatminh-ch02-s3-b4', voice: 'doozie', speaker: 'Doozie',
          focus: { target: [X - 0.55, 0.70, -0.7], yaw: 8, pitch: 8, dist: 3.4, fov: 38, up: 0.075 },
          text: 'Ông thử vải bông trước, rồi đổi sang nylon bền hơn. Năm 1951 ông xin bằng sáng chế cho Velcro: velours là nhung, crochet là móc!',
          do: [
            ['drop', 'demestral'],
            ['state', 'bangvai', 'dinh'],
            ['hold', 'doozie', 'bachkhoa'],
            ['pose', 'doozie', 'holdShow', w(-0.9, 2.2), true],
            ['pose', 'demestral', 'idle', w(-0.9, 0.6)],
            ['face', 'com', 'doozie'],
          ],
        },
        {
          id: 'phatminh-ch02-s3-b5', voice: 'sao', speaker: 'Sao Ước',
          focus: { target: [X - 0.05, 0.84, -0.7], yaw: 0, pitch: 8, dist: 4.2, fov: 38, up: 0.075 },
          text: 'Học từ hạt ké bé xíu mà nghĩ ra miếng dán khắp thế giới! Giờ mình đưa cả nhóm về lại bến gỗ Đảo Cún để sửa sổ nào!',
          do: [
            ['fly', 'sao', [X - 0.75, 1.5, 0.0], w(-0.6, 3), 1.4],
            ['delay', 1100, ['fx', [X - 0.75, 1.5, 0.1]]],
            ['delay', 1200, ['pose', 'com', 'cheer', w(-1.0, 3)]],
            ['delay', 1300, ['pose', 'gautruc', 'cheer', w(1.0, 3)]],
            ['delay', 1200, ['pose', 'demestral', 'wave', w(-0.2, 2)]],
          ],
        },
      ],
    },

    // ───────── Cảnh 4 — Sửa trang 2, tự dán quai giày, câu hỏi (về bến gỗ) ─────────
    {
      id: 's4', title: 'Sửa trang hai cuốn sổ', zone: 'pier', light: 'pier', travelMs: 6200,
      leave: [['pose', 'demestral', 'wave', w(-3, 1.2)]],
      camera: { target: [B - 0.15, 0.76, -0.5], yaw: 3.0, pitch: 9.0, dist: 4.9, fov: 40 },
      startActors: {
        com: { x: B - 1.22, z: -0.62, yaw: 100 },
        doozie: { x: B - 1.55, z: 0.2, yaw: 45 },
        gautruc: { x: B + 1.22, z: -0.55, yaw: -80 },
        sao: { x: B + 1.6, y: 1.45, z: -1.0, yaw: -30 },
      },
      state: { so: 'moTrenGhe', giay_day: 'cat', tuivai: 'mo', hatke: 'an' },
      beats: [
        {
          id: 'phatminh-ch02-s4-b1', voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [B - 0.2, 0.66, -0.4], yaw: 0, pitch: 8, dist: 3.9, fov: 38, up: 0.075 },
          text: 'Tôi tỉnh ngủ hẳn rồi! Cuốn sổ đang mở trên ghế. Bé vuốt cục tẩy qua trang hai để xóa hình chú nhện thợ may giúp tôi nhé!',
          do: [['state', 'so', 'moTrenGhe'], ['face', 'gautruc', 'so'], ['face', 'com', 'so']],
          interactive: {
            type: 'custom', kind: 'erase-page',
            hint: '🧽 Vuốt ngón tay để tẩy chú nhện nhé!',
            helpLabel: '✨ Cốm tẩy giúp',
            doneText: '🎉 Trang hai đúng rồi! Chạm màn hình để tiếp tục',
            onStart: [['pose', 'com', 'reachTouch', 'so', true]],
            onDone: [['state', 'so', 'dung'], ['pose', 'com', 'cheer', b(-0.9, 3)], ['fx', [B - 0.55, 0.75, -0.6]]],
          },
        },
        {
          id: 'phatminh-ch02-s4-b2', voice: 'doozie', speaker: 'Doozie',
          focus: { target: [B + 0.1, 0.66, -0.3], yaw: -5, pitch: 8, dist: 3.8, fov: 38, up: 0.075 },
          text: 'Chuẩn rồi! Trang hai giờ ghi: ông George de Mestral, năm 1941, học từ hạt ké bám lông chó. Học hỏi thiên nhiên giỏi ghê!',
          do: [
            ['state', 'so', 'dung'],
            ['hold', 'gautruc', 'so'],
            ['pose', 'gautruc', 'holdShow', b(0.9, 2.6)],
            ['pose', 'doozie', 'clap', b(-0.9, 2.2), true],
            ['pose', 'com', 'idle', 'gautruc'],
          ],
        },
        {
          id: 'phatminh-ch02-s4-b3', voice: 'gautruc', speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [B + 0.1, 0.58, -0.75], yaw: 10, pitch: 17, dist: 2.35, fov: 36, up: 0.08 },
          text: 'Tặng Cốm đôi giày quai dán này! Bé bấm nút để Cốm tự ép quai giày thật gọn, chạy nhảy cả ngày cũng không lo tuột dây nữa.',
          do: [
            ['state', 'so', 'dung'],
            ['drop', 'gautruc'],
            ['state', 'so', 'cat'],
            ['state', 'giay_dan', 'quaiMo'],
            ['pose', 'gautruc', 'pointAt', 'giay_dan', true],
            ['walk', 'com', b(-0.42, -0.46), 'giay_dan', 1.6],
          ],
          interactive: {
            type: 'action_btn', action: 's4_dan_quai',
            label: '👟 Cốm tự dán quai giày',
            runningText: '🤲 Cốm đang ép quai dán...',
            doneText: '✅ Quai giày gọn gàng! Chạm màn hình để tiếp tục',
            doneDelayMs: 2600,
            do: [
              ['interact', 'com', {
                at: b(-0.42, -0.46), face: 'giay_dan', pose: 'bendPull', wait: 700,
                then: [['state', 'giay_dan', 'quaiDong'], ['delay', 500, ['fx', [B + 0.1, 0.62, -0.7]]]],
                after: 'cheer', afterFace: b(-0.2, 3),
              }],
            ],
          },
        },
        {
          id: 'phatminh-ch02-s4-b4', voice: 'ke', speaker: 'Dẫn truyện',
          focus: { target: [B - 0.15, 0.76, -0.3], yaw: 3, pitch: 8, dist: 4.3, fov: 38, up: 0.075 },
          text: 'Bé ơi, hãy trả lời câu hỏi nhỏ dưới đây để gấp trang hai thật đẹp và mở khóa chương tiếp theo nhé!',
          do: [
            ['state', 'so', 'dung'],
            ['state', 'giay_dan', 'quaiDong'],
            ['hold', 'gautruc', 'so'],
            ['pose', 'gautruc', 'holdShow', b(1.0, 4)],
            ['pose', 'com', 'cheer', b(-0.3, 4)],
            ['pose', 'doozie', 'cheer', b(-1.6, 4)],
          ],
          interactive: {
            type: 'quiz',
            questions: [
              {
                id: 'phatminh-ch02-q1', voice: 'ke',
                q: 'Miếng dán Velcro được nghĩ ra nhờ đâu?',
                options: [
                  'Ông de Mestral soi hạt ké bám lông chó, thấy hàng trăm móc nhỏ',
                  'Một chú nhện thợ may dệt quai giày',
                  'Một lọ keo siêu dính đổ lên giày',
                ],
                answer: 0,
                praise: '🎉 Đúng rồi! George de Mestral, năm 1941!',
                hint: 'Nhớ lại chú cún chạy qua bụi cây trên núi Jura nhé!',
              },
              {
                id: 'phatminh-ch02-q2', voice: 'ke',
                q: 'Một băng của miếng dán có móc nhỏ. Băng còn lại có gì?',
                options: ['Những vòng sợi nhỏ mềm', 'Một cục nam châm', 'Một lớp keo dính'],
                answer: 0,
                praise: '🎉 Giỏi lắm! Móc bám vào vòng, giống hạt ké bám lông chó!',
                hint: 'Hạt ké móc vào gì trên lông cún nhỉ?',
              },
            ],
          },
        },
        {
          id: 'phatminh-ch02-s4-b5', voice: 'ke', speaker: 'Dẫn truyện',
          focus: { target: [B - 0.15, 0.80, -0.3], yaw: 0, pitch: 7, dist: 4.4, fov: 38, up: 0.075 },
          text: 'Trang hai đã gấp lại ngay ngắn. Hẹn bé ở chương sau, khi Gấu Trúc Mơ Màng chê một lọ keo dán yếu là đồ bỏ đi nhé!',
          do: [
            ['state', 'so', 'dung'],
            ['state', 'giay_dan', 'quaiDong'],
            ['hold', 'gautruc', 'so'],
            ['pose', 'gautruc', 'holdShow', b(1.0, 3)],
            ['pose', 'com', 'clap', b(-0.3, 3)],
            ['pose', 'doozie', 'wave', b(-1.6, 3)],
            ['fx', [B + 0.1, 1.15, 0.2]],
          ],
        },
      ],
    },
  ],
};

// every beat runs its own choreography through the action of the same id (see chapter-kit.js createChoreography)
CHAPTER_SCRIPT.scenes.forEach((sc, s) => sc.beats.forEach((bt, i) => { bt.action = `run_${s}_${i}`; }));
