"""Create an SVG preview and a pin list from the checked-in ASCII board."""
from check import get,pos,val,source,nets
import csv
from xml.sax.saxutils import escape
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 792" font-family="monospace"><rect width="960" height="760" fill="#0e1d2b"/>']
def text(x,y,t,h,color='#f2f8fa'):
    s.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{h}">{escape(t)}</text>')
text(40,43,'ENV IO   /   OLED + W25Q64JV',25)
text(682,42,'40 x 30 mm    REV A',18,'#adc7d6')
s.append('<g transform="translate(40,68) scale(22)"><rect width="40" height="30" fill="#133535" stroke="#91bfb0" stroke-width=".09"/>')
def rect(x,y,w,h,c):
    s.append(f'<rect x="{x-w/2}" y="{30-y-h/2}" width="{w}" height="{h}" fill="{c}"/>')
def circle(x,y,r,c):
    s.append(f'<circle cx="{x}" cy="{30-y}" r="{r}" fill="{c}"/>')
for layer,c in [('BOTTOM','#60aafa'),('TOP','#ff7761')]:
    for t in get('Track'):
        if t['LAYER']!=layer:continue
        x,y=pos(t,'1');u,v=pos(t,'2')
        s.append(f'<path d="M{x} {30-y} L{u} {30-v}" stroke="{c}" stroke-width="{val(t["WIDTH"])}" stroke-linecap="round"/>')
for v in get('Via'):
    x,y=pos(v);circle(x,y,.35,'#99bac9');circle(x,y,.15,'#081821')
refs=[c['SOURCEDESIGNATOR'] for c in get('Component')]
with source.with_name('pins.csv').open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['Ref','Pin','Net','X_mm','Y_mm'])
    for p in get('Pad'):
        x,y=pos(p);w=val(p['TOPXSIZE']);h=val(p['TOPYSIZE'])
        writer.writerow([refs[int(p['COMPONENT'])],p['NAME'],nets[int(p['NET'])],x,y])
        if p['TOPSHAPE']=='ROUND':circle(x,y,w/2,'#f9ce74')
        else:rect(x,y,w,h,'#f9ce74')
        if val(p['HOLESIZE']):circle(x,y,val(p['HOLESIZE'])/2,'#0e1d2b')
for t in get('Text'):
    if 'COMPONENT' in t:continue
    x,y=pos(t);text(x,30-y,t['TEXT'],val(t['HEIGHT']))
s.append('</g>')
text(40,750,'TOP COPPER',15,'#ff7761');text(200,750,'BOTTOM COPPER',15,'#60aafa')
text(392,750,'PADS',15,'#f9ce74');text(692,750,'VIEW FROM TOP',15,'#adc7d6')
s.append('<rect y="760" width="960" height="32" fill="#f5f9fb"/><text x="946" y="782" font-size="16" font-family="Microsoft YaHei, sans-serif" text-anchor="end" opacity=".68" fill="#082d44">张鑫溢 · github.com/zxinyi467-jpg</text>')
source.with_name('preview.svg').write_text('\n'.join(s+['</svg>']), encoding='utf-8')
