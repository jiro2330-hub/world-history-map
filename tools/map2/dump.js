// 앱이 실제로 쓰는 국경(모든 보정 적용) → geojsonl
global.window={};const fs=require('fs');process.chdir('/home/claude/app');const topo=require('/home/claude/app/lib/topojson-client.min.js');
for(const f of ['borders_e0','borders_e1','borders_e2','borders_e3','borders_e4','borders_fill_e3','borders_fill_e4','borders_fix_e2','borders_fix2'])eval(fs.readFileSync(`data/${f}.js`,'utf8'));
const h=fs.readFileSync('index.html','utf8');let fixName=()=>{};const m=h.match(/function fixName[\s\S]*?\n}/)||h.match(/const fixName = [\s\S]*?\n};/);if(m)fixName=eval('('+m[0].replace(/^const fixName = /,'').replace(/;$/,'')+')');
const out=fs.createWriteStream('/tmp/w/app.jsonl');
for(let i=0;i<5;i++){const t=window.BORDERS_CHUNKS[i];let C=topo.feature(t,Object.values(t.objects)[0]).features;
C.forEach((f,k)=>{f.idx=i+':'+k;const q=f.properties;if(q.n==='Republic of China'&&q.a>=1950){q.n='Taiwan';q.w='Taiwan';q.g=''}fixName(i,q)});
if(i>=3)((window.BORDERS_FILL||{})[i]||[]).forEach((f,k)=>{f.idx=`f${i}:`+k;fixName(i,f.properties);C.push(f)});
if(i===2){const X=window.BORDERS_FIX[2];const rm=new Set(X.remove.map(r=>r.n+'|'+r.a+'|'+r.b));C=C.filter(f=>!rm.has(f.properties.n+'|'+f.properties.a+'|'+f.properties.b));X.add.forEach((f,k)=>{f.idx='x2:'+k;C.push(f)})}
const X=window.BORDERS_FIX2[i];const hit=(r,q)=>q.n===r.n&&q.a>=r.a&&q.b<=r.b;
X.rename.forEach(r=>C.forEach(f=>{const q=f.properties;if(q.n===r.n&&q.a===r.a&&q.b===r.b){q.n=q.w=r.to;q.g=''}}));
(X.retime||[]).forEach(r=>C.forEach(f=>{const q=f.properties;if(q.n===r.n&&q.a===r.a&&q.b===r.b){q.a=r.na;q.b=r.nb}}));
const rm=new Set((X.remove||[]).map(r=>r.n+'|'+r.a+'|'+r.b));C=C.filter(f=>!rm.has(f.properties.n+'|'+f.properties.a+'|'+f.properties.b));
X.add.forEach((f,k)=>{f.idx=`y${i}:`+k;C.push(f)});const up=C.filter(f=>X.raise.some(r=>hit(r,f.properties)));C=C.filter(f=>!up.includes(f)).concat(up);
C.forEach((f,z)=>{out.write(JSON.stringify({i,z,idx:f.idx,p:f.properties,g:f.geometry})+'\n')});console.log(i,C.length,Math.min(...C.map(f=>f.properties.a)),Math.max(...C.map(f=>f.properties.b)))}
