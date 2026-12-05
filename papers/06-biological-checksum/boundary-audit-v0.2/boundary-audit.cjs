// Node.js 18+: node boundary-audit.cjs NC_012920.1.fa annotations.json
const fs=require('node:fs');
function run(dna,annotations){
const X=new Set("AAC AAT ACC ATC ATT CAG CTC CTG GAA GAC GAG GAT GCC GGC GGT GTA GTC GTT TAC TTC".split(" "));
const codes={};const B="TCAG", aa="FFLLSSSSYY**CCWWLLLLPPPPHHQQRRRRII MMTTTTNNKKSS**VVVVAAAADDEEGGGG".replace(/ /g,"");if(aa.length!==64)throw Error("code length");let i=0;for(const a of B)for(const b of B)for(const c of B)codes[a+b+c]=aa[i++];
const rev=s=>[...s].reverse().map(b=>({A:"T",T:"A",G:"C",C:"G"})[b]).join("");
let seed=20261205;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const genes=annotations.map(a=>{const m=a.location.match(/^(complement\()?(\d+)\.\.(\d+)\)?$/);if(!m)throw Error(a.location);let seq=dna.slice(Number(m[2])-1,Number(m[3]));if(m[1])seq=rev(seq);const n=seq.length%3||3;const end=seq.slice(-n);const payload=seq.slice(0,-n);if(/[^ACGT]/.test(payload))throw Error("ambiguous CDS");const codons=payload.match(/.{3}/g);if(codons.some(c=>!codes[c]||codes[c]==="*"))throw Error("unexpected internal stop "+a.gene);return {gene:a.gene,location:a.location,terminal:end,length:seq.length,partial:a.partial,codons}});
function rates(codons){const s=codons.join("");return [0,1,2].map(k=>{let n=0,h=0;for(let i=k;i+3<=s.length;i+=3){n++;h+=+X.has(s.slice(i,i+3))}return {n,h,rate:h/n}})}
function shuffleSyn(codons){const groups={};for(let i=0;i<codons.length;i++)(groups[codes[codons[i]]]??=[]).push(i);const result=codons.slice();for(const idx of Object.values(groups)){const shuffled=shuffle(idx.map(i=>codons[i]));idx.forEach((p,j)=>result[p]=shuffled[j])}return result}
function metric(r){return r[0].rate-Math.max(r[1].rate,r[2].rate)}
function checks(codons){let a=0,b=0;const s=codons.join("");for(const x of s.slice(0,-1)){const v="ACGT".indexOf(x);a=(a+v)%4;b^=v}const t="ACGT".indexOf(s.at(-1));return [+(a===t),+(b===t)]}
const obs=genes.map(g=>({...g,rates:rates(g.codons),checksum:checks(g.codons)}));
const summary=rs=>({frameRates:[0,1,2].map(k=>rs.reduce((v,r)=>v+r.rates[k].h,0)/rs.reduce((v,r)=>v+r.rates[k].n,0)),meanGeneMargin:rs.reduce((v,r)=>v+metric(r.rates),0)/rs.length,frameWins:rs.filter(r=>metric(r.rates)>0).length,sum4:rs.reduce((s,r)=>s+r.checksum[0],0),xor:rs.reduce((s,r)=>s+r.checksum[1],0)});
const original=summary(obs),nulls=[];for(let j=0;j<999;j++){const q=genes.map(g=>{const c=shuffleSyn(g.codons);return {rates:rates(c),checksum:checks(c)}});nulls.push(summary(q))}
const control={};for(const key of ["meanGeneMargin","frameWins","sum4","xor"]){const a=nulls.map(n=>n[key]).sort((a,b)=>a-b);control[key]={mean:a.reduce((s,x)=>s+x,0)/a.length,q025:a[24],q975:a[974],upperTail:(1+a.filter(x=>x>=original[key]).length)/1000}}
return {accession:"NC_012920.1",genes:obs.map(({codons,...g})=>g),observed:original,controls:control,replicates:999,seed:20261205,codeSet:[...X],scope:"Single genome; overlapping genes and shared lineage, conditional descriptive tests only; sense codons exclude annotated terminal stop or partial stop."}
}
const dna=fs.readFileSync(process.argv[2],'utf8').split(/\r?\n/).filter(x=>!x.startsWith('>')).join('').replace(/\s/g,'').toUpperCase();
console.log(JSON.stringify(run(dna,JSON.parse(fs.readFileSync(process.argv[3],'utf8'))),null,2));
