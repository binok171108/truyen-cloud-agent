// Kho Báu Phát Minh Của Gấu Trúc Mơ Màng — Chương 1: Que Kem (Frank Epperson, 1905)
// Story Kit v9: one seamless A Day Out garden (world.glb, sculpted in Blender) with the kit's watercolour trees,
// velvet grass and wildflowers; kit palette preset a-day-out-meadow; WebGPU-first shell.
// Lời thoại, tương tác và câu hỏi giữ nguyên bản Boss đã duyệt (2026-12-20); chỉ khung kỹ thuật đổi sang v9.
// Một khu vườn chung: Bảo Tàng Đồ Vật (hiên đọc sách) tâm X = 0 · nhà gỗ 1905 của Frank tâm X = 9,4, nối bằng một lối đá.
// Đêm và rạng sáng dùng chung hiên nhà Frank, chỉ đổi ánh sáng.
// Nguồn kiến thức: https://www.britannica.com/topic/Popsicle

const F = 9.4; // Frank's house zone (the museum zone is X = 0), 9.4 m along the same stone path

export const CHAPTER_SCRIPT = {
  id: 'phatminh-ch01-v9',
  palettePreset: 'a-day-out-meadow',
  theme: {
    exposure: 0.98,
    sunColor: '#fff4dc',
    sunIntensity: 1.12,
    sunDir: [-6.0, 9.0, 7.5],
    clearColor: [0.46, 0.79, 0.92],
  },
  cast: [
    { id: 'com', label: 'Cốm', type: 'glb', url: './models/cast/com.glb?v=4', height: 0.95 },
    { id: 'doozie', label: 'Doozie', type: 'glb', url: './models/cast/doozie.glb?v=3', height: 0.86 },
    { id: 'gautruc', label: 'Gấu Trúc Mơ Màng', type: 'glb', url: './models/cast/gautruc.glb?v=3', height: 0.92 },
    { id: 'frank', label: 'Frank', type: 'glb', url: './models/cast/frank.glb?v=3', height: 0.94 },
    { id: 'sao', label: 'Sao Ước', type: 'glb', url: './models/cast/sao.glb?v=3', height: 0.42, hover: true, yHover: 1.55 },
  ],

  // Bảng asset v9 (Boss duyệt 2026-12-21):
  // A · nhân vật: gautruc.glb, frank.glb (nặn Blender, tô lại theo bảng màu A Day Out), com/doozie/sao (kit v9).
  // B · đồ tương tác (nặn Blender, tô lại màu v9): bachkhoa, so (+ trang vẽ code), cuctay, ly (3 trạng thái), quekem, nhietke, ban.
  // C · thế giới 3D: models/world.glb (Blender, texture vẽ code WebP): khu vườn chung: bảo tàng (X=0) + nhà Frank 1905 (X=9,4), lightmap UV1 textures/ch01_lightmap.webp.
  scenes: [
    // ───────── Cảnh 1 — Cuốn sổ lịch sử bị ghi nhầm (thư viện) ─────────
    {
      id: 's1',
      title: 'Cuốn sổ lịch sử bị ghi nhầm',
      zone: 'library',
      light: 'library',
      camera: { target: [-0.45, 1.22, -0.6], yaw: 0.0, pitch: 5.0, dist: 6.5, fov: 42 },
      startActors: {
        com: { x: -1.32, z: 0.62, yaw: 38 },
        doozie: { x: -0.58, z: 0.80, yaw: 34 },
        gautruc: { x: 1.02, z: 0.72, yaw: -30 },
        sao: { x: 1.75, y: 1.45, z: 0.0, yaw: -25 },
      },
      hide: ['frank'],
      beats: [
        {
          speaker: 'Dẫn truyện',
          text: 'Chiều nay, góc thư viện Bảo Tàng Đồ Vật trên đảo sáng đèn vàng ấm, chào đón chú thủ thư mới là Gấu Trúc Mơ Màng.',
        },
        {
          speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [0.62, 0.74, 0.3], yaw: -9, pitch: 5.5, dist: 3.7, fov: 38 },
          text: 'Oáp... Chào Cốm và Doozie! Trang một cuốn sổ của tôi ghi rõ: kem que đầu tiên do Gấu Bắc Cực mở tiệm làm ra đấy!',
          do: [
            ['custom', 'yawn', 'gautruc'],
            ['delay', 900, ['custom', 'showProp', 'so']],
            ['delay', 900, ['grab', 'gautruc', 'so', [0, 0.02, 0.2]]],
            ['delay', 1000, ['pose', 'gautruc', 'holdShow', [1.02, 3.0]]],
          ],
        },
        {
          speaker: 'Cốm',
          focus: { target: [-0.55, 0.76, 0.4], yaw: 11, pitch: 5.5, dist: 3.5, fov: 38 },
          text: 'Ơ kìa, Gấu Bắc Cực làm gì có xưởng làm kem! Chắc bạn lại ngủ gật rồi mơ lẫn vào sổ lịch sử đúng không?',
          do: [['custom', 'ensureHeld', 'gautruc', 'so'], ['pose', 'com', 'clap', [1.02, 0.72], true]],
        },
        {
          speaker: 'Doozie',
          focus: { target: [-1.35, 1.02, -0.7], yaw: 4, pitch: 6, dist: 5.3, fov: 40 },
          text: 'Để mình mở cuốn bách khoa vàng ra xem nhé! Người làm ra kem que đầu tiên là một cậu bé chỉ lớn hơn Cốm vài tuổi thôi.',
          do: [
            ['custom', 'ensureHeld', 'gautruc', 'so'],
            ['custom', 'fetchProp', 'doozie', 'bachkhoa', [-3.15, -2.6], [-3.25, -3.22], [-0.58, 0.80], [1.02, 0.72], 2.2],
          ],
        },
        {
          speaker: 'Sao Ước',
          focus: { target: [-0.12, 0.92, 0.2], yaw: 0, pitch: 5, dist: 4.5, fov: 38 },
          text: 'Lấp lánh! Cả nhóm bám theo ánh sao nhé, mình đưa các bạn về một hiên nhà mùa đông năm 1905 để tận mắt xem nào!',
          do: [
            ['custom', 'ensureHeld', 'doozie', 'bachkhoa'],
            ['fly', 'sao', [0.0, 1.45, 0.4], [0, 0.6], 1.2],
            ['delay', 900, ['fx', 'star', [0.0, 1.45, 0.4]]],
            ['delay', 1000, ['pose', 'com', 'cheer']],
            ['delay', 1000, ['pose', 'doozie', 'cheer']],
          ],
        },
      ],
    },

    // ───────── Cảnh 2 — Đêm đông năm 1905 (hiên nhà, tuyết đêm) ─────────
    {
      id: 's2',
      title: 'Đêm đông năm 1905',
      zone: 'porch',
      light: 'night',
      camera: { target: [F - 0.5, 1.5, -0.6], yaw: 0.0, pitch: 4.0, dist: 8.0, fov: 42 },
      startActors: {
        com: { x: F - 1.55, z: 0.72, yaw: 32 },
        doozie: { x: F - 0.9, z: 0.95, yaw: 26 },
        gautruc: { x: F - 2.35, z: 0.52, yaw: 30 },
        frank: { x: F - 0.3, z: -0.45, yaw: 50 },
        sao: { x: F - 1.6, y: 1.6, z: 0.3, yaw: 20 },
      },
      state: { ly: 'long', nhietke: 'am' },
      beats: [
        {
          speaker: 'Dẫn truyện',
          focus: { target: [F - 0.62, 0.88, -0.1], yaw: 4, pitch: 6, dist: 4.5, fov: 38 },
          text: 'Năm 1905, trời đêm lạnh buốt. Cậu bé Frank Epperson mười một tuổi pha một ly nước ngọt ngoài hiên, cắm sẵn que gỗ để khuấy.',
          do: [
            ['pose', 'frank', 'waterLow', [F + 0.35, -0.62]],
            ['custom', 'stirGlass', 2600],
          ],
        },
        {
          speaker: 'Doozie',
          focus: { target: [F - 0.75, 0.92, -0.2], yaw: -3, pitch: 6, dist: 4.7, fov: 38 },
          text: 'Bạn ấy khuấy vài vòng rồi mải chạy vào nhà, thế là quên béng ly nước có que khuấy ở ngoài hiên suốt cả đêm.',
          do: [
            ['custom', 'walkExit', 'frank', [8.4, -0.98], [8.4, -2.4], 1.4],
          ],
        },
        {
          speaker: 'Cốm',
          focus: { target: [F + 0.80, 0.96, -0.5], yaw: -5, pitch: 6, dist: 3.35, fov: 37 },
          text: 'Đêm ấy nhiệt độ tụt xuống dưới không độ C. Bé hãy kéo vạch nhiệt kế xuống thật thấp xem ly nước sẽ ra sao nhé!',
          do: [['custom', 'hideActor', 'frank'], ['walk', 'gautruc', [F + 1.02, 0.5], [F + 0.35, -0.62], 1.7]],
          interactive: {
            type: 'custom',
            kind: 'thermo-slider',
            minC: -8,
            maxC: 8,
            freezeAtC: -1,
            onFreeze: [['custom', 'freezeGlass', 2200]],
            doneText: '❄️ Ly nước đông đá rồi! Chạm màn hình để tiếp tục',
          },
        },
        {
          speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [F + 0.14, 0.84, -0.2], yaw: 5, pitch: 7, dist: 3.7, fov: 38 },
          text: 'Ối, nước ngọt đông cứng thành đá rồi! Chiếc que gỗ bị giữ chặt ở giữa, kéo thử cũng chẳng nhúc nhích tí nào!',
          do: [
            ['state', 'nhietke', 'lanh'],
            ['state', 'ly', 'dongda'],
            ['custom', 'hideActor', 'frank'],
            ['walk', 'gautruc', [F + 0.98, -0.12], [F + 0.35, -0.62], 1.3],
            ['delay', 1500, ['pose', 'gautruc', 'gasp', [F + 0.35, -0.62], true]],
          ],
        },
      ],
    },

    // ───────── Cảnh 3 — Sáng hôm sau: kem que đầu tiên (hiên nhà, rạng sáng) ─────────
    {
      id: 's3',
      title: 'Kem que đầu tiên',
      zone: 'porch',
      light: 'dawn',
      camera: { target: [F + 0.1, 1.6, -0.55], yaw: 0.0, pitch: 3.0, dist: 7.6, fov: 41 },
      startActors: {
        com: { x: F - 1.75, z: 0.72, yaw: 32 },
        doozie: { x: F - 1.1, z: 0.95, yaw: 28 },
        gautruc: { x: F + 1.15, z: 0.55, yaw: -32 },
        frank: { x: 8.4, z: -0.98, yaw: 0 },
        sao: { x: F - 1.3, y: 1.55, z: 0.3, yaw: 20 },
      },
      state: { ly: 'dongda', nhietke: 'lanh' },
      beats: [
        {
          speaker: 'Dẫn truyện',
          focus: { target: [F - 0.35, 0.92, -0.2], yaw: 0, pitch: 5.5, dist: 4.7, fov: 38 },
          text: 'Sáng hôm sau, nắng sớm hắt lên lớp sương giá trắng trên lan can. Frank chạy ra hiên và thấy ly nước đã đông cứng từ lúc nào.',
          do: [
            ['walk', 'frank', [F - 0.3, -0.45], [F + 0.35, -0.62], 1.8, 'inspectGlasses'],
          ],
        },
        {
          speaker: 'Frank',
          focus: { target: [F + 0.34, 0.82, -0.3], yaw: 3, pitch: 7, dist: 3.35, fov: 37 },
          text: 'Ồ, ly nước ngọt của mình đông thành đá rồi! Mình ủ tay quanh ly cho ấm một chút, rồi nắm que gỗ rút nhẹ lên xem sao!',
          do: [['custom', 'placeActor', 'frank', F - 0.3, -0.45, 50]],
          interactive: {
            type: 'action_btn',
            label: '🧊 Rút que gỗ lên',
            action: 'pullStick',
            runningText: '🤲 Ủ ấm thành ly...',
            doneText: '🍦 Ra que kem rồi! Chạm màn hình để tiếp tục',
            doneDelayMs: 2600,
            do: [
              ['pose', 'frank', 'waterLow', [F + 0.35, -0.62]],
              ['delay', 1200, ['state', 'ly', 'rong']],
              ['delay', 1200, ['custom', 'showProp', 'quekem']],
              ['delay', 1250, ['grab', 'frank', 'quekem', [0.02, 0.06, 0.17]]],
              ['delay', 1300, ['pose', 'frank', 'holdShow', [F - 0.3, 3.0]]],
            ],
          },
        },
        {
          speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [F + 0.28, 0.8, -0.1], yaw: -7, pitch: 5.5, dist: 3.4, fov: 38 },
          text: 'Ồ! Cậu bé có ngay một cây kem mát lạnh cầm tay mà không hề ướt tay! Một phút lỡ quên lại thành phát minh tuyệt vời!',
          do: [
            ['state', 'ly', 'rong'],
            ['custom', 'placeActor', 'frank', F - 0.3, -0.45, 50],
            ['custom', 'ensureHeld', 'frank', 'quekem'],
            ['pose', 'frank', 'holdShow', [F - 0.3, 3.0]],
            ['pose', 'gautruc', 'gasp', [F - 0.3, -0.45], true],
            ['delay', 900, ['pose', 'gautruc', 'cheer']],
            ['delay', 900, ['fx', 'star', [F - 0.1, 1.2, -0.3]]],
          ],
        },
        {
          speaker: 'Doozie',
          focus: { target: [F - 0.55, 0.8, 0], yaw: 8, pitch: 6, dist: 3.7, fov: 38 },
          text: 'Gần hai mươi năm sau, Frank mới xin bằng sáng chế cho món kem que này, và các con của bạn ấy gọi nó là Popsicle đấy!',
          do: [
            ['state', 'ly', 'rong'],
            ['custom', 'placeActor', 'frank', F - 0.3, -0.45, 50],
            ['custom', 'ensureHeld', 'frank', 'quekem'],
            ['pose', 'frank', 'holdShow', [F - 0.3, 3.0]],
            ['pose', 'doozie', 'pointAt', [F + 0.5, 1.2], true],
          ],
        },
      ],
    },

    // ───────── Cảnh 4 — Chỉnh lại trang 1 cuốn sổ + câu hỏi (về thư viện) ─────────
    {
      id: 's4',
      title: 'Sửa lại trang 1 cuốn sổ',
      zone: 'library',
      light: 'library',
      camera: { target: [0.0, 1.2, -0.3], yaw: 0.0, pitch: 5.0, dist: 6.6, fov: 41 },
      startActors: {
        com: { x: -1.25, z: 0.6, yaw: 35 },
        doozie: { x: -0.55, z: 0.78, yaw: 20 },
        gautruc: { x: 1.05, z: 0.55, yaw: -30 },
        sao: { x: 1.9, y: 1.5, z: -0.1, yaw: -30 },
      },
      hide: ['frank'],
      state: { so: 'sai' },
      beats: [
        {
          speaker: 'Gấu Trúc Mơ Màng',
          focus: { target: [-0.1, 0.86, 0.3], yaw: 0, pitch: 6, dist: 4.4, fov: 38 },
          text: 'Tôi tỉnh ngủ hẳn rồi! Bé giúp tôi chà cục tẩy xóa hình Gấu Bắc Cực bán kem trên trang một cuốn sổ nhé!',
          do: [
            ['custom', 'showProp', 'so'],
            ['grab', 'gautruc', 'so', [0, 0.02, 0.2]],
            ['pose', 'gautruc', 'holdShow', [1.05, 3.0]],
          ],
          interactive: {
            type: 'custom',
            kind: 'erase-book',
            hint: '🧽 Vuốt ngón tay để tẩy Gấu Bắc Cực nhé!',
            onDone: [['state', 'so', 'dung'], ['fx', 'star', [1.05, 0.75, 0.6]]],
            doneText: '🎉 Trang một đúng rồi! Chạm màn hình để tiếp tục',
          },
        },
        {
          speaker: 'Doozie',
          focus: { target: [0.15, 0.76, 0.4], yaw: -8, pitch: 6, dist: 3.5, fov: 38 },
          text: 'Chuẩn rồi! Trang một giờ ghi: cậu bé Frank Epperson mười một tuổi, năm 1905. Biết quan sát điều bất ngờ là giỏi lắm đó!',
          do: [
            ['custom', 'ensureHeld', 'gautruc', 'so'],
            ['state', 'so', 'dung'],
            ['pose', 'doozie', 'clap', [0.7, 2.4], true],
          ],
        },
        {
          speaker: 'Cốm',
          focus: { target: [-0.2, 0.8, 0.4], yaw: 8, pitch: 6, dist: 3.7, fov: 38 },
          text: 'Còn bốn mươi trang nữa bị bạn viết nhầm đấy Gấu Trúc ơi! Ngày mai bọn mình cùng đi sửa hết sổ lịch sử nào!',
          do: [
            ['custom', 'ensureHeld', 'gautruc', 'so'],
            ['state', 'so', 'dung'],
            ['pose', 'com', 'cheer'],
            ['delay', 500, ['pose', 'gautruc', 'cheer']],
          ],
        },
        {
          speaker: 'Dẫn truyện',
          focus: { target: [-0.1, 0.98, 0.3], yaw: 0, pitch: 5.5, dist: 4.5, fov: 38 },
          text: 'Bé ơi, hãy trả lời câu hỏi nhỏ dưới đây để gấp trang sổ thật đẹp và mở khóa chương tiếp theo nhé!',
          do: [
            ['custom', 'ensureHeld', 'gautruc', 'so'],
            ['state', 'so', 'dung'],
            ['pose', 'com', 'cheer', [-1.25, 5.0]],
            ['pose', 'doozie', 'cheer', [-0.55, 5.0]],
            ['pose', 'gautruc', 'holdShow', [1.05, 5.0]],
          ],
          interactive: {
            type: 'quiz',
            questions: [
              {
                q: 'Chiếc kem que đầu tiên trên thế giới ra đời như thế nào?',
                options: [
                  'Cậu bé 11 tuổi quên ly nước ngọt cắm que khuấy ngoài trời đông lạnh',
                  'Một chú Gấu Bắc Cực mở tiệm kem',
                  'Kem mọc sẵn trên cành cây mùa đông',
                ],
                answer: 0,
                praise: '🎉 Đúng rồi! Frank Epperson, năm 1905!',
                hint: 'Nhớ lại ly nước ngọt để ngoài hiên suốt đêm lạnh nhé!',
              },
              {
                q: 'Sáng ra thấy ly nước đông đá, Frank đã làm gì?',
                options: ['Tò mò rút que gỗ lên xem thử', 'Đổ ngay ly nước đi', 'Đóng cửa không ra hiên nữa'],
                answer: 0,
                praise: '🎉 Giỏi lắm! Tò mò quan sát điều bất ngờ là bước đầu của sáng chế!',
                hint: 'Nhớ cây kem cầm tay không ướt tay của Frank nhé!',
              },
            ],
          },
        },
        {
          speaker: 'Dẫn truyện',
          focus: { target: [-0.1, 1.0, 0.0], yaw: 0, pitch: 5.5, dist: 5.2, fov: 40 },
          text: 'Trang một cuốn sổ đã gấp lại thật ngay ngắn. Hẹn bé ở chương sau, khi Gấu Trúc Mơ Màng mở trang thứ hai nhé!',
          do: [
            ['custom', 'ensureHeld', 'gautruc', 'so'],
            ['state', 'so', 'dung'],
            ['pose', 'gautruc', 'cheer', [1.05, 3.0]],
            ['pose', 'com', 'clap', [-1.25, 3.0]],
            ['pose', 'doozie', 'cheer', [-0.55, 3.0]],
            ['fx', 'star', [0.0, 1.1, 0.3]],
          ],
        },
      ],
    },
  ],
};

// every beat runs its own choreography through the action of the same id (see world-stage.js createChapterActions)
CHAPTER_SCRIPT.scenes.forEach((sc, s) => sc.beats.forEach((b, i) => { b.action = `run_${s}_${i}`; }));
