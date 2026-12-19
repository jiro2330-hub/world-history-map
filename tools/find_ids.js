const ROOT=require('path').resolve(__dirname,'..');process.chdir(ROOT);
global.window={EVENTS:[],DETAILS:{}};const fs=require('fs');
const html=fs.readFileSync('index.html','utf8');const srcs=[...html.matchAll(/src="(data\/events[^"]*)"/g)].map(m=>m[1]);
for(const s of srcs){try{eval(fs.readFileSync(s,'utf8'))}catch(e){}}
const want=process.argv.slice(2);for(const w of want){const e=window.EVENTS.find(x=>x.id===w);console.log(w,e?e.y+' '+e.title:'-- none')}
