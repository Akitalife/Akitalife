function analyze(panel, observations, manifest={}) {
 const surfaces=["chatgpt-search","google-ai-mode","claude-web"], fields=["source_urls","recommended_entities","mentioned_entities"];
 if(panel.length!==240 || new Set(panel.map(x=>x.question_id)).size!==240 || new Set(panel.map(x=>x.question)).size!==240)throw Error("Invalid frozen 240-question panel");
 const lookup=new Map(panel.map(x=>[x.question_id,x]));
 const counts={};for(const p of panel)counts[p.sector]=(counts[p.sector]||0)+1;
 if(Object.keys(counts).length!==12||Object.values(counts).some(n=>n!==20))throw Error("Expected 12 sectors × 20 questions");
 const normalized=(a,field)=>{
  if(a===null)return null;if(!Array.isArray(a))throw Error("Missing or invalid "+field);
  return new Set(a.map(v=>{if(typeof v!=="string"||!v.trim())throw Error("Invalid evidence value");if(field==="source_urls"){const m=v.match(/^https?:\/\/([^/?#]+)(?:[/?#]|$)/i);if(!m||m[1].includes("@")||/\s/.test(v))throw Error("Invalid public source URL");return m[1].toLowerCase().replace(/:\d+$/,"");}return v.trim().replace(/\s+/g," ").toLowerCase();}));
 };
 const key=(q,s,w)=>`${q}|${s}|${w}`;
 const completed=new Map(), attempts=[], exclusions=[];
 for(const o of observations) {
  const p=lookup.get(o.question_id);
  if(!p||o.study!=="v3"||o.question!==p.question||!surfaces.includes(o.surface)||![1,2,3].includes(o.wave))throw Error("Unplanned or changed observation");
  if(!Number.isFinite(Date.parse(o.utc))||!/Z$/.test(o.utc))throw Error("Invalid UTC timestamp");
  const k=key(o.question_id,o.surface,o.wave);
  if(o.status!=="completed"){if(!["quota","unavailable","error"].includes(o.status)||!o.reason)throw Error("Invalid failure log");attempts.push({key:k,status:o.status,reason:o.reason,utc:o.utc});continue;}
  if(completed.has(k))throw Error("Duplicate completed slot "+k);
  const frozen=manifest[o.surface];if(!frozen||typeof frozen.settings_id!=="string"||o.settings_id!==frozen.settings_id){exclusions.push({key:k,reason:"settings unavailable or mismatch"});continue;}
  const sets=Object.fromEntries(fields.map(f=>[f,normalized(o[f],f)]));
  completed.set(k,{...o,sets});
 }
 const coverage=[], pairs=[], cross=[];
 const compare=(a,b)=>{const out={};for(const f of fields){let x=a.sets[f],y=b.sets[f];if(x===null||y===null){out[f]=null;continue;}let both=[...x].filter(e=>y.has(e)).length,union=new Set([...x,...y]).size;out[f]={jaccard:union?both/union:null,shared:both,lost:x.size-both,new:y.size-both,a_count:x.size,b_count:y.size};}return out;};
 for(const p of panel)for(const s of surfaces){let available=[];for(let w=1;w<=3;w++){let k=key(p.question_id,s,w),o=completed.get(k);coverage.push({question_id:p.question_id,sector:p.sector,surface:s,wave:w,status:o?"completed":exclusions.some(e=>e.key===k)?"excluded":attempts.some(e=>e.key===k)?"attempted":"unstarted"});if(o)available.push(o);}
  for(let i=0;i<available.length;i++)for(let j=i+1;j<available.length;j++){let a=available[i],b=available[j],days=(Date.parse(b.utc)-Date.parse(a.utc))/86400000;if(days<7*(b.wave-a.wave)){exclusions.push({key:key(p.question_id,s,a.wave)+"→"+b.wave,reason:"repeat spacing below preregistered minimum"});continue;}pairs.push({question_id:p.question_id,sector:p.sector,surface:s,waves:[a.wave,b.wave],days,...compare(a,b)});}
 }
 for(const p of panel)for(let w=1;w<=3;w++)for(let i=0;i<surfaces.length;i++)for(let j=i+1;j<surfaces.length;j++){const a=completed.get(key(p.question_id,surfaces[i],w)),b=completed.get(key(p.question_id,surfaces[j],w));if(a&&b){let days=Math.abs(Date.parse(a.utc)-Date.parse(b.utc))/86400000;if(days>7)continue;cross.push({question_id:p.question_id,sector:p.sector,surfaces:[a.surface,b.surface],wave:w,days,...compare(a,b)});}}
 const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
 const quant=(a,q)=>{let sorted=[...a].sort((x,y)=>x-y),p=(sorted.length-1)*q,l=Math.floor(p),h=Math.ceil(p);return sorted[l]+(sorted[h]-sorted[l])*(p-l);};
 function summarize(data, field) {
  const groups=new Map();for(const p of data){const j=p[field]?.jaccard;if(j===null||j===undefined)continue;let g=groups.get(p.question_id)||{sector:p.sector,values:[]};g.values.push(j);groups.set(p.question_id,g);}
  const vals=[...groups.values()].map(g=>mean(g.values));if(!vals.length)return {eligible_questions:0,valid_pairs:0,mean:null,median:null,iqr:null,conditional_bootstrap_95:null};
  let seed=20261226;const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;};
  const bySector={};for(const g of groups.values())(bySector[g.sector]??=[]).push(mean(g.values));
  // Conditional bootstrap only when each stratum has >=2 observed questions, not population inference.
  const boot=[];if(Object.keys(bySector).length===12&&Object.values(bySector).every(v=>v.length>=2)){for(let r=0;r<1000;r++){const sample=[];for(const v of Object.values(bySector))for(let i=0;i<v.length;i++)sample.push(v[Math.floor(rand()*v.length)]);boot.push(mean(sample));}}
  return {eligible_questions:vals.length,valid_pairs:[...groups.values()].reduce((s,g)=>s+g.values.length,0),mean:mean(vals),median:quant(vals,.5),iqr:[quant(vals,.25),quant(vals,.75)],conditional_bootstrap_95:boot.length?[quant(boot,.025),quant(boot,.975)]:null};
 }
 const summary=surfaces.map(surface=>{let p=pairs.filter(x=>x.surface===surface);let q=new Set(p.map(x=>x.question_id));return {surface,completed:coverage.filter(x=>x.surface===surface&&x.status==="completed").length,planned:720,questions_with_valid_pair:q.size,headline_gate:q.size===240,metrics:Object.fromEntries(fields.map(f=>[f,summarize(p,f)])),sector_metrics:Object.fromEntries(Object.keys(counts).map(s=>[s,Object.fromEntries(fields.map(f=>[f,summarize(p.filter(x=>x.sector===s),f)]))]))};});
 const cross_summary=[];for(let i=0;i<surfaces.length;i++)for(let j=i+1;j<surfaces.length;j++){let rows=cross.filter(x=>x.surfaces[0]===surfaces[i]&&x.surfaces[1]===surfaces[j]);cross_summary.push({surfaces:[surfaces[i],surfaces[j]],matched_rows:rows.length,metrics:Object.fromEntries(fields.map(f=>[f,summarize(rows,f)]))});}
 return {planned:coverage.length,completed:completed.size,coverage,attempts,exclusions,pairs,cross,summary,cross_summary};
}

export { analyze };
