import sys; sys.path.insert(0, '/home/user/book/tools')
from bangtin import *
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
def mat(d):   # mắt mở (ảnh chụp mô hình đang khép mí)
    for x, y, r in ((236, 129, 7.5), (254, 129, 6)): d.oval(x-r, y-r, x+r, y+r, '#241820', None); d.oval(x-r*.6, y-r*.7, x, y-r*.1, '#ffffff', None)
make('36', 'BẢNG TIN ĐẠI HỘI', [lambda d: None], [fn(lambda d: (d.line([(60, 214), (384, 206)], '#8a6040', 14), d.line([(60, 209), (384, 201)], '#b88860', 4))), shot('vooc', 222, 216, 236), text('chân nâu đỏ', 112, 262, 21, '#b03c28'), arrow(140, 248, 196, 206, '#e0594f', 5), text('đuôi trắng', 326, 312, 21, '#5a6a8c'), arrow(268, 308, 226, 294, '#5a86ba', 5), text('râu trắng', 338, 132, 21, '#5a6a8c'), arrow(286, 136, 262, 142, '#5a86ba', 5)],
     'Nhìn lại, hỏi thêm, sửa ngay', ['Voọc chà vá', 'Sống trên cây', 'Ăn lá non', 'Lông nâu đỏ', 'Đã hỏi cô Thu'])

# mặt bảng lúc đầu: tờ tin vừa dán, bị sương đêm phủ mờ, lấm tấm giọt nước
f = '/home/user/book/ch36/textures/'; ro = Image.open(f+'kinh-ro.webp').convert('RGB'); W, H = ro.size; r = np.random.default_rng(36)
im = np.asarray(ro.filter(ImageFilter.GaussianBlur(17)), float); y, x = np.mgrid[0:H, 0:W]; k = .72+.10*np.sin(x*.012+1)*np.cos(y*.017); im = im*(1-k[..., None])+np.array([196, 220, 236.])*k[..., None]; im = Image.fromarray(np.clip(im, 0, 255).astype('uint8')); d = ImageDraw.Draw(im, 'RGBA')
for _ in range(330):
    a, b, s = r.uniform(24, W-24), r.uniform(22, H-22), r.choice([2, 2.5, 3, 4, 6, 9], p=[.3, .25, .2, .14, .08, .03]); d.ellipse([a-s, b-s, a+s, b+s*1.15], fill=(150, 190, 216, 210)); d.ellipse([a-s*.75, b-s*.55, a+s*.8, b+s*1.05], fill=(226, 242, 250, 235)); d.ellipse([a-s*.5, b-s*.6, a-s*.05, b-s*.1], fill=(255, 255, 255, 255))
for a, b, L in ((120, 90, 90), (300, 60, 130), (470, 150, 110), (560, 70, 80), (210, 260, 90)): d.line([(a, b), (a+2, b+L)], fill=(222, 240, 248, 190), width=5); d.ellipse([a-5, b+L-6, a+9, b+L+10], fill=(232, 246, 252, 240))
im.save(f+'kinh-mo.webp', quality=86, method=6)
