"""Revisión independiente de 99 JPG. Python 3 + SymPy.
Solo escribe cuentas.json; no modifica láminas ni certifica reproducción.
Identidades universales por casos, conjuntos exactos y controles adicionales.
"""
from pathlib import Path
import json
import sympy as s
x,u,c,a,b,z=s.symbols('x u c a b z',real=True)
p,q=s.symbols('p q',positive=True)
v,w=s.symbols('v w',nonnegative=True)
rows=[]
def ck(lam,title,L,R,kind='cuenta'):
    ok=L==R
    if not ok:
        try: ok=s.simplify(L-R)==0
        except (TypeError,AttributeError): ok=False
    rows.append(dict(lamina=str(lam),tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def chain(lam,title,values):
    for j in range(len(values)-1):ck(lam,title+f' paso {j+1}',values[j],values[j+1],'identidad / evaluación')
def sol(lam,title,lhs,rhs,expected):
    ck(lam,title,s.solveset(lhs-rhs,x,domain=s.S.Reals),expected,'conjunto solución exacto')
def ineq(lam,title,rel,expected):
    ck(lam,title,s.solve_univariate_inequality(rel,x,relational=False),expected,'conjunto solución exacto')
for xx in [-3,3,0,-5]:ck('4–7','Valor absoluto de '+str(xx),s.Abs(xx),abs(xx))
chain('7','Opuesto de menos cinco',[-(-s.Integer(5)),s.Integer(5)])
ck(8,'Dominio |x|',s.calculus.util.continuous_domain(s.Abs(x),x,s.S.Reals),s.S.Reals,'dominio')
ck(8,'Recorrido |x|',s.calculus.util.function_range(s.Abs(x),x,s.S.Reals),s.Interval(0,s.oo),'recorrido')
chain('9–10','Distancia 5 a 2',[s.Abs(s.Integer(5)-2),s.Abs(s.Integer(3)),s.Integer(3)])
f=s.Abs(x-2)+1
chain('11–13','f(2)',[f.subs(x,2),s.Abs(s.Integer(0))+1,s.Integer(0)+1,s.Integer(1)])
chain('14–15','f(0)',[f.subs(x,0),s.Abs(-s.Integer(2))+1,s.Integer(2)+1,s.Integer(3)])
ck(15,'Dominio trasladada',s.calculus.util.continuous_domain(f,x,s.S.Reals),s.S.Reals,'dominio')
ck(15,'Recorrido trasladada',s.calculus.util.function_range(f,x,s.S.Reals),s.Interval(1,s.oo),'recorrido')
chain('16–17','Derecha x=2+v, v≥0',[f.subs(x,2+v),((x-2)+1).subs(x,2+v),(x-1).subs(x,2+v)])
chain('18–20','Izquierda x=2−p, p>0',[f.subs(x,2-p),(-(x-2)+1).subs(x,2-p),(-x+2+1).subs(x,2-p),(-x+3).subs(x,2-p),(3-x).subs(x,2-p)])
ck(20,'Extensiones afines coinciden en 2',(x-1).subs(x,2),(3-x).subs(x,2),'la rama izquierda excluye 2')
for xx,yy in [(-3,3),(0,0),(3,3)]:ck('6–8','Punto abs '+str(xx),s.Abs(xx),yy,'figura')
for xx,yy in [(0,3),(2,1),(3,2)]:ck('11–20','Punto trasladada '+str(xx),f.subs(x,xx),yy,'figura / control adicional x=3')
P=s.Piecewise((x+1,s.And(x>=-1,x<1)),(3,s.And(x>=1,x<=3)))
for xx,yy in [(-1,0),(0,1),(1,3),(3,3)]:ck('21–23','p('+str(xx)+')',P.subs(x,xx),yy,'figura / evaluación')
ck(21,'Valor de extensión en círculo abierto',(x+1).subs(x,1),2,'no es p(1)')
d1=s.Interval.Ropen(-1,1);d2=s.Interval(1,3)
ck(24,'Unión de dominios',s.Union(d1,d2),s.Interval(-1,3),'dominio')
ck(24,'Recorrido primera rama',s.calculus.util.function_range(x+1,x,d1),s.Interval.Ropen(0,2),'recorrido')
ck(24,'Recorrido constante',s.calculus.util.function_range(s.Integer(3),x,d2),s.FiniteSet(3),'recorrido')
ck(24,'Recorrido unión',s.Union(s.Interval.Ropen(0,2),s.FiniteSet(3)),s.Union(s.Interval.Ropen(0,2),s.FiniteSet(3)),'unión de los dos resultados anteriores')
ck('21 adicional','Leyenda x<1 excede dominio inferior',s.And(x<1).subs(x,-2),s.S.true,'testigo de restricción incompleta')
ck('21 adicional','−2 fuera de dominio real',s.Interval(-1,3).contains(-2),s.S.false,'restricción')
ck('21 adicional','Leyenda x≥1 excede dominio superior',(x>=1).subs(x,4),s.S.true,'testigo de restricción incompleta')
ck('21 adicional','4 fuera de dominio real',s.Interval(-1,3).contains(4),s.S.false,'restricción')
# Pruebas universales: no se sustituyen por unos ejemplos de signos.
ck(25,'No negatividad, x=v≥0',s.Abs(v)>=0,s.S.true,'universal por casos')
ck(25,'No negatividad, x=−p<0',s.Abs(-p)>0,s.S.true,'universal por casos')
ck(26,'Cero único',s.solveset(s.Abs(x),x,domain=s.S.Reals),s.FiniteSet(0),'solución exacta')
for expr in [p,-p,s.Integer(0)]:
    chain('27–29','Simetría en '+str(expr),[s.Abs(-expr),s.Abs(expr)])
for aa,bb,label in [(v,w,'no negativos'),(v,-q,'primero no negativo'),(-p,w,'segundo no negativo'),(-p,-q,'ambos negativos')]:
    chain('30–36','Producto '+label,[s.Abs(aa*bb),s.Abs(aa)*s.Abs(bb)])
    ck('30–36','Forma '+label,s.Abs(aa*bb), aa*bb if label in ['no negativos','ambos negativos'] else -aa*bb,'caso universal, incluye factores cero donde corresponda')
for bb in [q,-q]:
    ck('37–39','Reconstruir a por divisor '+str(bb),(a/bb)*bb,a,'identidad universal b≠0')
    ck('37–39','Cociente '+str(bb),s.Abs(a/bb),s.Abs(a)/s.Abs(bb),'identidad universal')
    ck('37–39','Divisor abs no nulo '+str(bb),s.Abs(bb)>0,s.S.true,'restricción')
for zz in [v,-p]:
    ck('40–41','z≤|z| caso '+str(zz),zz<=s.Abs(zz),s.S.true,'universal por casos')
    ck('40–41','−z≤|z| caso '+str(zz),-zz<=s.Abs(zz),s.S.true,'universal por casos')
# Cota suma y pasos de sustitución. La prueba manual separa a+b≥0 / <0.
ck('42–43','Sumar dos cotas',(s.Abs(a)-a)+(s.Abs(b)-b),s.Abs(a)+s.Abs(b)-(a+b),'identidad; sumandos no negativos por L40–41')
chain('44–46','Extraer menos uno',[-a-b,-(a+b)])
ck('44–46','Sumar cotas opuestas',(s.Abs(a)+a)+(s.Abs(b)+b),s.Abs(a)+s.Abs(b)+(a+b),'identidad; sumandos no negativos')
for zz,label in [(v,'suma no negativa'),(-p,'suma negativa')]:
    ck('43–46','Abs suma '+label,s.Abs(zz),zz if label=='suma no negativa' else -zz,'caso universal')
for aa,bb in [(v,w),(v,-q),(-p,w),(-p,-q)]:
    # Universal: |t|≤M se verifica por −M≤t≤M; M=|a|+|b|.
    M=s.Abs(aa)+s.Abs(bb);t=aa+bb
    ck('42–46 adicional','Cota inferior '+str((aa,bb)),s.simplify(M+t)>=0,s.S.true,'triangular universal por signos')
    ck('42–46 adicional','Cota superior '+str((aa,bb)),s.simplify(M-t)>=0,s.S.true,'triangular universal por signos')
for ll,rr in [(s.Abs(5-2),s.Abs(5)+s.Abs(-2)),(s.Abs(3),s.Abs(5)+s.Abs(-2)),(s.Integer(3),s.Integer(5)+s.Abs(-2)),(s.Integer(3),s.Integer(5)+2),(s.Integer(3),s.Integer(7))]:
    ck('47–49','Desigualdad ejemplo',ll<=rr,s.S.true,'comparación')
ck(49,'Es estricta',s.Integer(3)<7,s.S.true,'comparación')
sol(50,'|x−2|=3',s.Abs(x-2),3,s.FiniteSet(-1,5))
for label,rhs,target in [('positiva',3,5),('negativa',-3,-1)]:
    for lam,L,R in [('51/53',x-2,rhs),('51/53',x-2+2,rhs+2),('52/54',x,rhs+2),('52/54',x,target)]:
        sol(lam,'Rama '+label,L,R,s.FiniteSet(target))
for xx in [5,-1]:
    chain('55–57','Sustituir '+str(xx),[s.Abs(s.Integer(xx)-2),s.Abs(s.Integer(xx-2)),s.Integer(3)])
cp=s.Symbol('c_pos',positive=True)
ck('58–60','|u|=c solución universal',s.solveset(s.Abs(u)-cp,u,domain=s.S.Reals),s.FiniteSet(-cp,cp),'parámetro positivo')
chain('59–60','Multiplicar ecuación negativa',[(-1)*(-u),u])
ck('59–60','Segundo miembro',(-1)*cp,-cp,'identidad')
ineq('61–63','|x−2|<3',s.Abs(x-2)<3,s.Interval.open(-1,5))
for lam,rel in [(62,s.And(-3+2<x-2+2,x-2+2<3+2)),(62,s.And(-3+2<x,x<3+2)),(63,s.And(-1<x,x<3+2)),(63,s.And(-1<x,x<5))]:
    ck(lam,'Doble desigualdad equivalente',s.reduce_inequalities(list(rel.args),x).as_set(),s.Interval.open(-1,5),'conjunto exacto')
ineq('64–66','Distancia menor general c>0',s.Abs(x)<cp,s.Interval.open(-cp,cp))
ck('65–66','Invertir sentido al multiplicar negativo',s.solve_univariate_inequality(-x<cp,x,relational=False),s.Interval.open(-cp,s.oo),'conjunto exacto')
ineq('67–71','|x−2|≥3',s.Abs(x-2)>=3,s.Union(s.Interval(-s.oo,-1),s.Interval(5,s.oo)))
for lam,rel,expected in [(68,x-2<=-3,s.Interval(-s.oo,-1)),(68,x-2+2<=-3+2,s.Interval(-s.oo,-1)),(69,x<=-3+2,s.Interval(-s.oo,-1)),(69,x<=-1,s.Interval(-s.oo,-1)),(70,x-2>=3,s.Interval(5,s.oo)),(70,x-2+2>=3+2,s.Interval(5,s.oo)),(71,x>=3+2,s.Interval(5,s.oo)),(71,x>=5,s.Interval(5,s.oo))]:
    ineq(lam,'Rama exterior',rel,expected)
ineq('72–74','Distancia mayor general c>0',s.Abs(x)>=cp,s.Union(s.Interval(-s.oo,-cp),s.Interval(cp,s.oo)))
ineq('73–74','Invertir ≥ al multiplicar negativo',-x>=cp,s.Interval(-s.oo,-cp))
sol(75,'|x|=0',s.Abs(x),0,s.FiniteSet(0))
sol(75,'|x|=−c_pos imposible',s.Abs(x),-cp,s.S.EmptySet)
ineq(76,'|x|<0 imposible',s.Abs(x)<0,s.S.EmptySet)
ineq(76,'|x|<negativo imposible',s.Abs(x)<-cp,s.S.EmptySet)
ineq(76,'|x|≤0',s.Abs(x)<=0,s.FiniteSet(0))
ineq('76 pie','|x|≤negativo imposible',s.Abs(x)<=-cp,s.S.EmptySet)
ineq(77,'|x|>negativo',s.Abs(x)>-cp,s.S.Reals)
ineq(77,'|x|≥negativo',s.Abs(x)>=-cp,s.S.Reals)
ineq(78,'|x|>0',s.Abs(x)>0,s.Union(s.Interval.open(-s.oo,0),s.Interval.open(0,s.oo)))
ineq(78,'|x|≥0',s.Abs(x)>=0,s.S.Reals)
sol('79–89','Ejercicio A original',s.Abs(2*x-1),5,s.FiniteSet(-2,3))
for label,rhs,target in [('positiva',5,3),('negativa',-5,-2)]:
    for L,R in [(2*x-1,rhs),(2*x-1+1,rhs+1),(2*x,rhs+1),(2*x,6 if rhs==5 else -4),(2*x/2,s.Rational(rhs+1,2)),(x,s.Rational(rhs+1,2)),(x,target)]:
        sol('79–85','A rama '+label,L,R,s.FiniteSet(target))
for xx in [3,-2]:
    chain('85–89','A comprobación '+str(xx),[s.Abs(2*s.Integer(xx)-1),s.Abs(s.Integer(2*xx)-1),s.Abs(s.Integer(2*xx-1)),s.Integer(5)])
ineq('90–92','Ejercicio B',s.Abs(x+1)<=2,s.Interval(-3,1))
for rel in [s.And(-2<=x+1,x+1<=2),s.And(-2-1<=x+1-1,x+1-1<=2-1),s.And(-2-1<=x,x<=2-1),s.And(-3<=x,x<=2-1),s.And(-3<=x,x<=1)]:
    ck('90–92','B doble desigualdad',s.reduce_inequalities(list(rel.args),x).as_set(),s.Interval(-3,1),'conjunto exacto')
for xx in [-3,1]:ck('92 adicional','B distancia del extremo '+str(xx),s.Abs(s.Integer(xx)+1),2,'extremos incluidos')
ineq('93–95','Ejercicio C tolerancia',s.Abs(x-20)<=2,s.Interval(18,22))
for rel in [s.And(-2<=x-20,x-20<=2),s.And(-2+20<=x-20+20,x-20+20<=2+20),s.And(-2+20<=x,x<=2+20),s.And(18<=x,x<=2+20),s.And(18<=x,x<=22)]:
    ck('93–95','C doble desigualdad',s.reduce_inequalities(list(rel.args),x).as_set(),s.Interval(18,22),'conjunto exacto')
for xx in [18,22]:ck('95 adicional','C distancia del extremo '+str(xx),s.Abs(s.Integer(xx)-20),2,'diferencia 2°C; temperatura en°C')
ck('96 adicional','Una función no inyectiva',s.Abs(-3),s.Abs(3),'dos entradas distintas, misma salida')
ck('96 adicional','Inversa f(x)=x+1 en x=2',s.Integer(2)-1,1,'contraejemplo: inversa 1 y recíproco 1/3')
ck('96 adicional','No confundir recíproco',s.Ne(1,s.Rational(1,3)),s.S.true,'inversa existe; denominador no nulo')
n=s.Symbol('n',integer=True,positive=True);r=s.Symbol('r',real=True,nonzero=True);a1=s.Symbol('a1',real=True)
ck(97,'Geométrica caso inicial',(a1*r**(n-1)).subs(n,1),a1,'recordatorio de tomos anteriores')
ck(97,'Geométrica recurrencia',a1*r**n,r*(a1*r**(n-1)),'identidad n≥1,r≠0')
for k in [2,3,4]:ck('97 adicional','Razón cero por recurrencia término '+str(k),s.Integer(0)*a1 if k==2 else s.Integer(0)*0,0,'sin evaluar 0^0')
sol(97,'|x|=−2 imposible',s.Abs(x),-2,s.S.EmptySet)
assert all(vv['coincide'] for vv in rows),[vv for vv in rows if not vv['coincide']]
obj=dict(pieza='E-0014-13',laminas_leidas=99,comprobaciones=len(rows),coinciden=len(rows),discrepancias_de_resultado=0,defectos_de_restriccion='Leyenda L21 omite −1≤x y x≤3; figura y definición principal sí los respetan.',detalle=rows,nota='No son ejercicios distintos. Incluye identidades, conjuntos exactos, casos universales y controles adicionales identificados. No certifica cada píxel, edición ni reproducción.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
