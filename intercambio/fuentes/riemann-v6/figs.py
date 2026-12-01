import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
plt.rcParams.update({"mathtext.fontset":"stix","font.family":"DejaVu Sans","font.size":11})
INK="#1B2B28"; BOARD="#1F3B36"; YEL="#F2B93B"; TEAL="#2E7D6B"; RED="#E4572E"; MUTE="#5B6E6A"; TINT="#EEF3F1"; SOFT="#7FB7A4"
def clean(ax):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    for s in ("left","bottom"): ax.spines[s].set_color(MUTE); ax.spines[s].set_linewidth(1.2)
    ax.tick_params(colors=MUTE, length=3)
g=lambda x: 1.5+0.6*np.sin(1.3*x)+0.15*x
a,b=0.8,5.2
X=np.linspace(0.3,5.7,400)

# 1 area
fig,ax=plt.subplots(figsize=(4.4,3.4)); clean(ax)
xs=np.linspace(a,b,200); ax.fill_between(xs,g(xs),color=YEL,alpha=.55,lw=0)
ax.plot(X,g(X),color=TEAL,lw=2.6)
ax.vlines([a,b],0,[g(a),g(b)],color=MUTE,ls="--",lw=1)
ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=15); ax.set_yticks([])
ax.text(3,0.9,"¿Área?",ha="center",fontsize=17,color=INK,weight="bold")
ax.text(4.55,2.75,"$y=f(x)$",fontsize=15,color=TEAL)
ax.set_ylim(0,3.2); ax.set_xlim(0.3,5.7); fig.tight_layout(); fig.savefig("img/fig_area.png",dpi=220); plt.close()

# 2 partition
fig,ax=plt.subplots(figsize=(4.6,3.5)); clean(ax)
P=np.linspace(a,b,6); k=2
for i in range(5):
    c=(P[i]+P[i+1])/2; hl=i==k
    ax.bar(P[i],g(c),P[i+1]-P[i],align="edge",color=YEL if hl else TINT,edgecolor=RED if hl else SOFT,lw=1.8 if hl else 1.1,alpha=.9)
ax.plot(X,g(X),color=TEAL,lw=2.6)
c=(P[k]+P[k+1])/2; ax.plot([c],[g(c)],"o",color=RED,ms=6)
ax.annotate("$f(c_i)$",(c,g(c)),(c-0.25,g(c)+0.75),fontsize=15,color=RED,arrowprops=dict(arrowstyle="-",color=RED,lw=1))
ax.set_xticks([a,P[k],P[k+1],b]); ax.set_xticklabels(["$a$","$x_{i-1}$","$x_i$","$b$"],fontsize=14)
ax.set_yticks([]); ax.set_ylim(0,3.2); ax.set_xlim(0.3,5.7)
ax.annotate("",(P[k],0.35),(P[k+1],0.35),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.2))
ax.text(c,0.5,r"$\Delta x_i$",ha="center",fontsize=12,color=INK)
fig.tight_layout(); fig.savefig("img/fig_partition.png",dpi=220); plt.close()

# 3 riemann frames  f=x^2 on [0,2], right endpoints
sums={}
for n in (4,8,16,32,64):
    fig,ax=plt.subplots(figsize=(5.4,3.6)); clean(ax)
    P=np.linspace(0,2,n+1); h=2/n; S=sum((P[1:])**2)*h; sums[n]=S
    ax.bar(P[:-1],P[1:]**2,h,align="edge",color=YEL,edgecolor="#C98F12",lw=0.9 if n<64 else 0.3,alpha=.85)
    x=np.linspace(0,2.08,200); ax.plot(x,x**2,color=TEAL,lw=2.8)
    ax.set_xlim(0,2.15); ax.set_ylim(0,4.4); ax.set_xticks([0,1,2]); ax.set_yticks([0,2,4])
    ax.text(0.12,3.75,f"$n = {n}$",fontsize=22,color=INK)
    ax.text(0.12,3.15,("$S_n \\approx %.3f$"%S).replace(".","{,}"),fontsize=17,color=RED)
    ax.text(1.45,3.3,"$f(x)=x^2$",fontsize=14,color=TEAL,ha="right")
    fig.subplots_adjust(left=.08,right=.98,top=.97,bottom=.1); fig.savefig(f"img/riemann_{n}.png",dpi=200,facecolor="white"); plt.close()

# 4 darboux
fig,ax=plt.subplots(figsize=(4.6,3.5)); clean(ax)
P=np.linspace(a,b,7)
for i in range(6):
    xx=np.linspace(P[i],P[i+1],100); m,M=g(xx).min(),g(xx).max(); w=P[i+1]-P[i]
    ax.bar(P[i],M,w,align="edge",color="#FBE3A6",edgecolor=RED,lw=1.2)
    ax.bar(P[i],m,w,align="edge",color=SOFT,edgecolor=TEAL,lw=1.2)
ax.plot(X,g(X),color=INK,lw=2.4)
ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=15); ax.set_yticks([]); ax.set_ylim(0,3.2); ax.set_xlim(0.3,5.7)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(fc=SOFT,ec=TEAL,label="Suma inferior $L$"),Patch(fc="#FBE3A6",ec=RED,label="Exceso de la superior $U$")],loc="lower center",frameon=False,fontsize=10.5,ncol=2,bbox_to_anchor=(0.5,1.0),columnspacing=1.2)
fig.tight_layout(); fig.savefig("img/fig_darboux.png",dpi=220); plt.close()

# 5 FTC base + overlay
f=lambda t: 1.3+0.7*np.sin(1.1*t+0.4)+0.1*t
def base(overlay):
    fig,ax=plt.subplots(figsize=(5.0,3.5)); 
    ax.set_xlim(0,6); ax.set_ylim(0,3.1)
    fig.subplots_adjust(left=.06,right=.98,top=.97,bottom=.12)
    A,B=0.8,5.0
    if overlay:
        ax.axis("off"); xs=np.linspace(A,B,300)
        ax.fill_between(xs,f(xs),color=YEL,alpha=.6,lw=0)
        ax.vlines([B],0,[f(B)],color=RED,lw=2)
        ax.text(2.9,0.7,r"$F(x)=\int_a^x f(t)\,dt$",ha="center",fontsize=15,color=INK)
        fig.savefig("img/ftc_area.png",dpi=200,transparent=True)
    else:
        clean(ax); T=np.linspace(0.2,5.8,300); ax.plot(T,f(T),color=TEAL,lw=2.8)
        ax.vlines([A],0,[f(A)],color=MUTE,ls="--",lw=1)
        ax.set_xticks([A,B]); ax.set_xticklabels(["$a$","$x$"],fontsize=15); ax.set_yticks([])
        ax.text(5.3,2.35,"$y=f(t)$",fontsize=14,color=TEAL,ha="center")
        fig.savefig("img/ftc_base.png",dpi=200,facecolor="white")
    plt.close()
base(False); base(True)

# formulas
F={
"riemann_sum": r"$S(f,P)=\sum_{i=1}^{n} f(c_i)\,\Delta x_i$",
"lower": r"$L(f,P)=\sum_{i=1}^{n} m_i\,\Delta x_i$",
"upper": r"$U(f,P)=\sum_{i=1}^{n} M_i\,\Delta x_i$",
"sandwich": r"$L(f,P)\ \leq\ S(f,P)\ \leq\ U(f,P)$",
"criterion": r"$\forall\,\varepsilon>0\ \ \exists\,P:\ \ U(f,P)-L(f,P)<\varepsilon$",
"definition": r"$\int_a^b f(x)\,dx\ =\ \lim_{\|P\|\to 0}\ \sum_{i=1}^{n} f(c_i)\,\Delta x_i$",
"ex1": r"$\Delta x=\frac{2}{n},\quad x_i=\frac{2i}{n}$",
"ex2": r"$S_n=\sum_{i=1}^{n}\left(\frac{2i}{n}\right)^{2}\frac{2}{n}=\frac{8}{n^3}\sum_{i=1}^{n} i^2$",
"ex3": r"$S_n=\frac{4}{3}\left(1+\frac{1}{n}\right)\left(2+\frac{1}{n}\right)$",
"ex4": r"$\lim_{n\to\infty} S_n=\frac{8}{3}$",
"exint": r"$\int_0^2 x^2\,dx$",
"p_lin": r"$\int_a^b(\alpha f+\beta g)=\alpha\int_a^b f+\beta\int_a^b g$",
"p_add": r"$\int_a^b f=\int_a^c f+\int_c^b f$",
"p_mon": r"$f\leq g\ \Rightarrow\ \int_a^b f\leq\int_a^b g$",
"p_abs": r"$\left|\int_a^b f\,\right|\leq\int_a^b |f|$",
"ftc1": r"$F(x)=\int_a^x f(t)\,dt\ \ \Rightarrow\ \ F'(x)=f(x)$",
"ftc2": r"$\int_a^b f(x)\,dx=F(b)-F(a)$",
"a_vol": r"$V=\pi\int_a^b f(x)^2\,dx$",
"a_work": r"$W=\int_a^b F(x)\,dx$",
"a_mean": r"$\bar f=\frac{1}{b-a}\int_a^b f(x)\,dx$",
}
man={}
for k,s in F.items():
    for suffix,col in (("",INK),("_w","#FFFFFF")):
        if suffix and k not in ("definition","exint"): continue
        fig=plt.figure(figsize=(8,1.5)); fig.text(0.5,0.5,s,fontsize=20,color=col,ha="center",va="center")
        p=f"img/f_{k}{suffix}.png"; fig.savefig(p,dpi=300,transparent=True,bbox_inches="tight",pad_inches=0.03); plt.close()
        w,h=Image.open(p).size; man[k+suffix]=[w/300,h/300]
json.dump({"f":man,"sums":sums},open("manifest.json","w"))
print(sums)
