"""Low trolley for the five dishes and the rainbow plate, metres, Y up."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
sys.argv=['food_cart','--','xeMon']
from anatomy import *
begin('xeMon')
for x in (-.49,.49):
 for z in (-.27,.27):
  curve('3c6876',.032,*[(x+.119*math.cos(a),.152+.119*math.sin(a),z) for a in np.linspace(0,2*math.pi,15)])
  blob('ffcb68',(x,.152,z,.105,.105,.035))
  blob('b46348',(x,.152,z+(.045 if z>0 else -.045),.036))
  curve('367b79',.044,(x,.18,z),(x,.36,z),(x*1.19,.468,z))
for y in [.285,.49]:
 for j in range(-2,3):
  curve('e6a36b' if y<.3 else 'ffdb98',.093,(-.647,y,j*.16),(.647,y,j*.16))
for x in (-.69,.69):
 curve('479c94',.033,(x,.49,-.39),(x,.49,.39))
for z in (-.413,.413):
 curve('46958d',.044,(-.69,.46,z),(.69,.46,z))
 for i in range(9):
  blob('f28d74' if i%2 else 'fff1cc',((i-4)*.149,.398,z,.083,.076,.027))
curve('429689',.039,(.626,.46,-.32),(.784,.67,-.31),(.79,.68,.31),(.626,.46,.32))
end(4800)
