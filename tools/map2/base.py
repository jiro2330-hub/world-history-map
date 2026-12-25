import json,pickle,shapely,numpy as np
from shapely.geometry import shape,Polygon,MultiPolygon,box
from shapely import affinity,make_valid
from shapely.ops import unary_union
def polys(g):
    if g.is_empty: return []
    if g.geom_type=='Polygon': return [g]
    return [p for x in getattr(g,'geoms',[]) for p in polys(x)]
def unstitch(geo):
    out=[]
    cs=[geo['coordinates']] if geo['type']=='Polygon' else geo['coordinates']
    for c in cs:
        ext=c[0]; x=np.array([p[0] for p in ext]); y=np.array([p[1] for p in ext])
        d=np.diff(x); 
        if (np.abs(d)>180).any():
            u=np.unwrap(x,period=360)
            if abs(u[-1]-u[0])>180: # 극 둘러쌈(남극)
                s=np.argsort(x); pts=[(-180,-90)]+[(-180,y[s[0]])]+list(zip(x[s],y[s]))+[(180,y[s[-1]]),(180,-90)]
                out+=polys(make_valid(Polygon(pts))); continue
            def sh(h):
                hx=np.array([p[0] for p in h]); hu=np.unwrap(hx,period=360)
                while hu.mean()<u.min(): hu=hu+360
                while hu.mean()>u.max(): hu=hu-360
                return list(zip(hu,[p[1] for p in h]))
            P=make_valid(Polygon(list(zip(u,y)),[sh(h) for h in c[1:] if len(h)>3]))
            for k in (-360,0,360):
                q=affinity.translate(P,k).intersection(box(-180,-90,180,90)); out+=polys(q)
        else: out+=polys(make_valid(Polygon(ext,[h for h in c[1:] if len(h)>3])))
    return out
if __name__=='__main__':
    L=json.load(open('/tmp/w/land-10m.geojson')); fs=L.get('features',[L]); land=[]
    for f in fs: land+=unstitch(f['geometry'] if 'geometry' in f else f)
    print('land10',len(land),sum(shapely.get_num_coordinates(p) for p in land))
    C={}
    for f in json.load(open('/tmp/w/countries-10m.geojson'))['features']: C[f['properties']['name']]=MultiPolygon(unstitch(f['geometry']))
    print('russia',C['Russia'].bounds,C['Russia'].area)
    pickle.dump((land,C),open('/tmp/w/base.pkl','wb'))
    A=[]; bad=0
    for l in open('/tmp/w/app.jsonl'):
        d=json.loads(l); A.append([d['i'],d['z'],d['idx'],d['p'],MultiPolygon(unstitch(d['g']))])
    pickle.dump(A,open('/tmp/w/app2.pkl','wb')); print(len(A))
    for q in [(131.87,37.24),(130.87,37.5),(118.35,24.45),(119.93,26.15),(119.6,23.57),(121.9,28.46)]:
        pt=shapely.Point(q); m=min(land,key=lambda p:p.distance(pt)); print(q,round(m.distance(pt),3),m.area)
