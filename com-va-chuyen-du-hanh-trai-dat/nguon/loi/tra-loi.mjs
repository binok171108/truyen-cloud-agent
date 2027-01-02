import fs from 'fs'; const [n,f]=process.argv.slice(2), A=JSON.parse(fs.readFileSync(f)), p=`/home/user/book/ch${n}/qa/soi-hinh.json`, Q=JSON.parse(fs.readFileSync(p));
for(const c of Q.cau){ if(A[c.cho]) c.dap=A[c.cho]; else console.log('thiếu',c.cho,c.hoi.slice(0,140)); } fs.writeFileSync(p,JSON.stringify(Q,null,1));
