import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
import math
def P(c, n): return f'/home/user/book/ch{c}/src/_raw/{n}.png'
def motdem(d):   # một người giỏi, một đêm, một cái bóng đèn: thế là xong?
    d.poly([(54,52),(292,52),(292,346),(54,346)],'#5a6cae',None); d.oval(226,66,274,114,'#fff2b8',None); d.oval(212,60,256,104,'#5a6cae',None); [d.oval(x-2.5,y-2.5,x+2.5,y+2.5,'#fff2b8',None) for x, y in ((82,80),(120,66),(170,84),(94,124),(200,130),(270,150))]
    d.poly([(54,288),(292,288),(292,346),(54,346)],'#c08a5c',None); d.poly([(70,262),(278,262),(278,304),(70,304)],'#e87a64','#8a3c34',3); d.poly([(70,234),(94,234),(94,316),(70,316)],'#a8643c','#6a3c2c',3); d.poly([(262,250),(278,250),(278,316),(262,316)],'#a8643c','#6a3c2c',3)
    d.oval(92,236,150,268,'#fffaf0','#b0a08c',2.5); d.oval(104,206,152,252,'#f6cfa8','#7a5040',3); d.poly([(102,222),(112,196),(140,192),(166,206),(152,216),(126,210)],'#5a9cc0','#35607c',2.5); d.oval(160,198,174,212,'#ffe07a','#b08a3c',2); d.arc(116,222,126,232,10,170,'#5a4236',2.5); d.arc(132,222,142,232,10,170,'#5a4236',2.5); d.arc(120,232,136,244,20,160,'#c0584c',2.5)
    d.oval(180,140,232,190,'#ffe98a','#c89a3c',3); d.poly([(196,188),(216,188),(214,206),(198,206)],'#b8c0d0','#5a6484',2.5); d.line([(200,176),(202,160),(206,170),(210,160),(212,176)],'#e8804c',3); [d.line([(206+36*math.cos(a),165+36*math.sin(a)),(206+48*math.cos(a),165+48*math.sin(a))],'#ffe98a',4) for a in [k*math.pi/4 for k in range(8)]]; [d.oval(164-7*k,186+8*k,172-7*k,194+8*k,'#fffaf0',None) for k in range(2)]
def noitay(d):   # người này nối tiếp người kia, vòng mũi tên thử lại
    d.poly([(54,300),(292,300),(292,350),(54,350)],'#a8d880',None)
    for x in (88,146,204): d.arc(x,52,x+48,96,205,335,'#e8705c',4); d.poly([(x+48,80),(x+34,75),(x+48,64)],'#e8705c',None)
make('41', 41, sai=[fn(motdem)], sai_note='Một người, một đêm?', dung=[fn(noitay), shot(P('30','props/_shots/lua'),84,122,50), shot(P('09','props/_shots/sachnoi'),144,122,56), shot(P('24','props/_shots/batmi'),204,122,56), shot(P('38','props/_shots/maytinh'),262,122,56), shot(P('30','cast/_shots/bagiu'),84,250,146), shot(P('09','cast/_shots/louis'),144,260,126), shot(P('24','cast/_shots/ando'),204,250,148), shot(P('38','cast/_shots/betty'),262,250,146)], label='Người này nối tiếp người kia',
     notes=['Rất nhiều người góp tay', 'Thử rồi sửa, sửa rồi thử', 'Bắt đầu từ điều nho nhỏ', 'Mình để ý thấy', 'Bé cũng làm được đấy!'])
