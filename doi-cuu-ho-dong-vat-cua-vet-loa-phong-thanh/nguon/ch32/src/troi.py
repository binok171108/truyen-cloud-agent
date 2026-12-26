# Dải Ngân Hà của chương 32: một tấm trời lớn cộng sáng lên nền trời (đen = không thêm gì) → ../textures/nganha.webp (2048×810)
import numpy as np
from PIL import Image, ImageFilter
W, H = 2048, 810; r = np.random.default_rng(32); y, x = np.mgrid[0:H, 0:W].astype(np.float32); X = x/W; Y = 1-y/H   # X 0..1 trái sang phải, Y 0..1 dưới lên
def fbm(s, oc, seed, sx=1., sy=1.):
    g = np.random.default_rng(seed); out = np.zeros((H, W), np.float32); a = 1.; t = 0
    for k in range(oc):
        nx, ny = max(2, int(s*2.53*2**k*sx)), max(2, int(s*2**k*sy)); im = Image.fromarray((g.random((ny, nx))*255).astype('uint8')).resize((W, H), Image.BICUBIC); out += (np.asarray(im, np.float32)/255-.5)*a; t += a; a *= .56
    return out/t*2.6
ss = lambda v, a, b: (lambda t: t*t*(3-2*t))(np.clip((v-a)/(b-a), 0, 1))
# trục dải: từ chân trời bên trái vắt lên cao bên phải; (X-.5)*430 m, Y*170 m
c = .235+.23*X+.060*np.sin((X-.1)*3.0); w = .108+.046*np.exp(-((X-.56)/.17)**2)+.012*np.sin(X*11)
n1, n2, n3 = fbm(3, 6, 1), fbm(6, 5, 2), fbm(9, 5, 3); d = (Y-c+n1*.030)/w
band = np.exp(-(d*1.02)**2)*(.86+.34*n2); halo = np.exp(-(d*.46)**2)*.42; core = np.exp(-((X-.56)/.135)**2-(d*1.15)**2)
lane = np.exp(-((d+.10+n3*.75)*3.3)**2)*ss(n1+.30*np.cos((X-.56)*7), -.34, .42); lane2 = np.exp(-((d-.52+n2*.9)*4.4)**2)*ss(n3, -.1, .5)*.8   # khe bụi tối
dust = np.clip(1-.80*lane-.55*lane2, .12, 1); L = np.clip(band*1.02+core*.62, 0, 2)*dust+halo*.62
col = np.zeros((H, W, 3), np.float32); A = lambda *q: np.array(q, np.float32)
hue = ss(n3+.5*n2, -.6, .7)[..., None]; col += L[..., None]*(A(88, 118, 190)*(1-hue)+A(132, 112, 196)*hue); col += (core*dust)[..., None]*A(112, 74, 34); col += (np.exp(-(d*2.4)**2)*dust*ss(n2, -.3, .9))[..., None]*A(52, 44, 40)
for q, (a, b) in enumerate(((.22, .02), (.37, .25), (.70, -.18), (.80, .15), (.90, -.12))):   # đám khí hồng
    X0 = a; Y0 = .235+.23*a+.060*np.sin((a-.1)*3)+b*.10; g = np.exp(-(((X-X0)*2.53)**2+(Y-Y0)**2)/(.022+.006*(q % 3))**2)*(.6+.6*n3); col += g[..., None]*A(120, 42, 76)
for a, b, s in ((.135, .70, .030), (.215, .80, .019)): g = np.exp(-(((X-a)*2.53/1.5)**2+(Y-b)**2)/s**2)*(.7+.5*n3); col += g[..., None]*A(70, 82, 120)   # hai đám mây Ma-gien-lăng của trời Nam
# sao: hàng nghìn chấm nhỏ, dày hơn trong dải
S = np.zeros((H, W, 3), np.float32); dens = np.clip(.10+.95*band*dust+.18*halo, 0, 1); N = 26000; px, py = r.integers(1, W-1, N), r.integers(1, H-1, N); k = r.random(N) < dens[py, px]; px, py = px[k], py[k]; m = r.random(len(px))**5*200+26
tone = r.random((len(px), 1)); cs = A(200, 218, 255)*(1-tone)+A(255, 232, 206)*tone; np.add.at(S, (py, px), cs/255*m[:, None])
S = np.asarray(Image.fromarray(np.clip(S, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.55)), np.float32)*1.9
G = np.zeros((H, W, 3), np.float32)
def sao(X0, Y0, R, t):
    cx, cy = X0*W, (1-Y0)*H; q = np.hypot(x-cx, y-cy); a = (np.clip(1.25-q/R, 0, 1)*255+np.exp(-(q/(R*3.0))**2)*88)[..., None]; G[:] = np.maximum(G, a*A(*t)/255)
for _ in range(90): sao(r.random(), r.random()**1.1, r.uniform(1.5, 3.0), ((214, 228, 255), (255, 240, 214), (255, 255, 255))[r.integers(3)])
for a, b, R in ((.350, .455, 4.0), (.366, .330, 4.4), (.339, .392, 3.6), (.375, .405, 3.5), (.366, .375, 2.4), (.425, .372, 4.6), (.452, .386, 4.4)): sao(a, b, R, (232, 240, 255))   # chòm Nam Thập và hai sao chỉ đường
out = col*.80+S+G; e = ss(X, 0, .05)*ss(1-X, 0, .05)*ss(1-Y, 0, .16)*ss(Y, .0, .10)[...]; out = out*e[..., None]
Image.fromarray(np.clip(out, 0, 255).astype('uint8')).save('../textures/nganha.webp', quality=78, method=6)
bg = np.zeros((H, W, 3), np.float32); bg[:] = A(30, 56, 124); bg = bg*(.72+.5*(1-Y))[..., None]; Image.fromarray(np.clip(bg+out, 0, 255).astype('uint8')).resize((1280, 506)).save('/tmp/32_sky.jpg')
