"""Khai món phải tự nặn của MỘT chương vào bảng bối cảnh:  python3 loi/tu-lam.py NN ten "lý do từ 25 ký tự" """
import sys,json,fcntl,os
n,ten,ly=sys.argv[1:4]; assert len(ly)>=25,'lý do phải cụ thể'
f=os.path.dirname(os.path.abspath(__file__))+'/BANG-BOI-CANH.json'
with open('/tmp/bang.lock','w') as k:
    fcntl.flock(k,fcntl.LOCK_EX); B=json.load(open(f)); B['chuong'][n]['tuLam'][ten]=ly; json.dump(B,open(f,'w'),ensure_ascii=False,indent=1)
print('đã khai',n,ten)
