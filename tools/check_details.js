const ROOT=require('path').resolve(__dirname,'..').replace(/\\/g,'/')+'/';
global.window={DETAILS:{}};const fs=require('fs');
const html=fs.readFileSync(ROOT+'index.html','utf8');
for(const f of html.match(/data\/events[^"]*\.js/g).filter(f=>!f.includes('wikidata'))) eval(fs.readFileSync(ROOT+f,'utf8'));
const ids=new Map(window.EVENTS.map(e=>[e.id,e]));
eval(fs.readFileSync(ROOT+process.argv[2],'utf8'));
for(const [id,d] of Object.entries(window.DETAILS)){ if(!ids.has(id))console.log('NO EVENT',id);
 let p=-Infinity;d.steps.forEach((s,i)=>{const t=s.y*12+s.m;if(t<p)console.log('ORDER',id,i,s.title);p=t;
 if(!isFinite(s.lat)||!isFinite(s.lon)||!s.zoom)console.log('COORD',id,i); if(s.y<-3400||s.y>2026)console.log('YEAR',id,i)});
 for(const k of ['background','steps','people','figures','outcome','perspectives','links']) if(!d[k]||!d[k].length) console.log('MISSING',id,k);
 if(/[Ѐ-ӿ]/.test(JSON.stringify(d))) console.log('CYR',id);
 console.log(id,d.steps.length,'steps',JSON.stringify(d).length,'chars');}
