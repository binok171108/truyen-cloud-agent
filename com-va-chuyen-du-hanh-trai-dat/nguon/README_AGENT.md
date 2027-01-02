> **Từ 02/01/2027, đọc `AGENTS.md` trước file này.** Trong `world.py` viết `from kho import *` rồi `mo(W)` thay cho `worldlib, lite, deco, wild, kitchen, track(W), small(W)`; cây và đồ đặt bằng `dat(W, tên, x, z)`, tên và ảnh ở `huong-dan/kho/KHO.md`. Chương xong khi `node tools/kiem-chuong.mjs NN soi` in `ĐẠT`.

# Universal Story Kit v9 — Phong Cách *A Day Out* 3D Liền Mạch · WebGPU Gốc · Hook QA Chống Bỏ Qua

Bộ kit v9 thay thế hoàn toàn kiến trúc nền 2.5D cũ của v8 bằng **1 Thế Giới 3D Liền Mạch** chuẩn thẩm mỹ *A Day Out* (đã duyệt trên `ch02-vuon-nguoc-3d` v13, ảnh mẫu tại `docs/a-day-out-golden-reference.png`) và **khóa cứng kiểm định chất lượng ở tầng Hook + Biên lai mật mã**, **không phụ thuộc việc LLM có nhớ hay thích chạy QA hay không**.

---

## 1. Quy Chuẩn Nghệ Thuật & Kỹ Thuật Bắt Buộc (Khóa cứng bởi `INV-V9-1`..`INV-V9-6`)

1. **100% Thế Giới 3D Liền Mạch (Cấm tuyệt đối nền 2D cắt ghép `farUrl`/`midUrl`):**
   - Toàn chương nằm trong **1 file GLB địa hình/kiến trúc thống nhất** (`<= 1,800 KB`, UV0 + UV1, texture nhúng nén **WebP**, cấm PNG thô `> 260 KB`).
   - **Khoảng cách giữa các khu cảnh khuyến nghị `16–22 m`** (hoặc `>= 9 m` bắt buộc kèm `createZoneVisibilityController`), đảm bảo khi đứng ở màn hiện tại **tuyệt đối không lọt mép màn khác** và các khu không hoạt động phát sinh **`0` draw call**.
2. **Ép cứng bảng màu & shader phong cách *A Day Out* (`engine/palette-lock.json` + `engine/storybook-shader.js`):**
   - Bắt buộc dùng preset `a-day-out-*` và `applyStorybookShader(mat, profile, SH, LT)`.
   - **Cấm tuyệt đối lớp phủ bạc/mù sương trên nhân vật và đạo cụ gần:** `character` và `propClean` bắt buộc `shadeBlend = 0`, `pastelLift = [0, 0, 0]`; tô màu nhân vật trực tiếp qua `engine/character-palette.js` (giữ mắt/kính đen nâu đậm sắc nét).
   - **Cây & cỏ hoa đồng bộ ngoài trời:** Dùng `engine/tree-billboards.js` (tán cây màu nước 1 draw call) và `engine/meadow-instanced.js` (cỏ + hoa dại 5 loài GPU-instanced 6 draw calls, `0 KB` GLB).
   - **Kiểm định pixel tự động (`qa/qa-palette-check.mjs`):** `muddyDarkPct <= 1%`, bóng mát nghiêng lạnh `shadowCoolDelta >= 2`, trời xanh trong `skyAzurePct >= 12%` (ngoài trời), độ bão hòa tự nhiên `meanSat ∈ [60..135]`.
3. **WebGPU Gốc + WGSL Song Song (Safari iOS Metal — 0 KB WASM biên dịch):**
   - Khởi tạo qua `engine/story-shell-v9.js` (`pc.createGraphicsDevice` ưu tiên `[DEVICETYPE_WEBGPU, DEVICETYPE_WEBGL2]`), kèm `fixContainerForWebgpu` (T283).
   - Mọi shader tùy chỉnh bắt buộc cung cấp đủ cả `SHADERLANGUAGE_GLSL` **và** `SHADERLANGUAGE_WGSL` (cấm phụ thuộc `glslangUrl`/`twgslUrl`).
   - Tải song song `Promise.all([buildWorldStage, loadStoryCast])` để triệt tiêu độ trễ nối đuôi.
4. **Ánh sáng tĩnh tối giản + Ngân sách Draw Call chặt:**
   - **Chỉ 1 đèn mặt trời định hướng tĩnh (`SHADOWUPDATE_THISFRAME`), `0` đèn omni/fill động, `0` bóng thời gian thực mỗi khung hình.**
   - Bắt buộc bật frustum culling thật (`mi.cull = true`), dùng `createZoneVisibilityController`, và dùng `mergeDirectChildrenByMaterial` gộp lưới đạo cụ nhiều chi tiết → **mọi cảnh bắt buộc `<= 165 draws`**.
5. **Giao diện Safari iPhone ngang `844×340` & `844×390` không che hình 3D:**
   - Dùng `engine/story-ui.css`: thanh phân loại `.sort-panel` 1 hàng ngang duy nhất (`bottom <= 78px`), mọi nút `>= 44×44 px`, tự ẩn `#mode-badge` & `#perf-pill` khi đang hiện câu hỏi (`hide-top-hud`), không tràn ngang.

---

## 2. Cơ Chế Hook Chống Bỏ Qua QA (Không Phụ Thuộc Ý Muốn Của LLM!)

Mọi agent (Claude Code, Codex, Antigravity, Gemini Task, Cloud CPU) bị chặn cơ học ở **4 tầng độc lập**:

| Tầng chặn | File cơ chế | Chặn cái gì? |
|---|---|---|
| **1. Claude Code `PreToolUse` Hook** | `.claude/settings.json` → `hooks/claude-pretool-guard.mjs` | **Chặn ngay lập tức** mọi lệnh `Edit`/`Write` đụng vào `engine/*`, `qa/*`, `hooks/*`, `.claude/*` (`INV-V9-0`). Tự kích hoạt ngay khi mở thư mục kit. |
| **2. Claude Code `Stop` Hook** | `.claude/settings.json` → `hooks/claude-stop-gate.mjs` | **Cấm Claude kết thúc lượt / báo xong** nếu bất kỳ thư mục chương nào chưa có biên lai `qa-v9/gate-pass.receipt.json` hợp lệ hoặc có file nào vừa bị sửa sau lần chạy QA cuối! |
| **3. Git `pre-commit` & `pre-push` Hook** | `hooks/install-hooks.mjs` → `hooks/git-gate-hook.mjs` | Chặn `git commit` / `git push` cho **Codex, Antigravity, Gemini CLI, Claude** nếu thiếu biên lai QA tươi khớp SHA-256 100% file hiện tại. |
| **4. Cổng đóng gói & nghiệm thu Cloud** | `qa/pack-release.mjs` + `qa/verify-receipt.mjs` | Với agent Cloud CPU không có hook cục bộ: **chỉ chấp nhận nộp gói đóng từ `node qa/pack-release.mjs --dir ./my-chapter`** (tự chạy `qa/v9-gate.mjs` trước khi nén). Boss/Orchestrator kiểm 1 giây bằng `node qa/pack-release.mjs --verify-dir ./my-chapter` — sửa dù chỉ **1 ký tự** sau QA cũng bị từ chối ngay lập tức (`CHAPTER EDITED AFTER QA`). |

---

## 3. Phân Vai Model (Harness-Agnostic)

- **Model suy luận cao** *(Neon / Opus / Astra)*: Biên kịch truyện hài hước lồng kiến thức, thiết kế bố cục 1 thế giới 3D liền mạch nhiều khu (`16–22m`), duyệt trực tiếp ảnh `qa-v9/scene_*.png` & `qa-v9/webkit_340_*.png` để kiểm logic tương tác (cầm đúng chiều, rễ/vật lý đúng thực tế).
- **Model mức trung** *(Helium / Sonnet / Sol)*: Dựng GLB bối cảnh & đạo cụ (Blender + nén WebP + kiểm `qa/glb-mesh-qa.mjs`), ráp script/stage từ `template/`, chạy `node qa/v9-gate.mjs` và `node qa/pack-release.mjs`.

---

## 4. Lệnh Chạy Chuẩn

```bash
# 0. Cài git hooks (nếu đang chạy trong git repo; Claude hooks tự chạy sẵn từ .claude/settings.json)
node hooks/install-hooks.mjs

# 1. Kiểm định đạo cụ/nhân vật 3D mới tự sculpt (trước khi ráp cảnh)
node qa/glb-mesh-qa.mjs ./my-chapter/models/prop.glb --kind prop --turntable ./my-chapter/.tmp/prop-turn.png

# 2. Chạy cổng QA tự động v9 (WebGPU + WebGL2 E2E + Palette Lock + Draw Budget + WebKit 844x340/390 + Ký biên lai)
node qa/v9-gate.mjs --dir ./my-chapter

# 3. Kiểm biên lai nhanh (<100ms, dùng trong hook hoặc nghiệm thu)
node qa/verify-receipt.mjs --dir ./my-chapter

# 4. Đóng gói bản bàn giao đã ký biên lai (tự chạy lại QA nếu thiếu/lỗi thời)
node qa/pack-release.mjs --dir ./my-chapter --out ./my-chapter-v9-verified.zip

# 5. Boss / Orchestrator xác thực bản nộp từ Cloud Agent trong 1 giây
node qa/pack-release.mjs --verify-dir ./my-chapter
```

## 5. Tóm Tắt 8 Bất Biến Khóa Cứng (`INV-V9-0`..`INV-V9-7`)
- **`INV-V9-0`:** Khóa SHA-256 toàn bộ `engine/*`, `qa/*`, `hooks/*`, `.claude/settings.json` tại `qa/engine-hashes.json`.
- **`INV-V9-1`:** 100% thế giới 3D, cấm `createBackdrop25D` / `createCutoutProp` / `farUrl` / `midUrl`.
- **`INV-V9-2`:** Bắt buộc preset `a-day-out-*` + `storybook-shader.js` + cấm lớp phủ bạc (`shadeBlend=0, pastelLift=0`) + pass pixel Palette Lock mọi cảnh.
- **`INV-V9-3`:** WebGPU-first (`DEVICETYPE_WEBGPU`) + WGSL gốc (`SHADERLANGUAGE_WGSL`) ở mọi custom shader, 0 WASM transpiler, 0 lỗi WebGPU live.
- **`INV-V9-4`:** Ánh sáng tĩnh (`omniLights=0`, `realtimeShadowLights=0`, `totalLights<=2`), `draws <= 165` mỗi cảnh, stage GLB `<= 1,800 KB`, cấm PNG nhúng `> 260 KB`.
- **`INV-V9-5`:** Playwright **WebKit** `844×340` & `844×390`: `.sort-panel` `bottom <= 78px`, mọi nút `>= 44×44 px`, ẩn `#mode-badge` khi tương tác, `0` lỗi, `0` tràn ngang.
- **`INV-V9-6`:** E2E đủ mọi cảnh trên WebGL2 fallback, `overlaps = 0`, kiểm an toàn xoay dọc `390×844`.
- **`INV-V9-7`:** Ký biên lai mật mã `qa-v9/gate-pass.receipt.json` khóa chặt theo SHA-256 toàn bộ file của chương + SHA-256 bộ kit khóa.
