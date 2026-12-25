"""Two small inputs of one_state.py. See ../ONE_STATE.md, part 4.

  LADDER_DIR=DIR python3 one_state_links.py compare n [n ...]   the worst-word tables of the ladder against the new enumeration of the rule (n <= 10)
                 python3 one_state_links.py insertions          chances of i insertions in m gaps, into DIR/insertions.json (needs the 14-place state)
"""
import json,os,sys
import numpy as np,one_state_tables as R
G0=1.265410303807134;LAD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','ladder')
def compare(ns):
    ok=R.allowed7();tab={};worst=0.;count=0
    for f in('links_counts','links_digits'):
        for l in open(os.path.join(LAD,f)):
            t=l.split()
            if t[0]=='C':tab['C',int(t[1]),int(t[2])]=float(t[3]);tab['Q',int(t[1]),int(t[2])]=float(t[4])
            elif t[0]=='V':tab['V',int(t[1]),int(t[2])]=float(t[3])
    for n in ns:
        for kind,key in(('counts','C'),('digits','Q')):
            cw={};vw={}
            for(j,m),(c,v,o)in R.events(n,kind).items():
                pc=R.C_law(j) if j else np.ones(1);pv=R.V_law(m)
                if j:
                    allowed=np.zeros(3**j,bool);allowed[R.language(j,ok)]=True;cw[j]=cw.get(j,0)+np.where(allowed,np.bincount(c,pv[v],3**j),0)
                vw[m]=vw.get(m,0)+np.bincount(v,pc[c],3**m)
            for k,d in((key,cw),('V',vw)):
                for j,x in d.items():worst=max(worst,x.max()/G0-tab.get((k,n,j),0.));count+=1
    print('link tables confirmed' if worst<1e-6 else 'LINK TABLES TOO SMALL','(%d entries, largest excess %.1e)'%(count,worst));return int(worst>=1e-6)
def insertions():
    F={}
    for m in range(1,14):
        c=R.C_law(m).reshape((3,)*m);w=np.sort(R.turn_to_base3(m+1));L=[w//3**(m-i)%3 for i in range(m+1)];th=tuple((3-L[i]-L[i+1])%3 for i in range(m));v=R.V_law(m+1)[w];y=[]
        for k in range(m+1):                         # generating function at the roots of unity: a gap inserts if its count is the third symbol
            z=np.exp(2j*np.pi*k/(m+1));T=c.astype(complex)
            for ax in range(m):T=T.sum(ax,keepdims=True)+(z-1)*T
            y.append((v*T[th]).sum())
        F[m]=[max(0.,x)*(1+1e-9)+1e-9 for x in np.fft.fft(y).real/(m+1)]
    json.dump(F,open(os.path.join(R.HERE,'insertions.json'),'w'))
    old=json.load(open(os.path.join(R.DATA,'insertions.json')));print('largest difference from the stored chances %.1e'%max(abs(x-y) for m in F for x,y in zip(F[m],old[str(m)])))
if __name__=='__main__':sys.exit(compare(map(int,sys.argv[2:])) if sys.argv[1]=='compare' else insertions())
