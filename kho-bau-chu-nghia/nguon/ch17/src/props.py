# đồ vật chương 17
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch17/src/_raw/props')
PK, PK2, CR, YE, TE, RE = '#ff5f9c', '#ff9cc4', '#fffaf0', '#ffc94c', '#4fb0bc', '#e04a48'
def hinh(s, y0=0):      # bốn mảnh vải của con diều; gốc ở mũi dưới
    T, L, B_, R = (0,.60*s+y0), (-.25*s,.375*s+y0), (0,y0), (.25*s,.375*s+y0); O = (0,.375*s+y0); return [([T,L,O], PK2), ([L,B_,O], PK), ([B_,R,O], PK2), ([R,T,O], PK)]
def no(c, w=.045): x, y, z = c; return [ell((x+q*w*.95,y,z), w,w*.62,w*.24,(0,0,q*20)) for q in (-1,1)]+[ball((x,y,z), w*.38)]
def tranh():      # diều hồng bay trên đồi cỏ, đuôi thắt nơ
    q = [(-.03+.60*(a-.0), b) for a, b in ()]; f = lambda p: (.045+(p[0]*.94+(p[1]-.375)*.34)*.40, .085+((p[1]-.375)*.94-p[0]*.34)*.40)
    M = [(extr([f(p) for p in t], .016, (0,0,.014)), c) for t, c in hinh(1.0)]; b = f((0,0)); tail = [(b[0]-.010-.030*k, b[1]-.030*k-.006*k*k*.5, .014+.0) for k in range(4)]
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#d8f0f8', '#8ccdf0', -.16, .28)), (ell((-.05,-.165,-.002), .20,.095,.012), '#8cd06a'), (ell((.10,-.180,.004), .14,.070,.012), '#a8dc74'), ([ell((-.13,.17,.004), .046,.018,.008), ell((-.10,.186,.004), .030,.018,.008), ell((.15,-.03,.004), .040,.015,.008)], '#ffffff')]+M+[(tube(tail, .0045), CR), (sum([no((p[0],p[1],.018), .020) for p in tail[1:3]], []), YE), (no((tail[3][0],tail[3][1],.018), .020), TE)]
trang5(P, 17, tranh)
def than():
    V = [(extr(t, .014, (0,0,0)), c) for t, c in hinh(1.0)]
    vien = [cap((a[0],a[1],.004), (b[0],b[1],.004), .0085) for a, b in (((0,.60),(-.25,.375)), ((-.25,.375),(0,0)), ((0,0),(.25,.375)), ((.25,.375),(0,.60)))]
    may = lambda x, y, s: [ell((x-.030*s,y,.010), .030*s,.018*s,.006), ell((x+.028*s,y,.010), .030*s,.017*s,.006), ell((x,y+.013*s,.010), .030*s,.023*s,.007)]
    return sculpt('than', V+[(vien, CR), ([cap((0,.012,.011), (0,.590,.011), .0075), cap((-.240,.375,.011), (.240,.375,.011), .0075)], '#d8a468'), (may(.105,.330,1.0)+may(-.100,.425,.8), '#ffffff'), ([extr(star(.026,.012), .010, (-.085,.300,.010)), extr(star(.020,.009), .010, (.080,.445,.010))], YE), (no((0,.012,.016), .030), RE)], .0060, tris_max=2300, clay_amp=.0002)
def duoi(ten, pts, nos, r=.0065):
    return sculpt(ten, [(tube(pts, r), CR)]+[(no((pts[i][0],pts[i][1],pts[i][2]+.004), .046), c) for i, c in nos], .0050, tris_max=1100, pivot=(0,0,0), clay_amp=.0002)
@P('dieu')
def f():      # con diều hồng: gốc ở mũi dưới, mặt nhìn +z. duoingan = đuôi cụt, duoidai = đuôi dài, daylech = dây buộc lệch, daythang = dây buộc thẳng
    ngan = duoi('duoingan', [(0,0,.004), (.010,-.040,.004), (-.004,-.085,.004), (.012,-.125,.004)], [(2, YE)])
    N = 26; pts = [(.050*math.sin(k/N*9.0)*min(1,k/6), -.90*k/N, .004) for k in range(N+1)]; dai = duoi('duoidai', pts, [(5, YE), (10, TE), (15, RE), (20, YE), (25, TE)])
    st = lambda P_, n: mix('#ffffff', RE, (np.sin(P_[:,1]*170+P_[:,0]*60) > .1)*1.0)
    lech = sculpt('daylech', [([cap((-.165,.440,.012), (-.150,.235,.115), .0075), cap((-.150,.235,.115), (.085,.150,.012), .0075), tube([(-.150,.235,.115), (-.205,.215,.120), (-.200,.165,.118), (-.150,.170,.118), (-.140,.215,.118)], .0065), tube([(-.150,.235,.115), (-.120,.180,.120), (-.135,.110,.118), (-.100,.080,.112)], .0065)], st), (ball((-.150,.235,.115), .018), '#c83c40')], .0050, tris_max=900, pivot=(0,.30,.012), clay_amp=0)
    thang = sculpt('daythang', [([cap((0,.545,.012), (0,.345,.125), .0075), cap((0,.345,.125), (0,.110,.012), .0075)], st), (ring((0,.345,.128), .017, .0065, axis='z'), '#c83c40')], .0050, tris_max=700, pivot=(0,.30,.012), clay_amp=0)
    return [than(), ngan, dai, lech, thang]
@P('cuon')
def f():      # cuộn dây trắng đỏ có hai tay cầm
    soc = lambda P_, n: mix('#ffffff', RE, (np.sin(P_[:,0]*175) > 0)*1.0)
    return sculpt('cuon', [(cyl((-.058,0,0), (.058,0,0), .052), soc), ([cyl((s*.066-.007,0,0), (s*.066+.007,0,0), .076) for s in (-1,1)], RE), ([cyl((s*.073-.003,0,0), (s*.073+.003,0,0), .040) for s in (-1,1)], '#ffffff'), ([cap((s*.075,0,0), (s*.135,0,0), .015, .017) for s in (-1,1)], '#f0c080')], .0052, tris_max=1300, clay_amp=.0002)
@P('soi')
def f(): return sculpt('soi', [(cyl((0,0,0), (0,1,0), .0058, n=6), '#ffffff')], .02, tris_max=60, clay_amp=0, it=0) if 0 else _soi()
def _soi():
    bm = bmesh.new(); cyl((0,0,0), (0,1,0), .0060, n=6)['mesh'](bm); me = bpy.data.meshes.new('soi'); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new('soi', me)); paint(ob, '#ffffff', ao=0, jitter=0); ob.data.materials.append(vmat(ob)) if not ob.data.materials else None; return ob
P.run()
