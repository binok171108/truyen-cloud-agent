#!/bin/bash
# Cài máy Linux (non-root) để dựng và kiểm truyện Học Viện Thám Tử Nhí.
set -e
if [ ! -x /tmp/bpyenv/venv311/bin/python ] || ! /tmp/bpyenv/venv311/bin/python -c 'import bpy,skimage' 2>/dev/null; then
  mkdir -p /tmp/bpyenv /home/antigravity/.local/bin
  /opt/pipx/bin/uv venv --python 3.11 --seed /tmp/bpyenv/venv311
  /tmp/bpyenv/venv311/bin/python -m pip install -q bpy==5.0.1 numpy==1.26.4 pillow scipy scikit-image
  printf '#!/bin/bash\nexec /tmp/bpyenv/venv311/bin/python "$@"\n' > /home/antigravity/.local/bin/bpy311
  chmod +x /home/antigravity/.local/bin/bpy311
fi
ls /tmp/node-tools/node_modules/playwright >/dev/null 2>&1 || { mkdir -p /tmp/node-tools; (cd /tmp/node-tools && PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm i --silent playwright@1.63.0); }
/tmp/bpyenv/venv311/bin/python -c 'import bpy; print("bpy", bpy.app.version_string)' | tail -1
google-chrome --version || true
