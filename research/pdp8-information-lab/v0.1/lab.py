"""PDP-8 architectural economy pilot; Python 3.10+, standard library only."""
import argparse, csv, gzip, json, random, hashlib
from pathlib import Path
MASK=0o7777; START=0o200; X=0o20; Y=0o60; TMP=0o120; SUB=0o121
SIZES=(1,2,4,8,16,32)

def build(n, shared, inputs):
    assert 1<=n<=32 and len(inputs)==n
    m=[0]*4096; roles={}; listing=[]
    def put(a,w,r,label):
        assert a not in roles and 0<=w<=MASK
        m[a]=w; roles[a]=r; listing.append((a,w,r,label))
    for i,x in enumerate(inputs):
        put(X+i,x,'input',f'X{i}'); put(Y+i,0,'output',f'Y{i}')
    p=START
    for i in range(n):
        seq=[(0o7200,'CLA'),(0o1000+X+i,f'TAD X{i}')]
        if shared: seq += [(0o4000+SUB,'JMS SUB')]
        else: seq += [(0o1000+X+i,f'TAD X{i}')]*6+[(0o7001,'IAC')]*3
        seq += [(0o3000+Y+i,f'DCA Y{i}')]
        for w,l in seq: put(p,w,'caller',l); p+=1
    put(p,0o7402,'caller','HLT')
    if shared:
        put(TMP,0,'scratch','TMP'); put(SUB,0,'return','SUB return word')
        seq=[(0o3000+TMP,'DCA TMP')]+[(0o1000+TMP,'TAD TMP')]*7+[(0o7001,'IAC')]*3+[(0o5400+SUB,'JMP I SUB')]
        for i,(w,l) in enumerate(seq,1): put(SUB+i,w,'routine',l)
    return m,roles,sorted(listing)

def run(image,n,limit=2000,trace=False):
    m=image.copy(); pc=START; ac=link=steps=cycles=0; status='timeout'; log=[]; touched=set()
    while steps<limit:
        a=pc; ir=m[a]; pc=(pc+1)&MASK; op=ir>>9; steps+=1; cycles+=1; touched.add(a)
        before=(ac,link); ea=None
        if op<=5:
            ea=(a&0o7600 if ir&0o200 else 0)|(ir&0o177)
            if ir&0o400:
                touched.add(ea); cycles+=1
                if 0o10<=ea<=0o17: m[ea]=(m[ea]+1)&MASK
                ea=m[ea]
            if op!=5: cycles+=1; touched.add(ea)
            if op==0: ac &= m[ea]
            elif op==1:
                total=ac+m[ea]; link ^= total>>12; ac=total&MASK
            elif op==2:
                m[ea]=(m[ea]+1)&MASK
                if m[ea]==0: pc=(pc+1)&MASK
            elif op==3: m[ea]=ac; ac=0
            elif op==4: m[ea]=pc; pc=(ea+1)&MASK
            elif op==5: pc=ea
        elif ir==0o7402: status='halt'
        elif ir in (0o7000,0o7200,0o7001):
            if ir==0o7200: ac=0
            elif ir==0o7001:
                total=ac+1; link^=total>>12; ac=total&MASK
        else: status='unsupported'
        if trace: log.append(dict(step=steps,pc=f'{a:04o}',ir=f'{ir:04o}',ea='' if ea is None else f'{ea:04o}',ac_before=before[0],link_before=before[1],ac_after=ac,link_after=link,next_pc=f'{pc:04o}',cycles=cycles))
        if status!='timeout': break
    return dict(status=status,steps=steps,memory_cycles=cycles,output=m[Y:Y+n],touched_words=len(touched),trace=log)

def oracle(xs): return [(7*x+3)&MASK for x in xs]

def write_csv(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def execute(out):
    out.mkdir(parents=True,exist_ok=True); baseline=[]; faults=[]; allchecks=0
    for n in SIZES:
        rng=random.Random(20261202+n)
        patterns=[[0]*n,[MASK]*n,[(i*257)&MASK for i in range(n)]]+[[rng.randrange(4096) for _ in range(n)] for _ in range(32)]
        xs=patterns[3]
        for shared in (False,True):
            name='shared' if shared else 'inline'
            for x in patterns:
                m,roles,listing=build(n,shared,x); r=run(m,n)
                assert r['status']=='halt' and r['output']==oracle(x),(n,name,x,r); allchecks+=1
            m,roles,listing=build(n,shared,xs); r=run(m,n,trace=n==8)
            code=sum(v in ('caller','routine') for v in roles.values()); allocated=len(roles)
            sparse=b''.join(a.to_bytes(2,'big')+w.to_bytes(2,'big') for a,w,_,_ in listing)
            baseline.append(dict(n=n,design=name,code_words=code,allocated_words=allocated,allocated_bits=allocated*12,code_bits=code*12,sparse_gzip_bytes=len(gzip.compress(sparse,mtime=0)),steps=r['steps'],memory_cycles=r['memory_cycles'],touched_words=r['touched_words']))
            if n==8:
                write_csv(out/f'{name}_trace.csv',r['trace']); write_csv(out/f'{name}_listing.csv',[dict(address=f'{a:04o}',word=f'{w:04o}',role=k,label=l) for a,w,k,l in listing])
            expected=oracle(xs)
            for a,role in sorted(roles.items()):
                for bit in range(12):
                    damaged=m.copy(); damaged[a]^=1<<bit; z=run(damaged,n)
                    correct=sum(u==v for u,v in zip(z['output'],expected)); halted=z['status']=='halt'
                    faults.append(dict(n=n,design=name,address=f'{a:04o}',role=role,bit=bit,status=z['status'],correct_outputs=correct,accepted_correct=correct if halted else 0,all_correct=int(halted and correct==n)))
    write_csv(out/'baseline.csv',baseline); write_csv(out/'faults.csv',faults)
    summary=[]
    for n in SIZES:
        for name in ('inline','shared'):
            for scope in ('code','all','caller','routine','return','scratch','input','output'):
                subset=[f for f in faults if f['n']==n and f['design']==name and (scope=='all' or (scope=='code' and f['role'] in ('caller','routine')) or f['role']==scope)]
                if not subset: continue
                k=len(subset); summary.append(dict(n=n,design=name,scope=scope,cases=k,halted=sum(f['status']=='halt' for f in subset),unsupported=sum(f['status']=='unsupported' for f in subset),timeouts=sum(f['status']=='timeout' for f in subset),all_correct=sum(f['all_correct'] for f in subset),mean_accepted_fraction=sum(f['accepted_correct'] for f in subset)/(k*n),mean_raw_fraction=sum(f['correct_outputs'] for f in subset)/(k*n)))
    write_csv(out/'fault_summary.csv',summary)
    report=dict(oracle_checks=allchecks,individual_output_checks=2*35*sum(SIZES),fault_cases=len(faults),fault_seed='20261202+n; first random vector',fault_limit=2000,model='12-bit single-field PDP-8 subset; memory-cycle proxy',sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.glob('*.csv'))})
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--out',type=Path,default=Path('results')); execute(p.parse_args().out)
