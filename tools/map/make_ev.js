// 지도 점검용 사건·상세 위치 목록을 tools/map/cache/ev.json으로 만든다. 사용: node tools/map/make_ev.js
const path=require('path'),fs=require('fs');
const ROOT=path.resolve(__dirname,'..','..');process.chdir(ROOT);
global.window={EVENTS:[],DETAILS:{}};
const html=fs.readFileSync('index.html','utf8');
for(const m of html.matchAll(/src="(data\/(?:events|details|names)[^"]*\.js)"/g)){if(/wikidata/.test(m[1]))continue;try{eval(fs.readFileSync(m[1],'utf8'))}catch(e){}}
for(const f of ['data/names_ko.js','data/names_ko_pre.js'])if(fs.existsSync(f))try{eval(fs.readFileSync(f,'utf8'))}catch(e){}
const ko=window.NAMES_KO||{};
const ev=window.EVENTS.map(e=>({id:e.id,y:e.y,m:e.m,t:e.title,place:e.place,lat:e.lat,lon:e.lon,cat:e.cat}));
const st=[];for(const[id,d]of Object.entries(window.DETAILS))(d.steps||[]).forEach((s,i)=>st.push({id,i,y:s.y,t:s.title,lat:s.lat??null,lon:s.lon??null}));
fs.mkdirSync('tools/map/cache',{recursive:true});
fs.writeFileSync('tools/map/cache/ev.json',JSON.stringify({ev,st,ko}));
console.log('ev',ev.length,'st',st.length,'ko',Object.keys(ko).length);
