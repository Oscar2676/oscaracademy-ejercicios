"""Python3+SymPy. Recálculo de81 JPG; solo escribe cuentas.json.
Conjuntos exactos y transiciones; muestras de figuras rotuladas como adicionales.
"""
from pathlib import Path
import sympy as s
from sympy.calculus.util import function_range
import json
x,a,b,h,t=s.symbols('x a b h t',real=True)
rows=[]
def ck(lam,title,left,right,kind='cuenta'):
 if left==right:ok=True
 elif isinstance(left,s.Set) and isinstance(right,s.Set):ok=s.simplify(s.SymmetricDifference(left,right))==s.S.EmptySet
 else:ok=s.simplify(left-right)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(left),esperado=str(right),coincide=bool(ok)))
def chain(lam,title,vs):
 for i in range(len(vs)-1):ck(lam,title+f' paso{i+1}',vs[i],vs[i+1],'identidad')
g=4-x*x;D=s.Interval(-3,3)
for xx,yy in [(-3,-5),(-2,0),(0,4),(1,3),(2,0),(3,-5)]:ck('4–20','g('+str(xx)+')',g.subs(x,xx),yy)
chain('4–5','g(0)',[g.subs(x,0),s.Integer(4)-0**2,s.Integer(4)-0,s.Integer(4)])
chain('6–7','g(1)',[g.subs(x,1),s.Integer(4)-1**2,s.Integer(4)-1,s.Integer(3)])
ck(7,'3<4',s.Lt(3,4),s.S.true)
ck('8–20','Recorrido exacto',function_range(g,x,D),s.Interval(-5,4),'imagen exacta')
ck('9–12','Cuadrado no negativo',s.solve_univariate_inequality(x*x>=0,x,relational=False),s.S.Reals,'conjunto exacto')
chain('9–12','Residuos al invertir orden',[x*x-0,-((-1)*x*x-(-1)*0),-(-x*x-0),-((4-x*x)-(4+0)),-(g-4)])
ck('13–17','Acotación cuadrado en dominio',function_range(x*x,x,D),s.Interval(0,9),'imagen exacta')
for title,l,r in [('producto izq',(-s.Integer(1))*0,0),('producto der',(-s.Integer(1))*9,-9),('suma izq',-s.Integer(9)+4,-5),('suma der',s.Integer(0)+4,4)]:ck('13–17',title,l,r)
for xx in [-3,3]:chain('17–20','Extremo '+str(xx),[g.subs(x,xx),s.Integer(4)-s.Integer(xx)**2,s.Integer(4)-9,-s.Integer(5)])
ck(21,'Cota local en(-1,1)',function_range(g,x,s.Interval.open(-1,1)),s.Interval.Lopen(3,4),'imagen exacta')
ck(22,'Imagen identidad en(0,1)',function_range(x,x,s.Interval.open(0,1)),s.Interval.open(0,1),'imagen exacta')
# Prueba universal de L23 por conjuntos solución, no muestreo.
for expr in [x/2,x-x/2,(x+1)/2-x,1-(x+1)/2]:ck(23,'Positividad '+str(expr),s.solve_univariate_inequality(expr>0,x,relational=False).intersect(s.Interval.open(0,1)),s.Interval.open(0,1),'conjunto exacto')
ck(25,'Signo positivo en dominio',s.solve_univariate_inequality(g>0,x,relational=False).intersect(D),s.Interval.open(-2,2),'signos exactos')
ck(25,'Signo negativo en dominio',s.solve_univariate_inequality(g<0,x,relational=False).intersect(D),s.Union(s.Interval.Ropen(-3,-2),s.Interval.Lopen(2,3)),'signos exactos')
ck(25,'Ceros',s.solveset(g,x,domain=D),s.FiniteSet(-2,2),'raíces exactas')
chain('28–29','Diferencia cuadrados',[(a-b)*(a+b),a*(a+b)-b*(a+b),a*a+a*b-b*(a+b),a*a+a*b-b*a-b*b,a*a-b*b])
chain('30–36','Diferencia salidas',[g.subs(x,b)-g.subs(x,a),(4-b*b)-(4-a*a),4-b*b-4+a*a,a*a-b*b,(a-b)*(a+b)])
# Parametrización de CUALQUIER par ordenado: u=b-a>0, v=-b>=0 a la izquierda.
u=s.Symbol('u',positive=True);v=s.Symbol('v',nonnegative=True)
left={a:-v-u,b:-v};right={a:v,b:v+u}
for label,sub,expected in [('izquierda',left,s.S.true),('derecha',right,s.S.false)]:
 ck('30–36',label+' diferencia positiva',s.simplify(((a-b)*(a+b)).subs(sub))>0,expected,'signo universal parametrizado')
 ck('30–36',label+' a−b',s.simplify((a-b).subs(sub)),-u,'identidad')
ck('32–33','Suma negativa izquierda',(-2*v-u).is_negative,True,'signo universal')
ck('34–36','Suma positiva derecha',(2*v+u).is_positive,True,'signo universal')
ck(37,'Recorrido x−3',function_range(x-3,x,s.Interval(0,2)),s.Interval(-3,-1),'imagen exacta')
ck(37,'Diferencia positiva',(b-3)-(a-3),b-a,'identidad')
chain('39–40','Cociente incremental h≠0',[(g.subs(x,h)-g.subs(x,0))/h,((4-h*h)-4)/h,-h*h/h,-h])
ck(41,'Límite cociente',s.limit(-h,h,0),0,'límite')
ck(41,'Derivada directa',s.diff(g,x).subs(x,0),0,'adicional')
ck('39–41','P en secante',g.subs(x,0),4,'figura')
ck('39–41','Q para h=1',g.subs(x,1),3,'figura')
for xx,yy in [(0,4),(1,3)]:ck('39–41','Secante y=4−x en '+str(xx),(4-x).subs(x,xx),yy,'figura')
ck('39–41','Pendiente secante',s.Rational(3-4,1-0),-1,'figura')
chain(42,'q cociente',[(h**3-0)/h,h**3/h,h*h])
ck(43,'q derivada en0',s.limit(h*h,h,0),0,'límite')
ck(43,'Signo izquierda cubo',(-u)**3<0,s.S.true,'signo universal')
ck(43,'Signo derecha cubo',u**3>0,s.S.true,'signo universal')
ck(45,'Valor absoluto mínimo',s.Abs(s.Integer(0)),0)
ck(45,'Pendiente izquierda',s.limit(s.Abs(h)/h,h,0,dir='-'),-1,'límite lateral')
ck(45,'Pendiente derecha',s.limit(s.Abs(h)/h,h,0,dir='+'),1,'límite lateral')
ck(45,'Pendientes distintas',s.Ne(-1,1),s.S.true)
p=3-(x-1)**2
ck('46–50','Imagen p en[-1,3]',function_range(p,x,s.Interval(-1,3)),s.Interval(-1,3),'imagen exacta')
chain('46–48','Residuos cota p',[(x-1)**2,-(-1*(x-1)**2-(-1)*0),-(3-(x-1)**2-(3+0)),-(p-3)])
chain('49–50','p(1)',[p.subs(x,1),s.Integer(3)-(1-1)**2,s.Integer(3)-0**2,s.Integer(3)-0,s.Integer(3)])
for xx,yy in [(-1,-1),(1,3),(3,-1)]:ck('46–50 figura','p('+str(xx)+')',p.subs(x,xx),yy,'figura')
r=x-2
ck('51–53','Región positiva',s.solve_univariate_inequality(r>0,x,relational=False).intersect(s.Interval(-1,4)),s.Interval.Lopen(2,4),'conjunto exacto')
ck(52,'Sumar2 conserva diferencia',(x-2+2)-(0+2),x-2,'identidad')
ck(52,'0+2',s.Integer(0)+2,2)
ck(53,'Diferencia para crecimiento',r.subs(x,b)-r.subs(x,a),b-a,'identidad')
for xx,yy in [(-1,-3),(2,0),(4,2)]:ck('51–53 figura','r('+str(xx)+')',r.subs(x,xx),yy,'figura')
V=9-(t-3)**2
ck('54–59','Imagen volumen',function_range(V,t,s.Interval(0,6)),s.Interval(0,9),'imagen exacta')
chain('54–57','Residuos cota V',[(t-3)**2,-(-(t-3)**2-(-1)*0),-(9-(t-3)**2-(9+0)),-(V-9)])
chain('57–59','V(3)',[V.subs(t,3),s.Integer(9)-(3-3)**2,s.Integer(9)-0**2,s.Integer(9)-0,s.Integer(9)])
for tt,vv in [(0,0),(3,9),(6,0)]:ck('54–59 figura','V('+str(tt)+')',V.subs(t,tt),vv,'litros; t en minutos')
T1=8+2*t;T2=s.Integer(12);T3=24-3*t
for tt,val,expr in [(0,8,T1),(2,12,T1),(2,12,T2),(4,12,T2),(4,12,T3),(6,6,T3)]:ck('61–67','Temperatura en '+str(tt),expr.subs(t,tt),val,'dato/interpolación')
for lam,title,vs in [(64,'Constante',[s.Integer(12)-12,s.Integer(0)]),(65,'Subida',[s.Integer(12)-8,s.Integer(4)]),(66,'Bajada',[s.Integer(6)-12,-s.Integer(6)])]:chain(lam,title,vs)
ck(67,'Salida no es variación',s.Integer(12)-4,8,'adicional')
H=4-(t-2)**2
for tt,val in [(0,0),(1,3),(2,4),(3,3),(4,0)]:ck('68–76','H('+str(tt)+')',H.subs(t,tt),val,'metros; t en segundos')
for tt in [1,3]:chain('69–72','EvaluarH'+str(tt),[H.subs(t,tt),s.Integer(4)-(tt-2)**2,s.Integer(4)-1,s.Integer(3)])
ck(73,'Alturas iguales',H.subs(t,1),H.subs(t,3))
ck(73,'Velocidad de subida signo',s.diff(H,t).subs(t,1)>0,s.S.true,'adicional')
ck(73,'Velocidad de bajada signo',s.diff(H,t).subs(t,3)<0,s.S.true,'adicional')
chain('74–75','Temperatura1',[T1.subs(t,1),s.Integer(8)+2*1,s.Integer(8)+2,s.Integer(10)])
ck(76,'Ceros deH en dominio',s.solveset(H,t,domain=s.Interval(0,4)),s.FiniteSet(0,4),'raíces exactas')
chain(77,'Bebida primera diferencia',[s.Integer(60)-80,-s.Integer(20)])
chain(78,'Bebida segunda diferencia',[s.Integer(50)-60,-s.Integer(10)])
ck(79,'Magnitudes20>10',s.Abs(-s.Integer(20))>s.Abs(-s.Integer(10)),s.S.true)
# Interpolaciones declaradas: comprobación adicional de pendientes y continuidad.
for title,got,want in [('T primer pendiente',(s.Integer(12)-8)/(2-0),2),('T última pendiente',(s.Integer(6)-12)/(6-4),-3),('D primera pendiente',(s.Integer(60)-80)/5,-4),('D segunda pendiente',(s.Integer(50)-60)/5,-2)]:ck('61/77 adicional',title,got,want,'grados Celsius por unidad de tiempo declarada')
assert all(r['coincide'] for r in rows),[r for r in rows if not r['coincide']]
obj=dict(pieza='E-0014-08',laminas_leidas=81,comprobaciones=len(rows),coinciden=len(rows),discrepancias_de_cuenta=0,detalle=rows,nota='Conjuntos exactos y signos universales con u>0,v≥0. Restricción de h en dominio de g se informa aparte; no es discrepancia aritmética. No certifica cada píxel ni reproducción.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
