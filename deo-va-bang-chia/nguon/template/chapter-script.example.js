// Story Kit v9 Starter Script (1 Seamless 3D World, 18m Zone Spacing, A Day Out Palette)
export const CHAPTER_SCRIPT = {
  id: 'template-ch-v9',
  palettePreset: 'a-day-out-meadow',
  theme: {
    exposure: 0.94,
    sunColor: '#fff4dc',
    sunIntensity: 1.12,
    sunDir: [7.2, 6.2, -5.5],
    clearColor: [0.64, 0.84, 0.96],
  },
  cast: [
    { id: 'doozie', label: 'Doozie', glb: '../models/cast/doozie.glb', scale: 1.0 },
    { id: 'com', label: 'Cốm', glb: '../models/cast/com.glb', scale: 0.95 },
    { id: 'sao', label: 'Sao Ước', glb: '../models/cast/sao.glb', scale: 0.62, hover: true },
  ],
  scenes: [
    {
      id: 'zone_1',
      title: 'Khu 1 (X = 0)',
      camera: { target: [0.0, 0.92, -0.45], dist: 7.8, yaw: 0, pitch: 12.0, fov: 39 },
      startActors: {
        doozie: { x: -1.1, z: 0.55, yaw: 35 },
        com: { x: -0.3, z: 0.62, yaw: 15 },
        sao: { x: 0.2, y: 1.65, z: -0.8, yaw: 0 },
      },
      beats: [
        { speaker: 'Dẫn truyện', text: 'Chào mừng đến với thế giới 3D liền mạch phong cách Thảo Nguyên Nắng (Story Kit v9).' },
      ],
    },
    {
      id: 'zone_2',
      title: 'Khu 2 (X = +18 — cách đủ xa để không thấy Khu 1)',
      camera: { target: [18.0, 0.92, -0.45], dist: 6.0, yaw: 0, pitch: 11.5, fov: 39 },
      startActors: {
        doozie: { x: 16.9, z: 0.55, yaw: 25 },
        com: { x: 17.6, z: 0.62, yaw: 10 },
        sao: { x: 18.0, y: 1.75, z: -0.6, yaw: 0 },
      },
      beats: [
        { speaker: 'Doozie', text: 'Nhờ tách khu 18m và ẩn khu không hoạt động, GPU chỉ vẽ đúng cảnh hiện tại!' },
      ],
    },
  ],
};
