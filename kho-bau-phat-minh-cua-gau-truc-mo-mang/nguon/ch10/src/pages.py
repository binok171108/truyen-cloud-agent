import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def nhay(d):   # dizzy swirls round the dancing letters
    for x, y, r in ((92, 120, 20), (250, 150, 24), (110, 292, 18)): d.arc(x-r, y-r, x+r, y+r, 20, 300, '#b088c8', 3); d.arc(x-r*.5, y-r*.5, x+r*.5, y+r*.5, 160, 420, '#b088c8', 3)
make('10', 10, sai=[fn(nhay), shot('kinhtim', 172, 226, 92, rot=180), text('A', 112, 84, 54, '#d85c48', 160), text('B', 178, 116, 48, '#3a6cb0', -28), text('C', 244, 88, 50, '#3f8f78', 100), text('a', 84, 208, 34, '#e09a3c', 40), text('m', 258, 296, 36, '#8a5a8c', 195)], sai_note='Kính làm chữ nhảy múa?',
     dung=[shot('trangsach', 104, 200, 250), shot('kinhco', 216, 142, 128, rot=-6), shot('tusi', 246, 270, 150)], label='Kính giúp mắt nhìn rõ hơn',
     notes=['Khoảng năm 1286, nước Ý', 'Hai mắt kính, một chiếc đinh', 'Kẹp lên mũi để đọc sách', 'Người làm đầu tiên là ai?', 'Vẫn là điều bí ẩn!'])
