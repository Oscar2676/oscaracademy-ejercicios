"""Recálculo independiente de86 JPG. Python3+SymPy; solo escribe cuentas.json.
Rama general r≠0,1; casos0/1 aparte, sin evaluar0^0. Índices positivos.
"""
from pathlib import Path
import sympy as s
import json
n,k=s.symbols('n k',integer=True,positive=True)
a=s.Symbol('a',real=True);r=s.Symbol('r',real=True,nonzero=True)
B,T=s.symbols('B T',real=True)
rows=[]
def ck(lam,title,L,R,kind='cuenta'):
 ok=L==R or s.simplify(L-R)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def chain(lam,title,V):
 for j in range(len(V)-1):ck(lam,title+f' paso{j+1}',V[j],V[j+1],'identidad')
for den,num in [(3,6),(6,12),(12,24)]:ck('4–5','Cociente '+str(num)+'/'+str(den),s.Rational(num,den),2)
for j,prev,res in [(2,3,6),(3,6,12),(4,12,24)]:chain('7–11','Recurrencia n'+str(j),[s.Integer(2)*prev,s.Integer(res)])
chain('12–13','Productos repetidos',[s.Integer(3)*2*2,s.Integer(3)*2**2,s.Integer(12)])
ck(13,'Tres factores2',s.Integer(3)*2**3,24)
A=a*r**(n-1)
ck(14,'r^0 no nulo',r**0,1,'definición de potencia')
ck(15,'Recurrencia satisfecha',A.subs(n,n+1),r*A,'identidad universal r≠0')
ck(15,'Cociente cuando término no nulo',s.cancel((r*T)/T),r,'identidad condicionada T≠0')
chain('16–17','Base inducción',[a*r**(s.Integer(1)-1),a*r**0,a*1,a])
chain('18–20','Paso inducción',[r*(a*r**(k-1)),a*(r*r**(k-1)),a*r**k,a*r**((k+1)-1)])
for j,powval,val in [(2,2,6),(3,4,12),(4,8,24)]:chain('21–26','Explícita n'+str(j),[s.Integer(3)*2**(j-1),s.Integer(3)*powval,s.Integer(val)])
# Recurrencias concretas: no se usa fórmula que evalúe0^0.
for lam,aa,rr,values in [('27–31',7,1,[7,7,7,7]),('32–35',5,0,[5,0,0,0]),('36–39',0,r,[0,0,0,0]),('40–43',2,-s.Rational(1,2),[2,-1,s.Rational(1,2),-s.Rational(1,4)]),('44–47',1,s.sqrt(2),[1,s.sqrt(2),2,2*s.sqrt(2)])]:
 current=s.sympify(aa)
 for j,value in enumerate(values,1):
  ck(lam,'Recurrencia término'+str(j),current,value,'dato/figura exacta')
  if j>1:ck(lam,'Producto paso'+str(j),s.sympify(values[j-2])*rr,value)
  current=s.simplify(rr*current)
ck('35 adicional','Cero absorbe cualquier razón',s.Integer(0)*r,0,'identidad universal')
ck('39 adicional','Razón no determinada por ceros',s.Integer(0)*(-3),0,'ejemplo adicional')
ck('39 adicional','Otra razón en ceros',s.Integer(0)*5,0,'ejemplo adicional')
ck(49,'Cocientes distintos',s.Ne(s.Rational(7,4),2),s.S.true,'comparación exacta')
ck('48–49','Primer cociente',s.Rational(4,2),2)
terms=[3,6,12,24]
for j,total in enumerate([3,9,21,45],1):ck('50–55','S'+str(j),sum(terms[:j]),total,'suma exacta')
for prev,term,total in [(3,6,9),(9,12,21),(21,24,45)]:chain('50–55','Agregar'+str(term),[s.Integer(prev)+term,s.Integer(total)])
ck(56,'Sumatoria concreta',s.summation(3*2**(k-1),(k,1,4)),45,'sumatoria exacta')
raw=s.piecewise_fold(s.summation(a*r**(k-1),(k,1,n)))
# SymPy devuelve rama r=1 y rama general; ésta se compara SOLO bajo r≠1.
S=raw.args[-1][0] if isinstance(raw,s.Piecewise) else raw
ck('57–63','Fórmula sumatoria rama r≠1',S,a*(1-r**n)/(1-r),'identidad universal r≠0,1')
tail=s.piecewise_fold(s.summation(a*r**(k-1),(k,2,n)));tail=tail.args[-1][0] if isinstance(tail,s.Piecewise) else tail
ck(57,'S=a+B',a+tail-S,0,'rama r≠1')
# Reindexación exacta por rama genérica.
shift=s.piecewise_fold(s.summation(a*r**k,(k,1,n)));shift=shift.args[-1][0] if isinstance(shift,s.Piecewise) else shift
ck('58–59','rS suma desplazada',r*S,shift,'rama r≠1')
ck('59 adicional','B más término final',S-a+a*r**n,r*S,'rama r≠1')
chain('60–62','Restar miembros',[(a+B)-(B+a*r**n),a+B-B-a*r**n,a-a*r**n,a*(1-r**n)])
ck(62,'Factor miembro izquierdo',T-r*T,(1-r)*T,'identidad universal')
ck(63,'Dividir1−r≠0',((1-r)*T-a*(1-r**n))/(1-r),T-a*(1-r**n)/(1-r),'ecuación equivalente r≠1')
ck('57 borde','Suma vacía n1',s.summation(a*r**(k-1),(k,2,1)),0,'borde')
ck('59 borde','rS1',r*a,0+a*r**1,'borde')
chain('64–66','Comprobar suma45',[s.Integer(3)*(1-2**4)/(1-2),s.Integer(3)*(1-16)/(1-2),s.Integer(3)*(-15)/(1-2),s.Integer(3)*(-15)/(-1),s.Rational(-45,-1),s.Integer(45)])
ck('67–69','Suma constante general',s.summation(a,(k,1,n)),n*a,'identidad universal r=1')
ck(69,'S3 constante7',s.Integer(3)*7,21)
# Para r=0, inicial separado y sólo potencias positivas en fórmula de suma.
ck('70–73','0^n con n≥1',s.Integer(0)**n,0,'exponente positivo, no0^0')
chain('71–73','Suma razón0',[a*(1-s.Integer(0)**n)/(1-0),a*(1-0)/(1-0),a/(1-0),a/1,a])
for j in [1,2,3,5]:ck('70 adicional','Suma por recurrencia r0 n'+str(j),sum([a]+[s.Integer(0)]*(j-1)),a,'borde exacto')
# Ejemplos adicionales: comparación de sumas finitas por recurrencia y fórmula.
for aa,rr in [(3,2),(2,-s.Rational(1,2)),(1,s.sqrt(2)),(0,3),(-2,s.Rational(1,3))]:
 for j in [1,2,4]:ck('74 adicional','Suma a='+str(aa)+' r='+str(rr)+' n='+str(j),sum(aa*rr**i for i in range(j)),aa*(1-rr**j)/(1-rr),'ejemplo adicional, no prueba universal')
for j,val in enumerate([2,6,18,54,162],1):ck('75 adicional','Triplicar término'+str(j),2*3**(j-1),val,'dato adicional de animación; no certifica reproducción')
chain('76–78','EjercicioA',[s.Integer(5)*3**(4-1),s.Integer(5)*3**3,s.Integer(5)*27,s.Integer(135)])
for den,num in [(16,8),(8,4),(4,2)]:ck('79–80','Razón '+str(num)+'/'+str(den),s.Rational(num,den),s.Rational(1,2))
ck(81,'Quinto término',s.Rational(1,2)*2,1)
for j,val in enumerate([16,8,4,2,1],1):ck('79–81','Explícita término'+str(j),16*s.Rational(1,2)**(j-1),val,'comprobación exacta')
chain('82–84','Tres filtros',[s.Integer(80)*s.Rational(1,2)**(4-1),s.Integer(80)*s.Rational(1,2)**3,s.Integer(80)*s.Rational(1,8),s.Integer(10)])
current=s.Integer(80)
for j,val in enumerate([80,40,20,10],1):
 ck('84 adicional','Estado tras'+str(j-1)+'filtros',current,val,'recurrencia adicional; unidades de intensidad')
 current=current/2
assert all(z['coincide'] for z in rows),[z for z in rows if not z['coincide']]
obj=dict(pieza='E-0014-11',laminas_leidas=86,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Rama simbólica r≠0,1; razón1/0 aparte sin0^0. Índices positivos. Ejemplos adicionales no prueban universalidad ni cada píxel. No certifica reproducción.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
