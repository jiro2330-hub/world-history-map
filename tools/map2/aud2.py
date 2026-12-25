import sys; sys.argv=['x']
exec(open('/tmp/w/aud1.py').read().split("if __name__")[0])
import collections
Ys=[-2500,-1500,-1000,-700,-500,-400,-300,-200,-100,1,100,200,300,400,480,550,600,650,700,750,800,850,900,950,1000,1050,1100,1150,1200,1250,1300,1350,1400,1450,1500,1550,1600,1650,1700,1750,1780,1800,1815,1830,1850,1870,1890,1900,1910,1915,1920,1925,1930,1935,1938,1940,1942,1945,1946,1948,1950,1953,1955,1960,1962,1965,1970,1975,1980,1985,1990,1992,1995,2000,2005,2010,2015,2020,2024]
D=collections.defaultdict(lambda:[0,[],None]); tot={}
for y in Ys:
    a=app(y);b=new(y); d=np.where(a!=b)[0]; tot[y]=int(W[d].sum()/1e3)
    c=collections.Counter(); P={}
    for j in d: k=(str(a[j]),str(b[j]),C[cid[j]][0]); c[k]+=W[j]; P.setdefault(k,(X[j],Y[j]))
    for k,v in c.items():
        if v>25000: r=D[k]; r[0]=max(r[0],int(v)); r[1].append(y); r[2]=P[k]
print(tot)
pickle.dump({k:v for k,v in D.items()},open('/tmp/w/diff.pkl','wb'))
for k,v in sorted(D.items(),key=lambda t:-t[1][0]): print(f"{k[2]}|{k[0]} -> {k[1]}|{v[0]//1000}k|{v[1][0]}..{v[1][-1]}({len(v[1])})")
