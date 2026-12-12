"""Geometric checks on parsed ASCII records. Does not model masks, creepage or manufacturing tolerances."""
from pathlib import Path
from math import hypot
from itertools import combinations
import sys
source=Path(sys.argv[1] if len(sys.argv)>1 else 'EnvIO.PcbDoc')
records=[dict(t.split('=',1) for t in row.split('|') if '=' in t) for row in source.read_bytes().decode('latin1').splitlines()]
def get(k):return [r for r in records if r.get('RECORD')==k]
def val(t):return round(float(t.removesuffix('mil'))*.0254,4)
def pos(r,s=''):return tuple(round(val(r[k+s])-50.8,3) for k in 'XY')
nets=[r['NAME'] for r in get('Net')]
assert len(nets)==10 and len(get('Component'))==9
assert len(get('Pad'))==32
copper=[]; graph={n:{} for n in nets}
def add(r,pts,rad,layers):
    n=nets[int(r['NET'])]
    copper.append((n,pts,rad,layers))
    nodes=[(p,l) for p in pts for l in layers]
    for key in nodes:graph[n].setdefault(key,set()).update(nodes)
for r in get('Track'):
    if r['LAYER'] in ('TOP','BOTTOM'):add(r,[pos(r,'1'),pos(r,'2')],val(r['WIDTH'])/2,[r['LAYER']])
for r in get('Via'):add(r,[pos(r)],val(r['DIAMETER'])/2,['TOP','BOTTOM'])
for r in get('Pad'):
    layers=['TOP','BOTTOM'] if r['LAYER']=='MULTILAYER' else ['TOP']
    add(r,[pos(r)],0,layers)
    x,y=pos(r); w=val(r['TOPXSIZE'])/2;h=val(r['TOPYSIZE'])/2
    if r['TOPSHAPE']=='ROUND':copper[-1]=(copper[-1][0],[(x,y)],w,layers)
    else:copper[-1]=(copper[-1][0],[(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)],0,layers)
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy or 1)))
    return hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def gap(p,q):
    for r,s in [(p,q),(q,p)]:
        if len(r)==4 and any(r[0][0]<=x<=r[2][0] and r[0][1]<=y<=r[2][1] for x,y in s):return 0
    d=99
    for a,b in zip(p,p[1:]+p[:1]):
        for c,e in zip(q,q[1:]+q[:1]):
            if cross(a,b,c)*cross(a,b,e)<0 and cross(c,e,a)*cross(c,e,b)<0:return 0
            d=min(d,dist(a,c,e),dist(b,c,e),dist(c,a,b),dist(e,a,b))
    return d
minimum=100; errors=[]
for (n,p,r,l),(m,q,s,k) in combinations(copper,2):
    if m==n or not set(l).intersection(k):continue
    d=gap(p,q)-r-s
    minimum=min(minimum,d)
    if d<.1999:errors.append((n,p,m,q,round(d,4)))
edge=min(min(x,y,40-x,30-y)-r for _,p,r,_ in copper for x,y in p)
for n,g in graph.items():
    seen=set();todo=[next(iter(g))]
    while todo:
        v=todo.pop()
        if v not in seen:seen.add(v);todo.extend(g[v]-seen)
    if len(g)!=len(seen):errors.append((n,'open',set(g)-seen))
print('Components:',len(get('Component')),'Pads:',len(get('Pad')),'Vias:',len(get('Via')),'Nets:',len(nets))
print('Top / bottom copper segments:',*[sum(r['LAYER']==layer for r in get('Track')) for layer in ['TOP','BOTTOM']])
print('Min different-net copper gap: %.3f mm. Edge: %.3f mm.'%(minimum,edge))
for e in errors:print(e)
if errors or edge<.3:raise SystemExit(1)
print('PASS: endpoint connectivity, 0.20 mm different-net gap and 0.30 mm edge margin.')
