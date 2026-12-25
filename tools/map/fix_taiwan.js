// 대만(1950~) 국경 바로잡기 — 원본(Cliopatria)이 중국 저장성·푸젠성 해안 2곳과 하이난섬을 대만 땅으로 넣은 오류 (2026-12-25)
// 대만섬·진먼은 land.js 해안선, 마쭈는 땅 자료에 없어 작은 다각형으로 표시. 실행: node tools/map/fix_taiwan.js
const fs=require('fs'),R=require('path').resolve(__dirname,'../..')+'/';global.window={};
const topo=require(R+'lib/topojson-client.min.js');
for(const f of ['borders_e4','borders_fix2','land'])(0,eval)(fs.readFileSync(R+`data/${f}.js`,'utf8').replace(/^const LAND/m,'window.LAND'));
const L=window.LAND||globalThis.LAND, l=topo.feature(L,L.objects.land), lands=(l.features||[l]).flatMap(f=>f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates);
const r3=r=>r.map(c=>c.map(v=>+v.toFixed(3)));
const isl=(x0,y0,x1,y1)=>{const m=lands.filter(p=>p[0].every(c=>c[0]>x0&&c[0]<x1&&c[1]>y0&&c[1]<y1));if(m.length!==1)throw Error('섬 '+m.length);return [r3(m[0][0])]};
const taiwan=isl(119.9,21.8,122.1,25.4), kinmen=isl(118.25,24.38,118.5,24.55);
const matsu=[[[119.90,26.14],[119.92,26.17],[119.96,26.18],[119.98,26.16],[119.95,26.14],[119.90,26.14]]];
const X=window.BORDERS_FIX2[4], src=topo.feature(window.BORDERS_CHUNKS[4],Object.values(window.BORDERS_CHUNKS[4].objects)[0]).features;
const bad=src.find(f=>f.properties.n==='Republic of China'&&f.properties.a===1950).geometry.coordinates.filter(p=>{const x=p[0][0][0],y=p[0][0][1];return !(x>119.9&&y<25.5&&y>22)});
if(bad.length!==3)throw Error('잘못된 조각 '+bad.length);
const mk=(n,w,a,b,c,t)=>({type:'Feature',properties:{n,w,g:'',a,b,fix2:t},geometry:{type:'MultiPolygon',coordinates:c}});
X.add=X.add.filter(f=>!/^대만\(/.test(f.properties.fix2||''));
X.add.push(mk("People's Republic of China","China",1950,1952,bad.map(p=>[r3(p[0])]),'대만(원본 오류): 저장성·푸젠성 해안, 하이난섬을 중국으로'));
X.add.push(mk('Taiwan','Taiwan',1950,2024,[taiwan,kinmen,matsu],'대만(대만섬, 진먼, 마쭈)'));
X.remove=(X.remove||[]).filter(r=>r.n!=='Taiwan').concat([{n:'Taiwan',a:1950,b:2023},{n:'Taiwan',a:2024,b:2024}]);
const s=fs.readFileSync(R+'data/borders_fix2.js','utf8');fs.writeFileSync(R+'data/borders_fix2.js',s.slice(0,s.indexOf('window.BORDERS_FIX2='))+'window.BORDERS_FIX2='+JSON.stringify(window.BORDERS_FIX2)+';\n');
