"""BIOS-03: dimensionless open reversible reaction model, Python 3.10+ only."""
import argparse, csv, json, math, random, subprocess, time
from pathlib import Path
MODES=('self','cross','fixed_initial','basal','fixed_equilibrium','fixed_upper','cross_normalized')
DRIVES=(0., math.log(2), math.log(4), math.log(8))

def inputs(n,seed):
    rng=random.Random(seed)
    params=[tuple(10**rng.uniform(a,b) for a,b in [(-1.5,-.5)]*2+[(-1.7,-.7)]*2+[(-1,0)]*2) for _ in range(n)]
    return [(i,m,d,*p) for d in DRIVES for i,p in enumerate(params) for m in range(len(MODES))]

def cats(m,x,y,k,l,z):
    if m==0:return x,y
    if m==1:return y,x
    if m==2:return .001,.001
    if m==3:return 0.,0.
    if m==4:return l,k
    if m==5:return l*z,k*z
    if m==6:return y*k/l,x*l/k
    raise ValueError('unknown mode')

def solve(row,dt=.05,steps=800):
    i,m,d,k,l,b,e,c,f=row; z=math.exp(d); x=y=.001; hit=-1; fuel=entropy=0.; hold=0
    def advance(v,k,b,c,h):
        rate=b+c; eq=k*(b+c*z)/rate
        return eq+(v-eq)*math.exp(-rate*h)
    for j in range(steps):
        a,q=cats(m,x,y,k,l,z)
        u=advance(x,k,b,c*a,dt/2); v=advance(y,l,e,f*q,dt/2)
        a,q=cats(m,u,v,k,l,z)
        for w,K,B,C in ((u,k,b,c*a),(v,l,e,f*q)):
            jb=B*(K-w); jd=C*(K*z-w)
            fuel+=dt*jd; entropy+=dt*(jb*math.log(K/w)+jd*math.log(K*z/w))
        x=advance(x,k,b,c*a,dt); y=advance(y,l,e,f*q,dt)
        if x>=2*k and y>=2*l:
            if hit<0: hit=j+1
            hold+=1
        else: hold=0
    return (x/k,y/l,hit,hold,fuel,entropy)

def run(n,seed,out,backend,exe,dt,steps):
    out.mkdir(parents=True,exist_ok=True); rows=inputs(n,seed); start=time.perf_counter()
    with (out/'inputs.txt').open('w') as f:
        f.write(f'{len(rows)} {dt:.17g} {steps}\n');f.writelines(' '.join(map(str,r))+'\n' for r in rows)
    if backend=='cpu': ans=[solve(r,dt,steps) for r in rows]
    else:
        subprocess.run([str(Path(exe).resolve()),str(out/'inputs.txt'),str(out/'native.txt')],check=True)
        ans=[tuple(map(float,l.split())) for l in (out/'native.txt').read_text().splitlines()]
        if len(ans)!=len(rows): raise RuntimeError('output count mismatch')
    elapsed=time.perf_counter()-start
    with (out/'trials.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['trial','mode','drive_RT','Kx','Ky','bx','by','cx','cy','x_over_K','y_over_K','first_hit_step','final_hold_steps','fuel_net','entropy_R']);w.writerows((*r[:1],MODES[r[1]],*r[2:],*a) for r,a in zip(rows,ans))
    summary=[]
    for d in DRIVES:
        for m in range(len(MODES)):
            a=[v for r,v in zip(rows,ans) if r[1]==m and r[2]==d]; hits=[v[2]*dt for v in a if v[2]>=0]; sustained=sum(v[3]>=math.ceil(5/dt) for v in a)
            summary.append(dict(drive=d,mode=MODES[m],n=n,started=len(hits),sustained=sustained,mean_hit=sum(hits)/len(hits) if hits else None,mean_fuel=sum(v[4] for v in a)/n,mean_entropy=sum(v[5] for v in a)/n))
    meta=dict(backend=backend,seed=seed,n=n,dt=dt,steps=steps,seconds=elapsed,summary=summary)
    (out/'summary.json').write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2));return rows,ans
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=64);p.add_argument('--seed',type=int,default=20261203);p.add_argument('--out',type=Path,default=Path('results_new'));p.add_argument('--backend',choices=['cpu','cuda','native'],default='cpu');p.add_argument('--exe',default='./bios03_cuda');p.add_argument('--dt',type=float,default=.05);p.add_argument('--steps',type=int,default=800);a=p.parse_args()
    if not 1<=a.n<=100000 or not 0<a.dt<=.1 or not 1<=a.steps<=100000: p.error('invalid experiment size or timestep')
    run(a.n,a.seed,a.out,a.backend,a.exe,a.dt,a.steps)
