import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
plt.rcParams.update({"mathtext.fontset":"stix","font.family":"DejaVu Sans","font.size":11})
INK="#1B2B28"; YEL="#F2B93B"; GOLD="#B8860B"; TEAL="#2E7D6B"; RED="#E4572E"; MUTE="#5B6E6A"; TINT="#EEF3F1"; SOFT="#7FB7A4"; ORA="#F6A45C"; GRID="#C9D6D2"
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
man=json.load(open("manifest.json")); num={}
def save(fig,name,dpi=200,tr=False):
    if tr: fig.savefig(f"img/{name}.png",dpi=dpi,transparent=True)
    else: fig.savefig(f"img/{name}.png",dpi=dpi,facecolor="white")
    plt.close(fig)

# ---------- S5 overlays + zoom panels
P=np.linspace(a,b,6); k=4; m,M=LSU(P); h=P[1]-P[0]; ci=(P[k]+P[k+1])/2; ck=g(ci)
for key,lo,hi,fc,ec,lab,ly in (("m",0,m[k],SOFT,TEAL,r"$m_i\,\Delta x_i$",0.35),("c",m[k],ck,YEL,GOLD,r"$f(c_i)\,\Delta x_i$",0.8),("M",ck,M[k],ORA,RED,r"$M_i\,\Delta x_i$",1.25)):
    fig,ax=plt.subplots(figsize=(5.0,3.5)); ax.set_ylim(0,3.3); ax.set_xlim(0.3,5.6); fig.subplots_adjust(left=.14,right=.98,top=.97,bottom=.12); ax.axis("off")
    ax.add_patch(Rectangle((P[k],lo),h,hi-lo,fc=fc,ec=ec,lw=1.8,alpha=.8))
    ax.annotate("área "+lab,(P[k]+0.05,(lo+hi)/2 if key!="m" else 0.6),(1.0,ly),fontsize=13,color=ec,va="center",arrowprops=dict(arrowstyle="->",color=ec,lw=1.2))
    if key=="m":
        ax.annotate("",(P[k],0.12),(P[k+1],0.12),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.2)); ax.text(ci,0.2,r"$\Delta x_i$",ha="center",fontsize=11,color=INK)
    save(fig,"mM_rect_"+key,220,True)
for key,hv,fc,ec,sym in (("m",m[k],SOFT,TEAL,"m_i"),("c",ck,YEL,GOLD,"f(c_i)"),("M",M[k],ORA,RED,"M_i")):
    fig,ax=plt.subplots(figsize=(2.9,2.6)); clean(ax)
    ax.add_patch(Rectangle((P[k],0),h,hv,fc=fc,ec=ec,lw=1.8,alpha=.85))
    xx=np.linspace(P[k]-0.3,P[k+1]+0.3,100); ax.plot(xx,g(xx),color=INK,lw=2.4)
    ax.hlines(hv,P[k]-0.3,P[k],color=ec,ls="--",lw=1.3)
    if key=="c": ax.plot([ci],[ck],"o",color=GOLD,ms=7)
    ax.set_xlim(P[k]-0.3,P[k+1]+0.3); ax.set_ylim(0,3.3)
    ax.set_yticks([hv]); ax.set_yticklabels([f"${sym}$"],fontsize=13,color=ec)
    ax.set_xticks([P[k],P[k+1]]); ax.set_xticklabels(["$x_{i-1}$","$x_i$"],fontsize=12)
    ax.text(ci,hv/2+0.12,"altura\n"+com(hv),ha="center",va="center",fontsize=10.5,color=INK)
    ax.annotate("",(P[k],0.22),(P[k+1],0.22),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.1)); ax.text(ci,0.3,"base "+com(h),ha="center",fontsize=10,color=INK)
    ax.text(P[k]-0.25,3.0,f"área = ${sym}\\cdot\\Delta x_i$ = {com(hv*h)}",fontsize=12,color=ec,weight="bold")
    fig.subplots_adjust(left=.2,right=.97,top=.98,bottom=.13); save(fig,"zoom_"+key,240)

# ---------- S8 partición
def nline(name,pts,title,labels=None,hl=None,delta=None):
    fig,ax=plt.subplots(figsize=(9,0.9)); ax.axis("off"); ax.set_xlim(0.2,5.8); ax.set_ylim(-1.15,2.3)
    ax.plot([a,b],[0,0],color=INK,lw=3,solid_capstyle="butt")
    if hl is not None: ax.plot([pts[hl],pts[hl+1]],[0,0],color=RED,lw=7,solid_capstyle="butt")
    for i,p in enumerate(pts):
        ax.plot([p,p],[-0.3,0.45],color=TEAL,lw=2.4)
        if labels: ax.text(p,-1.05,labels[i],ha="center",fontsize=12,color=INK)
    if delta is not None:
        ax.annotate("",(pts[delta],0.75),(pts[delta+1],0.75),arrowprops=dict(arrowstyle="<->",color=GOLD,lw=1.3)); ax.text((pts[delta]+pts[delta+1])/2,0.9,r"$\Delta x_i$",ha="center",fontsize=12,color=GOLD)
    ax.text(0.2,1.6,title,fontsize=12.5,color=INK,weight="bold")
    fig.subplots_adjust(left=0,right=1,top=1,bottom=0); save(fig,name,220)
nline("part_0",[a,b],"El intervalo [a, b]: un potrero de punta a punta",["$a$","$b$"])
Pr=np.linspace(a,b,6); nline("part_1",Pr,"Partición P: clavar estacas que lo dividen en tramos",["$a=x_0$","$x_1$","$x_2$","$x_3$","$x_4$","$x_5=b$"],delta=2)
Pi=np.array([a,1.5,2.0,3.5,4.3,b]); nline("part_2",Pi,r"Los tramos pueden ser distintos.  $\|P\|$ = largo del tramo más ancho (en rojo)",["$x_0$","$x_1$","$x_2$","$x_3$","$x_4$","$x_5$"],hl=2)
Pf=np.sort(np.concatenate([Pi,[1.15,2.5,3.0,3.9,4.75]])); nline("part_3",Pf,r"Afinar la partición = agregar estacas: $\|P\|$ se achica",None,hl=int(np.argmax(np.diff(Pf))))

# ---------- S9 frames con medidor + S10 desafío
def epsfig(n,eps,name,size=(5.4,3.6),head=None,gmax=2.0):
    P=np.linspace(a,b,n+1); m,M=LSU(P); h=(b-a)/n; d=((M-m)*h).sum(); ok=d<eps
    fig=plt.figure(figsize=size); gs=fig.add_gridspec(1,2,width_ratios=[5.2,1],wspace=.08,left=.04,right=.97,top=.8 if head else .97,bottom=.11)
    ax=fig.add_subplot(gs[0]); clean(ax)
    ax.bar(P[:-1],m,h,align="edge",color="#DCE9E4",edgecolor="#A9C7BC",lw=0.5)
    ax.bar(P[:-1],M-m,h,bottom=m,align="edge",color=ORA,edgecolor=RED,lw=0.8)
    ax.plot(X,g(X),color=INK,lw=2); ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=12); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
    if head is None:
        ax.text(0.55,3.2,f"$n={n}$",fontsize=19,color=INK); ax.text(5.5,3.2,f"$U-L$ = {com(d)}",fontsize=15,color=RED,ha="right")
        ax.annotate("",(P[0],0.3),(P[1],0.3),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.1)); ax.text(P[1]+0.1,0.22,r"$\|P\|$ = "+com(h),fontsize=11.5,color=INK)
    else:
        fig.text(0.04,0.93,head[0],fontsize=12.5,weight="bold",color=INK); fig.text(0.04,0.84,f"Respuesta: {n} tramos, U − L = {com(d)}",fontsize=10.5,color=TEAL if ok else RED)
    gx=fig.add_subplot(gs[1]); clean(gx); gx.bar([0],[d],0.6,color=ORA,edgecolor=RED); gx.axhline(eps,color=INK,ls="--",lw=1.6)
    gx.set_xlim(-0.6,0.6); gx.set_ylim(0,gmax); gx.set_xticks([]); gx.set_yticks([]); gx.spines["left"].set_visible(False)
    gx.text(0,eps+gmax*0.03,r"$\varepsilon$ = "+com(eps,2 if eps<0.5 else 1),ha="center",fontsize=10.5 if head else 12,color=INK)
    gx.set_xlabel("cabe" if ok else "no cabe",fontsize=11,color=TEAL if ok else RED,weight="bold")
    save(fig,name,200 if head is None else 240); return d,h
for n in (5,10,20,40): epsfig(n,0.5,f"eps_{n}")
ch=[]
for j,(e,n) in enumerate(((1.0,10),(0.5,20),(0.25,40))):
    d,h=epsfig(n,e,f"chal_{j}",(2.9,2.7),(f"Desafío: ε = {com(e,2 if e<0.5 else 1)}",None),1.2); ch.append([e,n,d])

# ---------- S13 límite en movimiento
rng=np.random.default_rng(7); pts=np.array([a,a+1.5,a+2.3,a+3.4,b]); lim=[]
for step in range(5):
    n=len(pts)-1; w=np.diff(pts); cs=pts[:-1]+w*rng.uniform(0.2,0.8,n); S=(g(cs)*w).sum(); j=int(np.argmax(w)); lim.append([n,w.max(),S,abs(S-I)])
    fig=plt.figure(figsize=(5.4,3.6)); gs=fig.add_gridspec(2,1,height_ratios=[5,1],hspace=.38,left=.05,right=.97,top=.97,bottom=.1)
    ax=fig.add_subplot(gs[0]); clean(ax)
    cols=[RED if i==j else YEL for i in range(n)]
    ax.bar(pts[:-1],g(cs),w,align="edge",color=YEL,edgecolor="#C98F12",lw=0.8 if n<40 else 0.3,alpha=.85)
    ax.bar(pts[j],g(cs[j]),w[j],align="edge",color=ORA,edgecolor=RED,lw=1.6)
    ax.plot(X,g(X),color=INK,lw=2.2); 
    if n<=16: ax.plot(cs,g(cs),"o",color=GOLD,ms=4)
    ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=12); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
    ax.text(0.55,3.2,f"$n={n}$",fontsize=18,color=INK); ax.text(5.5,3.2,r"$\|P\|$ = "+com(w.max()),fontsize=15,color=RED,ha="right")
    ax.annotate("",(pts[j],0.25),(pts[j+1],0.25),arrowprops=dict(arrowstyle="<->",color=RED,lw=1.2))
    bx=fig.add_subplot(gs[1]); bx.set_xlim(I-0.7,I+0.7); bx.set_ylim(-1,1); bx.axis("off")
    bx.plot([I-0.65,I+0.65],[0,0],color=MUTE,lw=1.5); bx.plot([I,I],[-0.6,0.6],color=INK,lw=2); bx.text(I,-1.6,f"integral = {com(I)}",ha="center",fontsize=10.5,color=INK)
    bx.plot([S],[0],"o",color=RED,ms=10); bx.text(S,0.75,f"$S$ = {com(S)}",ha="center",fontsize=11.5,color=RED)
    save(fig,f"lim_{n}")
    new=[]
    for i in range(n): new+= [pts[i], pts[i]+w[i]*rng.uniform(0.35,0.65)]
    pts=np.array(new+[b])

# ---------- S15 Dirichlet
for n in (4,8,16):
    fig,ax=plt.subplots(figsize=(4.9,3.5)); clean(ax); Pd=np.linspace(0,1,n+1)
    ax.bar(Pd[:-1],1,1/n,align="edge",color=ORA,edgecolor=RED,lw=1,alpha=.45)
    xr=np.linspace(0.005,0.995,90); ax.plot(xr,np.ones_like(xr),".",color=TEAL,ms=5); ax.plot(xr+0.004,np.zeros_like(xr),".",color=RED,ms=5,clip_on=False)
    ax.set_xlim(0,1.02); ax.set_ylim(-0.02,1.55); ax.set_yticks([0,1]); ax.set_xticks([0,1])
    ax.text(0.02,1.38,f"$n={n}$",fontsize=18,color=INK); ax.text(1.0,1.38,"$U-L$ = 1",fontsize=16,color=RED,ha="right")
    ax.text(0.5,1.08,"racionales: altura 1  →  $M_i=1$",ha="center",fontsize=10.5,color=TEAL); ax.text(0.5,0.1,"irracionales: altura 0  →  $m_i=0$",ha="center",fontsize=10.5,color=RED)
    fig.subplots_adjust(left=.08,right=.97,top=.97,bottom=.1); save(fig,f"dir_{n}")

# ---------- Ejemplo paso 1, 2, 3, 4
for n in (2,4,8):
    fig,ax=plt.subplots(figsize=(5.4,3.6)); clean(ax); Pn=np.linspace(0,2,n+1); x=np.linspace(0,2.08,200)
    ax.plot(x,x**2,color=TEAL,lw=2.6); ax.vlines(Pn,0,Pn**2,color=GOLD,lw=1.6); ax.plot(Pn,np.zeros_like(Pn),"|",color=GOLD,ms=16,mew=2.5,clip_on=False)
    ax.set_xlim(0,2.15); ax.set_ylim(0,4.4); ax.set_xticks(Pn); ax.set_xticklabels([com(p,2).rstrip("0").rstrip(",") or "0" for p in Pn],fontsize=11 if n<8 else 9.5); ax.set_yticks([])
    ax.text(0.1,3.8,f"$n={n}$ tramos",fontsize=18,color=INK); ax.text(0.1,3.2,rf"$\Delta x=\frac{{2}}{{{n}}}$ = {com(2/n,2).rstrip('0').rstrip(',')}",fontsize=17,color=RED)
    ax.annotate("",(Pn[0],0.3),(Pn[1],0.3),arrowprops=dict(arrowstyle="<->",color=RED,lw=1.3)); ax.text(Pn[1]/2,0.42,r"$\Delta x$",ha="center",fontsize=12,color=RED)
    fig.subplots_adjust(left=.05,right=.98,top=.97,bottom=.1); save(fig,f"p1_{n}")
fig,ax=plt.subplots(figsize=(4.6,3.5)); clean(ax); Pn=np.linspace(0,2,5); x=np.linspace(0,2.05,200)
ax.bar(Pn[:-1],Pn[1:]**2,0.5,align="edge",color=YEL,edgecolor="#C98F12",lw=1.2,alpha=.85); ax.plot(x,x**2,color=TEAL,lw=2.6)
for p in Pn[1:]: ax.text(p-0.25,p**2+0.12,com(p**2).rstrip("0").rstrip(","),ha="center",fontsize=11.5,color=INK,weight="bold")
ax.set_xticks(Pn); ax.set_xticklabels(["0","0,5","1","1,5","2"]); ax.set_yticks([]); ax.set_xlim(0,2.1); ax.set_ylim(0,5.2)
ax.text(0.05,4.7,"$n=4$:  base 0,5 y alturas $x_i^{\\,2}$",fontsize=12.5,color=INK)
ax.text(0.05,4.05,"$S_4$ = 0,5·(0,25 + 1 + 2,25 + 4) = 3,75",fontsize=11,color=RED)
fig.subplots_adjust(left=.05,right=.98,top=.97,bottom=.1); save(fig,"p2",220)
fig,ax=plt.subplots(figsize=(4.6,2.2)); ax.axis("off"); x0=0; tot=0
for kk in range(1,5):
    for i in range(kk):
        for j in range(kk): ax.add_patch(Rectangle((x0+i,j),1,1,fc=YEL,ec="#C98F12",lw=1))
    tot+=kk*kk; cx=x0+kk/2
    ax.text(cx,-0.8,f"${kk}^2$ = {kk*kk}",ha="center",fontsize=12,color=INK)
    ax.text(cx,-1.9,f"suma: {tot}",ha="center",fontsize=12,color=RED,weight="bold")
    ax.text(cx,-3.0,f"$\\frac{{{kk}\\cdot{kk+1}\\cdot{2*kk+1}}}{{6}}$ = {tot}",ha="center",fontsize=12.5,color=TEAL)
    x0+=kk+2.6
ax.set_xlim(-1.8,x0-1.6); ax.set_ylim(-3.7,4.3); fig.subplots_adjust(left=0,right=1,top=1,bottom=0); save(fig,"squares",220)
fig,ax=plt.subplots(figsize=(4.6,3.5)); clean(ax); nn=np.arange(1,41); Sn=4/3*(1+1/nn)*(2+1/nn)
ax.plot(nn,Sn,"o",color=GOLD,ms=4.5); ax.axhline(8/3,color=RED,ls="--",lw=1.5); ax.text(40,8/3-0.5,"8/3 ≈ 2,667",ha="right",color=RED,fontsize=12)
ax.set_xlabel("$n$ (cantidad de rectángulos)",fontsize=11,color=INK); ax.set_ylabel("$S_n$",fontsize=13,color=INK); ax.set_ylim(2,8.3)
ax.annotate("$S_1$ = 8",(1,8),(6,7.6),fontsize=11,color=INK,arrowprops=dict(arrowstyle="-",color=MUTE)); ax.annotate("$S_4$ = 3,75",(4,3.75),(9,4.8),fontsize=11,color=INK,arrowprops=dict(arrowstyle="-",color=MUTE))
fig.tight_layout(); save(fig,"p4",220)

# ---------- Lebesgue
for key in "RL":
    fig,ax=plt.subplots(figsize=(4.4,2.5)); clean(ax); ax.set_xlim(0.4,5.6); ax.set_ylim(0,3.3); ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=12); ax.set_yticks([])
    if key=="R":
        Pp=np.linspace(a,b,9); mm,_=LSU(Pp); ax.bar(Pp[:-1],mm,np.diff(Pp),align="edge",color=SOFT,edgecolor=TEAL,lw=1.1)
        ax.plot(Pp,np.zeros_like(Pp),"|",color=TEAL,ms=14,mew=2.5,clip_on=False); ax.text(0.5,3.0,"Riemann: cortar el eje $x$",fontsize=12.5,weight="bold",color=TEAL)
    else:
        lv=np.linspace(0,2.5,9); xs=np.linspace(a,b,600)
        for j in range(len(lv)-1): ax.fill_between(xs,lv[j],lv[j+1],where=g(xs)>=lv[j+1],color=YEL,edgecolor="#C98F12",lw=0.9)
        ax.plot(np.full_like(lv,0.4),lv,"_",color=GOLD,ms=14,mew=2.5,clip_on=False); ax.text(0.5,3.0,"Lebesgue: cortar el eje $y$",fontsize=12.5,weight="bold",color=GOLD)
    ax.plot(X,g(X),color=INK,lw=2.2); fig.subplots_adjust(left=.05,right=.97,top=.97,bottom=.13); save(fig,"leb_"+key,220)

# ---------- Volumen (3D)
fv=lambda x: 1.0+0.4*np.sin(1.1*x)+0.08*x; gv=lambda x: 0.45+0.08*np.cos(1.3*x); va,vb=0.5,4.5
th=np.linspace(0,2*np.pi,48)
def ax3():
    fig=plt.figure(figsize=(5.4,3.6)); ax=fig.add_axes([-0.12,-0.22,1.24,1.4],projection="3d"); ax.set_axis_off()
    ax.set_xlim(va-0.2,vb+0.2); ax.set_ylim(-1.7,1.7); ax.set_zlim(-1.7,1.7); ax.set_box_aspect((4.4,3.4,3.4)); ax.view_init(elev=16,azim=-62)
    ax.plot([va-0.6,vb+0.7],[0,0],[0,0],color=MUTE,lw=1.2); return fig,ax
def cyl(ax,x0,x1,R,col,r0=0,alpha=1,ec="#C98F12"):
    TH,XS=np.meshgrid(th,np.array([x0,x1])); ax.plot_surface(XS,R*np.cos(TH),R*np.sin(TH),color=col,alpha=alpha,linewidth=0,shade=True)
    for xc in (x0,x1):
        TH,RR=np.meshgrid(th,np.array([r0,R])); ax.plot_surface(np.full_like(TH,xc),RR*np.cos(TH),RR*np.sin(TH),color=col,alpha=alpha,linewidth=0,shade=True)
        ax.plot(np.full_like(th,xc),R*np.cos(th),R*np.sin(th),color=ec,lw=0.7)
        if r0>0: ax.plot(np.full_like(th,xc),r0*np.cos(th),r0*np.sin(th),color=ec,lw=0.7)
def profile(ax,f=fv,col=TEAL):
    xs=np.linspace(va,vb,100); ax.plot(xs,np.zeros_like(xs),f(xs),color=col,lw=2.4)
from scipy.integrate import quad
V=np.pi*quad(lambda x: fv(x)**2,va,vb)[0]; vols={}
def lab(fig,t1,t2=""): fig.text(0.04,0.9,t1,fontsize=15,color=INK); fig.text(0.04,0.8,t2,fontsize=12.5,color=RED)
fig,ax=ax3(); xs=np.linspace(va,vb,100)
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
ax.add_collection3d(Poly3DCollection([[(x,0,0) for x in xs]+[(x,0,fv(x)) for x in xs[::-1]]],fc=YEL,ec="none",alpha=.6)); profile(ax)
fig.text(0.04,0.92,"La región bajo $y=f(x)$ gira alrededor del eje $x$",fontsize=12.5,color=INK); save(fig,"vol_0")
fig,ax=ax3(); profile(ax); cyl(ax,2.3,2.7,fv(2.5),YEL); lab(fig,"Una rodaja: un disco","radio $f(c_i)$, grosor $\\Delta x$"); save(fig,"vol_1")
for name,n in (("vol_2",6),("vol_3",20)):
    fig,ax=ax3(); Pv=np.linspace(va,vb,n+1); cs=(Pv[:-1]+Pv[1:])/2; Vn=(np.pi*fv(cs)**2*np.diff(Pv)).sum(); vols[n]=Vn
    for i in range(n): cyl(ax,Pv[i],Pv[i+1],fv(cs[i]),YEL)
    lab(fig,f"$n={n}$ discos",f"$V\\approx$ {com(Vn)}"); save(fig,name)
fig,ax=ax3(); TH,XS=np.meshgrid(th,np.linspace(va,vb,80)); ax.plot_surface(XS,fv(XS)*np.cos(TH),fv(XS)*np.sin(TH),color=YEL,linewidth=0,shade=True)
TH,RR=np.meshgrid(th,np.array([0,fv(vb)])); ax.plot_surface(np.full_like(TH,vb),RR*np.cos(TH),RR*np.sin(TH),color=YEL,linewidth=0)
lab(fig,"Discos infinitamente finos",f"$V$ = {com(V)}"); save(fig,"vol_4")
# arandelas
fig,ax=plt.subplots(figsize=(5.4,3.6)); clean(ax); xs=np.linspace(va,vb,200)
ax.fill_between(xs,gv(xs),fv(xs),color=YEL,alpha=.6,lw=0); ax.plot(xs,fv(xs),color=TEAL,lw=2.6); ax.plot(xs,gv(xs),color=RED,lw=2.6)
ax.add_patch(Rectangle((2.4,gv(2.5)),0.2,fv(2.5)-gv(2.5),fc=ORA,ec=RED,lw=1.3))
ax.text(4.55,fv(4.5),"$f$",color=TEAL,fontsize=15,va="center"); ax.text(4.55,gv(4.5),"$g$",color=RED,fontsize=15,va="center")
ax.annotate("esta tirita, al girar,\nforma una arandela",(2.5,1.0),(0.6,1.95),fontsize=11,color=INK,arrowprops=dict(arrowstyle="->",color=INK))
ax.set_xlim(0.2,4.9); ax.set_ylim(0,2.3); ax.set_xticks([va,vb]); ax.set_xticklabels(["$a$","$b$"],fontsize=14); ax.set_yticks([])
fig.subplots_adjust(left=.05,right=.97,top=.97,bottom=.1); save(fig,"wash_0")
fig,ax=ax3(); n=9; Pv=np.linspace(va,vb,n+1); cs=(Pv[:-1]+Pv[1:])/2
for i in range(n): cyl(ax,Pv[i],Pv[i+1]-0.08,fv(cs[i]),YEL,r0=gv(cs[i]))
Vw=np.pi*quad(lambda x: fv(x)**2-gv(x)**2,va,vb)[0]
lab(fig,"Arandelas: disco grande menos disco chico",f"$V$ = {com(Vw)}"); save(fig,"wash_1")

# ---------- Trabajo
Ff=lambda x: 1.3+0.8*np.sin(0.9*x-0.3)+0.12*x; wa,wb=0.5,5.0; W=quad(Ff,wa,wb)[0]; xs=np.linspace(wa,wb,200)
def wax(t1,t2):
    fig,ax=plt.subplots(figsize=(5.4,3.6)); clean(ax); ax.set_xlim(0,5.5); ax.set_ylim(0,3.4); ax.set_xticks([wa,wb]); ax.set_xticklabels(["$a$","$b$"],fontsize=14); ax.set_yticks([])
    ax.set_xlabel("posición $x$",fontsize=11,color=INK); ax.set_ylabel("fuerza $F$",fontsize=11,color=INK); ax.text(0.15,3.1,t1,fontsize=14,color=INK); ax.text(0.15,2.7,t2,fontsize=12.5,color=RED)
    fig.subplots_adjust(left=.07,right=.97,top=.97,bottom=.14); return fig,ax
fig,ax=wax("Fuerza constante","$W=F\\cdot d$  (un rectángulo)"); ax.add_patch(Rectangle((wa,0),wb-wa,1.8,fc=YEL,ec="#C98F12",alpha=.8)); ax.hlines(1.8,0,5.4,color=TEAL,lw=2.6)
ax.annotate("",(wa,0.25),(wb,0.25),arrowprops=dict(arrowstyle="<->",color=INK)); ax.text(2.75,0.35,"distancia $d$",ha="center",fontsize=11); ax.text(2.75,1.05,"área = $F\\cdot d$",ha="center",fontsize=13); save(fig,"work_0")
for name,n in (("work_1",4),("work_2",16)):
    Pw=np.linspace(wa,wb,n+1); cs=(Pw[:-1]+Pw[1:])/2; Wn=(Ff(cs)*np.diff(Pw)).sum()
    fig,ax=wax(f"Fuerza variable, $n={n}$ tramitos",f"$W\\approx$ {com(Wn)}"); ax.bar(Pw[:-1],Ff(cs),np.diff(Pw),align="edge",color=YEL,edgecolor="#C98F12",lw=1,alpha=.85); ax.plot(np.linspace(0.2,5.3,200),Ff(np.linspace(0.2,5.3,200)),color=TEAL,lw=2.6); save(fig,name)
fig,ax=wax("Tramitos infinitamente finos",f"$W$ = área bajo la curva = {com(W)}"); ax.fill_between(xs,Ff(xs),color=YEL,alpha=.8,lw=0); ax.plot(np.linspace(0.2,5.3,200),Ff(np.linspace(0.2,5.3,200)),color=TEAL,lw=2.6); save(fig,"work_3")

# ---------- Valor medio
fb=I/(b-a); xs=np.linspace(a,b,400)
def max_(t1,t2=""):
    fig,ax=plt.subplots(figsize=(5.4,3.6)); clean(ax); ax.set_xlim(0.4,5.6); ax.set_ylim(0,3.4); ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=14); ax.set_yticks([])
    ax.text(0.5,3.1,t1,fontsize=14,color=INK); ax.text(0.5,2.72,t2,fontsize=12.5,color=RED); fig.subplots_adjust(left=.09,right=.97,top=.97,bottom=.1); return fig,ax
fig,ax=max_("El terreno bajo la curva",f"área = {com(I)}"); ax.fill_between(xs,g(xs),color=YEL,alpha=.75,lw=0); ax.plot(X,g(X),color=INK,lw=2.2); save(fig,"mean_0")
fig,ax=max_("Emparejar: los cerros rellenan las hondonadas"); ax.fill_between(xs,np.minimum(g(xs),fb),color=YEL,alpha=.75,lw=0)
ax.fill_between(xs,fb,g(xs),where=g(xs)>fb,color=RED,alpha=.7,lw=0); ax.fill_between(xs,g(xs),fb,where=g(xs)<fb,facecolor="white",edgecolor=TEAL,hatch="///",lw=0.8)
ax.hlines(fb,a,b,color=TEAL,ls="--",lw=2); ax.plot(X,g(X),color=INK,lw=2.2); ax.set_yticks([fb]); ax.set_yticklabels([r"$\bar f$"],fontsize=15,color=TEAL); save(fig,"mean_1")
fig,ax=max_("Terreno parejo: misma área",f"altura $\\bar f$ = {com(I)} / {com(b-a,1)} = {com(fb)}"); ax.add_patch(Rectangle((a,0),b-a,fb,fc=SOFT,ec=TEAL,lw=1.8,alpha=.85)); ax.plot(X,g(X),color=INK,lw=1.4,ls=":")
ax.set_yticks([fb]); ax.set_yticklabels([r"$\bar f$"],fontsize=15,color=TEAL); save(fig,"mean_2")

# ---------- fórmulas
F={"c_dx":r"$\Delta x_i$","c_f":r"$f(c_i)$","c_prod":r"$f(c_i)\,\Delta x_i$","c_sum":r"$\sum_{i=1}^{n}$","c_lim":r"$\lim_{\|P\|\to 0}$","c_int":r"$\int_a^b f(x)\,dx$",
"s2a":r"$f(x_i)\,\Delta x=\left(\frac{2i}{n}\right)^{2}\cdot\frac{2}{n}$","s2b":r"$=\frac{4i^2}{n^2}\cdot\frac{2}{n}=\frac{8}{n^3}\,i^2$","s2c":r"$S_n=\sum_{i=1}^{n}\frac{8}{n^3}\,i^2=\frac{8}{n^3}\sum_{i=1}^{n}i^2$",
"sq":r"$1^2+2^2+\cdots+n^2=\frac{n(n+1)(2n+1)}{6}$","ind":r"$\frac{n(n+1)(2n+1)}{6}+(n+1)^2=\frac{(n+1)(n+2)(2n+3)}{6}$",
"s3a":r"$S_n=\frac{8}{n^3}\cdot\frac{n(n+1)(2n+1)}{6}$","s3b":r"$=\frac{4}{3}\cdot\frac{n}{n}\cdot\frac{n+1}{n}\cdot\frac{2n+1}{n}$","s3c":r"$=\frac{4}{3}\left(1+\frac{1}{n}\right)\left(2+\frac{1}{n}\right)$",
"l1":r"$\frac{1}{n}\ \to\ 0$","l2":r"$S_n\ \to\ \frac{4}{3}(1+0)(2+0)=\frac{8}{3}$",
"v_disk":r"$\pi\,f(c_i)^2\,\Delta x$","v_sum":r"$V\approx\sum_{i=1}^{n}\pi\,f(c_i)^2\,\Delta x$","v_wash":r"$V=\pi\int_a^b\left(f(x)^2-g(x)^2\right)dx$",
"w_const":r"$W=F\cdot d$","w_sum":r"$W\approx\sum_{i=1}^{n}F(c_i)\,\Delta x$","mean_eq":r"$\bar f\cdot(b-a)=\int_a^b f(x)\,dx$"}
for kf,s in F.items():
    for suf,col in (("",INK),("_w","#FFFFFF")):
        if suf and kf!="l2": continue
        fig=plt.figure(figsize=(8,1.5)); fig.text(0.5,0.5,s,fontsize=20,color=col,ha="center",va="center")
        p=f"img/f_{kf}{suf}.png"; fig.savefig(p,dpi=300,transparent=True,bbox_inches="tight",pad_inches=0.03); plt.close()
        w_,h_=Image.open(p).size; man["f"][kf+suf]=[w_/300,h_/300]
man["lim"]=lim; man["chal"]=ch; man["I"]=I
json.dump(man,open("manifest.json","w")); print(lim, ch, vols, V, Vw, W, fb)
