# Generates the isometric steel-frame drawing (SVG fragment) used in site/index.html hero.
# Grid and members follow the "Steel Frame - Skeleton" model; sizes are the macro placeholders (9000 x 6000 x 3000 mm).
import math
S=0.023; C=math.cos(math.radians(30)); SN=0.5; OX=196; OY=128
L=[0,3000,6000,9000]; W=[0,3000,6000]; H=3000
def p(x,y,z=0): return (round(OX+(x-y)*C*S,1), round(OY+(x+y)*SN*S-z*S,1))
def line(a,b,cls): return f'<line class="{cls}" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'
o=[]
# ground grid (dashed), extended
ext=900
for i,x in enumerate(L):
    a,b=p(x,-300),p(x,W[-1]+ext); o.append(line(a,b,'d-center'))
for j,y in enumerate(W):
    a,b=p(-300,y),p(L[-1]+ext,y); o.append(line(a,b,'d-center'))
# grid bubbles
for i,x in enumerate(L):
    c=p(x,W[-1]+ext+480); o.append(f'<circle class="d-hole" cx="{c[0]}" cy="{c[1]}" r="10"/><text class="d-lbl" x="{c[0]}" y="{c[1]+4}" text-anchor="middle">{i+1}</text>')
for j,y in enumerate(W):
    c=p(L[-1]+ext+480,y); o.append(f'<circle class="d-hole" cx="{c[0]}" cy="{c[1]}" r="10"/><text class="d-lbl" x="{c[0]}" y="{c[1]+4}" text-anchor="middle">{"ABC"[j]}</text>')
cols=[(x,y) for x in L for y in W if not (y==3000 and x in (3000,6000))]
# base plates
for x,y in cols:
    q=125; pts=' '.join('%s,%s'%p(x+dx,y+dy) for dx,dy in [(-q,-q),(q,-q),(q,q),(-q,q)])
    o.append(f'<polygon class="d-plate" points="{pts}"/>')
# secondary beams: two per bay, parallel to MB-W (across width)
for k in range(3):
    for t in (1/3,2/3):
        x=L[k]+(L[k+1]-L[k])*t; o.append(line(p(x,0,H),p(x,W[-1],H),'d-sec'))
# main beams along length (A,B,C) and across width (1-4)
for y in W: o.append(line(p(0,y,H),p(L[-1],y,H),'d-main'))
for x in L: o.append(line(p(x,0,H),p(x,W[-1],H),'d-main'))
# columns
for x,y in cols: o.append(line(p(x,y,0),p(x,y,H),'d-main'))
# nodes
for x,y in cols:
    c=p(x,y,H); o.append(f'<circle class="d-fill" cx="{c[0]}" cy="{c[1]}" r="3"/>')
def callout(pt,tx,ty,lines,side='left'):
    last=ty+(len(lines)-1)*16
    if side=='left': sx=tx+max(len(t) for t in lines)*7.8+6
    else: sx=tx-6
    s=f'<polyline class="d-dim" points="{sx},{last-4} {pt[0]},{pt[1]}" marker-end="url(#arr)"/>'
    for n,t in enumerate(lines): s+=f'<text class="d-text" x="{tx}" y="{ty+n*16}">{t}</text>'
    return s
# callouts
a=p(9000,0,1600); o.append(callout(a,326,56,['COL A4','150UC23.4'],'left'))
a=p(4500,6000,H); o.append(callout(a,24,318,['MB-L C 2-3','180UB16.1'],'left'))
a=p(1000,4500,H); o.append(callout(a,24,92,['SB 1-2.1','150UB14'],'left'))
a=p(9000,6000,0); o.append(callout(a,372,330,['BP C4'],'right'))
print('\n'.join(o))
