// phatminh shared fixes for every chapter (NOT part of the hash-locked kit v9 files; safe to edit).
// See build9/SHARED-FIXES.md for how a chapter uses them.
//
// 1. installSubtitleSafeFrame(app): keeps every visible character (feet included) above the subtitle dock.
//    Each frame it projects each actor's feet and head, measures the dock's real top edge on the page
//    (so long two-line captions, iPhone safe areas and portrait all count), and slides the picture up with a
//    camera lens shift (projection offset). The camera pose, depth and composition stay as the chapter set
//    them; only the image moves up, and only by as much as needed, eased so it never jumps.
// 2. Subtitle dock CSS that respects the landscape notch safe areas (the locked story-ui.css centres a fixed
//    width box, which on iPhone landscape runs under the notch/home bar), and the phone touch fix for .action-zone.
// 3. bootMark(name): timing marks for load measurements (window.__bootMarks).

const DOCK_CSS = `
/* phatminh-fixes: subtitle dock inside the iPhone landscape safe area */
.subtitle-dock {
  width: min(840px, calc(100vw - max(8px, env(safe-area-inset-left)) - max(8px, env(safe-area-inset-right)) - 8px)) !important;
  left: calc(50% + (env(safe-area-inset-left) - env(safe-area-inset-right)) / 2) !important;
  bottom: max(6px, env(safe-area-inset-bottom)) !important;
}
.subtitle-dock .sub-line { overflow-wrap: anywhere; }
/* phatminh-fixes: the locked story-ui.css gives .action-zone both top and (under 900 px wide) bottom, so on phones the
   empty box stretches over the screen and swallows the "tap to continue" touch. Pin it to the top, let touches
   through the box itself, and keep its buttons/panels clickable. */
#app-shell .action-zone { bottom: auto !important; pointer-events: none; }
#app-shell .action-zone > * { pointer-events: auto; }
`;

function injectCss() {
  if (document.getElementById('phatminh-fixes-css')) return;
  const st = document.createElement('style');
  st.id = 'phatminh-fixes-css';
  st.textContent = DOCK_CSS;
  document.head.appendChild(st);
}

export function bootMark(name) {
  (window.__bootMarks ||= []).push({ name, t: Math.round(performance.now()) });
}
window.__bootMark = bootMark;

export function installSubtitleSafeFrame(app, opts = {}) {
  const {
    margin = 16,          // px of clear space between the lowest foot and the dock's top edge
    topLimit = 44,        // px kept free at the top (chapter badge / stats pill) for heads
    maxShiftFrac = 0.24,  // never slide the picture more than this fraction of the screen height
    maxSpeed = 1e6,       // px per second the picture may slide
    dockSelector = '.subtitle-dock',
    extraBottomSelectors = [],   // other bottom overlays to keep characters above (optional)
  } = opts;
  injectCss();
  const tmp = new pc.Vec3();
  const scr = new pc.Vec3();
  const off = new pc.Vec2();
  let shift = 0;          // current lens shift in CSS px (picture moved up by this much)
  let camComp = null;
  const state = { shift: 0, need: 0, dockTop: 0, enabled: true };

  function lowestOverlayTop(canvasRect) {
    let top = Infinity;
    for (const sel of [dockSelector, ...extraBottomSelectors]) {
      for (const el of document.querySelectorAll(sel)) {
        if (!el.offsetParent && getComputedStyle(el).position !== 'fixed') continue;
        const r = el.getBoundingClientRect();
        if (r.height < 4 || r.width < 40) continue;
        if (r.top < canvasRect.top + canvasRect.height * 0.5) continue;   // only overlays in the lower half
        top = Math.min(top, r.top - canvasRect.top);
      }
    }
    return top;
  }

  // 'prerender' fires after every 'update' listener (the shell's camera included) and before the frame is drawn
  let lastT = performance.now();
  app.on('prerender', () => {
    const now = performance.now(); const dt = Math.min(0.1, (now - lastT) / 1000); lastT = now;
    if (!camComp) camComp = app.root.findByName('MainCamera')?.camera || null;
    const story = window.__story;
    if (!camComp || !story?.cast?.actors || !state.enabled) return;
    const canvasRect = app.graphicsDevice.canvas.getBoundingClientRect();
    const H = canvasRect.height;
    if (H < 50) return;
    const dockTop = lowestOverlayTop(canvasRect);
    let need = 0;
    let headRoom = Infinity;
    if (Number.isFinite(dockTop)) {
      for (const a of Object.values(story.cast.actors)) {
        if (!a?.wrap?.enabled || a.visible === false) continue;
        const p = a.wrap.getPosition();
        // feet (screen y measured without the current shift)
        camComp.worldToScreen(tmp.set(p.x, p.y, p.z), scr);
        if (scr.z <= 0) continue;
        const feetY = scr.y + shift;
        if (scr.x < -40 || scr.x > canvasRect.width + 40) continue;   // off screen sideways
        need = Math.max(need, feetY + margin - dockTop);
        const h = a.spec?.height ?? 0.9;
        camComp.worldToScreen(tmp.set(p.x, p.y + h * 1.05, p.z), scr);
        headRoom = Math.min(headRoom, scr.y + shift - topLimit);
      }
    }
    let target = Math.max(0, Math.min(need, H * maxShiftFrac));
    if (Number.isFinite(headRoom)) target = Math.max(0, Math.min(target, headRoom));
    const k = Math.min(1, (target > shift ? 7 : 2.5) * (dt || 0.016));
    shift += Math.max(-maxSpeed * dt, Math.min(maxSpeed * dt, (target - shift) * k));
    if (Math.abs(target - shift) < 0.25) shift = target;
    state.shift = shift; state.need = need; state.dockTop = dockTop;
    // projection offset is in NDC: moving the picture up by `shift` px = -2*shift/H
    off.set(0, -2 * shift / H);
    const cam = camComp.camera;
    if (Math.abs(cam.projectionOffset.y - off.y) > 1e-5) cam.projectionOffset = off;
  });
  window.__safeFrame = state;
  return state;
}
