import sys, math, sexpdata as S
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
src=open(sys.argv[1]).read(); out=sys.argv[2]
tree=S.loads(src)
def name(x): return x[0].value() if isinstance(x,list) and x and isinstance(x[0],S.Symbol) else None
def find(x,n): return [c for c in x if name(c)==n]
def one(x,n):
    r=find(x,n); return r[0] if r else None
def tf(X,Y,a,lx,ly):
    r=math.radians(a); return X+lx*math.cos(r)+ly*math.sin(r), Y-lx*math.sin(r)+ly*math.cos(r)
fig,ax=plt.subplots(figsize=(12,9))
nets={}
fpcol={'switch_choc':'#999','diode':'#c0392b','mcu':'#2471a3','battery':'#7d3c98','power':'#d68910','reset':'#117a65'}
labels=[]
for fp in find(tree,'footprint'):
    lib=fp[1]; at=one(fp,'at'); X,Y=at[1],at[2]; A=at[3] if len(at)>3 else 0
    col=next((v for k,v in fpcol.items() if k in lib),'k')
    for g in find(fp,'fp_line'):
        lay=str(one(g,'layer')[1])
        if lay not in ('F.SilkS','F.Fab','Dwgs.User','Eco1.User'): continue
        s=one(g,'start'); e=one(g,'end')
        p1=tf(X,Y,A,s[1],s[2]); p2=tf(X,Y,A,e[1],e[2])
        ax.plot([p1[0],p2[0]],[p1[1],p2[1]],color=col if lay!='Dwgs.User' else '#ddd',lw=0.6)
    for g in find(fp,'fp_rect'):
        lay=str(one(g,'layer')[1])
        if lay not in ('F.SilkS','F.Fab','Dwgs.User'): continue
        s=one(g,'start'); e=one(g,'end')
        pts=[tf(X,Y,A,a,b) for a,b in [(s[1],s[2]),(e[1],s[2]),(e[1],e[2]),(s[1],e[2])]]
        ax.add_patch(Polygon(pts,fill=False,ec='#bbb' if lay=='Dwgs.User' else col,lw=0.6))
    for p in find(fp,'pad'):
        pa=one(p,'at'); sz=one(p,'size'); net=one(p,'net')
        px,py=tf(X,Y,A,pa[1],pa[2]); pr=pa[3] if len(pa)>3 else 0
        lay=[str(l) for l in one(p,'layers')[1:]]
        if not any(l in ('F.Cu','*.Cu') for l in lay): continue
        shape=p[3].value(); w,h=sz[1],sz[2]
        if shape=='circle': ax.add_patch(Circle((px,py),w/2,fc=col,ec='none',alpha=.8))
        else:
            pts=[tf(px,py,pr,a,b) for a,b in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]
            ax.add_patch(Polygon(pts,fc=col,ec='none',alpha=.8))
        if net is not None and len(net)>2:
            nets.setdefault(str(net[2]),[]).append((px,py))
    ref=None
    for t in find(fp,'property')+find(fp,'fp_text'):
        pass
    short=lib.split(':')[1]
    if not short.startswith(('switch','diode')): labels.append((X,Y,short))
for g in find(tree,'gr_line'):
    if str(one(g,'layer')[1])!='Edge.Cuts': continue
    s=one(g,'start'); e=one(g,'end'); ax.plot([s[1],e[1]],[s[2],e[2]],'k',lw=1.6)
for g in find(tree,'gr_arc'):
    if str(one(g,'layer')[1])!='Edge.Cuts': continue
    pts=[one(g,k) for k in ('start','mid','end')]; ax.plot([p[1] for p in pts],[p[2] for p in pts],'k',lw=1.6)
# ratsnest: minimal spanning tree per matrix net
import itertools
cmap={'R':'#e67e22','C':'#16a085'}
for n,pts in nets.items():
    if not (n[:1] in 'RC' and n[1:].isdigit()): continue
    pts=list(dict.fromkeys(pts)); inT=[pts[0]]; rest=pts[1:]
    while rest:
        a,b=min(((a,b) for a in inT for b in rest),key=lambda ab:math.dist(*ab))
        ax.plot([a[0],b[0]],[a[1],b[1]],color=cmap[n[0]],lw=0.9,ls='--',alpha=.9); inT.append(b); rest.remove(b)
LM={'mcu_nice_nano':'nice!nano','power_switch_smd_side':'power switch','reset_switch_tht_side':'reset','battery_connector_jst_ph_2':'battery','mounting_hole_npth':'M2 hole'}
for X,Y,t in labels: ax.annotate(LM.get(t,t),(X,Y),fontsize=8,ha='center',va='center',color='k',bbox=dict(fc='white',alpha=.7,ec='none',pad=1))
ax.plot([],[],color=cmap['C'],ls='--',label='column wires C0–C4 (to be routed)')
ax.plot([],[],color=cmap['R'],ls='--',label='row wires R0–R3 (to be routed)')
ax.plot([],[],color='#c0392b',lw=3,label='diodes'); ax.plot([],[],color='#999',lw=3,label='Choc sockets / keycaps')
ax.legend(loc='lower left',fontsize=9,frameon=False)
ax.set_aspect('equal'); ax.invert_yaxis(); ax.axis('off')
ax.set_title('Banana-split, one half (front view), straight from Ergogen',fontsize=12)
plt.savefig(out,dpi=150,bbox_inches='tight')
