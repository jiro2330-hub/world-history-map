import pickle,shapely,collections,json,re,subprocess
A=pickle.load(open('/tmp/w/app.pkl','rb')); O=[(p,g) for p,g in pickle.load(open('/tmp/clio.pkl','rb')) if p['Type']=='POLITY']
O=[(p,shapely.make_valid(g) if not g.is_valid else g) for p,g in O]
T=shapely.STRtree([g for _,g in O])
KO=json.loads(subprocess.check_output(['node','-e','global.window={};eval(require("fs").readFileSync("/home/claude/app/data/names_ko.js","utf8"));console.log(JSON.stringify(window.NAMES_KO))']))
norm=lambda s:re.sub(r'[^a-z]','',s.lower().replace('dynasty','').replace('kingdom of','').replace('republic of','').replace('empire','').replace('the ',''))
M=collections.defaultdict(list); J={}
for i,z,idx,p,g in A:
    y=(p['a']+p['b'])//2; best=(0,None)
    c=[k for k in T.query(g) if O[k][0]['FromYear']<=y<=O[k][0]['ToYear']]
    ar=g.area
    for k in c:
        o=O[k][1]
        if not .5<o.area/max(ar,1e-9)<2: continue
        it=shapely.intersection(g,o).area; u=it/(ar+o.area-it)
        if u>best[0]: best=(u,O[k][0])
    J[(i,idx)]=(best[0],best[1] and best[1]['Name'])
    if best[0]>.75 and norm(best[1]['Name'])!=norm(p['n']): M[(p['n'],best[1]['Name'])].append((p['a'],p['b'],idx,i,ar))
pickle.dump((J,dict(M)),open('/tmp/w/names.pkl','wb'))
print(len(M))
for (a,b),v in sorted(M.items(),key=lambda t:-max(x[4] for x in t[1])):
    print(f"{a}[{KO.get(a,'-')}] -> {b}[{KO.get(b,'-')}] {min(x[0] for x in v)}~{max(x[1] for x in v)} n{len(v)} {max(x[4] for x in v):.0f}")
