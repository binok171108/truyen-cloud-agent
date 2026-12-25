import sys; sys.path.insert(0, '/home/user/book/tools'); import importlib.util as u
s = u.spec_from_file_location('pg', '/home/user/book/tools/pages.py'); g = u.module_from_spec(s); s.loader.exec_module(g); globals().update({k: v for k, v in vars(g).items() if not k.startswith('__')})
def cay(d):   # banana plant behind the leaf
    d.poly([(196,340),(206,196),(232,196),(246,340)], '#c8d884')
    for pts in ([(218,204),(262,120),(300,132),(286,190)], [(216,204),(150,96),(96,84),(120,150)], [(220,202),(214,92),(244,62),(262,112)]): d.poly(pts, '#7cc464')
make('05', 5, sai=[fn(cay), shot('lachuoi', 160, 250, 128, rot=10), text('Bài tập', 118, 178, 25, '#c85a44', -10)], sai_note='Học trò toàn viết lên lá chuối',
     dung=[shot('thailuan', 112, 168, 214), shot('giaychu', 230, 132, 130, rot=4), shot('khung', 222, 286, 84), shot('gie', 98, 316, 52)], label='Thái Luân làm giấy tốt hơn',
     notes=['Trước đó: thẻ tre, lụa', 'và vài mảnh giấy thô', 'Năm 105: vỏ cây, giẻ,', 'lưới cũ hóa thành giấy tốt', 'Đừng phí giấy nhé!'])
