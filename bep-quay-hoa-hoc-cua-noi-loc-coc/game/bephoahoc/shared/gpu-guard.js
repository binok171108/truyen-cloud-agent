// If WebGPU really failed on this device earlier in this tab (see gpu-watch.js), go straight to the kit shell's WebGL2.
(function () { var f = false; try { f = sessionStorage.getItem('bephoahoc-gpu2') === 'webgl'; } catch (e) { /* storage blocked */ }
  if (f && !/[?&]gpu=/.test(location.search) && 'gpu' in navigator) { try { Object.defineProperty(navigator, 'gpu', { value: undefined, configurable: true }); } catch (e) { /* ignore */ } } })();
