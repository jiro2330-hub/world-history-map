import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json,pickle,subprocess
from shapely.geometry import shape
def load():
    F=pickle.load(open(CACHE+'feats.pkl','rb'))
    out=subprocess.check_output(['node','-e','global.window={};eval(require("fs").readFileSync("'+ROOT+'data/borders_fix2.js","utf8"));console.log(JSON.stringify(window.BORDERS_FIX2))'])
    X=json.loads(out)
    for i in F:
        x=X[str(i)]; L=F[i]
        for r in x['rename']:
            for p,g in L:
                if p['n']==r['n'] and p['a']==r['a'] and p['b']==r['b']: p['n']=r['to']
        for r in x.get('retime',[]):
            for p,g in L:
                if p['n']==r['n'] and p['a']==r['a'] and p['b']==r['b']: p['a']=r['na']; p['b']=r['nb']
        rm={(r['n'],r['a'],r['b']) for r in x.get('remove',[])}
        L=[t for t in L if (t[0]['n'],t[0]['a'],t[0]['b']) not in rm]
        L=L+[(dict(f['properties']),shape(f['geometry'])) for f in x['add']]
        up=[t for t in L if any(t[0]['n']==r['n'] and t[0]['a']>=r['a'] and t[0]['b']<=r['b'] for r in x['raise'])]
        ids={id(t) for t in up}
        F[i]=[t for t in L if id(t) not in ids]+up
    return F
