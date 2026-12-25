import pickle,shapely,geom
from shapely import set_precision as sp
R=pickle.load(open('geom.pkl','rb')); bad=[r[0] for r in R if r[2].startswith('ERR')]
import sys
g5=float(sys.argv[1])
geom.unary_union=lambda x:shapely.union_all([sp(shapely.make_valid(q),g5) for q in (x if isinstance(x,(list,tuple)) else [x]) if not q.is_empty],grid_size=g5)
geom.cell={k:sp(shapely.make_valid(v),g5) for k,v in geom.cell.items()}
class G: pass
_d=shapely.difference; _i=shapely.intersection
from shapely.geometry.base import BaseGeometry as B
B.difference=lambda a,b,grid_size=None:_d(shapely.make_valid(a),shapely.make_valid(b),grid_size=g5)
B.intersection=lambda a,b,grid_size=None:_i(shapely.make_valid(a),shapely.make_valid(b),grid_size=g5)
for i in bad: geom.W[i]=sp(shapely.make_valid(geom.F[i][4].buffer(0)),g5)
D={r[0]:r for r in R}; n=0; import collections; c=collections.Counter()
for i in bad:
    r=geom.job(i); c[r[2][:40]]+=1; D[i]=r
print(c); pickle.dump([D[k] for k in sorted(D)],open('geom.pkl','wb'))
