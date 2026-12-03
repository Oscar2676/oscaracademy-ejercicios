"""Factorial REV03: Python3 + SymPy. Identidades exactas y redondeos indicados.
Las pruebas por desigualdades y límites se reconstruyen en informe.md;
los ensayos finitos no reemplazan sus cuantificadores universales.
"""
import sympy as s
import itertools,json,math
from pathlib import Path
R=s.Rational
rows=[]
def ck(l,desc,v,w):
 v,w=s.sympify(v),s.sympify(w)
 rows.append(dict(lamina=l,cuenta=desc,obtenido=str(v),esperado=str(w),coincide=bool(v==w or s.simplify(v-w)==0)))
def approx(l,desc,v,w,d):ck(l,desc,R(str(round(float(v),d))),R(str(w)))
n=s.symbols('n',positive=True,integer=True);x,t,u=s.symbols('x t u',positive=True);j,k=s.symbols('j k',integer=True,nonnegative=True)
ck('3–7','órdenes únicos de ABC',len(set(itertools.permutations('ABC'))),6)
ck('4–8','regla multiplicativa',3*2*1,6)
for a,b in enumerate([1,1,2,6,24,120,720,5040,40320,362880,3628800]):
 ck('8–18','factorial '+str(a),s.factorial(a),b)
 if a:ck('16–18','recurrencia '+str(a),a*s.factorial(a-1),b)
ck('12','potencia distinta',4**4,256);ck('19','cociente 6!/5!',s.factorial(6)/s.factorial(5),6)
ck('20','cociente consecutivo',s.combsimp(s.factorial(n+1)/s.factorial(n)),n+1)
ck('21','productoria4',s.product(j,(j,1,4)),24)
ck('22–23','7!/5!',s.factorial(7)/s.factorial(5),42)
ck('24','dos factores',s.combsimp(s.factorial(n+1)/s.factorial(n-1)),n*(n+1))
ck('25,47','5!/3!',s.factorial(5)/s.factorial(3),20)
ck('26–27','producto 4…6',4*5*6,120);ck('26','6!/3!',s.factorial(6)/s.factorial(3),120)
for a,b in [(1,1),(1,6),(4,6),(6,6)]:ck('27','extremos '+str((a,b)),math.prod(range(a,b+1)),s.factorial(b)/s.factorial(a-1))
ck('28–29,47','3!+4!',s.factorial(3)+s.factorial(4),30)
ck('30','suma general',s.combsimp(s.factorial(n)+s.factorial(n+1)),(n+2)*s.factorial(n))
ck('31','suma factoriales',s.factorial(2)+s.factorial(3),8);ck('31','factorial suma',s.factorial(2+3),120)
ck('33','solución n!24',s.factorial(4),24)
for v in [0,1]:ck('34,47','solución n!1 '+str(v),s.factorial(v),1)
ck('35–36','solución cociente8',s.factorial(8)/s.factorial(7),8)
ck('37–38','raíces polinomio sin dominio',s.Tuple(*s.solve(n*(n+1),n)),s.Tuple()) # n es positivo: ninguna
ck('39–40','órdenes dos cargos',len(list(itertools.permutations('ABC',2))),6)
ck('39–40','grupos sin cargos',len(list(itertools.combinations('ABC',2))),3)
ck('41','dos cargos cinco personas',5*4,20);ck('41–45','parejas cinco',s.binomial(5,2),10)
ck('44','factorización',s.expand((n-5)*(n+4)),n*n-n-20)
ck('50','primera derivada',s.diff(3*x*x,x),6*x);ck('50','segunda derivada',s.diff(3*x*x,x,2),6)
ck('50','coeficiente',6/s.factorial(2),3)
for d,expr in [(1,4*x**3),(2,4*3*x*x),(3,4*3*2*x),(4,s.factorial(4))]:ck('52–53','derivada x4 orden'+str(d),s.diff(x**4,x,d),expr)
for term,der,val in [(2,0,0),(3*x,0,0),(5*x*x,10,10),(7*x**3,42*x,0)]:
 ck('54','segunda derivada '+str(term),s.diff(term,x,2),der);ck('54','en cero '+str(term),s.diff(term,x,2).subs(x,0),val)
ck('54','recuperar coeficiente',10/s.factorial(2),5)
for d,a in enumerate([2,3,5,7]):ck('55–56','coeficiente orden'+str(d),s.diff(2+3*x+5*x*x+7*x**3,x,d).subs(x,0)/s.factorial(d),a)
ck('57','serie exponencial hasta grado3',s.exp(x).series(x,0,4).removeO(),1+x+x*x/2+x**3/6)
ck('58','evaluación grado3 en1',1+1+R(1,2)+R(1,6),R(8,3))
ck('60','integral potencia cerca0',s.integrate(t**(x-1),(t,0,1)),1/x)
ck('61–63','Gamma1',s.integrate(s.exp(-t),(t,0,s.oo)),1)
ck('63','integral finita',s.integrate(s.exp(-t),(t,0,x)),1-s.exp(-x))
ck('63','límite',s.limit(1-s.exp(-x),x,s.oo),1)
ck('64–66','du/dt',s.diff(t**x,t),x*t**(x-1));ck('64','dv/dt',s.diff(-s.exp(-t),t),s.exp(-t))
ck('66','borde0',s.limit(t**x*s.exp(-t),t,0,dir='+'),0)
ck('66','borde infinito',s.limit(t**x*s.exp(-t),t,s.oo),0)
ck('66','recurrencia Gamma',s.expand_func(s.gamma(x+1)),x*s.gamma(x))
for q in range(0,7):ck('67–69','Gamma entero '+str(q+1),s.gamma(q+1),s.factorial(q))
S=lambda q:s.sqrt(2*s.pi*q)*(q/s.E)**q
approx('71','S10',S(10),3598695.62,2);approx('71','diferencia',s.factorial(10)-S(10),30104.38,2)
approx('71','porcentaje relativo',100*(s.factorial(10)-S(10))/s.factorial(10),.8296,4)
an=lambda q:s.log(s.factorial(q))-(q+R(1,2))*s.log(q)+q
eps=(n+R(1,2))*s.log(1+1/n)-1
ck('75–78','diferencia auxiliar',s.expand_log(s.log(s.factorial(n))-(n+R(1,2))*s.log(n)+n-(s.log(n+1)+s.log(s.factorial(n))-(n+R(3,2))*s.log(n+1)+n+1),force=True),s.expand_log(eps,force=True))
for M in [0,1,2,3]:
 ck('79','geométrica finita M'+str(M),sum(u**(2*j) for j in range(M+1))+u**(2*M+2)/(1-u*u),1/(1-u*u))
 ck('79–80','derivada resto integral M'+str(M),s.diff(s.log((1+t)/(1-t))-2*sum(t**(2*j+1)/s.Integer(2*j+1) for j in range(M+1)),t),2*t**(2*M+2)/(1-t*t))
 ck('81','integral cota M'+str(M),2/(1-t*t)*s.integrate(u**(2*M+2),(u,0,t)),2*t**(2*M+3)/((2*M+3)*(1-t*t)))
ck('83','cambio cociente',((1+t)/(1-t)).subs(t,1/(2*n+1)),1+1/n)
ck('84','cambio coeficiente',(1/(2*t)).subs(t,1/(2*n+1)),n+R(1,2))
ck('86','suma geométrica en t=1/3',s.summation(s.Rational(1,3)**(2*j)/3,(j,1,s.oo)),s.Rational(1,24))
ck('87','cota en n',(t*t/(3*(1-t*t))).subs(t,1/(2*n+1)),1/(12*n*(n+1)))
ck('88','fracción telescópica',1/(n*(n+1)),1/n-1/(n+1))
ck('90','a1',an(1),1);ck('90','suma cotas finita',s.summation(1/(k*(k+1)),(k,1,n)),1-1/(n+1))
ck('93','cota resto',1/(12*n*(n+1))+1/(12*(n+1)),1/(12*n))
ck('95','I0',s.pi/2,s.pi/2);ck('95','I1',s.integrate(s.sin(x),(x,0,s.pi/2)),1)
I=[s.pi/2,s.Integer(1)]
for m in range(2,10):
 I.append(R(m-1,m)*I[m-2]);ck('96–106','integral seno potencia'+str(m),s.integrate(s.sin(x)**m,(x,0,s.pi/2)),I[m])
cn=lambda q:s.factorial(2*q)/(4**q*s.factorial(q)**2)
for q in range(1,5):
 ck('101–102','sándwich n'+str(q),int(bool(I[2*q+1]<=I[2*q]<=I[2*q-1])),1)
 ck('104','producto par n'+str(q),math.prod(range(2,2*q+1,2)),2**q*s.factorial(q))
 ck('104','producto impar n'+str(q),math.prod(range(1,2*q,2)),s.factorial(2*q)/(2**q*s.factorial(q)))
 ck('105','integral par n'+str(q),I[2*q],s.pi*cn(q)/2)
 ck('106','integral impar n'+str(q),I[2*q+1],1/((2*q+1)*cn(q)))
 ck('107','cociente integrales n'+str(q),I[2*q]/I[2*q+1],s.pi*(2*q+1)*cn(q)**2/2)
ck('102–103','límite cota cociente',s.limit((2*n+1)/(2*n),n,s.oo),1)
aa,bb=s.symbols('aa bb',real=True)
ck('109–110','log c simplificado',s.expand_log(bb-2*aa+(2*n+R(1,2))*s.log(2*n)-(2*n+1)*s.log(n)-2*n*s.log(2),force=True),bb-2*aa+s.log(2)/2-s.log(n)/2)
ck('111','recíproco c al cuadrado',1/((2*n+1)*(s.exp(bb-2*aa)*s.sqrt(2/n))**2),n*s.exp(-2*bb+4*aa)/(2*(2*n+1)))
ck('111','factor racional límite',s.limit(n/(2*(2*n+1)),n,s.oo),R(1,4))
ck('112','constante positiva',s.sqrt(4*s.pi/2),s.sqrt(2*s.pi))
ck('113–115','reconstrucción exponencial',s.exp((n+R(1,2))*s.log(n)-n+s.log(2*s.pi)/2+aa),S(n)*s.exp(aa))
for q in [1,2,3,5,10,20,100]:
 ep=eps.subs(n,q);rn=an(q)-s.log(2*s.pi)/2
 ck('87','ensayo cota epsilon n'+str(q),int(0<float(ep)<1/(12*q*(q+1))),1)
 ck('93,114','ensayo cota r n'+str(q),int(0<float(rn)<1/(12*q)),1)
 ck('73,115','ensayo cota factorial n'+str(q),int(float(S(q))<float(s.factorial(q))<float(S(q)*s.exp(R(1,12*q)))),1)
out=dict(pieza='E-0014-37',total=len(rows),coinciden=sum(r['coincide'] for r in rows),discrepancias=sum(not r['coincide'] for r in rows),comprobaciones=rows,limites='Identidades algebraicas exactas; cifras decimales comprobadas por redondeo. Ensayos finitos de desigualdades no son pruebas generales. Las demostraciones generales se reconstruyen a mano en informe.md. No ejecuta animaciones.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['pieza','total','coinciden','discrepancias']}))
assert out['discrepancias']==0,[r for r in rows if not r['coincide']]
