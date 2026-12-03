"""Biological Time Machine v0.1 — callable-site distance and CUDA benchmark."""
import argparse, csv, hashlib, json, time
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
import numpy as np

ACCESSIONS = ['NC_012920.1','AM948965','FM865407','FM865408','FM865409','FM865410','FM865411','FR695060']
EXTENDED = ['PZ099884','PZ099885','PZ099886','PZ099887']

def fetch(extended=False):
    records=[]; chunks=[]
    for acc in ACCESSIONS+(EXTENDED if extended else []):
        url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'+urlencode(dict(db='nuccore',id=acc,rettype='fasta',retmode='text'))
        with urlopen(url,timeout=60) as response: data=response.read()
        t=data.decode('ascii').strip()
        if not t.startswith('>') or t.count('>')!=1: raise ValueError('Unexpected FASTA: '+acc)
        header,*lines=t.splitlines()
        seq=''.join(lines).upper()
        if len(seq)<1000 or any(x not in 'ACGTRYSWKMBDHVN' for x in seq): raise ValueError('Unexpected sequence: '+acc)
        chunks.append(t)
        records.append(dict(requested=acc,returned=header[1:],length=len(seq),sha256=hashlib.sha256(data).hexdigest(),url=url))
        time.sleep(.4)
    Path('raw.fa').write_text('\n'.join(chunks)+'\n',encoding='ascii')
    Path('manifest.json').write_text(json.dumps(records,indent=2))
    print('Saved raw.fa and manifest.json. Align before analysis.')

def read_fasta(path):
    from Bio import SeqIO
    rows=list(SeqIO.parse(path,'fasta'))
    if len(rows)<2 or len({len(r.seq) for r in rows})!=1 or not len(rows[0].seq): raise ValueError('Need at least two equal-length aligned sequences')
    if len({r.id for r in rows})!=len(rows): raise ValueError('Duplicate IDs')
    return [r.id for r in rows], np.array([list(str(r.seq).upper().encode('ascii')) for r in rows],dtype=np.uint8)

def pairs(n):
    return np.array([(i,j) for i in range(n) for j in range(i)],dtype=np.int32).reshape(-1,2)

def cpu(a,p):
    valid=np.isin(a,[65,67,71,84])
    out=np.empty((len(p),2),np.int32)
    for k,(i,j) in enumerate(p):
        mask=valid[i]&valid[j]
        out[k]=[np.count_nonzero(mask&(a[i]!=a[j])),np.count_nonzero(mask)]
    return out

from functools import lru_cache
@lru_cache(maxsize=1)
def get_kernel():
    global cuda, int32
    from numba import cuda, int32
    @cuda.jit
    def kernel(a,p,out):
        k=cuda.blockIdx.x; t=cuda.threadIdx.x
        sm=cuda.shared.array(128,int32)
        sv=cuda.shared.array(128,int32)
        i=p[k,0]; j=p[k,1]; m=0; v=0
        for x in range(t,a.shape[1],128):
            b=a[i,x]; c=a[j,x]
            if (b==65 or b==67 or b==71 or b==84) and (c==65 or c==67 or c==71 or c==84):
                v+=1
                if b!=c: m+=1
        sm[t]=m; sv[t]=v; cuda.syncthreads()
        s=64
        while s>0:
            if t<s: sm[t]+=sm[t+s]; sv[t]+=sv[t+s]
            cuda.syncthreads(); s//=2
        if t==0: out[k,0]=sm[0]; out[k,1]=sv[0]
    return kernel

def gpu(a,p):
    from numba import cuda
    kernel=get_kernel()
    da=cuda.to_device(a); dp=cuda.to_device(p); d=cuda.device_array((len(p),2),dtype=np.int32)
    kernel[len(p),128](da,dp,d)
    return d.copy_to_host()

def run(a,use_cuda=False):
    p=pairs(len(a))
    t=time.perf_counter(); counts=cpu(a,p); ct=time.perf_counter()-t
    result=dict(samples=len(a),columns=a.shape[1],pairs=len(p),cpu_seconds=ct)
    if use_cuda:
        # Warm up compilation and context before timing.
        gpu(a,p)
        t=time.perf_counter(); other=gpu(a,p); gt=time.perf_counter()-t
        np.testing.assert_array_equal(counts,other)
        result.update(cuda_seconds=gt,cpu_over_cuda=ct/gt,exact_match=True)
    return p,counts,result

def analyze(path,use_cuda,coverage):
    names,a=read_fasta(path); p,c,r=run(a,use_cuda)
    from Bio.Phylo.TreeConstruction import DistanceMatrix,DistanceTreeConstructor
    from Bio import Phylo
    mat=[[0.0]*(i+1) for i in range(len(names))]
    excluded=0
    with open('distances.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['sample_a','sample_b','mismatches','callable','fraction','status'])
        for (i,j),(m,v) in zip(p,c):
            ok=v>0 and v/a.shape[1]>=coverage
            d=float(m/v) if ok else None
            if ok: mat[i][j]=d
            else: excluded+=1
            w.writerow([names[i],names[j],m,v,d,'ok' if ok else 'excluded'])
    Path('tree.nwk').unlink(missing_ok=True)
    if not excluded:
        tree=DistanceTreeConstructor().nj(DistanceMatrix(names,mat))
        Phylo.write(tree,'tree.nwk','newick')
    r.update(input_sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),minimum_callable_fraction=coverage,excluded_pairs=excluded,tree_written=not excluded)
    Path('results.json').write_text(json.dumps(r,indent=2))
    print(json.dumps(r,indent=2))

def selftest(use_cuda):
    a=np.array([list(x) for x in [b'ACGTN-',b'ATGTAA',b'NCGT--']],dtype=np.uint8)
    p,c,r=run(a,use_cuda)
    np.testing.assert_array_equal(c,[[1,4],[0,3],[1,3]])
    rng=np.random.default_rng(20261203)
    a=rng.choice(np.array([65,67,71,84,78,45],np.uint8),(5,257))
    p=pairs(len(a)); c=cpu(a,p)
    ref=[]
    for i,j in p:
        good=[(x,y) for x,y in zip(a[i],a[j]) if x in (65,67,71,84) and y in (65,67,71,84)]
        ref.append([sum(x!=y for x,y in good),len(good)])
    np.testing.assert_array_equal(c,ref)
    if use_cuda: np.testing.assert_array_equal(c,gpu(a,p))
    print('Self-test passed: 3 known pairs and 10 seeded independent scalar comparisons',r)

def bench(sizes,length,use_cuda):
    for n in sizes:
        rng=np.random.default_rng(20261203)
        a=rng.choice(np.array([65,67,71,84,78],np.uint8),(n,length))
        _,_,r=run(a,use_cuda); print(json.dumps(r))

if __name__=='__main__':
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    f=sub.add_parser('fetch'); f.add_argument('--extended',action='store_true')
    for name in ['selftest','analyze','bench']:
        q=sub.add_parser(name); q.add_argument('--cuda',action='store_true')
        if name=='analyze': q.add_argument('fasta'); q.add_argument('--coverage',type=float,default=.8)
        if name=='bench': q.add_argument('--samples',nargs='+',type=int,default=[64,128,256]); q.add_argument('--length',type=int,default=16569)
    args=p.parse_args()
    if args.cmd=='fetch': fetch(args.extended)
    elif args.cmd=='selftest': selftest(args.cuda)
    elif args.cmd=='analyze':
        if not 0<=args.coverage<=1: p.error('coverage must be between 0 and 1')
        analyze(args.fasta,args.cuda,args.coverage)
    else:
        if min(args.samples)<2 or args.length<1: p.error('samples >=2, length >=1')
        bench(args.samples,args.length,args.cuda)
