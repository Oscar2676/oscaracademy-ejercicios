"""Riemann v6: Python3,SymPy,NumPy,mpmath. Fuentes originales solo para datos
ocultos de las figuras; no se ejecutan sus generadores ni se modifican.
"""
import sympy as s,json,math,numpy as np,mpmath as mp
from pathlib import Path
mp.mp.dps=40
R=s.Rational;n=s.symbols('n',positive=True,integer=True);i=s.symbols('i',integer=True);x=s.symbols('x',real=True)
rows=[]
def ck(l,desc,v,w,tipo='cuenta'):
 v,w=s.sympify(v),s.sympify(w);rows.append(dict(lamina=l,cuenta=desc,obtenido=str(v),esperado=str(w),coincide=bool(v==w or s.simplify(v-w)==0),tipo=tipo))
def dec(l,desc,v,w,d=2,tipo='cuenta'):ck(l,desc,R(str(round(float(v),d))),R(str(w)),tipo)
Sn=R(4,3)*(1+1/n)*(2+1/n)
for q,val,err in [(4,3.750,1.083),(8,3.188,.521),(16,2.922,.255),(32,2.793,.126),(64,2.729,.063)]:
 v=Sn.subs(n,q);dec('4','S'+str(q),v,val,3);dec('4','error'+str(q),v-R(8,3),err,3)
ck('4','8/3 igual decimal exacto mostrado',R(8,3),R(2667,1000),'exactitud/redondeo')
for l,h,area in [('6',1.78,1.56),('6',2.16,1.90),('6',2.56,2.25)]:dec(l,'base visible0.88 por altura'+str(h),R(str(h))*R(88,100),area,2,'trazabilidad visible')
lo=[2.14,1.77,1.43,1.43,1.78];hi=[2.29,2.24,1.77,1.78,2.56];d=[.15,.47,.34,.34,.78];ar=[.14,.41,.30,.30,.69]
for k in range(5):
 dec('9','resta visible tramo'+str(k+1),R(str(hi[k]))-R(str(lo[k])),d[k],2,'trazabilidad visible')
 dec('9','área con resta mostrada tramo'+str(k+1),R(str(d[k]))*R(88,100),ar[k],2,'trazabilidad visible')
ck('9','suma áreas mostradas',sum(R(str(v)) for v in ar),R(184,100))
g=lambda z:mp.mpf('1.5')+mp.mpf('.6')*mp.sin(mp.mpf('1.3')*z)+mp.mpf('.15')*z
G=lambda z:mp.mpf('1.5')*z-mp.mpf('6')/13*mp.cos(mp.mpf('1.3')*z)+mp.mpf('.075')*z*z
a,b=mp.mpf('.8'),mp.mpf('5.2');I=G(b)-G(a)
crit=[];theta=mp.acos(-mp.mpf(5)/26)
for k in range(-3,4):
 for arg in [theta+2*mp.pi*k,-theta+2*mp.pi*k]:
  v=arg/mp.mpf('1.3')
  if a<=v<=b:crit.append(v)
def lsu(q):
 h=(b-a)/q;ls=[];us=[]
 for k in range(q):
  l=a+k*h;r=l+h;vs=[g(l),g(r)]+[g(v) for v in crit if l<=v<=r]
  ls.append(min(vs));us.append(max(vs))
 mids=[g(a+(mp.mpf(k)+mp.mpf('.5'))*h) for k in range(q)]
 return h*sum(ls),h*sum(us),h*sum(mids)
L,U,S=lsu(5)
for desc,v,w in [('L',L,7.53),('S',S,8.39),('U',U,9.36)]:dec('7',desc+' con extremos analíticos',v,w)
for q,w in [(5,1.84),(10,.94),(20,.47),(40,.24)]:
 l,u,_=lsu(q);dec('10–12','U−L,n'+str(q),u-l,w)
 dec('10','norma regular,n'+str(q),(b-a)/q,{5:.88,10:.44,20:.22,40:.11}[q])
ck('10–12','comparación epsilon.5,n10',int(float(lsu(10)[1]-lsu(10)[0])<.5),0)
for q,e in [(10,1),(20,.5),(40,.25)]:ck('12','cabe bajo epsilon'+str(e),int(float(lsu(q)[1]-lsu(q)[0])<e),1)
# Refinar puede conservar norma: máximo [0,1] sin tocar,mientras se parte [1,2].
ck('8','refinamiento reduce estrictamente norma siempre',int(max([1,.5,.5])<max([1,1])),1,'contraejemplo general')
# Reconstrucción de datos aleatorios de la fuente (semilla7); no números inventados.
rng=np.random.default_rng(7);pts=np.array([.8,2.3,3.1,4.2,5.2])
for q,wn,ws,we in [(4,1.50,8.241,.163),(8,.84,8.457,.053),(16,.49,8.321,.083),(32,.25,8.409,.005),(64,.14,8.403,.000)]:
 widths=np.diff(pts);cs=pts[:-1]+widths*rng.uniform(.2,.8,q)
 val=sum(g(mp.mpf(str(c)))*mp.mpf(str(w)) for c,w in zip(cs,widths))
 dec('15','norma no regular,n'+str(q),max(widths),wn)
 dec('15','S no regular,n'+str(q),val,ws,3);dec('15','distancia absoluta,n'+str(q),abs(val-I),we,3)
 if q in [8,32]:ck('15','no falta: S mayor que integral,n'+str(q),int(val>I),1)
 new=[]
 for j in range(q):new += [pts[j],pts[j]+widths[j]*rng.uniform(.35,.65)]
 pts=np.array(new+[5.2])
ck('17','DirichletU−L',1-0,1)
for q,val in [(1,1),(2,5),(3,14),(4,30),(5,55),(10,385),(20,2870)]:ck('21','suma cuadrados'+str(q),sum(k*k for k in range(1,q+1)),val)
F=lambda q:q*(q+1)*(2*q+1)/6
ck('21','paso inducción',s.expand(F(n)+(n+1)**2-F(n+1)),0)
ck('18–22','suma general',s.simplify(8*s.summation(i*i,(i,1,n))/n**3),Sn)
ck('19','ancho n8',R(2,8),R(1,4));ck('20','suma cuatro alturas',R(1,4)+1+R(9,4)+4,R(15,2))
ck('20','suma4',R(1,2)*R(15,2),R(15,4));ck('22','comprobación n4',Sn.subs(n,4),R(15,4))
for q,w in [(10,3.080),(100,2.707),(1000,2.671)]:dec('23','S'+str(q),Sn.subs(n,q),w,3)
ck('23','límite exacto',s.limit(Sn,n,s.oo),R(8,3))
ck('24','monotonía sin orden a≤b: f0≤g1,1→0',int(bool(s.integrate(0,(x,1,0))<=s.integrate(1,(x,1,0)))),1,'contraejemplo general')
h=s.symbols('h',positive=True);AF=lambda z:s.Max(0,z-R(1,2))
izq=s.simplify((AF(R(1,2)-h)-AF(R(1,2)))/(-h))
der=s.simplify((AF(R(1,2)+h)-AF(R(1,2)))/h)
ck('25','derivadas laterales de acumulación en salto deben coincidir si derivable',izq,der,'contraejemplo general')
fv=lambda z:1+mp.mpf('.4')*mp.sin(mp.mpf('1.1')*z)+mp.mpf('.08')*z
gv=lambda z:mp.mpf('.45')+mp.mpf('.08')*mp.cos(mp.mpf('1.3')*z)
V=mp.pi*mp.quad(lambda z:fv(z)**2,[mp.mpf('.5'),mp.mpf('4.5')])
VW=mp.pi*mp.quad(lambda z:fv(z)**2-gv(z)**2,[mp.mpf('.5'),mp.mpf('4.5')])
W=mp.quad(lambda z:mp.mpf('1.3')+mp.mpf('.8')*mp.sin(mp.mpf('.9')*z-mp.mpf('.3'))+mp.mpf('.12')*z,[mp.mpf('.5'),5])
dec('29','volumen disco,datos ocultos fuente',V,20.41);dec('30','volumen arandelas,datos ocultos',VW,18.01);dec('31','trabajo,datos ocultos fuente',W,8.65)
dec('32','integral curva genérica',I,8.40);dec('32','promedio usando precisión interna',I/(b-a),1.91)
dec('32','promedio usando solo números visibles',mp.mpf('8.40')/mp.mpf('4.4'),1.91)
out=dict(pieza='E-0014-40',total=len(rows),coinciden=sum(r['coincide'] for r in rows),discrepancias=sum(not r['coincide'] for r in rows),comprobaciones=rows,limites='Cifras de datos ocultos comprobadas desde fórmulas de fuente;no todas reproducibles para alumno desde JPG. Extremos se localizaron con raíces de derivada cos(1.3x)=−5/26. Contraejemplos de hipótesis no son valores originales de tablas. Cuadraturas son numéricas a40dígitos,no certificados exactos de error. Semilla7 reproduce la fuente y no inventa datos pedagógicos.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['pieza','total','coinciden','discrepancias']}));print(json.dumps([{'lamina':r['lamina'],'cuenta':r['cuenta'],'obtenido':r['obtenido'],'esperado':r['esperado']} for r in rows if not r['coincide']],ensure_ascii=False))
