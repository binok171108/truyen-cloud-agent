import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vi_sinh import *
reset()
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
j={'root':(None,(0,0,0)), 'spine':('root',(0,.1,0)), 'head':('spine',(0,.213,0)),
   'eyes':('head',(0,.271,.091)), 'mouth':('head',(0,.245,.092))}
for s,k in ((1,'A'),(-1,'B')):
    j['arm'+k]=('spine',(s*.049,.195,0))
    j['leg'+k]=('root',(s*.031,.108,0))
f=MetaFig('minh',j,tex=1024)
f.k=1
def rig(P):
    x,y,z=P.T; a=ss(abs(x),.046,.069)*(1-ss(y,.2,.223))*ss(y,.093,.13)
    l=(1-ss(y,.086,.121))*(1-a); h=ss(y,.197,.227)
    return dict(armA=a*(x>0),armB=a*(x<=0),legA=l*(x>0),legB=l*(x<=0),head=h,spine=1-h-a-l)
def paint(P,n):
    x,y,z=P.T;u=abs(x); fr=ss(z,.043,.068)
    c=mix('#ea9c71','#ffcea1',ss(y,.21,.284))
    c=over(c,'#ff8868',np.exp(-((u-.055)/.017)**2-((y-.249)/.010)**2)*.86*fr)
    c=over(c,'#67362d',soft(e2(u,y,.036,.296,.013,.0028,-8),.00065)*fr)
    c=over(c,'#ef9373',soft(e2(u,y,.094,.259,.009,.013),.002)*ss(z,.01,.019))
    c=over(c,'#f39774',soft(e2(x,y,0,.255,.006,.003),.002)*fr)
    for dx,dy in ((.047,.249),(.055,.245),(.058,.25)):
        c=over(c,'#c46a51',soft(e2(u,y,dx,dy,.0016,.0016),.0004)*fr)
    c=over(c,'#fce4a2',((y<.069)&(y>.017)).astype(float))
    c=over(c,'#fff7de',((y<.055)&(y>.039)).astype(float))
    c=over(c,'#487786',ss(.039-y,0,.003))
    c=over(c,'#fdf3db',ss(.014-y,0,.003))
    c=over(c,'#ffb85d',ss(.029-y,0,.004)*ss(z,.034,.051))
    short=mix('#465583','#6480a8',ss(y,.047,.101))
    c=over(c,short,((y>.061)&(y<.114)&(u<.063)).astype(float))
    c=over(c,'#90b0cf',((y>.061)&(y<.068)).astype(float))
    sh=(y<.214)&(y>.116)&((u<.059)|(y>.161))
    c=over(c,mix('#328685','#67cbb5',ss(y,.113,.21)),sh)
    c=over(c,'#ffdf96',sh&((y<.122)|((u>.055)&(y<.17))|(y>.202)))
    c=over(c,'#fff6de',soft(e2(x,y,.001,.163,.016,.023,-36),.001)*ss(z,.025,.036))
    c=over(c,'#5aaa91',soft(e2(x,y,0,.158,.0016,.021,-36),.001)*ss(z,.025,.036))
    return c
body=[((0,.282,0),(.100,.090,.093)),((0,.256,.021),(.087,.049,.068)),
      ((0,.204,.0),(.031,.036,.030)),((0,.157,0),(.057,.063,.045)),
      ((0,.108,0),(.055,.035,.041)),((0,.256,.090),(.007,.006,.007))]
for s in (-1,1):
    body+=[((s*.095,.26,0),(.017,.022,.021)),((s*.052,.187,0),(.025,.023,.025)),
           ((s*.070,.167,0),(.018,.028,.020)),((s*.078,.145,.009),(.014,.026,.016)),
           ((s*.081,.125,.019),(.018,.021,.019)),((s*.069,.13,.03),(.008,.011,.009)),
           ((s*.031,.086,0),(.029,.036,.035)),((s*.034,.049,.0),(.019,.034,.019)),
           ((s*.034,.022,.011),(.029,.022,.044))]
f.surface('Minh',body,paint,'head',4900,.00225,rig)
hair=[((0,.325,-.027),(.108,.064,.093)),((0,.293,-.049),(.105,.076,.055))]
for s in (-1,1):
    hair.extend([((s*.088,.308,.013),(.021,.041,.051)),((s*.096,.329,-.033),(.018,.028,.043)),
                 ((s*.072,.362,.005),(.042,.031,.05)),((s*.05,.382,-.028),(.038,.022,.046))])
for i,x in enumerate([-.079,-.055,-.026,.006,.038,.068,.088]):
    y=[.322,.329,.342,.350,.335,.329,.318][i]
    hair.append(((x,y,.082-.035*(x/.09)**2),(.027,.032,.026)))
hair+=[((-.02,.392,.01),(.03,.019,.029)),((-.036,.407,.012),(.021,.013,.015)),((-.052,.412,.005),(.012,.009,.011))]
def haircolor(P,n):
    x,y,z=P.T
    c=mix('#432737','#814937',ss(y,.29,.397))
    return over(c,'#ac6944',np.exp(-((y-.351+.005*np.sin(85*x))/.004)**2)*ss(z,.05,.103)*.51)
f.surface('Curls',hair,haircolor,'head',2200,.002)
def eyes(P,n):
    x,y,z=P.T;u=x-np.sign(x)*.036;v=y-.271
    c=mix('#ac6335','#2f2128',ss(v,-.015,.002))
    c=over(c,'#291d29',soft(e2(u,v,0,.002,.008,.011),.0005))
    for xx,vy,r in ((-.003,.006,.0037),(.004,-.004,.0016)):
        c=over(c,'#fffef2',soft(e2(u,v,xx,vy,r,r),.00045))
    return c
f.surface('Eyes', [((s*.036,.271,.086),(.0115,.015,.0075)) for s in (-1,1)],eyes,'eyes',1060,.0014)
def lips(P,n):
    x,y,z=P.T
    return mix('#893b43','#fd9692',ss(.243-y,0,.004))
f.surface('Mouth',[((0,.242,.09),(.011,.006,.005))]+[((s*.009,.245,.088),(.004,.0028,.003)) for s in (-1,1)],lips,'mouth',400,.001)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'minh.blend'),copy=True,compress=True)
f.build(str(out/'minh.glb'),webp_q=90)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(out/'minh-rig.blend'),copy=True,compress=True)
