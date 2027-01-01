import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vi_sinh import *
out=Path(__file__).resolve().parents[2]/'shared/models/cast/v2'
for name,base,bib in zip('giay nut saochim lua tra bong kem bot gio dom'.split(),'b37650 98c757 564973 e8ae56 7bc9bd cda2df 4b8fbc ff9182 b36b44 3db499'.split(),'ffe6b2 fdf4a4 ffce53 924967 e2fff2 ffeac4 ffbb96 ffcf86 ffe9cf ffe375'.split()):
 reset()
 j={'root':(None,(0,0,0)), 'spine':('root',(0,.09,0)), 'head':('spine',(0,.20,0)),'eyes':('head',(0,.264,.096)), 'mouth':('head',(0,.222,.096))}
 for s,k in [(1,'A'),(-1,'B')]:
  j['arm'+k]=('spine',(s*.083,.16,0));j['leg'+k]=('root',(s*.045,.069,0))
 f=MetaFig(name,j,tex=768);f.k=1
 def rig(P):
  x,y,z=P.T;h=ss(y,.169,.211);a=ss(abs(x),.068,.096)*(1-h)*ss(y,.06,.10);l=ss(y,.091,.054)*(1-a)
  return dict(head=h,armA=a*(x>0),armB=a*(x<=0),legA=l*(x>0),legB=l*(x<=0),spine=1-a-h-l)
 def color(P,n):
  x,y,z=P.T;u=abs(x);c=mix('#'+base,'#fff1dd',.21*ss(y,.09,.35))
  c=over(c,'#'+bib,ss(z,.022,.05)*ss(y,.17,.139)*ss(u,.08,.058))
  c=over(c,'#fff2d5',g(u,y,.0,.229,.05,.026)*ss(z,.053,.08))
  c=over(c,'#f79786',g(u,y,.065,.235,.021,.012)*ss(z,.042,.069)*.86)
  if name in ('bong','dom','gio'):c=over(c,'#'+bib,ss(u,.103,.15)*ss(-z,.014,.05))
  if name=='dom':c=over(c,'#ffe664',ss(-z,.07,.12))
  if name=='saochim':c=over(c,'#ffcc60',ss(y,.34,.366))
  if name in ('lua','gio','giay'):c=over(c,'#ffc6a8',g(u,y,.083,.354,.019,.03)*ss(z,0,.008))
  return c
 def g(u,v,x,y,a,b):return np.exp(-((u-x)/a)**2-((v-y)/b)**2)
 p=[((0,.264,0),(.119,.098,.103)),((0,.117,0),(.087,.096,.076))]
 for s in (-1,1):
  p.extend([((s*.048,.032,.012),(.038,.032,.052)),((s*.088,.14,.008),(.03,.044,.035)),((s*.105,.108,.026),(.027,.032,.034))])
  if name in ('giay','lua','gio','nut'):p.append(((s*.081,.335,-.006),(.037,.068 if name=='lua' else .038,.034)))
  if name in ('bong','dom','gio'):
   p+= [((s*.131,.156,-.066),(.063,.087,.035)),((s*.126,.093,-.051),(.048,.057,.036))]
   if name!='gio':p+= [((s*.047,.362,-.004),(.009,.043,.009)),((s*.048,.4,-.004),(.015,.018,.015))]
  if name=='tra':p.append(((s*.12,.104,.017),(.036,.045,.03)))
 if name in ('giay','lua','gio','dom'):p.append(((0,.092,-.098),(.066,.048,.087)))
 if name in ('bot','saochim'):p+=[((0,.35,-.008),(.033,.046,.03)),((.024,.38,-.01),(.03,.019,.021))]
 if name=='bot':p.extend([((.069,.048,-.018),(.07,.031,.035)),((.123,.072,-.022),(.025,.034,.032))])
 f.surface('Friend',p,color,'spine',4800,.003,rig)
 def eyes(P,n):
  x,y,z=P.T
  c=mix('#784537','#302234',ss(y,.247,.266))
  return over(c,'#fffdf4',ss(np.hypot(abs(x+.004)-.045,y-.27),.0055,.0035))
 f.surface('Look',[((s*.045,.264,.095),(.013,.017,.008)) for s in [-1,1]],eyes,'eyes',1050,.0014)
 beak=name in ('saochim','kem','bot')
 f.surface('Voice',[((0,.228,.097),(.024,.012,.023 if name!='bot' else .043) if beak else (.012,.006,.007))],'#ffb043' if beak else '#763936','mouth',360,.0013)
 f.build(str(out/(name+'.glb')),webp_q=85)
 (out/(name+'.png')).unlink(missing_ok=True)
