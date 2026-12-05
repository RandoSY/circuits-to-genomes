// Node.js, no dependencies. Run: node reproduce.cjs > results.json
const fs = require('node:fs');
const dna = fs.readFileSync(require('node:path').join(__dirname,'NC_012920.1.fa'),'utf8').split(/\r?\n/).filter(s=>!s.startsWith('>')).join('').replace(/\s/g,'').toUpperCase();
if(dna.length!==16569) throw Error('Unexpected reference length');
function experiment(dna){
 let seed=20261205;const random=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
 const stats=a=>{let mean=a.reduce((s,x)=>s+x,0)/a.length;let sd=Math.sqrt(a.reduce((s,x)=>s+(x-mean)**2,0)/a.length);return {n:a.length,mean,sd,cv:sd/mean,min:Math.min(...a),max:Math.max(...a)}};
 const names=["add","subtract","xor","and","or","minimum","maximum","equal"];
 const native=[(a,b)=>(a+b)&15,(a,b)=>(a-b)&15,(a,b)=>a^b,(a,b)=>a&b,(a,b)=>a|b,Math.min,Math.max,(a,b)=>+(a===b)];
 function serial(op,a,b){let out=0,c=op===1?1:0,cmp=0;for(let i=0;i<4;i++){let x=(a>>i)&1,y=(b>>i)&1;if(op<2){let t=x+(op===1?1-y:y)+c;out|=(t%2)<<i;c=t>>1}else if(op<5){let z=op===2?(x+y)%2:op===3?x*y:Math.max(x,y);out|=z<<i}else if(x!==y)cmp=x-y}return op<5?out:op===5?(cmp<0?a:b):op===6?(cmp>0?a:b):+(cmp===0)}
 const models=shuffle(names.flatMap((_,i)=>[0,1].map(impl=>({op:i,impl,trace:Array.from({length:256},(_,j)=>impl?serial(i,j>>4,j&15):native[i](j>>4,j&15))}))));
 const split=shuffle(Array.from({length:256},(_,i)=>i)),train=split.slice(0,64),test=split.slice(64);
 const distance=(a,b,ix)=>ix.reduce((s,k)=>s+Number(a[k]!==b[k]),0);
 function nearest(items,dist){return items.map((t,i)=>{const ranked=items.map((u,j)=>({j,d:i===j?Infinity:dist(t,u)})).sort((a,b)=>a.d-b.d);return ranked[0].d===ranked[1].d?-1:ranked[0].j})}
 const traces=models.map(m=>m.trace), discover=t=>nearest(t,(a,b)=>distance(a,b,train)), matches=discover(traces),hits=m=>m.filter((j,i)=>j>=0&&models[i].op===models[j].op).length;
 const verified=matches.filter((j,i)=>j>=0&&distance(traces[i],traces[j],test)===0).length;
 const nulls=Array.from({length:200},()=>hits(discover(traces.map(shuffle))));
 const histogram=t=>Array.from({length:16},(_,i)=>t.filter(x=>x===i).length);
 const histogramHits=hits(nearest(traces.map(histogram),(a,b)=>a.reduce((s,x,k)=>s+Math.abs(x-b[k]),0)));
 const behavior={models:16,functions:8,discoveryInputs:64,heldOutInputs:192,correctNearest:hits(matches),exactHeldOut:verified,heldOutComparisons:verified*192,histogramHits,shuffleTrials:200,shuffleMean:stats(nulls).mean,shuffleMax:Math.max(...nulls),monteCarloP:(1+nulls.filter(x=>x>=hits(matches)).length)/201,matches:matches.map((j,i)=>({id:i,partner:j,function:names[models[i].op],implementation:models[i].impl?"bit-serial":"native",heldOutDisagreements:j<0?null:distance(traces[i],traces[j],test)}))};
 // Linear within-ACGT-run distances; ambiguous positions reset every base.
 function gapFeatures(s){let prev={},gaps={A:[],C:[],G:[],T:[]};for(let i=0;i<s.length;i++){let b=s[i];if(!(b in gaps)){prev={};continue}if(prev[b]!==undefined)gaps[b].push(i-prev[b]);prev[b]=i}return Object.fromEntries(Object.entries(gaps).map(([b,g])=>[b,stats(g)]))}
 const observed=gapFeatures(dna), chars=[...dna], known=chars.filter(b=>"ACGT".includes(b));
 const counts=Object.fromEntries([... "ACGT"].map(b=>[b,known.filter(x=>x===b).length]));
 const expected=Object.fromEntries(Object.entries(counts).map(([b,n])=>[b,Math.sqrt(1-n/known.length)]));
 const score=f=>Object.keys(expected).reduce((s,b)=>s+(f[b].cv-expected[b])**2,0);
 const obsScore=score(observed), permutation=[],blockPermutation=[];
 const blocks=[];for(let i=0;i<chars.length;i+=128)blocks.push(chars.slice(i,i+128));
 // All full blocks except those containing ambiguous bases are shuffled; remainder and ambiguous blocks stay fixed.
 const movable=blocks.map((v,i)=>v.length===128&&v.every(b=>"ACGT".includes(b))?i:-1).filter(i=>i>=0);
 for(let k=0;k<200;k++){const p=shuffle(known);let i=0;const s=chars.map(b=>"ACGT".includes(b)?p[i++]:b);permutation.push(score(gapFeatures(s)));
 const order=shuffle(movable),copy=blocks.slice();movable.forEach((v,j)=>copy[v]=blocks[order[j]]);blockPermutation.push(score(gapFeatures(copy.flat())))}
 const nullSummary=a=>({trials:a.length,mean:stats(a).mean,max:Math.max(...a),atLeastObserved:a.filter(x=>x>=obsScore).length,monteCarloP:(1+a.filter(x=>x>=obsScore).length)/(a.length+1)});
 const genome={accession:"NC_012920.1",length:dna.length,ambiguous:chars.length-known.length,counts,observed,geometricCV:expected,statistic:obsScore,globalShuffle:nullSummary(permutation),block128Shuffle:nullSummary(blockPermutation),movableBlocks:movable.length};
 const lattice=[];for(let x=0;x<5;x++)for(let y=0;y<5;y++)for(let z=0;z<5;z++)lattice.push([x,y,z]);
 function nn(points){return points.map((p,i)=>Math.sqrt(Math.min(...points.map((q,j)=>i===j?Infinity:p.reduce((s,v,k)=>s+(v-q[k])**2,0)))))}
 function ensemble(make){const values=Array.from({length:100},()=>stats(nn(make())).cv);return {replicates:100,meanCV:stats(values).mean,minCV:Math.min(...values),maxCV:Math.max(...values)}}
 const physical={idealCubic:{points:lattice.length,...stats(nn(lattice))},jitteredCubic:ensemble(()=>lattice.map(p=>p.map(v=>v+(random()-.5)*.3))),uniformCube:ensemble(()=>lattice.map(()=>[random()*4,random()*4,random()*4]))};
 // Convenience extract of experimental rCH rows from displayed NIST CCCBDB table, not a random sample.
 const bond=[["2-chloropropane",1.091],["methoxyethane",1.100],["methylketene",1.083],["aziridine",1.083],["methyl formate",1.086],["(Z)-2-pentene",1.092],["methylene chloride",1.085],["fluoroethane",1.090],["fluoroethene",1.082],["isobutane",1.092],["fluoroethane",1.091],["methylthioethane",1.090],["2-chloropropane",1.092],["cyclobutane",1.091],["aziridine",1.084],["methane",1.087],["acetylene",1.063]];
 physical.experimentalCH={source:"https://cccbdb.nist.gov/bondlengthmodel2x.asp?basis=1&method=2",selection:"Experimental rCH entries in displayed excerpt rows 609–630; table sorted by calculation residual, duplicates retained; convenience sample only",units:"angstrom",rows:bond,...stats(bond.map(x=>x[1]))};
 return {version:"0.1",seed:20261205,behavior,genome,physical};
}
console.log(JSON.stringify(experiment(dna),null,2));
