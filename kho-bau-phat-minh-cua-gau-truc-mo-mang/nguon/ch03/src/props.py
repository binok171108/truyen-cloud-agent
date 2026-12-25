import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch03/src/_raw/props')
NOTE = '#ffe36e'
@P('truyen')
def f():   # open storybook lying on the table
    def pg(s): return [box((s*.115, .022, 0), .108, .014, .085, .012, (0, 0, -s*7))]
    return sculpt('truyen', [(box((0, .007, 0), .235, .007, .095, .006), '#e0794f'), (pg(-1), grad('#fff6dc', '#fffdf4', 0, .05)), (pg(1), grad('#fff6dc', '#fffdf4', 0, .05)),
        (box((-.12, .0365, -.012), .06, .003, .045, .003, (0, 0, 7)), '#8fd0ee'), (ball((-.14, .04, -.02), .02), '#ffd85a'), ([box((.12, .0365, -.05+.028*k), .07, .002, .005, .002, (0, 0, -7)) for k in range(4)], '#b8a48c')], .005, tris_max=2200)
@P('giaymau')
def f():   # three loose paper markers
    out = []
    for k, (x, c, a) in enumerate(((-.06, '#f4849c', 10), (.0, '#5fb8e4', -8), (.06, '#8fce5c', 16))): out.append(sculpt(f'g{k}', [(box((x, .008, .01*k), .022, .004, .07, .004, (0, a, 3)), grad(c, '#fff8ec', .0, .03, 1))], .0035, tris_max=360, pivot=(x, .008, .01*k), clay_amp=.0015))
    return out
@P('lokeo')
def f():
    return [sculpt('than', [(lathe(curve([(0,0), (.07,0), (.085,.03), (.085,.13), (.06,.165), (.058,.185), (0,.185)], 3)), lambda P, n: mix('#f4fafa', '#ffffff', ss(P[:,1], 0, .15))), (box((0, .085, .08), .052, .035, .012, .01), '#ffd85a'), (ring((0, .085, .094), .017, .005, axis='z'), '#e0794f')], .004, tris_max=2000),
            sculpt('nap', [(lathe(curve([(0,.18), (.068,.18), (.07,.215), (.05,.228), (0,.23)], 3)), stripes('#4f94b8', '#66acd0', 90, 0)), (cap((0,.225,0), (0,.262,0), .02, .024), '#3f7ea0')], .004, tris_max=900, pivot=(0, .18, 0))]
@P('giaytrang')
def f(): return sculpt('giay', [(box((0,0,0), .095, .11, .006, .008), grad('#f6f0e0', '#fffef8', -.1, .1)), ([box((-.0, .05-.034*k, .0065), .062-.012*(k%2), .004, .003, .003) for k in range(4)], '#8fa8c0'), (box((0, .098, -.004), .088, .01, .004, .003), '#bfe8dc')], .0042, tris_max=1100)
@P('bangthu')
def f():   # small cork test board on an easel
    return sculpt('bang', [(box((0,.36,0), .27, .2, .014, .012), speck('#e2b480', '#c08e5e', 38)), ([box((0,.36+s*.205,.004), .295,.022,.024,.01) for s in (-1,1)] + [box((s*.285,.36,.004), .022,.22,.024,.01) for s in (-1,1)], wood('#b07c50', '#7a5440')), ([cap((s*.18,.15,-.01), (s*.24,.0,.05), .016) for s in (-1,1)] + [cap((0,.2,-.02), (0,.0,-.16), .016)], '#8e6656')], .006, tris_max=2600)
@P('kinhlup')
def f():   # giant magnifier showing the tiny glue balls
    balls = [ell((-.17+.068*i+(.034 if j%2 else 0), .31+.052*j+(.012 if i%2 else 0), .012), .03, .03, .026) for j in range(-2,4) for i in range(6) if math.hypot(-.17+.068*i+(.034 if j%2 else 0), .052*j-.02) < .165]
    return [sculpt('khung', [(ring((0,.33,0), .215,.026, axis='z', n=36), metal()), (cap((0,.12,0), (0,.02,0), .02), '#8e6656'), (lathe([(0,0), (.12,0), (.11,.02), (.03,.035), (0,.035)]), wood('#b07c50','#7a5440')), (cyl((0,.33,-.012), (0,.33,-.002), .205), grad('#a8dcf0','#e2f6fa', .15,.5))], .006, tris_max=2600),
            sculpt('hat', [(balls, lambda P, n: mix('#f4a84c', '#fff0b8', ss(n[:,1]*.6+n[:,2]*.5, -.2, .9)))], .0052, tris_max=2600),
            sculpt('togiay', [(box((0,.33,.052), .155,.13,.007,.008), grad('#f2ead6','#fffdf6',.2,.45)), ([box((0,.38-.036*k,.06), .10-.02*(k%2),.005,.003,.003) for k in range(4)], '#8fa8c0')], .005, tris_max=900, pivot=(0,.33,.052))]
@P('sachhat')
def f():   # hymn book on a stand, pages open to the camera
    a = (-22, 0, 0)
    return [sculpt('gia', [(cap((0,.05,-.03), (0,.62,-.03), .017), DARKWOOD), ([cap((0,.06,-.03), (math.cos(t)*.17,.012,-.03+math.sin(t)*.15), .015) for t in (.5, 2.64, 4.71)], DARKWOOD), (box((0,.70,-.035), .24,.15,.012,.01,a), wood('#a8744c','#6e4a3a')), (box((0,.565,.05), .24,.012,.035,.008), wood('#a8744c','#6e4a3a'))], .006, tris_max=1500),
            sculpt('sach', [(box((0,.715,-.01), .225,.142,.012,.01,a), '#7c4468'), ([box((s*.11,.72,.014), .1,.13,.012,.012,(-22,s*7,0)) for s in (-1,1)], grad('#fbf0d4','#fffdf2',.6,.85)), ([box((s*.11,.79-.045*k,.052-.018*k*-1-.036*(1 if True else 0)+.0), .078,.0035,.003,.002,(-22,s*7,0)) for s in (-1,1) for k in range(4)], '#8a7a90')], .005, tris_max=2400)]
@P('manhgiay')
def f():   # plain slips that keep falling out of the hymn book
    return [sculpt(f'm{k}', [(box((x,.006,z), .02,.0035,.05,.003,(0,a,0)), '#fffef6')], .003, tris_max=240, pivot=(x,.006,z), clay_amp=.001) for k, (x, z, a) in enumerate(((-.12,.0,20), (0,.05,-34), (.13,.01,70)))]
@P('giayvang')
def f(): return sculpt('to', [(box((0,0,0), .075,.075,.0055,.006), grad('#ffd84e', '#fff08c', -.07, .07)), (box((0,.06,-.004), .07,.012,.004,.003), '#fff8d0'), ([box((-.008,.02-.026*k,.006), .045-.012*(k%2),.0035,.003,.002) for k in range(3)], '#a88a4c')], .0036, tris_max=900)
@P('tapgiay')
def f(): return sculpt('tap', [([box((.003*(k%2),.011+.015*k,0), .08,.0075,.08,.006,(0,k*3-4,0)) for k in range(5)], lambda P, n: mix('#f2c23c', '#fff08c', ss(P[:,1]+n[:,1]*.03, .0, .1)))], .004, tris_max=900)
@P('choikeo')
def f(): return sculpt('choi', [(cap((0,.05,0), (0,.24,0), .011, .015), '#e0794f'), (cyl((0,.03,0), (0,.066,0), .018), metal('#b8c4d4','#ffffff','#7c8ca4')), (extr([(-.02,.035), (.02,.035), (.016,-.012), (0,-.024), (-.016,-.012)], .018), grad('#fff6d8','#e8c078', -.02, .035))], .0032, tris_max=1300)
P.run()
