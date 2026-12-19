const ROOT=require('path').resolve(__dirname,'..').replace(/\\/g,'/')+'/';
global.window={};const fs=require('fs');
const files=fs.readFileSync(ROOT+'index.html','utf8').match(/data\/events[^"]*\.js/g).filter(f=>!f.includes('wikidata'));
for(const f of files) eval(fs.readFileSync(ROOT+f,'utf8'));
const E=window.EVENTS, ids=new Map(); let bad=0;
for(const e of E){ if(ids.has(e.id)){console.log('DUP',e.id);bad++} ids.set(e.id,e); }
for(const e of E) for(const c of e.causes||[]) if(!ids.has(c.id)){console.log('MISSING cause',e.id,'->',c.id);bad++}
for(const e of E){ if(!(e.lat>=-90&&e.lat<=90&&e.lon>=-180&&e.lon<=180)){console.log('COORD',e.id);bad++} if(e.m&&(e.m<1||e.m>12)){console.log('MONTH',e.id);bad++} if(/[Ѐ-ӿ]/.test(JSON.stringify(e))){console.log('CYR',e.id);bad++} if(!Array.isArray(e.causes)){console.log('NOCAUSES',e.id);bad++} }
console.log('files',files.length,'events',E.length,'problems',bad);
// 원인이 결과보다 늦은 경우
let late=0; for(const e of E) for(const c of e.causes||[]){ const o=ids.get(c.id); if(o && o.y>e.y){ console.log('LATE cause',e.id,e.y,'<-',c.id,o.y); late++; } }
console.log('late',late);
