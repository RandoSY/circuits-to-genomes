// Node.js 18+; node reproduce.cjs inputs
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const manifest=require('./manifest.json');
const files=manifest.files.map(f=>{const raw=fs.readFileSync(path.join(process.argv[2]||'inputs',f.name));const sha=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');if(sha!==f.sha)throw Error('Blob mismatch: '+f.name);return {...f,body:raw.toString('utf8')}});
function analyze(files){
  let seed=20261205;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
  function parse(text){let section="",rows=[];for(const line of text.replace(/\\\r?\n/g," ").split(/\r?\n/)){let s=line.trim();if(!s||/^[#;]/.test(s))continue;let m=s.match(/^\[([^\]]+)\]$/);if(m){section=m[1];continue}m=s.match(/^([A-Za-z][A-Za-z0-9]*)=(.*)$/);if(m&&section)rows.push({section,key:m[1],value:m[2]})}return rows}
  const units=files.map(f=>({name:f.name,rows:parse(f.body)}));
  const discovery=units.slice(0,12),holdout=units.slice(12);
  const counts={};const sectionCounts={};for(const u of discovery)for(const r of u.rows){(counts[r.key]??={})[r.section]=(counts[r.key][r.section]||0)+1;sectionCounts[r.section]=(sectionCounts[r.section]||0)+1}
  const predict={};for(const [key,c] of Object.entries(counts)){let a=Object.entries(c).sort((x,y)=>y[1]-x[1]);if(a.length===1||a[0][1]>a[1][1])predict[key]=a[0][0]}
  const baseline=Object.entries(sectionCounts).sort((x,y)=>y[1]-x[1])[0][0];
  let correct=0,known=0,baseCorrect=0,total=0;const perFile=[];
  for(const u of holdout){let c=0,k=0;for(const r of u.rows){total++;if(!predict[r.key])continue;known++;k++;if(baseline===r.section)baseCorrect++;if(predict[r.key]===r.section){correct++;c++}}perFile.push({name:u.name,total:u.rows.length,known:k,correct:c})}
  let nulls=[];for(let j=0;j<500;j++){let c=0;for(const u of holdout){let sh=shuffle(u.rows.map(r=>r.section));u.rows.forEach((r,i)=>{if(predict[r.key]===sh[i])c++})}nulls.push(c)}
  // Treat directive occurrence as a structural role. No execution or causal inference.
  let roles={};for(const u of units)for(const r of u.rows){(roles[r.key]??=new Set()).add(u.name)}
  let countsByRole={};for(const key of ["After","Before","Requires","Wants","ConditionPathExists","ConditionFirstBoot","ExecStart","ExecStartPre","Type","RemainAfterExit"]){countsByRole[key]=roles[key]?.size||0}
  return {discoveryFiles:discovery.length,holdoutFiles:holdout.length,discoveryDirectives:discovery.reduce((s,u)=>s+u.rows.length,0),distinctDiscoveryKeys:Object.keys(counts).length,holdoutDirectives:total,known,correct,baseCorrect,baselineSection:baseline,perFile,shuffled:{trials:nulls.length,meanCorrect:nulls.reduce((a,b)=>a+b,0)/nulls.length,maxCorrect:Math.max(...nulls),atLeastObserved:nulls.filter(x=>x>=correct).length},countsByRole,sourceFiles:files.map(f=>({name:f.name,sha:f.sha}))}
}
console.log(JSON.stringify(analyze(files),null,2));
