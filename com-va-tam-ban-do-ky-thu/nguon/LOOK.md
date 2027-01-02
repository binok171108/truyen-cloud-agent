> Tài liệu tra cứu về dáng nhân vật của bộ dựng, viết cho một truyện khác. Nhân vật của Kho Báu Chữ Nghĩa: xem `../nhan-vat/NHAN-VAT.md`.

# LOOK: the prettier cast (2026-12-23), and how to give every chapter the same look

Picture: `docs/look/cast-before-after.jpg` (top = old, bottom = new, same engine, same light).

## 1. The four friends: ready to use
`shared/models/cast/v2/{com,doozie,gautruc,sao}.glb`. Same 9 joints, same joint positions, same heights, feet at y 0, rest rotation 0, so every pose,
`hold` offset and height in your scripts stays valid. To switch, in `shared/setup.js` change the cast url to `../shared/models/cast/v2/${id}.glb?v=2`.
Nothing else changes. The old files are untouched.

| | old KB | new KB | triangles |
|---|---|---|---|
| com | 337 | 468 | 11156 |
| doozie | 268 | 395 | 9665 |
| gautruc | 313 | 281 | 7098 |
| sao | 102 | 86 | 2150 |

They passed `qa/glb-mesh-qa.mjs --kind char`. They carry a painted WebP texture (EXT_texture_webp, like world.glb), not vertex colours, so
the kit's runtime recolouring of Cốm and Doozie no longer touches them: what is painted is what you see.

## 2. Your chapter's own people and puppies: one word to change
In `chNN/src/cast.py` use `from people2 import *` instead of `from people import *`. `human(...)` and `puppy(...)` take the same arguments.
Extra arguments: `glove_col='#hex'`, `coat_len=.92` (1 = ends at the hip, .45 = the old long coat). A colour may be a function (e.g. `stripes(a, b, 42, 1)`).
Then `tools/build.sh NN cast` as before; people2 puts the finished GLB in `models/cast` itself (the quantizer would strip its texture, and leaves it alone).
About 40 s and 350-420 KB per person. Needs scikit-image in the Blender Python: `bpy311 -m pip install scikit-image`.
Tried on: Crum, Silver, Ông thợ, Tu sĩ, Kate, Frank, de Mestral, a puppy. Not every hat, beard and top: look at each new person once.

## 3. Why it looks better (for anything you build yourself)
- Separate overlapping shells per material (hair, skin, sleeve, lace), so borders are crisp edges and not blurred vertex colours.
- One 1024 px texture painted per texel by a function of the 3D position: `tools/blender/figlib.py`, `Fig.part(name, field([...]), colour, bone)`.
- Eyes: dark top, glowing lower iris, two glints on the same side (one light), soft upper lash. Brows slope down outward, or the face looks angry.
- Hair: real locks (`lock(points, r0, r1)`) plus painted strands and one broken ring of light (`hair_paint`).
- Occlusion painted into the texture in warm violet, never grey. Arms and legs must not cast it (`occl=False`) or a dark print shows when they move.

## 4. The erase step and the waiting story
See `../build9/SHARED-FIXES.md` section 3 (`engine/phatminh-steps.js`). In `shared/interact.js` a second tap still skips an unfinished activity
("a second tap moves on"), so a child can lose the erase page there too: that file is yours, please take the gate from phatminh-steps.js.

## 5. Scenery, framing and lamp light (added when chapters 1 and 2 were finished)

See `build9/SHARED-FIXES.md` section 4. In short: `engine/phatminh-dressing.js` places small sculpted set pieces from one GLB (ready to reuse: `build9/ch01/models/set/winter.glb`, `build9/ch02/models/set/summer.glb`), adds soft contact shadows and warm lamp pools without extra lights; every line gets its own closer `focus`; the notebook page is unlit so its picture stays bright (`engine/phatminh-steps.js`, use `?v=2`).
