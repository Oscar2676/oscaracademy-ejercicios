"""Recálculo independiente de38 JPG. Python3+SymPy. Solo escribe cuentas.json.
Cálculo manual transcrito; controles extra rotulados. No certifica animación.
"""
from pathlib import Path
import sympy as s
import json
x,p,n,u=s.symbols('x p n u',real=True)
v=s.Symbol('v',real=True,nonzero=True);t,d=s.symbols('t d',real=True)
rows=[]
def ck(lam,title,left,right,kind='cuenta'):
 if left==right:ok=True
 elif isinstance(left,(s.Set,set,dict,list,tuple)) or isinstance(right,(s.Set,set,dict,list,tuple)):ok=left==right
 else:ok=s.simplify(left-right)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(left),esperado=str(right),coincide=bool(ok)))
def chain(lam,title,vals):
 for j in range(len(vals)-1):ck(lam,title+f' · transición{j+1}',vals[j],vals[j+1],'identidad')
P=(x+1)*(x-2)**2
ck('4–6','Expandir P',P,x**3-3*x*x+4,'identidad')
ck(4,'Raíces con multiplicidad',s.roots(P,x),{-1:1,2:2},'raíces')
for xx,yy in [(-1,0),(0,4),(2,0),(-2,-16),(4,20)]:ck('4–7','Valor figura '+str(xx),P.subs(x,xx),yy)
ck(5,'Región negativa',s.solve_univariate_inequality(P<0,x,relational=False),s.Interval.open(-s.oo,-1),'signos')
ck(5,'Región positiva',s.solve_univariate_inequality(P>0,x,relational=False),s.Union(s.Interval.open(-1,2),s.Interval.open(2,s.oo)),'signos')
ck(6,'Dividir por x³,x≠0',s.expand(P)/x**3,1-3/x+4/x**3,'identidad')
for direction,value in [(s.oo,s.oo),(-s.oo,-s.oo)]:
 ck('6–7','Límite de cociente '+str(direction),s.limit(P/x**3,x,direction),1,'límite')
 ck('6–7','Extremo P '+str(direction),s.limit(P,x,direction),value,'límite')
# Casos representativos de tabla general, no prueba por muestreo.
for label,poly,left,right in [('impar positivo',x**3+1,-s.oo,s.oo),('impar negativo',-x**3+1,s.oo,-s.oo),('par positivo',x**4+1,s.oo,s.oo),('par negativo',-x**4+1,-s.oo,-s.oo)]:
 ck('8 adicional',label+' izquierda',s.limit(poly,x,-s.oo),left,'límite adicional')
 ck('8 adicional',label+' derecha',s.limit(poly,x,s.oo),right,'límite adicional')
 ck('8 adicional',label+' razón principal',s.limit(poly/s.LT(s.Poly(poly,x)).as_expr(),x,s.oo),1,'límite adicional')
Q=-2*x**4+3*x*x
ck(9,'Grado Q',s.degree(Q,x),4)
ck(9,'Coeficiente principal Q',s.Poly(Q,x).LC(),-2)
ck(9,'Intersección Q',Q.subs(x,0),0)
for direction in [s.oo,-s.oo]:ck(9,'ExtremoQ '+str(direction),s.limit(Q,x,direction),-s.oo,'límite')
for xx,yy in [(-2,-20),(2,-20),(-1,1),(1,1)]:ck('9 adicional','Forma de Q '+str(xx),Q.subs(x,xx),yy)
ck(10,'Punto inicial parábola',(-s.Integer(2))**2,4)
ck(10,'Punto final parábola',s.Integer(1)**2,1)
ck(10,'Δx',s.Integer(1)-(-2),3)
ck(10,'Δy',s.Integer(1)-4,-3)
chain('10–11','Pendiente secante',[(s.Integer(1)-4)/(1-(-2)),s.Rational(-3,3),-s.Integer(1)])
for xx,yy in [(-2,4),(1,1)]:ck('10–11','Secante en '+str(xx),(-x+2).subs(x,xx),yy)
F=(x-1)*(x+2)
ck(13,'Ceros ejercicioA',s.solveset(F,x,domain=s.S.Reals),s.FiniteSet(-2,1),'raíces')
ck('13–14','Conjunto negativo',s.solve_univariate_inequality(F<0,x,relational=False),s.Interval.open(-2,1),'signos')
for xx,sgn in [(-3,1),(-2,0),(0,-1),(1,0),(2,1)]:ck('13–14 adicional','Signo '+str(xx),s.sign(F.subs(x,xx)),sgn)
B=(x-3)**2
ck(16,'P(3)',B.subs(x,3),0)
ck(16,'Raíz doble',s.roots(B,x),{3:2},'raíces')
ck(16,'Positividad salvo3',s.solve_univariate_inequality(B>0,x,relational=False),s.Complement(s.S.Reals,s.FiniteSet(3)),'signos')
for direction in [s.oo,-s.oo]:ck(17,'ExtremoB '+str(direction),s.limit(B,x,direction),s.oo,'límite')
I=p*(10-p)
ck(19,'Ceros ingreso',s.solveset(I,p,domain=s.S.Reals),s.FiniteSet(0,10),'raíces')
ck(20,'Ingreso positivo en dominio',s.solve_univariate_inequality(I>0,p,relational=False).intersect(s.Interval(0,10)),s.Interval.open(0,10),'signos')
for pp,val in [(0,0),(5,25),(10,0)]:ck('19–20 adicional','Ingreso'+str(pp),I.subs(p,pp),val)
C=1200+300*n;R=500*n
chain('22–23','Ganancia',[R-C,500*n-(1200+300*n),200*n-1200])
ck(24,'Definición composición',2*(x+1),(2*u).subs(u,x+1),'identidad')
ck(25,'Distribuir composición',2*(x+1),2*x+2,'identidad')
ck('24–25 adicional','Composición inversa orden',2*x+1,(x+1).subs(x,2*x),'identidad')
ck('24–25 adicional','Diferencia de órdenes',(2*x+2)-(2*x+1),1)
ck(26,'Dividir ecuación porv≠0',(d-v*t)/v,d/v-t,'identidad')
ck(27,'Solución para t',s.solve(s.Eq(d,v*t),t),[d/v],'despeje')
chain(29,'Evaluar g(3)',[s.Integer(3)+1,s.Integer(4)])
chain(30,'Evaluar f(g(3))',[2*(s.Integer(3)+1),s.Integer(2)*4,s.Integer(8)])
ck(32,'Tiempo en horas',s.Rational(120,30),4)
ck(32,'Distancia comprobada',s.Integer(30)*4,120)
# Normalización de unidades con factores exactos: metros y segundos.
ck('32 adicional','Conversión120km a metros',s.Integer(120)*1000,120000)
ck('32 adicional','Conversión30km/h a m/s',s.Rational(30*1000,3600),s.Rational(25,3))
ck('32 adicional','Tiempo en segundos',s.Integer(120000)/s.Rational(25,3),14400)
ck('32 adicional','14400s a horas',s.Rational(14400,3600),4)
ck(34,'Restar300n a ambos lados:residuo',500*n-(1200+300*n),200*n-1200,'identidad')
ck(35,'Solución real',s.solve_univariate_inequality(500*n>=1200+300*n,n,relational=False),s.Interval(6,s.oo),'conjunto solución')
ck(35,'Solución entera no negativa',s.Interval(6,s.oo).intersect(s.S.Naturals0),s.Range(6,s.oo),'conjunto solución')
for nn,cc,rr,gg in [(0,1200,0,-1200),(5,2700,2500,-200),(6,3000,3000,0),(7,3300,3500,200)]:
 ck('34–35 adicional','Costo '+str(nn),C.subs(n,nn),cc)
 ck('34–35 adicional','Ingreso '+str(nn),R.subs(n,nn),rr)
 ck('34–35 adicional','Ganancia '+str(nn),(R-C).subs(n,nn),gg)
assert all(row['coincide'] for row in rows),[row for row in rows if not row['coincide']]
obj=dict(pieza='E-0014-06',laminas_leidas=38,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Muestreos de tabla general rotulados como ejemplos, no prueba universal; conjuntos concretos exactos. Unidades comprobadas y normalizadas. No certifica animación ni cada píxel de curvas.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
