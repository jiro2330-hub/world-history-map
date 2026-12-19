const ROOT=require('path').resolve(__dirname,'..').replace(/\\/g,'/')+'/';
global.window={DETAILS:{}};const fs=require('fs');
for(const f of fs.readdirSync(ROOT+'data').filter(f=>/^(events|details)/.test(f)&&!/wikidata/.test(f))){try{eval(fs.readFileSync(ROOT+'data/'+f,'utf8'))}catch(e){}}
const all=[].concat(...Object.keys(window).filter(k=>/^EVENTS/.test(k)&&Array.isArray(window[k])).map(k=>window[k]));
const todo=all.filter(e=>!window.DETAILS[e.id]).sort((a,b)=>(b.y*12+(b.m||0))-(a.y*12+(a.m||0)));
console.log(all.length,Object.keys(window.DETAILS).length,todo.length);
console.log(todo.slice(0,40).map(e=>e.y+' '+e.title+' ('+e.id+')').join('\n'));
