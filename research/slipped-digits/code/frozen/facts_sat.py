# By another Claude session, from its review of pull request 122, unchanged below this line. Needs: pip install python-sat
# facts 1 and 2 for slip S on FINITE stretches, as a yes/no question for a SAT solver. No graphs, no machines.
import sys,time,itertools
from pysat.solvers import Cadical153
class P:
    def __init__(s): s.n=0; s.c=[]
    def one(s,m=3):
        v=[s.n+i+1 for i in range(m)]; s.n+=m; s.c.append(v[:]); s.c+=[[-a,-b] for a,b in itertools.combinations(v,2)]; return v
    def solve(s):
        with Cadical153(bootstrap_with=s.c) as g: r=g.solve(); return set(x for x in g.get_model() if x>0) if r else None
def length(p,cond,out,v,c,d):
    """under the literals cond: out = 1 + [c = digit v] + [d = digit v]; everything one-hot with values 1..3"""
    for x in range(3):
        for a in range(3):
            for b in range(3): p.c.append([-l for l in cond]+[-v[x],-c[a],-d[b],out[(a==x)+(b==x)]])
def differ(p,a,b): p.c+=[[-a[x],-b[x]] for x in range(3)]
def fact1(S,J,A,B):
    """a stretch with A runs left and B runs right of run A, no new run in J steps, run A changed by the first step"""
    N=A+1+B; p=P(); v=[p.one() for _ in range(N)]; k=[[p.one() for _ in range(N)]]
    for i in range(N-1): differ(p,v[i],v[i+1])
    n=N
    for t in range(J):
        n-=S+1
        if n<=0: break
        for i in range(n):                                       # what run i+S+1 has as length is the digit of run i or of run i+1
            for x in range(3): p.c.append([-k[t][i+S+1][x],v[i][x],v[i+1][x]])
        k.append([p.one() for _ in range(n)])
        for i in range(n): length(p,[],k[t+1][i],v[i],k[t][i+S],k[t][i+S+1])
    if len(k)<2 or len(k[1])<=A: return True
    differ(p,k[1][A],k[0][A]); return p.solve()
def fact2(S,A,B):
    """the image is unchanged by the next step at the run that run A becomes, at A places left and B places right of it; run A was not"""
    N=A+1+B+S+1; M=A+1+B+S+1; C=max(A,B)+2; p=P(); v=[p.one() for _ in range(N)]; k=[p.one() for _ in range(N)]; Y=M+4; o=2      # image place of run A is A+o
    w=[p.one() for _ in range(Y)]; l=[p.one() for _ in range(Y)]
    for i in range(N-1): differ(p,v[i],v[i+1])
    T=N-S-1; ins=[]
    for i in range(T):                                           # is a run inserted after run i?
        p.n+=1; z=p.n; ins.append(z)
        for x in range(3): p.c+=[[-z,-k[i+S+1][x],-v[i][x]],[-z,-k[i+S+1][x],-v[i+1][x]],[z,-k[i+S+1][x],v[i][x],v[i+1][x]]]
    pos={A:{A+o:None}}; at=lambda i,j: pos[i].get(j,0)
    def new(i,js): pos[i]={j:p.n+1+a for a,j in enumerate(js)}; p.n+=len(js); vs=list(pos[i].values()); p.c.append(vs); p.c.extend([-a,-b] for a,b in itertools.combinations(vs,2))
    big=10**6
    new(A,[A+o])
    far=Y+N
    for i in range(A+1,T): new(i,range(A+o+(i-A),A+o+2*(i-A)+1))
    for i in range(A-1,-1,-1): new(i,range(A+o-2*(A-i),A+o-(A-i)+1))
    for i in range(T):
        for j,q in pos[i].items():
            if i+1<T: p.c+=[[-q,ins[i],pos[i+1][j+1]] if j+1 in pos[i+1] else [-q,ins[i]], [-q,-ins[i],pos[i+1][j+2]] if j+2 in pos[i+1] else [-q,-ins[i]]]
            if 0<=j<Y:
                for x in range(3): p.c+=[[-q,-v[i][x],w[j][x]]]
                length(p,[q],l[j],v[i],k[i+S],k[i+S+1])
            if 0<=j+1<Y:
                for x in range(3): p.c.append([-q,-ins[i],-k[i+S+1][x],w[j+1][x]])
                p.c.append([-q,-ins[i],l[j+1][0]])
    for j in range(o,o+A+B-S):                                    # image places that stay as they are
        length(p,[],l[j],w[j],l[j+S],l[j+S+1])
        for x in range(3): p.c.append([-l[j+S+1][x],w[j][x],w[j+1][x]])
    # run A is changed: another length, or a run inserted after it
    p.c+=[[ins[A],-k[A][x],-l[A+o][x]] for x in range(3)]
    return p.solve()
def least(f,name,lim):
    """the smallest contexts for which nothing is left"""
    t=time.time(); n=lim
    if f(n,n): print(name,'STILL POSSIBLE with',n,'runs on each side',flush=True); return
    a=n
    while a and not f(a-1,n): a-=1
    b=n
    while b and not f(a,b-1): b-=1
    print(name,': impossible with %d runs on the left and %d on the right; possible with one less on the left: %s, on the right: %s  (%.0fs)'%(a,b,bool(a and f(a-1,n)),bool(b and f(n,b-1)),time.time()-t),flush=True)
if __name__=='__main__':
    S=int(sys.argv[1]); m=int(sys.argv[2])
    least(lambda a,b:fact1(S,5,a,b),'S=%d fact 1, five steps'%S,m)
    least(lambda a,b:fact1(S,4,a,b),'S=%d four steps'%S,m)
    least(lambda a,b:fact2(S,a,b),'S=%d fact 2'%S,m//2)
