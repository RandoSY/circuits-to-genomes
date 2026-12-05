"use strict";
function analyze(){
 const bases="TCAG", codons=[...bases].flatMap(a=>[...bases].flatMap(b=>[...bases].map(c=>a+b+c)));
 const maps={standard:"FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG",vertebrate_mitochondrial:"FFLLSSSSYY**CCWWLLLLPPPPHHQQRRRRIIMMTTTTNNKKSS**VVVVAAAADDEEGGGG"};
 const hydro={A:1.8,R:-4.5,N:-3.5,D:-3.5,C:2.5,Q:-3.5,E:-3.5,G:-0.4,H:-3.2,I:4.5,L:3.8,K:-3.9,M:1.9,F:2.8,P:-1.6,S:-0.8,T:-0.7,W:-0.9,Y:-1.3,V:4.2};
 const aa=Object.keys(hydro).sort(), N=10000, seed=20261205;
 let state=seed>>>0; function rand(){state=(state+0x6D2B79F5)>>>0;let t=state;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296;}
 function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
 const output={source_code:"NCBI translation tables 1 and 2, ordinary internal codon meanings",source_hydropathy:"Kyte-Doolittle, Expasy ProtScale",seed,N,primary:"standard code, squared hydropathy difference on directed nonsynonymous sense-to-sense edges, equal weighting",results:{}};
 for(const [name,str] of Object.entries(maps)){
  if(str.length!==64)throw Error("code table length");
  const counts=Object.fromEntries(aa.map(a=>[a,[...str].filter(x=>x===a).length]));
  const position=Array.from({length:3},()=>({same:0,different:0,stop:0})),edges=[];
  for(let i=0;i<64;i++){if(str[i]==="*")continue;for(let j=0;j<64;j++){let d=[];for(let k=0;k<3;k++)if(codons[i][k]!==codons[j][k])d.push(k);if(d.length!==1)continue;const x=str[i],y=str[j];let p=position[d[0]];if(y==="*")p.stop++;else if(x===y)p.same++;else{p.different++;edges.push([aa.indexOf(x),aa.indexOf(y)])}}}
  const totals=position.reduce((a,p)=>({same:a.same+p.same,different:a.different+p.different,stop:a.stop+p.stop}),{same:0,different:0,stop:0});
  if(Object.values(totals).reduce((a,b)=>a+b,0)!==(64-[...str].filter(x=>x==="*").length)*9)throw Error("edge count");
  const weights=Array.from({length:20},()=>Array(20).fill(0));for(const [i,j] of edges)weights[i][j]++;
  const pairs=[];for(let i=0;i<20;i++)for(let j=i+1;j<20;j++){const w=weights[i][j]+weights[j][i];if(w)pairs.push([i,j,w])}
  function score(labels){let s=0,a=0;for(const [i,j,w] of pairs){let d=Math.abs(hydro[labels[i]]-hydro[labels[j]]);s+=w*d*d;a+=w*d}return [s/edges.length,a/edges.length]}
  const observed=score(aa); const groups=Object.values(aa.reduce((o,a)=>{(o[counts[a]]??=[]).push(a);return o},{}));
  const nulls={};for(const mode of ["all_class_labels","equal_degeneracy_only"]){const vals=[[],[]];for(let k=0;k<N;k++){let labels;if(mode==="all_class_labels")labels=shuffle(aa);else{labels=aa.slice();for(const group of groups){let sh=shuffle(group);group.forEach((a,i)=>labels[aa.indexOf(a)]=sh[i])}}let v=score(labels);v.forEach((x,i)=>vals[i].push(x))}
   nulls[mode]=Object.fromEntries(vals.map((v,i)=>{v.sort((a,b)=>a-b);let mean=v.reduce((a,b)=>a+b,0)/N,le=v.filter(x=>x<=observed[i]+1e-10).length;return [i===0?"squared":"absolute",{observed:observed[i],nullMean:mean,nullMedian:v[N/2],nullP05:v[Math.floor(.05*N)],nullP95:v[Math.floor(.95*N)],atOrBelow:le,empiricalLowerTail:(le+1)/(N+1),reductionVsMean:1-observed[i]/mean}]}))}
  output.results[name]={totals,position,degeneracyCounts:counts,nonsynonymousEdges:edges.length,nulls};
 }
 return output;
}
console.log(JSON.stringify(analyze(),null,2));
