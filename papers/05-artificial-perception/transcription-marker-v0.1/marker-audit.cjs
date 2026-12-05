// Node.js; node marker-audit.cjs urtecho3c.csv hossain3d.csv
const fs=require('node:fs');
function analyze(csv){
 const lines=csv.trim().split(/\r?\n/); if(lines.shift()!=="seq,promcalc_Tx,observed_logTxTxref")throw Error("header");
 const unique=[...new Set(lines.map(l=>l.split(",")[0]).filter(s=>/^[ACGT]+$/.test(s)))];
 let seed=20261205;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 function shuffle(s){let a=[...s];for(let i=a.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a.join("")}
 const rows=unique.map((s,i)=>({s,key:rnd()})).sort((a,b)=>a.key-b.key).map(r=>r.s);
 const split=Math.floor(rows.length*.8),discovery=rows.slice(0,split),holdout=rows.slice(split);
 function counts(seqs){const m=new Map();for(const s of seqs){let seen=new Set();for(let i=0;i<=s.length-6;i++)seen.add(s.slice(i,i+6));for(const k of seen)m.set(k,(m.get(k)||0)+1)}return m}
 const c=counts(discovery),nullc=counts(discovery.map(shuffle));
 const ranked=[...c].map(([word,n])=>({word,n,prevalence:n/discovery.length,shufflePrevalence:(nullc.get(word)||0)/discovery.length,score:(n-(nullc.get(word)||0))/discovery.length})).sort((a,b)=>b.score-a.score||a.word.localeCompare(b.word));
 const top=ranked.slice(0,10);const hc=counts(holdout),hn=counts(holdout.map(shuffle));
 for(const row of top){row.holdoutPrevalence=(hc.get(row.word)||0)/holdout.length;row.holdoutShufflePrevalence=(hn.get(row.word)||0)/holdout.length;}
 return {raw:lines.length,unique:rows.length,discovery:discovery.length,holdout:holdout.length,top};
}
console.log(JSON.stringify(Object.fromEntries(['urtecho3c','hossain3d'].map((k,i)=>[k,analyze(fs.readFileSync(process.argv[i+2],'utf8'))])),null,2));
