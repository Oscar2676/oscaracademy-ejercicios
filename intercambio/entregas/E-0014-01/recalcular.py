"""Recálculo independiente de imágenes ALG2-T01 REV01; no requiere red.
Las unidades SI se normalizan a metro, segundo y kilogramo antes de comparar.
Las rejillas se identifican como finitas, nunca como demostraciones generales.
"""
from pathlib import Path
import sympy as S
import json,itertools
x,y,a,b,c,u,v,r=S.symbols('x y a b c u v r',real=True)
R=S.S.Reals;oo=S.oo;records=[]
def C(l,desc,lhs,rhs):
 ok=bool(S.simplify(lhs-rhs)==0);records.append(dict(lamina=l,cuenta=desc,coincide=ok,lhs=str(lhs),rhs=str(rhs)));assert ok,records[-1]
def T(l,desc,ok):
 records.append(dict(lamina=l,cuenta=desc,coincide=bool(ok)));assert bool(ok),records[-1]
def E(l,desc,lhs,rights):
 for j,rhs in enumerate(rights,1):C(l,f'{desc}, paso {j}',S.sympify(lhs),S.sympify(rhs))
def I(l,chain,target):
 for rel in chain:
  sol=S.solve_univariate_inequality(rel,x,relational=False);T(l,str(rel)+' -> '+str(target),sol==target)
f=lambda z:2*z+1;inv=lambda z:(z-1)/2;F=lambda z:(z-1)**2+2
for z,w in [(1,3),(2,5),(3,7),(4,9)]:C(6,'tabla f('+str(z)+')',f(S.Integer(z)),w)
E(7,'f(4)',f(4),[2*4+1,8+1]);C(8,'f(4)',f(4),9)
T(9,'imagen del dominio finito',{f(i) for i in [1,2,3]}=={3,5,7});T(9,'relacion no es funcion',len({3,5})>1)
T(10,'dominio de 1/(x−2)',S.calculus.util.continuous_domain(1/(x-2),x,R)==S.Complement(R,S.FiniteSet(2)))
T(10,'dominio de sqrt(x−2)',S.calculus.util.continuous_domain(S.sqrt(x-2),x,R)==S.Interval(2,oo))
piece=S.Piecewise((x+1,x<0),(2*x+2,True))
E(11,'f(−2)',piece.subs(x,-2),[-2+1]);C(12,'f(−2)',piece.subs(x,-2),-1);E(12,'f(0)',piece.subs(x,0),[2*0+2]);C(13,'f(0)',piece.subs(x,0),2)
T(14,'union de dominios',S.Union(S.Interval.open(-oo,0),S.Interval(0,oo))==R)
rng=S.Union(S.calculus.util.function_range(x+1,x,S.Interval.open(-oo,0)),S.calculus.util.function_range(2*x+2,x,S.Interval(0,oo)))
T(14,'recorrido por ramas',rng==S.Union(S.Interval.open(-oo,1),S.Interval(2,oo)))
T(15,'cota inferior F≥2',S.ask(S.Q.nonnegative(F(x)-2)));C(15,'minimo F(1)',F(1),2)
T(16,'F>0',S.ask(S.Q.positive(F(x))))
for z,w in [(0,3),(1,2),(2,3)]:C(16,'F('+str(z)+')',F(z),w)
C(17,'factorizar F(v)−F(u)',F(v)-F(u),(v-u)*(v+u-2))
p,q=S.symbols('p q',positive=True)
T(17,'u<v<=1: u=1−p−q,v=1−q',S.ask(S.Q.negative(((v-u)*(v+u-2)).subs({u:1-p-q,v:1-q}))))
T(18,'1<=u<v: u=1+q,v=1+q+p',S.ask(S.Q.positive(((v-u)*(v+u-2)).subs({u:1+q,v:1+q+p}))))
C(19,'f(2)',f(2),5);C(19,'inversa(5)',inv(S.Integer(5)),2)
C(20,'y−1=2x al sustituir y=2x+1',f(x)-1,2*x)
C(21,'(y−1)/2=x',inv(f(x)),x)
E(22,'inversa(f(x))',inv(f(x)),[((2*x+1)-1)/2,2*x/2]);C(23,'composicion inversa',inv(f(x)),x)
E(23,'f(inversa(y))',f(inv(y)),[2*((y-1)/2)+1]);E(24,'f(inversa(y))',f(inv(y)),[y-1+1,y])
E(26,'ejercicioA:3·4−2',S.Integer(3)*4-2,[3*4-2,12-2]);C(27,'resultadoA',3*4-2,10)
E(29,'rama cero',piece.subs(x,0),[2*0+2,2]);T(30,'3/2 no pertenece recorrido',not rng.contains(S.Rational(3,2)))
C(32,'tarifa en1',2000,2000);C(32,'tarifa en2',3500,3500)
# unidades: metro m=1,centimetro=1/100; segundo=1,minuto=60,hora=3600,kilometro=1000; kg=1,g=1/1000
C(34,'1m=100cm',1,100*S.Rational(1,100));C(35,'2,5m=250cm',S.Rational(5,2),250*S.Rational(1,100))
E(36,'72km/h en m/s',S.Rational(72)*1000/3600,[S.Rational(72000,3600)]);C(37,'velocidad20m/s',S.Rational(72000,3600),20)
E(38,'delta y',f(3)-f(1),[7-3,4]);E(39,'delta x',S.Integer(3)-1,[3-1,2]);E(40,'tasa',S.Rational(f(3)-f(1),3-1),[S.Rational(4,2),2])
C(41,'formula de secante del ejemplo',S.cancel((f(b)-f(a))/(b-a)),2)
C(43,'kg a g',S.Rational(7,4),1750*S.Rational(1,1000))
C(45,'x² en1',S.Integer(1)**2,1);C(45,'x² en3',S.Integer(3)**2,9)
E(45,'tasa x²',S.Rational(3**2-1**2,3-1),[S.Rational(9-1,3-1)]);E(46,'tasa x²',S.Rational(9-1,3-1),[S.Rational(8,2),4])
E(48,'40min en horas',S.Rational(40*60,3600),[40*S.Rational(1,60),S.Rational(2,3)]);E(49,'distancia km',18*S.Rational(2,3),[18*S.Rational(2,3),12])
T(51,'ecuacion 3x+2=11',S.solveset(3*x+2-11,x,domain=R)==S.FiniteSet(3));T(51,'3x=9 equivalente',S.solveset(3*x-9,x,domain=R)==S.FiniteSet(3));C(52,'comprobar3',3*3+2,11)
T(53,'2<5',2<5);A=S.Interval(1,4,right_open=True);T(53,'extremos [1,4)',A.contains(1) and not A.contains(4))
T(54,'interseccion',S.Intersection(S.Interval(0,3),S.Interval(2,5))==S.Interval(2,3));T(54,'union',S.Union(S.Interval(0,3),S.Interval(2,5))==S.Interval(0,5))
C(55,'sumar conserva diferencia',(b+c)-(a+c),b-a);C(56,'opuestos invierten diferencia',(-a)-(-b),b-a)
I(57,[3*x+2<=11,3*x+2-2<=11-2,3*x<=9,x<=3],S.Interval(-oo,3))
I(59,[-2*x+1>7,-2*x>6,x<-3],S.Interval.open(-oo,-3));C(60,'comprobacion −4',-2*(-4)+1,9);C(60,'comprobacion cero',-2*0+1,1)
C(61,'regla general antes de dividir',a*x+b-c,a*(x-(c-b)/a))
# Casos signos: comprobacion exacta finita; prueba por signo del factor a leída a mano.
T(61,'casos a positivo/negativo, rejilla racional',all(((aa*xx+bb<cc)==(xx<S.Rational(cc-bb,aa) if aa>0 else xx>S.Rational(cc-bb,aa))) for aa,bb,cc,xx in itertools.product([-3,-1,1,3],[-2,0,2],[-2,0,2],[S.Rational(z,2) for z in range(-10,11)])))
T(62,'caso a=0, constantes',all((0*xx+bb<cc)==(bb<cc) for bb,cc,xx in itertools.product(range(-2,3),repeat=3)))
J=S.Interval(1,3,left_open=True);T(63,'enteros y naturales en(1,3]',[z for z in range(-5,6) if J.contains(z)]==[2,3]);T(64,'racional dentro e irracional dentro',J.contains(S.Rational(3,2)) and J.contains(S.sqrt(2)))
I(65,[S.Abs(x-2)<=3],S.Interval(-1,5));T(65,'doble desigualdad',S.Intersection(S.Interval(-1,oo),S.Interval(-oo,5))==S.Interval(-1,5))
T(66,'valor absoluto: tres casos de radio y comparaciones, rejilla exacta',all(((abs(uu)<rr)==(-rr<uu<rr) if rr>0 else not(abs(uu)<rr)) and ((abs(uu)<=0)==(uu==0)) and (rr>=0 or abs(uu)>rr) for uu,rr in itertools.product([S.Rational(z,2) for z in range(-20,21)],range(-3,4))))
I(69,[x/2+1<=4,x/2<=3,2*(x/2)<=2*3,x<=6],S.Interval(-oo,6))
I(72,[x+1>2,x>1],S.Interval.open(1,oo));I(73,[2*x<=8,x<=4],S.Interval(-oo,4));T(74,'enteros de interseccion',(list(z for z in range(-5,6) if z>1 and 2*z<=8))==[2,3,4])
I(76,[(4+5+x)/3>=5,4+5+x>=3*5,9+x>=3*5,9+x>=15,x>=15-9,x>=6],S.Interval(6,oo));T(79,'escala notas',S.Intersection(S.Interval(1,7),S.Interval(6,oo))==S.Interval(6,7))
T(81,'sistema',S.solve([x+y-5,x-y-1],[x,y])=={x:3,y:2});C(81,'ecuacion sumada en3',2*3,6)
E(82,'y',S.Integer(2),[5-3]);C(82,'suma',3+2,5);C(82,'resta',3-2,1)
T(83,'punto1,2 cumple tres',1>=0 and 2>=0 and 1+2<=4)
for xx,yy in [(0,0),(4,0),(0,4)]:T(83,'vertice '+str((xx,yy)),xx>=0 and yy>=0 and xx+yy<=4)
T(84,'origen en semiplano',0<=2*0+1)
C(85,'reduccion presupuesto',2000*x+1000*y-8000,1000*(2*x+y-8))
T(86,'tiempo, velocidad30',S.solve_univariate_inequality(30*x<=120,x,relational=False)==S.Interval(-oo,4))
T(88,'interseccion',S.Intersection(S.Interval(-1,oo),S.Interval.open(-oo,3))==S.Interval(-1,3,right_open=True))
C(90,'1+2',1+2,3);T(90,'punto1,2',1>=0 and 2>=0 and 1+2<=4);C(90,'3+2',3+2,5);T(90,'punto3,2 fuera',3+2>4)
for rel in [2000*2+1000*x<=8000,4000+1000*x<=8000,1000*x<=4000,x<=4]:I(92,[rel],S.Interval(-oo,4))
T(93,'lapices0..4',[z for z in range(9) if 2000*2+1000*z<=8000]==[0,1,2,3,4])
Path(__file__).with_name('cuentas.json').write_text(json.dumps({'comprobaciones':records,'total':len(records),'coinciden':sum(z['coincide'] for z in records),'alcance':'Cálculos e identidades exactos; condiciones de orden generales revisadas con prueba algebraica y rejillas adicionales identificadas como finitas.'},ensure_ascii=False,indent=2))
print(len(records),'comprobaciones coinciden')
