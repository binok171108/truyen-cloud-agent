import sys
from PIL import Image
for n in sys.argv[1:]:
    im = Image.open(f'/tmp/poster-{n}.jpg').convert('RGB'); im.save(f'ch{n}/textures/poster.webp', quality=78)
