const ROOT=require('path').resolve(__dirname,'..');process.chdir(ROOT);
global.window={EVENTS:[],DETAILS:{}};const fs=require('fs');
const h=fs.readFileSync('index.html','utf8');for(const m of h.matchAll(/src="(data\/[^"]+\.js)"/g)){try{eval(fs.readFileSync(m[1],'utf8'))}catch(e){}}
const re=new RegExp(process.argv[2],'i');
for(const e of window.EVENTS){if(re.test(e.title)||re.test(e.sum||''))console.log('EV',e.id,e.y,e.title)}
for(const[k,d]of Object.entries(window.DETAILS))for(const s of d.steps||[])if(re.test(s.title)||re.test(s.text))console.log('ST',k,s.y,s.title)
