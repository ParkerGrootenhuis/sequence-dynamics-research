import subprocess, collections
# prefixes of S_n for n in a long window, every step
out=subprocess.run(['./states','1000000','1','3000000'],capture_output=True,text=True).stdout.split('\n')
c=collections.Counter(); after=collections.Counter(); anch=0; tot=0
for l in out:
    if not l: continue
    s=l.split()[2]; tot+=1
    if s.startswith('10110'): after[s[5]]+=1
    if s[1:4]=='110': anch+=1
    c[s[:6]]+=0
print('steps',tot,'; rows whose digits 2-4 are "110" (a wave anchored on the leftmost digit):',anch)
print('rows starting 10110 (leftmost just fired while anchoring a wave):',sum(after.values()),' next digit counts:',dict(after))
