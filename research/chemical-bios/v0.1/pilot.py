"""Toy binary polymer ligation/cleavage RAF vs strict food-start closure.
Python standard library; outputs little-endian uint64 masks for CUDA.
"""
import argparse, csv, itertools, math, random, struct, time
from pathlib import Path

def system(n):
    species=[''.join(x) for k in range(1,n+1) for x in itertools.product('01',repeat=k)]
    bit={s:1<<i for i,s in enumerate(species)}
    rx=[]
    for s in species:
        for j in range(1,len(s)):
            a,b=bit[s[:j]],bit[s[j:]]; c=bit[s]
            rx.extend([(a|b,c),(c,a|b)])
    return species,rx,3

def closure(rx, food, active, cats=None):
    seen=food
    while True:
        old=seen
        for i,(a,b) in enumerate(rx):
            if active[i] and a&seen==a and (cats is None or cats[i]&seen): seen|=b
        if old==seen:return seen

def classify(rx,food,cats):
    active=[True]*len(rx)
    while True:
        seen=closure(rx,food,active)
        new=[k and a&seen==a and bool(c&seen) for k,(a,b),c in zip(active,rx,cats)]
        if new==active:break
        active=new
    raf=sum(active)
    seen=closure(rx,food,[True]*len(rx),cats)
    caf=sum(a&seen==a and bool(c&seen) for (a,b),c in zip(rx,cats))
    return raf,caf

def main():
    p=argparse.ArgumentParser();p.add_argument('--trials',type=int,default=200);p.add_argument('--out',type=Path,default=Path('results'));args=p.parse_args();assert args.trials>0
    args.out.mkdir(exist_ok=True,parents=True);rng=random.Random(20261202);summary=[];start=time.perf_counter()
    assert classify([(1,4)],1,[4])==(1,0)
    assert classify([(1,4)],1,[1])==(1,1)
    assert classify([(1,4)],1,[0])==(0,0)
    assert classify([(4,8),(8,4)],1,[8,4])==(0,0)
    for n in (3,4,5):
        sp,rx,food=system(n);m,r=len(sp),len(rx)
        for f in (0,.25,.5,1,2,4,8,16):
            prob=f/r; raf_hits=caf_hits=0
            name=f'n{n}_f{f:g}'
            with (args.out/(name+'.bin')).open('wb') as b:
                b.write(struct.pack('<QQQ',r,args.trials,food))
                for a,z in rx:b.write(struct.pack('<QQ',a,z))
                for _ in range(args.trials):
                    cats=[sum(1<<i for i in range(m) if rng.random()<prob) for j in rx]
                    a,c=classify(rx,food,cats);assert c<=a
                    raf_hits+=a>0;caf_hits+=c>0
                    b.write(struct.pack('<'+'Q'*r,*cats));b.write(struct.pack('<QQ',a,c))
            summary.append(dict(n=n,species=m,reactions=r,mean_catalyzed_reactions_per_species=f,trials=args.trials,raf_hits=raf_hits,strict_food_start_hits=caf_hits))
    with (args.out/'summary.csv').open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
    print('Trials:',24*args.trials,'seconds:',round(time.perf_counter()-start,3));print((args.out/'summary.csv').read_text())
if __name__=='__main__':main()
