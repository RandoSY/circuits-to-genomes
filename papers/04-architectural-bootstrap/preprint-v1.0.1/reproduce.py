"""Paper 4 v1.0: dependency-free reproduction of two exploratory models."""
import csv, itertools, math, random, sys
from pathlib import Path

def system(n=3):
    sp=[''.join(s) for k in range(1,n+1) for s in itertools.product('01',repeat=k)]
    rx=[]
    for s in sp:
        for j in range(1,len(s)):
            a=frozenset((s[:j],s[j:])); b=frozenset((s,))
            rx.extend(((a,b),(b,a)))
    return sp,rx,{'0','1'}

def reach(rx,food,indices,cats=None):
    seen=set(food)
    while True:
        nxt=seen.union(*(rx[i][1] for i in indices if rx[i][0]<=seen and (cats is None or cats[i]&seen)))
        if nxt==seen:return seen
        seen=nxt

def classify(rx,food,cats):
    active=set(range(len(rx)))
    while True:
        seen=reach(rx,food,active)
        keep={i for i in active if rx[i][0]<=seen and cats[i]&seen}
        if active==keep:break
        active=keep
    seen=reach(rx,food,range(len(rx)),cats)
    caf={i for i in range(len(rx)) if rx[i][0]<=seen and cats[i]&seen}
    assert caf<=active
    return len(active),len(caf)

def memory(g,dt):
    f=lambda x:.04+1.5*g*x*x-x*x*x-.54*x
    x=[.05,1.2,.05]; rows=[]
    for k in range(round(80/dt)+1):
        if k==round(20/dt):x[2]+=.5
        if k%round(.25/dt)==0:rows.append([round(k*dt,5),*x])
        for i,v in enumerate(x):
            a=f(v);b=f(v+dt*a/2);c=f(v+dt*b/2);d=f(v+dt*c);x[i]=v+dt*(a+2*b+2*c+d)/6
    return rows

def run(out):
    out.mkdir(parents=True,exist_ok=True); sp,rx,food=system(); summary=[]
    with (out/'networks.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['density','trial','raf_reactions','caf_reactions'])
        for density in (0,.5,1,2,4,8,16):
            rng=random.Random(f'20261202/3/{density}'); a=b=c=0
            for j in range(100):
                cats=[{s for s in sp if rng.random()<density/len(rx)} for _ in rx]
                r,q=classify(rx,food,cats);w.writerow([density,j,r,q]);a+=r>0;b+=q>0;c+=r>0 and r==q
            summary.append((density,a,b,c))
    assert summary==[(0,0,0,0),(.5,18,12,12),(1,27,13,7),(2,74,31,20),(4,98,64,30),(8,100,84,80),(16,100,97,97)]
    print('density,RAF,CAF,full RAF');print(*summary,sep='\n')
    for g in (0,1):
        a=memory(g,.025);b=memory(g,.0125);err=max(abs(x-y) for u,v in zip(a,b) for x,y in zip(u[1:],v[1:]));print('feedback',g,'final',a[-1][1:],'step-halving',err)
        assert err<1e-6
        with (out/f'memory_g{g}.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['time','low_initial','high_initial','pulsed_low']);w.writerows(a)
if __name__=='__main__':run(Path(sys.argv[1] if len(sys.argv)>1 else 'results'))
