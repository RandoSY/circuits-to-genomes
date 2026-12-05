// Node.js 18+. Run: node checksum.cjs NC_012920.1.fa
const fs=require('node:fs');
function run(seq){
const symbols=[...seq].map(b=>"ACGT".indexOf(b));let state=20261205;function rng(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296}function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const cut=8192, train=symbols.slice(0,cut),test=symbols.slice(cut);const lens=[16,32,64,128], rules=["SUM4","XOR"];function blocks(a,L){const out=[];for(let i=0;i+L<=a.length;i+=L){const b=a.slice(i,i+L);if(b.every(x=>x>=0))out.push(b)}return out}
function check(b,rule){let c=0;for(let i=0;i<b.length-1;i++)c=rule==="SUM4"?(c+b[i])%4:c^b[i];return c}
function matches(bs,rule){return bs.reduce((n,b)=>n+Number(check(b,rule)===b[b.length-1]),0)}
function localShuffle(a){let out=[];for(let i=0;i<a.length;i+=256){let q=a.slice(i,i+256),valid=shuffle(q.filter(x=>x>=0)),j=0;out.push(...q.map(x=>x<0?x:valid[j++]))}return out}
const nulls=Array.from({length:999},()=>localShuffle(test));const results=[];
for(const L of lens){const tr=blocks(train,L),te=blocks(test,L),end=[0,0,0,0];for(const b of tr)end[b[L-1]]++;const majority=end.indexOf(Math.max(...end)),majorityHits=te.filter(b=>b[L-1]===majority).length;
for(const rule of rules){const hits=matches(te,rule),counts=nulls.map(a=>matches(blocks(a,L),rule)),mean=counts.reduce((s,x)=>s+x,0)/counts.length,p=(1+counts.filter(n=>n>=hits).length)/(1+counts.length);const positive=Array.from({length:64},()=>{const b=Array.from({length:L},()=>Math.floor(rng()*4));b[L-1]=check(b,rule);return b});let detected=0,mutations=0;for(const b of positive)for(let j=0;j<L;j++)for(let d=1;d<=3;d++){const x=b.slice();x[j]=(x[j]+d)%4;detected+=Number(check(x,rule)!==x[L-1]);mutations++}results.push({length:L,rule,trainBlocks:tr.length,holdoutBlocks:te.length,trainHits:matches(tr,rule),hits,rate:hits/te.length,majoritySymbol:"ACGT"[majority],majorityHits,majorityRate:majorityHits/te.length,nullMean:mean,nullRate:mean/te.length,p,pBonferroni:Math.min(1,p*8),nullQ025:counts.slice().sort((a,b)=>a-b)[24]/te.length,nullQ975:counts.slice().sort((a,b)=>a-b)[974]/te.length,positiveHits:matches(positive,rule),positiveN:positive.length,detected,mutations})}}
return {accession:"NC_012920.1",length:symbols.length,ambiguous:symbols.filter(x=>x<0).length,split:cut,seed:20261205,permutations:999,results}
}
const seq=fs.readFileSync(process.argv[2],'utf8').split(/\r?\n/).filter(s=>!s.startsWith('>')).join('').replace(/\s/g,'').toUpperCase();if(seq.length!==16569)throw Error('Unexpected reference length');console.log(JSON.stringify(run(seq),null,2));
