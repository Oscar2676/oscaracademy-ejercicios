import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
plt.rcParams.update({"mathtext.fontset":"stix","font.family":"DejaVu Sans","font.size":11})
INK="#1B2B28"; YEL="#F2B93B"; TEAL="#2E7D6B"; RED="#E4572E"; MUTE="#5B6E6A"; TINT="#EEF3F1"; SOFT="#7FB7A4"; ORA="#F6A45C"
def clean(ax):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    for s in ("left","bottom"): ax.spines[s].set_color(MUTE); ax.spines[s].set_linewidth(1.2)
    ax.tick_params(colors=MUTE, length=3)
g=lambda x: 1.5+0.6*np.sin(1.3*x)+0.15*x
G=lambda x: 1.5*x-(0.6/1.3)*np.cos(1.3*x)+0.075*x**2
a,b=0.8,5.2; I=G(b)-G(a)
X=np.linspace(0.3,5.7,400)
com=lambda v,d=2: (f"%.{d}f"%v).replace(".",",")
def LSU(n):
    P=np.linspace(a,b,n+1); m=[];M=[];c=[]
    for i in range(n):
        xx=np.linspace(P[i],P[i+1],400); m.append(g(xx).min()); M.append(g(xx).max()); c.append(g((P[i]+P[i+1])/2))
    h=(b-a)/n; return P,np.array(m),np.array(M),np.array(c),h
# --- m_i, M_i en un tramo
n=5; P,m,M,c,h=LSU(n); k=4
fig,ax=plt.subplots(figsize=(5.0,3.5)); clean(ax)
for p in P: ax.vlines(p,0,g(p),color="#C9D6D2",lw=1)
ax.axvspan(P[k],P[k+1],color=TINT,lw=0)
ax.plot(X,g(X),color=TEAL,lw=2.8)
ci=(P[k]+P[k+1])/2
for val,col,lab in ((m[k],TEAL,"$m_i$"),(c[k],"#B8860B","$f(c_i)$"),(M[k],RED,"$M_i$")):
    ax.hlines(val,0.3,P[k+1],color=col,ls="--",lw=1.4)
xm=P[k]; xM=P[k+1]
ax.plot([xm],[m[k]],"o",color=TEAL,ms=8); ax.plot([ci],[c[k]],"o",color="#B8860B",ms=8); ax.plot([xM],[M[k]],"o",color=RED,ms=8)
ax.set_yticks([m[k],c[k],M[k]]); ax.set_yticklabels(["$m_i$","$f(c_i)$","$M_i$"],fontsize=15)
for t,col in zip(ax.get_yticklabels(),(TEAL,"#B8860B",RED)): t.set_color(col)
ax.set_xticks([a,P[k],ci,P[k+1]]); ax.set_xticklabels(["$a$","$x_{i-1}$","$c_i$","$x_i$"],fontsize=14)
ax.vlines(ci,0,c[k],color="#B8860B",ls=":",lw=1.2)
ax.text(2.3,2.75,"$y=f(x)$",fontsize=14,color=TEAL)
ax.set_ylim(0,3.3); ax.set_xlim(0.3,5.6); fig.subplots_adjust(left=.14,right=.98,top=.97,bottom=.12)
fig.savefig("img/fig_mM.png",dpi=220,facecolor="white"); plt.close()
# --- tres paneles
L=(m*h).sum(); U=(M*h).sum(); S=(c*h).sum()
for key,hs,fc,ec,ttl,val in (("L",m,SOFT,TEAL,"Suma inferior",L),("S",c,YEL,"#B8860B","Suma de Riemann",S),("U",M,ORA,RED,"Suma superior",U)):
    fig,ax=plt.subplots(figsize=(2.9,2.3)); clean(ax)
    ax.bar(P[:-1],hs,h,align="edge",color=fc,edgecolor=ec,lw=1.2)
    ax.plot(X,g(X),color=INK,lw=2.2)
    if key=="S": ax.plot((P[:-1]+P[1:])/2,c,"o",color="#B8860B",ms=4.5)
    ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=13); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
    ax.text(0.5,3.25,f"{ttl}",fontsize=11.5,color=ec,weight="bold"); ax.text(5.5,3.25,f"${key}$ = {com(val)}",fontsize=12.5,color=INK,ha="right")
    fig.subplots_adjust(left=.05,right=.97,top=.98,bottom=.14); fig.savefig(f"img/panel_{key}.png",dpi=240,facecolor="white"); plt.close()
# --- criterio epsilon
eps={}
for n in (5,10,20,40):
    P,m,M,c,h=LSU(n); d=((M-m)*h).sum(); eps[n]=[h,(m*h).sum(),(M*h).sum(),d]
    fig,ax=plt.subplots(figsize=(5.4,3.6)); clean(ax)
    ax.bar(P[:-1],m,h,align="edge",color="#DCE9E4",edgecolor="#A9C7BC",lw=0.6)
    ax.bar(P[:-1],M-m,h,bottom=m,align="edge",color=ORA,edgecolor=RED,lw=0.9)
    ax.plot(X,g(X),color=INK,lw=2.2)
    ax.set_xticks([a,b]); ax.set_xticklabels(["$a$","$b$"],fontsize=14); ax.set_yticks([]); ax.set_ylim(0,3.6); ax.set_xlim(0.4,5.6)
    ax.text(0.55,3.2,f"$n={n}$",fontsize=20,color=INK)
    ax.text(5.5,3.2,f"$U-L$ = {com(d)}",fontsize=17,color=RED,ha="right")
    ax.annotate("",(P[0],0.3),(P[1],0.3),arrowprops=dict(arrowstyle="<->",color=INK,lw=1.1))
    ax.text(P[1]+0.1,0.22,r"$\|P\|$ = "+com(h),fontsize=12,color=INK)
    fig.subplots_adjust(left=.04,right=.98,top=.98,bottom=.1); fig.savefig(f"img/eps_{n}.png",dpi=200,facecolor="white"); plt.close()
# --- squeeze
ns=[5,10,20,40,80]; Ls=[];Us=[];Ss=[];hs=[]
for n in ns:
    P,m,M,c,h=LSU(n); Ls.append((m*h).sum()); Us.append((M*h).sum()); Ss.append((c*h).sum()); hs.append(h)
fig,ax=plt.subplots(figsize=(4.6,2.7)); clean(ax); xs=range(len(ns))
ax.fill_between(xs,Ls,Us,color=YEL,alpha=.3,lw=0)
ax.plot(xs,Us,"-o",color=RED,lw=2,ms=5); ax.plot(xs,Ls,"-o",color=TEAL,lw=2,ms=5); ax.plot(xs,Ss,"D",color="#B8860B",ms=5)
ax.axhline(I,color=INK,ls="--",lw=1.2)
ax.text(0.08,Us[0]+0.03,"$U$",color=RED,fontsize=14); ax.text(0.08,Ls[0]-0.15,"$L$",color=TEAL,fontsize=14); ax.text(0.12,Ss[0]+0.07,"$S$",color="#B8860B",fontsize=14)
ax.text(4.05,I+0.1,"Integral",ha="right",fontsize=11,color=INK)
ax.set_xticks(list(xs)); ax.set_xticklabels([com(h) for h in hs],fontsize=10.5); ax.set_xlabel(r"$\|P\|$  (ancho del tramo mayor)  $\rightarrow\ 0$",fontsize=11,color=INK)
ax.set_ylim(Ls[0]-0.3,Us[0]+0.3); ax.tick_params(axis="y",labelsize=10)
fig.tight_layout(); fig.savefig("img/fig_squeeze.png",dpi=220,facecolor="white"); plt.close()
# formulas
F={"mfM": r"$m_i\ \leq\ f(c_i)\ \leq\ M_i$","mfM_dx": r"$m_i\,\Delta x_i\ \leq\ f(c_i)\,\Delta x_i\ \leq\ M_i\,\Delta x_i$",
   "norm": r"$\|P\|=\max_i\,\Delta x_i$","sumS": r"$S=\sum_{i=1}^{n} f(c_i)\,\Delta x_i$","sumL": r"$L=\sum_{i=1}^{n} m_i\,\Delta x_i$","sumU": r"$U=\sum_{i=1}^{n} M_i\,\Delta x_i$",
   "diff": r"$U-L=\sum_{i=1}^{n}(M_i-m_i)\,\Delta x_i$"}
man=json.load(open("manifest.json"))
for k,s in F.items():
    fig=plt.figure(figsize=(8,1.5)); fig.text(0.5,0.5,s,fontsize=20,color=INK,ha="center",va="center")
    p=f"img/f_{k}.png"; fig.savefig(p,dpi=300,transparent=True,bbox_inches="tight",pad_inches=0.03); plt.close()
    w,hh=Image.open(p).size; man["f"][k]=[w/300,hh/300]
man["lsu"]=[L,S,U]; man["eps"]={str(n):v for n,v in eps.items()}; man["I"]=I
json.dump(man,open("manifest.json","w"))
print(L,S,U,I,eps)
