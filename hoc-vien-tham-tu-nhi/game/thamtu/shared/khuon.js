// Shared animation helpers for Học Viện Thám Tử Nhí chapters.
export const vo = (n = 6, p = 'trangbay') => Array.from({ length: n }, (_, i) => [
  ['delay', i * 420, ['turn', `${p}/canhT`, [0, 38, 0], 200, [0, -30, 0]]],
  ['delay', i * 420, ['turn', `${p}/canhP`, [0, -38, 0], 200, [0, 30, 0]]],
  ['delay', i * 420 + 210, ['turn', `${p}/canhT`, [0, -30, 0], 200, [0, 38, 0]]],
  ['delay', i * 420 + 210, ['turn', `${p}/canhP`, [0, 30, 0], 200, [0, -38, 0]]],
]).flat();
// mouth open/close helper for jointed props
export const noi = (id, n = 4, ms = 260, dong = 1, mo = 1.7) => Array.from({ length: n }, (_, i) => [
  ['delay', i * ms * 2, ['size', `${id}/mieng`, [1, mo, 1], ms * 0.8, dong]],
  ['delay', i * ms * 2 + ms, ['size', `${id}/mieng`, dong, ms * 0.8, [1, mo, 1]]],
]).flat();
