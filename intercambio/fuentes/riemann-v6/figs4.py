import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from scipy.integrate import quad
from PIL import Image
plt.rcParams.update({"mathtext.fontset":"stix","font.family":"DejaVu Sans","font.size":11})
INK="#1B2B28"; YEL="#F2B93B"; GOLD="#B8860B"; TEAL="#2E7D6B"; RED="#E4572E"; MUTE="#5B6E6A"; TINT="#EEF3F1"; SOFT="#7FB7A4"; ORA="#F6A45C"
def clean(ax):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    for s in ("left","bottom"): ax.spines[s].set_color(MUTE); ax.spines[s].set_linewidth(1.2)
    ax.tick_params(colors=MUTE, length=3)
g=lambda x: 1.5+0.6*np.sin(1.3*x)+0.15*x
G=lambda x: 1.5*x-(0.6/1.3)*np.cos(1.3*x)+0.075*x**2
a,b=0.8,5.2; I=G(b)-G(a); X=np.linspace(0.3,5.7,400)
com=lambda v,d=2: (f"%.{d}f"%v).replace(".",",")
def LSU(P):
    m=[];M=[]
    for i in range(len(P)-1):
        xx=np.linspace(P[i],P[i+1],400); m.append(g(xx).min()); M.append(g(xx).max())
    return np.array(m),np.array(M)
def save(fig,name,dpi=200): fig.savefig(f"img/{name}.png",dpi=dpi,facecolor="white"); plt.close(fig)
def brace(ax,x0,x1,y,h,color=INK):
    n=200; x=np.linspace(x0,x1,n); beta=300/(x1-x0); xh=x[:n//2]
    yh=1/(1+np.exp(-beta*(xh-xh[0])))+1/(1+np.exp(-beta*(xh-xh[-1]))); yy=np.concatenate([yh,yh[::-1]])
    ax.plot(x,y-h*(yy-0.5)/1.0,color=color,lw=1.5,clip_on=False)
def dbl(ax,p0,p1,color=INK,lw=1.2): ax.annotate("",p0,p1,arrowprops=dict(arrowstyle="<->",color=color,lw=lw))
man=json.load(open("manifest.json"))

# ---- fig_partition con altura f(c_i)
fig,ax=plt.subplots(figsize=(4.6,3.5)); clean(ax); P=np.linspace(a,b,6); k=2
for i in range(5):
    c=(P[i]+P[i+1])/2; hl=i==k
    ax.bar(P[i],g(c),P[i+1]-P[i],align="edge",color=YEL if hl else TINT,edgecolor=RED if hl else SOFT,lw=1.8 if hl else 1.1,alpha=.9)
ax.plot(X,g(X),color=TEAL,lw=2.6); c=(P[k]+P[k+1])/2
ax.plot([c],[g(c)],"o",color=RED,ms=6); ax.vlines(c,0,g(c),color=RED,ls=":",lw=1.1)
dbl(ax,(P[k]-0.12,0),(P[k]-0.12,g(c)),RED,1.4); ax.text(P[k]-0.2,g(c)/2,"altura $f(c_i)$",rotation=90,ha="right",va="center",fontsize=12.5,color=RED)
dbl(ax,(P[k],0.3),(P[k+1],0.3)); ax.text(c,0.42,r"base $\Delta x_i$",ha="center",fontsize=11,color=INK)
ax.set_xticks([a,P[k],c,P[k+1],b]); ax.set_xticklabels(["$a$","$x_{i-1}$","$c_i$","$x_i$","$b$"],fontsize=13)
ax.set_yticks([]); ax.set_ylim(0,3.2); ax.set_xlim(0.3,5.7); fig.tight_layout(); save(fig,"fig_partition",220)

# ---- paneles L, S, U con etiquetas y llave
P=np.linspace(a,b,6); m,M=LSU(P); h=P[1]-P[0]; cm=g((P[:-1]+P[1:])/2); j=2
for key,hs,fc,ec,ttl,sym in (("L",m,SOFT,TEAL,"Suma inferior","m_i"),("S",cm,YEL,GOLD,"Suma de Riemann","f(c_i)"),("U",M,ORA,RED,"Suma superior","M_i")):
    fig,ax=plt.subplots(figsize=(2.9,2.6)); clean(ax)
    ax.bar(P[:-1],hs,h,align="edge",color=fc,edgecolor=ec,lw=1.2); ax.plot(X,g(X),color=INK,lw=2.2)
    if key=="S": ax.plot((P[:-1]+P[1:])/2,cm,"o",color=GOLD,ms=4.5)
    xc=(P[j]+P[j+1])/2; dbl(ax,(xc+0.25,0),(xc+0.25,hs[j]),INK,1.1); ax.text(xc+0.17,hs[j]*0.5,f"${sym}$",ha="right",va="center",fontsize=11.5,color=INK)
    dbl(ax,(P[j+1],0.3),(P[j+2],0.3),INK,1.0); ax.text(xc+h,0.42,r"$\Delta x_i$",ha="center",fontsize=10,color=INK)
    ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=13); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
    val=(hs*h).sum(); ax.text(0.5,3.25,ttl,fontsize=11.5,color=ec,weight="bold"); ax.text(5.5,3.25,f"${key}$ = {com(val)}",fontsize=12.5,color=INK,ha="right")
    brace(ax,a,b,-0.72,0.3); ax.text(3,-1.2,"se suman todos los rectángulos",ha="center",fontsize=8.5,color=MUTE,clip_on=False)
    fig.subplots_adjust(left=.05,right=.97,top=.98,bottom=.3); save(fig,f"panel_{key}",240)

# ---- de dónde sale U - L (n=5)
d=(M-m); areas=d*h; man["ul"]=[[float(m[i]),float(M[i]),float(d[i]),float(areas[i])] for i in range(5)]; man["ul_h"]=float(h)
fig,ax=plt.subplots(figsize=(4.6,3.5)); clean(ax)
ax.bar(P[:-1],m,h,align="edge",color="#DCE9E4",edgecolor="#A9C7BC",lw=0.8); ax.bar(P[:-1],d,h,bottom=m,align="edge",color=ORA,edgecolor=RED,lw=1.2)
ax.plot(X,g(X),color=INK,lw=2.2)
for i in range(5):
    ax.text(P[i]+h/2,0.2,f"tramo {i+1}",ha="center",fontsize=8.5,color=MUTE)
    ax.text(P[i]+h/2,M[i]+0.1,com(areas[i]),ha="center",fontsize=11,color=RED,weight="bold")
i=4; dbl(ax,(P[i]+h+0.12,m[i]),(P[i]+h+0.12,M[i]),RED,1.3); ax.text(P[i]+h+0.2,(m[i]+M[i])/2,"$M_i-m_i$",fontsize=10.5,color=RED,va="center",clip_on=False)
dbl(ax,(P[i],m[i]-0.15),(P[i+1],m[i]-0.15),INK,1.1); ax.text(P[i]+h/2,m[i]-0.42,r"$\Delta x_i$",ha="center",fontsize=10.5)
ax.text(0.45,3.25,"Área de cada cajita naranja",fontsize=12,color=INK,weight="bold")
ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=13); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,6.4)
fig.subplots_adjust(left=.04,right=.98,top=.98,bottom=.1); save(fig,"ul_boxes",220)

# ---- medidor mejorado: frames eps y desafíos
def epsfig(n,eps,name,size=(5.4,3.6),head=None,gmax=2.0):
    P=np.linspace(a,b,n+1); m,M=LSU(P); h=(b-a)/n; d=((M-m)*h).sum(); ok=d<eps; small=head is not None
    fig=plt.figure(figsize=size); gs=fig.add_gridspec(1,2,width_ratios=[4.2,1],wspace=.1,left=.04,right=.97,top=.8 if small else .9,bottom=.2 if small else .17)
    ax=fig.add_subplot(gs[0]); clean(ax)
    ax.bar(P[:-1],m,h,align="edge",color="#DCE9E4",edgecolor="#A9C7BC",lw=0.5); ax.bar(P[:-1],M-m,h,bottom=m,align="edge",color=ORA,edgecolor=RED,lw=0.8)
    ax.plot(X,g(X),color=INK,lw=2); ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=12); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
    if not small:
        ax.text(0.55,3.2,f"$n={n}$ tramos",fontsize=16,color=INK); ax.text(5.5,3.2,f"franja naranja: {com(d)}",fontsize=13,color=RED,ha="right")
        dbl(ax,(P[0],0.3),(P[1],0.3),INK,1.1); ax.text(P[1]+0.1,0.22,r"$\|P\|$ = "+com(h),fontsize=11.5,color=INK)
        fig.text(0.895,0.93,"cajitas naranjas\napiladas",ha="center",va="center",fontsize=9,color=RED)
    else:
        fig.text(0.04,0.93,head,fontsize=12.5,weight="bold",color=INK); fig.text(0.04,0.84,f"{n} tramos: las cajitas suman {com(d)}",fontsize=9.5,color=TEAL)
    gx=fig.add_subplot(gs[1]); clean(gx); gx.bar([0],[d],0.6,color=ORA,edgecolor=RED); gx.axhline(eps,color=INK,ls="--",lw=1.8)
    gx.set_xlim(-0.6,0.6); gx.set_ylim(0,gmax); gx.set_xticks([]); gx.set_yticks([]); gx.spines["left"].set_visible(False)
    es=com(eps,2 if eps<0.5 else 1); gx.text(0,eps+gmax*0.03,(f"ε = {es}" if small else f"tope ε = {es}"),ha="center",fontsize=9 if small else 10.5,color=INK)
    gx.text(0,d/2,com(d),ha="center",va="center",fontsize=9.5 if small else 11,color=INK,weight="bold",rotation=90 if d>0.6 else 0)
    gx.set_xlabel((f"{com(d)} < {es}\n"+("cabe" if small else "cabe bajo el tope") if ok else f"{com(d)} > {es}\nno cabe"),fontsize=7.5 if small else 9.5,color=TEAL if ok else RED,weight="bold")
    save(fig,name,240 if small else 200); return d
for n in (5,10,20,40): epsfig(n,0.5,f"eps_{n}")
for jx,(e,n) in enumerate(((1.0,10),(0.5,20),(0.25,40))): epsfig(n,e,f"chal_{jx}",(2.9,2.7),f"Desafío: tope ε = {com(e,2 if e<0.5 else 1)}",1.2)

# ---- mapa del criterio (n=10, eps=1)
n=10; P10=np.linspace(a,b,n+1); m10,M10=LSU(P10); h10=(b-a)/n; d10=((M10-m10)*h10).sum()
fig=plt.figure(figsize=(4.9,3.6)); gs=fig.add_gridspec(1,2,width_ratios=[4.6,1],wspace=.1,left=.04,right=.97,top=.97,bottom=.14)
ax=fig.add_subplot(gs[0]); clean(ax)
ax.bar(P10[:-1],m10,h10,align="edge",color=SOFT,edgecolor=TEAL,lw=0.8); ax.bar(P10[:-1],M10-m10,h10,bottom=m10,align="edge",color=ORA,edgecolor=RED,lw=1)
ax.plot(X,g(X),color=INK,lw=2); ax.plot(P10,np.zeros_like(P10),"|",color=INK,ms=13,mew=2.2,clip_on=False)
ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=12); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
def tag(axx,num,xy,xyt,col):
    axx.annotate(str(num),xy,xyt,fontsize=11,color="white",weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle,pad=0.25",fc=col,ec=col),arrowprops=dict(arrowstyle="-",color=col,lw=1.3))
tag(ax,2,(P10[3],0.0),(1.6,0.55),INK); tag(ax,3,(3.2,0.8),(3.2,0.8),TEAL); tag(ax,4,(P10[9]+0.1,M10[9]),(4.3,3.1),RED); tag(ax,5,(P10[8]+0.2,(m10[8]+M10[8])/2),(5.3,1.6),"#C2571A")
gx=fig.add_subplot(gs[1]); clean(gx); gx.bar([0],[d10],0.6,color=ORA,edgecolor=RED); gx.axhline(1.0,color=INK,ls="--",lw=1.8); gx.set_xlim(-0.6,0.6); gx.set_ylim(0,1.5); gx.set_xticks([]); gx.set_yticks([]); gx.spines["left"].set_visible(False)
tag(gx,1,(0.0,1.0),(0,1.3),INK); tag(gx,5,(0,d10/2),(0,d10/2),"#C2571A")
save(fig,"crit_map",220)

# ---- límite en movimiento (mismos números) + cuadro final
rng=np.random.default_rng(7); pts=np.array([a,a+1.5,a+2.3,a+3.4,b])
def strip(fig,gs,S,lab):
    bx=fig.add_subplot(gs[1]); bx.set_xlim(I-0.7,I+0.7); bx.set_ylim(-1,1); bx.axis("off")
    bx.plot([I-0.65,I+0.65],[0,0],color=MUTE,lw=1.5); bx.plot([I,I],[-0.6,0.6],color=INK,lw=2); bx.text(I,-1.6,f"integral = {com(I)}",ha="center",fontsize=10.5,color=INK)
    bx.plot([S],[0],"o",color=RED,ms=10); bx.text(I-0.68,0.95,lab,ha="left",fontsize=10.5,color=RED)
for step in range(5):
    n=len(pts)-1; w=np.diff(pts); cs=pts[:-1]+w*rng.uniform(0.2,0.8,n); S=(g(cs)*w).sum(); jm=int(np.argmax(w))
    fig=plt.figure(figsize=(5.4,3.6)); gs=fig.add_gridspec(2,1,height_ratios=[5,1],hspace=.42,left=.05,right=.97,top=.97,bottom=.1)
    ax=fig.add_subplot(gs[0]); clean(ax)
    ax.bar(pts[:-1],g(cs),w,align="edge",color=YEL,edgecolor="#C98F12",lw=0.8 if n<40 else 0.3,alpha=.85); ax.bar(pts[jm],g(cs[jm]),w[jm],align="edge",color=ORA,edgecolor=RED,lw=1.6)
    ax.plot(X,g(X),color=INK,lw=2.2)
    if n<=16: ax.plot(cs,g(cs),"o",color=GOLD,ms=4)
    if n==4:
        for i in range(n): ax.text(pts[i]+w[i]/2,g(cs[i])/2+0.2,"área\n"+com(g(cs[i])*w[i]),ha="center",va="center",fontsize=10,color=INK)
    ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=12); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
    ax.text(0.55,3.2,f"$n={n}$",fontsize=18,color=INK); ax.text(5.5,3.25,r"$\|P\|$ = "+com(w.max()),fontsize=15,color=RED,ha="right"); ax.text(5.5,2.93,"ancho del tramo rojo",fontsize=9.5,color=RED,ha="right")
    dbl(ax,(pts[jm],0.22),(pts[jm+1],0.22),RED,1.2)
    strip(fig,gs,S,f"$S$ = suma de las áreas = {com(S)}"); save(fig,f"lim_{n}")
    new=[]
    for i in range(n): new+= [pts[i], pts[i]+w[i]*rng.uniform(0.35,0.65)]
    pts=np.array(new+[b])
fig=plt.figure(figsize=(5.4,3.6)); gs=fig.add_gridspec(2,1,height_ratios=[5,1],hspace=.42,left=.1,right=.97,top=.97,bottom=.1)
ax=fig.add_subplot(gs[0]); clean(ax); xs=np.linspace(a,b,300); ax.fill_between(xs,g(xs),color=YEL,alpha=.8,lw=0); ax.plot(X,g(X),color=INK,lw=2.2)
x0=1.55; ax.add_patch(Rectangle((x0,0),0.07,g(x0),fc="white",ec=RED,lw=1.3)); ax.hlines(g(x0),0.4,x0,color=RED,ls="--",lw=1)
ax.set_yticks([g(x0)]); ax.set_yticklabels(["$f(x)$"],fontsize=12,color=RED); ax.set_xticks([a,x0+0.035,b]); ax.set_xticklabels(["$a$","$dx$","$b$"],fontsize=12)
ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6); ax.text(0.55,3.2,"tiritas infinitamente finas",fontsize=14,color=INK); ax.text(5.5,3.2,r"$\|P\|\to 0$",fontsize=15,color=RED,ha="right")
ax.text(3.4,0.9,"cada tirita: alto $f(x)$, ancho $dx$\nsumadas desde $a$ hasta $b$:\n"+r"$\int_a^b f(x)\,dx$",ha="center",va="center",fontsize=11.5,color=INK)
strip(fig,gs,I,f"$S$ llegó a la integral = {com(I)}"); save(fig,"lim_inf")

# ---- volumen con eje de giro visible
fv=lambda x: 1.0+0.4*np.sin(1.1*x)+0.08*x; gv=lambda x: 0.45+0.08*np.cos(1.3*x); va,vb=0.5,4.5; th=np.linspace(0,2*np.pi,48)
def ax3():
    fig=plt.figure(figsize=(5.4,3.6)); ax=fig.add_axes([-0.1,-0.24,1.2,1.4],projection="3d"); ax.set_axis_off(); ax.computed_zorder=False
    ax.set_xlim(va-1.0,vb+0.9); ax.set_ylim(-1.75,1.75); ax.set_zlim(-1.75,1.75); ax.set_box_aspect((6.4,3.5,3.5)); ax.view_init(elev=14,azim=-68); return fig,ax
def axis_line(ax):
    GR="#8E9A97"; ds=(0,(8,3,2,3)); ox=va-1.0
    ax.plot([ox,va],[0,0],[0,0],color=INK,lw=1.5,ls=ds,zorder=5000)
    ax.plot([va,vb],[0,0],[0,0],color=GR,lw=1.5,ls=ds,zorder=5000)
    ax.plot([vb,vb+1.25],[0,0],[0,0],color=INK,lw=1.5,ls=ds,zorder=5000)
    ax.quiver(vb+1.25,0,0,1,0,0,length=0.3,color=INK,arrow_length_ratio=0.9,lw=1.5,zorder=5004); ax.text(vb+1.6,0,-0.38,"$x$",fontsize=14,color=INK,zorder=5005)
    ax.quiver(ox,0,0,0,0,1,length=1.25,color=INK,arrow_length_ratio=0.2,lw=1.5,zorder=5004); ax.text(ox-0.12,0,1.4,"$y$",fontsize=14,color=INK,zorder=5005)
    ax.quiver(ox,0,0,0,-1,0,length=1.9,color=INK,arrow_length_ratio=0.13,lw=1.5,zorder=5004); ax.text(ox-0.05,-2.3,-0.1,"$z$",fontsize=14,color=INK,zorder=5005)
    t=np.linspace(-0.3*np.pi,1.35*np.pi,60); xr=vb+0.7; r=0.5
    ax.plot(np.full_like(t,xr),r*np.cos(t),r*np.sin(t),color=RED,lw=1.8,zorder=5001)
    ax.quiver(xr,r*np.cos(t[-1]),r*np.sin(t[-1]),0,-np.sin(t[-1]),np.cos(t[-1]),length=0.22,color=RED,arrow_length_ratio=1,lw=1.8,zorder=5002)
    ax.text(vb+0.9,0,-1.3,"eje de giro",fontsize=10,color=INK,ha="center",zorder=5003)
def cyl(ax,x0,x1,R,col,z,r0=0,ec="#C98F12"):
    TH,XS=np.meshgrid(th,np.array([x0,x1])); ax.plot_surface(XS,R*np.cos(TH),R*np.sin(TH),color=col,linewidth=0,shade=True,zorder=z)
    TH,RR=np.meshgrid(th,np.array([r0,R])); ax.plot_surface(np.full_like(TH,x1),RR*np.cos(TH),RR*np.sin(TH),color=col,linewidth=0,shade=True,zorder=z+1)
    ax.plot(np.full_like(th,x1),R*np.cos(th),R*np.sin(th),color=ec,lw=0.7,zorder=z+2)
    if r0>0: ax.plot(np.full_like(th,x1),r0*np.cos(th),r0*np.sin(th),color=ec,lw=0.7,zorder=z+2)
def lab(fig,t1,t2=""): fig.text(0.04,0.92,t1,fontsize=14,color=INK); fig.text(0.04,0.83,t2,fontsize=12.5,color=RED)
V=np.pi*quad(lambda x: fv(x)**2,va,vb)[0]
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
fig,ax=ax3(); xs=np.linspace(va,vb,100)
pc=Poly3DCollection([[(x,0,0) for x in xs]+[(x,0,fv(x)) for x in xs[::-1]]],fc=YEL,ec="none",alpha=.6); pc.set_zorder(1); ax.add_collection3d(pc)
ax.plot(xs,np.zeros_like(xs),fv(xs),color=TEAL,lw=2.4,zorder=2); axis_line(ax); lab(fig,"La región bajo $y=f(x)$","gira alrededor del eje $x$"); save(fig,"vol_0")
fig,ax=ax3(); ax.plot(xs,np.zeros_like(xs),fv(xs),color=TEAL,lw=2.4,zorder=2); cyl(ax,2.3,2.7,fv(2.5),YEL,10); axis_line(ax); lab(fig,"Una rodaja: un disco","radio $f(c_i)$, grosor $\\Delta x$"); save(fig,"vol_1")
for name,n in (("vol_2",6),("vol_3",20)):
    fig,ax=ax3(); Pv=np.linspace(va,vb,n+1); cs=(Pv[:-1]+Pv[1:])/2; Vn=(np.pi*fv(cs)**2*np.diff(Pv)).sum()
    for i in range(n): cyl(ax,Pv[i],Pv[i+1],fv(cs[i]),YEL,10+i*4)
    axis_line(ax); lab(fig,f"$n={n}$ discos",f"$V\\approx$ {com(Vn)}"); save(fig,name)
fig,ax=ax3(); TH,XS=np.meshgrid(th,np.linspace(va,vb,80)); ax.plot_surface(XS,fv(XS)*np.cos(TH),fv(XS)*np.sin(TH),color=YEL,linewidth=0,shade=True,zorder=10)
TH,RR=np.meshgrid(th,np.array([0,fv(vb)])); ax.plot_surface(np.full_like(TH,vb),RR*np.cos(TH),RR*np.sin(TH),color=YEL,linewidth=0,zorder=11)
axis_line(ax); lab(fig,"Discos infinitamente finos",f"$V$ = {com(V)}"); save(fig,"vol_4")
fig,ax=ax3(); n=9; Pv=np.linspace(va,vb,n+1); cs=(Pv[:-1]+Pv[1:])/2
for i in range(n): cyl(ax,Pv[i],Pv[i+1]-0.08,fv(cs[i]),YEL,10+i*4,r0=gv(cs[i]))
Vw=np.pi*quad(lambda x: fv(x)**2-gv(x)**2,va,vb)[0]; axis_line(ax); lab(fig,"Arandelas: disco grande menos disco chico",f"$V$ = {com(Vw)}"); save(fig,"wash_1")
# región entre curvas con eje marcado
fig,ax=plt.subplots(figsize=(5.4,3.6)); clean(ax); xs=np.linspace(va,vb,200)
ax.fill_between(xs,gv(xs),fv(xs),color=YEL,alpha=.6,lw=0); ax.plot(xs,fv(xs),color=TEAL,lw=2.6); ax.plot(xs,gv(xs),color=RED,lw=2.6)
ax.add_patch(Rectangle((2.4,gv(2.5)),0.2,fv(2.5)-gv(2.5),fc=ORA,ec=RED,lw=1.3))
ax.text(4.55,fv(4.5),"$f$",color=TEAL,fontsize=15,va="center"); ax.text(4.55,gv(4.5),"$g$",color=RED,fontsize=15,va="center")
ax.annotate("esta tirita, al girar,\nforma una arandela",(2.5,1.0),(0.5,2.0),fontsize=11,color=INK,arrowprops=dict(arrowstyle="->",color=INK))
ax.axhline(0,color=INK,lw=1.6,ls=(0,(8,3,2,3))); ax.text(3.3,0.1,"eje de giro",fontsize=10.5,color=INK); ax.annotate("",(4.88,0),(4.6,0),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.5),annotation_clip=False); ax.text(4.8,0.1,"$x$",fontsize=14); ax.annotate("",(0.2,2.3),(0.2,2.0),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.5),annotation_clip=False); ax.text(0.27,2.15,"$y$",fontsize=14)
ax.set_xlim(0.2,4.9); ax.set_ylim(0,2.3); ax.set_xticks([va,vb]); ax.set_xticklabels(["$a$","$b$"],fontsize=14); ax.set_yticks([])
fig.subplots_adjust(left=.05,right=.97,top=.97,bottom=.1); save(fig,"wash_0")

# ---- fórmulas nuevas
F={"q_all":r"$\forall\,\varepsilon>0$","q_ex":r"$\exists\,P$","q_L":r"$L(f,P)$","q_U":r"$U(f,P)$","q_lt":r"$U-L<\varepsilon$"}
for kf,s in F.items():
    fig=plt.figure(figsize=(8,1.5)); fig.text(0.5,0.5,s,fontsize=20,color=INK,ha="center",va="center")
    p=f"img/f_{kf}.png"; fig.savefig(p,dpi=300,transparent=True,bbox_inches="tight",pad_inches=0.03); plt.close()
    w_,h_=Image.open(p).size; man["f"][kf]=[w_/300,h_/300]
json.dump(man,open("manifest.json","w")); print(man["ul"],d10)
