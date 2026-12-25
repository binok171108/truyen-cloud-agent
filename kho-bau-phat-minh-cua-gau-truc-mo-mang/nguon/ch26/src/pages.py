import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def dem(d): d.rect(52,50,294,350,'#5a70b4',None,0,10); [d.oval(x-2,y-2,x+2,y+2,'#fff2b0',None) for x, y in ((80,74),(118,92),(210,70),(262,96),(170,64),(240,120))]
def song(y): return lambda d: d.poly([(52,y)]+[(52+k*12.1, y+(4 if k%2 else -4)) for k in range(1,20)]+[(294,y),(294,352),(52,352)], '#7cc4e8', None)
def khonglo(d):   # sleepy make-believe giant under the river, arms up to the bridge
    for s in (-1,1): d.line([(172+s*44,300),(172+s*86,250),(172+s*70,196)], '#5fae90', 24); d.oval(172+s*70-17,180,172+s*70+17,212,'#78c8a4','#3f7c68',2.5)
    d.oval(112,250,232,372,'#78c8a4','#3f7c68',3); d.oval(120,228,224,318,'#8cd8b4','#3f7c68',3); d.arc(138,262,160,280,200,340,'#3f5c58',3.5); d.arc(184,262,206,280,200,340,'#3f5c58',3.5); d.arc(156,280,188,302,20,160,'#3f5c58',3.5); d.oval(130,284,148,294,'#f4a8a0',None); d.oval(196,284,214,294,'#f4a8a0',None)
    d.poly([(136,234),(146,206),(156,232)],'#4a9c80','#3f7c68',2); d.poly([(188,232),(198,206),(208,234)],'#4a9c80','#3f7c68',2)
def quay(d): d.arc(110,120,236,164,20,160,'#ffd45c',4); d.poly([(118,160),(104,142),(128,140)],'#ffd45c',None)
make('26', 26, sai=[fn(dem), fn(song(232)), shot('cauquay', 172, 138, 128), fn(khonglo)], sai_note='Người khổng lồ xoay cầu?',
     dung=[fn(dem), fn(song(206)), shot('truxoay', 128, 200, 60), shot('cauquay', 132, 128, 116), fn(lambda d: d.poly([(52,226),(294,226),(294,352),(52,352)], '#4a62a8', None)), fn(lambda d: [d.oval(x-2,y-2,x+2,y+2,'#fff2b0',None) for x, y in ((70,240),(150,236),(274,250))]), shot('daurong', 118, 290, 104), shot('lua', 226, 282, 52)], label='Cầu quay và cầu phun lửa',
     notes=['Cầu Sông Hàn: năm 2000', 'Mâm xoay nằm trong trụ', 'Mỗi lần quay: 15 phút', 'Cầu Rồng: năm 2013', 'Phun lửa, rồi phun nước'])
