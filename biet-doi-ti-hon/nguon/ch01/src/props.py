import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'tools/blender'))
from metaclay import *
import claylib as lib
P=Props(str(here/'_raw/props'))
# Review quantized exports in the kit instead of rendering individual raw turntables.
lib.snapshot=lambda *a,**k:None
def build(name,strokes,step=.009,count=1900):
    return sculpt(name,strokes,step,count,.035*step)
teal='#4a9478';lime='#94cc62';yellow='#ffc452';ivory='#fff7dc';glass='#dff1f2';blue='#52bce0';orange='#fc9147'
@P('tau')
def tau():
    return build('tau',[(ell((0,.37,0),.745,.34,.34),teal),(ell((.12,.56,0),.47,.22,.265),lime),
       (ell((-.35,.13,0),.27,.075,.23),'#327e73'),(ell((.39,.13,0),.25,.075,.23),'#327e73'),
       (ell((.19,.741,0),.17,.073,.14),ivory),(ball((.19,.807,0),.057),yellow),
       (ell((-.57,.59,0),.087,.17,.077,rot=(0,0,30)),lime),
       (ell((-.64,.436,0),.115,.065,.13),yellow)],.014,3400)
@P('kinh')
def kinh():
    def p(P,n):
        r=np.linalg.norm(P[:,:2],axis=1)
        c=mix('#71c9dc',glass,ss(P[:,1],-.12,.1))
        c=mix(c,'#ffda77',ss(r,.098,.116))
        return mix(c,'#fffef5',ss(P[:,1]-.35*P[:,0],.036,.048)*(1-ss(r,.078,.101)))
    return build('kinh',[(ell((0,0,0),.143,.143,.041),p)],.005,850)
@P('vit')
def vit():
    return build('vit',[(ball((0,0,0),.066),yellow)]+[(ell((.119*math.cos(a),.119*math.sin(a),0),.107,.053,.038,(0,0,math.degrees(a))),orange) for a in [0,2.094,4.189]],.005,1250)
@P('pha')
def pha():
    return build('pha',[(ell((0,0,0),.121,.115,.106),yellow),(ell((.056,.01,.054),.091,.090,.074),ivory)],.006,740)
@P('bongem')
def bong():
    def rainbow(P,n):
        angle=np.arctan2(P[:,1]-.39,P[:,0])
        return .76+.23*np.sin(angle[:,None]*2+np.array([0,2,4]))
    return build('bongem',[(ring((0,.39,0),.99,.022,'z'),rainbow),(ell((-.53,1.22,.01),.17,.04,.03,(0,0,34)),ivory),(ball((-.73,1.066,.01),.043),ivory)],.012,2700)
@P('denmam')
def den():
    return build('denmam',[(ell((0,0,0),.23,.084,.08),teal),(ell((.22,0,0),.099,.125,.111),blue),
      (ell((-.22,0,0),.099,.125,.111),orange),(ball((0,0,.075),.039),yellow),
      (ell((-.062,.116,0),.097,.043,.039,(0,0,-38)),lime),(ell((.061,.125,0),.094,.042,.038,(0,0,50)),'#71b860')],.007,1720)
@P('hop')
def hop():
    return build('hop',[(box((0,.135,0),.304,.142,.194,.038),'#dc8d62'),(box((0,.256,0),.324,.074,.214,.043),yellow),(ball((0,.218,.197),.076),teal),(ball((0,.22,.254),.033),ivory)],.009,1310)
@P('goi')
def goi():
    return build('goi',[(ell((0,.11,0),.33,.145,.196),check('#7dcac7','#c6efdb',28,0,2))]+[(ball((s*.259,.11,t*.134),.057),'#7ec8c7') for s in (-1,1) for t in (-1,1)],.01,960)
@P('kemque')
def kem():
    return build('kemque',[(ell((0,.22,0),.079,.122,.052),'#ff9eab'),(ell((0,.283,0),.08,.077,.053),ivory),(cap((0,.015,0),(0,.15,0),.017),'#da9b63')],.004,815)
@P('lon')
def lon():
    def label(P,n):
        y=P[:,1];c=mix('#5ea5bf','#efb462',ss(y,.083,.103))
        return mix(c,ivory,ss(abs(y-.137),.09,.106))
    return build('lon',[(cap((0,.068,0),(0,.208,0),.072),label)],.005,600)
@P('nuoc')
def nuoc():
    return build('nuoc',[(cap((0,.08,0),(0,.19,0),.093),'#6cc2cd'),(ell((0,.236,0),.105,.044,.105),ivory),(ring((.098,.14,0),.065,.018,'z'),'#6cc2cd')],.0057,1040)
@P('suong')
def suong():
    return build('suong',[(ell((0,.23,0),.242,.235,.24),lit('#6ba8de','#b8faff')),(ell((-.092,.353,.151),.057,.062,.028),ivory),(ball((.02,.413,.135),.025),ivory)],.009,1300)
@P('laem')
def la():
    return build('laem',[(ell((0,.23,0),.76,.12,.29,(0,0,12)),lit('#4c9c69','#add656')),(cap((-.61,.117,.24),(.57,.35,.12),.028),'#fff393')],.013,1310)
@P('banhmi')
def banh():
    return build('banhmi',[(ell((0,.13,0),.28,.15,.174),lit('#db9556','#fff2bc')),(ball((.17,.138,.053),.134),'#e8ad68')],.009,830)
@P('tebao')
def cell():
    return build('tebao',[(ell((0,.5,0),.617,.56,.43),lit('#da8eab','#ffd4bd')),
        (ell((0,.842,0),.645,.298,.46),lit('#e97795','#ffb6b2')),
        (ell((.03,1.05,0),.296,.194,.236),'#ffbe9e'),
        (ell((-.04,.236,.362),.169,.25,.079),'#82659a'),
        (ell((.278,.558,.374),.126,.127,.067),'#ffdf99'),(ell((-.278,.558,.374),.126,.127,.067),'#ffdf99'),
        (ell((0,1.21,0),.137,.123,.109),'#ffdb73')],.016,1960)
@P('catgio')
def cat():
    return build('catgio',[(ell((0,y,0),.157,.042,.157),teal) for y in (.045,.52)]+[(ell((0,y,0),.125,.135,.125),lit('#f6bb48',glass)) for y in (.17,.395)]+[(ball((0,.28,0),.047),yellow)],.0065,1300)
@P('sohon')
def so():
    return build('sohon',[(box((0,.225,0),.178,.235,.042,.018),'#438581'),(box((.012,.23,.034),.163,.215,.022,.012),'#f8d89b'),(ell((0,.24,.059),.087,.09,.026),teal),(ell((0,.24,.083),.035,.061,.015,(0,0,-35)),lime)],.006,1240)
P.run()
