import subprocess,json,sys
o=subprocess.run(['node','tools/pubdiff.mjs','_pub'],capture_output=True,text=True,cwd='/home/user/book').stdout
l=[x for x in o.split('GONE')[0].replace('CHANGED','').split() if x]
print(json.dumps([{'as':x,'path':'/home/user/book/_pub/'+x} for x in l]))
