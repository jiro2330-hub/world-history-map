const ROOT=require('path').resolve(__dirname,'..').replace(/\\/g,'/')+'/';
// 중세 국경 보정 생성기: 고려 서북부(강동 6주·천리장성), 원 간섭기 고려, 동북 9성, 제주(탐라)
const fs=require('fs'),topo=require('topojson-client'),turf=require('@turf/turf');
global.window={};eval(fs.readFileSync(ROOT+'data/borders_e2.js','utf8'));
const t=window.BORDERS_CHUNKS[2]; const F=topo.feature(t,Object.values(t.objects)[0]).features;
const P=c=>turf.polygon([c.concat([c[0]])]);
const inter=(a,b)=>turf.intersect(turf.featureCollection([a,b]));
const diff=(a,b)=>turf.difference(turf.featureCollection([a,b]));
const uni=arr=>arr.length==1?arr[0]:turf.union(turf.featureCollection(arr));
const yalu=[[124.0,39.6],[124.15,39.8],[124.36,40.02],[124.45,40.1],[124.6,40.2],[125.0,40.3],[125.4,40.25],[125.9,40.1]];
const R1w=P([...yalu,[126.2,40.0],[126.2,39.0],[124.0,39.0]]);
const R1=P([...yalu,[126.4,39.95],[126.9,39.85],[127.45,39.75],[127.8,39.75],[127.8,39.0],[124.0,39.0]]);
// 동북 9성(1108~1109): 함흥 평야~길주 해안 (위치는 학설이 갈림 — 함흥평야설과 두만강 이북설의 중간쯤)
const R9=P([[127.3,39.7],[127.6,40.25],[128.3,40.45],[128.9,40.85],[129.2,41.15],[129.8,41.15],[129.8,39.7]]);
const RJ=P([[125.9,32.9],[127.2,32.9],[127.2,33.8],[125.9,33.8]]);   // 제주도
const G=F.find(f=>f.properties.n==='Goryeo'&&f.properties.a===1227);
const Gb=uni([turf.feature(G.geometry),R1]);
const DN=P([[123.5,38.5],[126.9,38.5],[126.9,41],[123.5,41]]);
const SS=P([[126.6,39.0],[129.5,39.0],[129.5,41.5],[126.6,41.5]]);
// 규칙: [시작, 끝, 영역, 넘겨받을 나라]
const RULES=[[994,1043,R1w],[1044,1259,R1],[1260,1269,diff(Gb,SS)],[1270,1290,diff(diff(Gb,DN),SS)],[1291,1355,diff(Gb,SS)],[1356,1362,Gb],
  [1108,1109,R9],[1105,1272,RJ],[1294,1362,RJ],[1273,1278,RJ,'Mongol Empire']];
const MOD_A=994, MOD_B=1362;
const bounds=[...new Set(RULES.flatMap(r=>[r[0],r[1]+1]))].sort((x,y)=>x-y);
// 기간마다 (넘겨받을 나라 → 영역) 
function regionsAt(a){const m=new Map();for(const r of RULES) if(r[0]<=a&&r[1]>=a){const k=r[3]||'Goryeo';m.set(k,m.has(k)?uni([m.get(k),r[2]]):r[2]);}return m;}
const remove=[],add=[],gain=[];
const rnd=g=>JSON.parse(JSON.stringify(g,(k,v)=>typeof v==='number'?Math.round(v*100)/100:v));
const mk=(p,a,b,geom)=>({type:'Feature',properties:{...p,a,b,fix:1},geometry:rnd(turf.rewind(turf.feature(geom),{reverse:true}).geometry)});
const TGT=new Set(['Goryeo','Mongol Empire']);
for(const f of F){
  const p=f.properties; if(p.b<MOD_A||p.a>MOD_B) continue;
  const bb=turf.bbox(f); if(bb[0]>130||bb[2]<123.5||bb[1]>41.6||bb[3]<32.8) continue;
  const cuts=[...new Set([p.a,p.b+1,...bounds.filter(x=>x>p.a&&x<=p.b)])].sort((x,y)=>x-y);
  const parts=[]; let touched=false;
  for(let k=0;k<cuts.length-1;k++){
    const a=cuts[k],b=cuts[k+1]-1; let geom=turf.feature(f.geometry);
    for(const [tg,R] of regionsAt(a)){
      if(tg===p.n){ if(tg==='Goryeo') touched=true; continue; }
      const x=geom&&inter(geom,R); if(x&&turf.area(x)>1e6){ touched=true; gain.push({a,b,tg,g:x}); const d=diff(geom,R); geom=d; }
    }
    if(p.n==='Goryeo'&&geom) gain.push({a,b,tg:'Goryeo',g:geom,base:1});
    else if(geom) parts.push([a,b,geom.geometry]);
  }
  if(touched){ remove.push({n:p.n,a:p.a,b:p.b}); for(const [a,b,g] of parts) add.push(mk(p,a,b,g));
    console.log('modify',p.n,p.a,p.b,'->',cuts.slice(0,-1).join(','));}
}
const props=(tg,a)=>{const o=F.find(f=>f.properties.n===tg&&f.properties.a<=a&&f.properties.b>=a)||(tg==='Goryeo'?G:null); const {a:_a,b:_b,...q}=o.properties; return q;};
const yrs=[...new Set(gain.flatMap(x=>[x.a,x.b+1]))].sort((x,y)=>x-y);
for(const tg of TGT) for(let k=0;k<yrs.length-1;k++){
  const a=yrs[k],b=yrs[k+1]-1, ps=gain.filter(x=>x.tg===tg&&x.a<=a&&x.b>=b).map(x=>turf.feature(x.g.geometry));
  if(ps.length) add.push(mk(props(tg,a),a,b,uni(ps).geometry));
}
console.log('Goryeo',add.filter(f=>f.properties.n==='Goryeo').map(f=>f.properties.a+'-'+f.properties.b).join(' '));
console.log('Mongol pieces',add.filter(f=>f.properties.n==='Mongol Empire').map(f=>f.properties.a+'-'+f.properties.b).join(' '));
const out='// 국경 보정(중세) — scan/gen_fix_e2.js로 생성\n// 고려 서북부 강동 6주(994~)·천리장성 이남(1044~), 동북 9성(1108~1109), 제주 편입(1105~1272, 1294~; 1273~1278 원 직할),\n// 원 간섭기 고려(1260~1362; 동녕부 1270~90·쌍성총관부 ~1355 제외)\nwindow.BORDERS_FIX=window.BORDERS_FIX||{};window.BORDERS_FIX[2]='+JSON.stringify({remove,add})+';\n';
fs.writeFileSync(ROOT+'data/borders_fix_e2.js',out); console.log('bytes',out.length);
