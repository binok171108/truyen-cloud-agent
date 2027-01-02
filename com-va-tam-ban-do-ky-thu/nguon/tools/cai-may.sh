#!/bin/bash
# Cài máy cloud mới để dựng và kiểm truyện (chạy một lần, vài phút). Mỗi bước tự bỏ qua nếu đã có. Nguồn phải nằm ở /home/user/book.
set -e
if [ ! -x /tmp/bpyenv/venv311/bin/python ] || ! /tmp/bpyenv/venv311/bin/python -c 'import bpy,skimage' 2>/dev/null; then
  mkdir -p /tmp/bpyenv; (python3.11 -m venv /tmp/bpyenv/venv311 || uv venv --python 3.11 --seed /tmp/bpyenv/venv311)
  /tmp/bpyenv/venv311/bin/python -m pip install -q bpy==5.0.1 numpy==1.26.4 pillow scipy scikit-image
fi
printf '#!/bin/bash\nexec /tmp/bpyenv/venv311/bin/python "$@"\n' > /usr/local/bin/bpy311; chmod +x /usr/local/bin/bpy311
if [ ! -x /tmp/chromium ] || [ ! -f /tmp/libEGL.so ]; then
  mkdir -p /tmp/spc /tmp/al2023; (cd /tmp/spc && npm i --silent @sparticuz/chromium >/dev/null)
  cat > /tmp/spc/mo.mjs <<'J'
import fs from 'node:fs'; import zlib from 'node:zlib'; import { execSync } from 'node:child_process'; const B = '/tmp/spc/node_modules/@sparticuz/chromium/bin/', D = process.argv[2] || '/tmp';
fs.writeFileSync(`${D}/chromium`, zlib.brotliDecompressSync(fs.readFileSync(B + 'chromium.br')), { mode: 0o755 });
for (const [f, o] of [['swiftshader.tar.br', D], ['al2023.tar.br', `${D}/al2023`]]) if (fs.existsSync(B + f)) { fs.mkdirSync(o, { recursive: true }); fs.writeFileSync('/tmp/spc/x.tar', zlib.brotliDecompressSync(fs.readFileSync(B + f))); execSync(`tar -xf /tmp/spc/x.tar -C ${o}`); }
J
  node /tmp/spc/mo.mjs
fi
ls /opt/node-tools/node_modules/playwright >/dev/null 2>&1 || { mkdir -p /opt/node-tools; (cd /opt/node-tools && PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm i --silent playwright@1.63.0); }
bpy311 -c 'import bpy; print("bpy", bpy.app.version_string)' | tail -1; LD_LIBRARY_PATH=/tmp:/tmp/al2023/lib /tmp/chromium --version
