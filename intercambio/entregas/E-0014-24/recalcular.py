"""Revisión P-0014/24. Python3+SymPy. Solo genera cuentas.json junto al script.
La discrepancia prevista de L16 es un contraejemplo al alcance general,
no un fallo en el caso2×2. Los ensayos finitos no prueban teoremas generales.
"""
import json,itertools
from pathlib import Path
import sympy as s
R=[]
def check(l,n,a,b):
 if isinstance(a,s.MatrixBase):z=a-b;good=all(s.simplify(t)==0 for t in z)
 elif isinstance(a,(set,frozenset,s.Set)):good=a==b;z='igual' if good else 'distinto'
 elif isinstance(a,bool) or a is s.true or a is s.false:good=a==b;z=str(good)
 else:z=s.simplify(s.sympify(a)-s.sympify(b));good=z==0
 R.append(dict(lamina=l,cuenta=n,obtenido=str(a),esperado=str(b),residuo=str(z),coincide=bool(good)))
def chain(l,n,*xs):
 for j,(a,b) in enumerate(zip(xs,xs[1:]),1):check(l,f'{n}, paso{j}',a,b)
a,b,c,d,k,t=s.symbols('a b c d k t',real=True)
A=s.Matrix([[a,b],[c,d]]);B=s.Matrix(2,2,s.symbols('b:4'));C=s.Matrix(2,2,s.symbols('c:4'));I=s.eye(2);D=a*d-b*c
check('4','dimensiones del ejemplo',s.Matrix([[1,2,3],[4,5,6]]).shape==(2,3),True)
check('5','identidad orden3',s.eye(3),s.Matrix([[1,0,0],[0,1,0],[0,0,1]]))
for l,n,izq,der in [('7–8','suma conmutativa',A+B,B+A),('9','suma asociativa',(A+B)+C,A+(B+C)),('10','distributividad escalar',k*(A+B),k*A+k*B),('11–12','opuesto',A+(-A),s.zeros(2)),('13','suma escalares',(k+t)*A,k*A+t*A),('14','asociar escalares',k*(t*A),(k*t)*A),('17','doble traspuesta',A.T.T,A),('18–19','trasponer producto',(A*B).T,B.T*A.T)]:check(l,n,izq,der)
M=s.Matrix(2,3,s.symbols('m:6'));N=s.Matrix(3,2,s.symbols('n:6'))
for i in range(2):
 for j in range(2):check('15',f'producto rectangular entrada{i+1}{j+1}',(M*N)[i,j],sum(M[i,z]*N[z,j] for z in range(3)))
check('16','AB12 en caso2×2',(A*B)[0,1],A[0,0]*B[0,1]+A[0,1]*B[1,1])
check('16','BA12 en caso2×2',(B*A)[0,1],B[0,0]*A[0,1]+B[0,1]*A[1,1])
E13=s.zeros(3);E13[0,2]=1;E32=s.zeros(3);E32[2,1]=1
check('16','CONTRAEJEMPLO: sin limitar a2×2, AB12', (E13*E32)[0,1],E13[0,0]*E32[0,1]+E13[0,1]*E32[1,1])
check('20','diagonal',s.diag(2,-3).is_diagonal(),True)
adj=s.Matrix([[d,-b],[-c,a]])
check('21–24','adjunta',A.adjugate(),adj)
for i in range(2):
 for j in range(2):
  check('21',f'menor{i+1}{j+1}',A.minor(i,j),[[d,c],[b,a]][i][j])
  check('21',f'cofactor{i+1}{j+1}',A.cofactor(i,j),(-1)**(i+j)*A.minor(i,j))
check('25','A por adjunta',A*adj,s.Matrix([[D,0],[0,D]]))
check('26','adjunta por A',adj*A,D*I)
check('27–28','inversa derecha, D≠0',A*(adj/D),I)
check('27–28','inversa izquierda, D≠0',(adj/D)*A,I)
u=s.Matrix([1,1]);v=s.Matrix([1,-1]);P=s.Matrix.hstack(u,v);w=3*u+v
check('29,32','independencia base',P.det(),-2)
check('32','3u+v',w,s.Matrix([4,2]))
check('32','coordenadas nuevas',P.inv()*w,s.Matrix([3,1]))
check('33','AP=PB',A*P,P*(P.inv()*A*P))
AA=s.Matrix([[1,2],[3,4]]);BB=s.Matrix([[4,1],[2,5]]);out=AA+BB
for i in range(2):
 for j in range(2):chain('34–38',f'suma{i+1}{j+1}',out[i,j],AA[i,j]+BB[i,j],[[5,3],[5,9]][i][j])
rank=s.Matrix([[1,2],[2,4]])
check('39–41','F2=2F1',rank[1,:],2*rank[0,:]);check('40','F2−2F1',rank[1,:]-2*rank[0,:],s.zeros(1,2));check('41','rango',rank.rank(),1)
check('31','pivotes y cota en ejemplo',len(rank.rref()[1])==1 and rank.rank()<=min(rank.shape),True)
for l,n,vals in [('43–44','día1',[2*1000+3*1500,2000+4500,6500]),('44–45','día2',[4*1000+1*1500,4000+1500,5500])]:chain(l,n,*vals)
check('42–45','ingresos matriciales',s.Matrix([[2,3],[4,1]])*s.Matrix([1000,1500]),s.Matrix([6500,5500]))
# Conjuntos: cuentas de la pieza y tablas de pertenencia exhaustivas.
U={1,2,3,4};S={1,2,3};T={3,4}
check('47','pares de2 a8',{x for x in range(9) if x%2==0 and 2<=x<=8},{2,4,6,8})
check('48','pertenencia',4 in {2,4,6,8} and 5 not in {2,4,6,8},True)
check('52','subconjunto del universo',{1,3}<=U,True)
check('52','conjunto de conjuntos',len({frozenset({1}),frozenset({1,3})}),2)
check('53','potencia de dos elementos',set(map(frozenset,[[],['a'],['b'],['a','b']])),{frozenset(z) for n in range(3) for z in itertools.combinations(['a','b'],n)})
check('53','cardinal potencia',2**2,4);check('54','cardinal cuatro pares',len({2,4,6,8}),4)
for l,n,izq,der in [('55,69–70','unión',S|T,U),('55,69–70','intersección',S&T,{3}),('56','diferencia',S-T,{1,2}),('56','diferencia simétrica',S^T,{1,2,4}),('57','complemento',U-{1,3},{2,4}),('71–72','complemento B',{1,2,3,4,5}-{2,4},{1,3,5})]:check(l,n,izq,der)
pb,qb,rb=s.symbols('p q r')
from sympy.logic.boolalg import And,Or,Not,Implies,Equivalent
laws=[('49','subconjunto',Implies(pb,qb),Or(Not(pb),qb)),('50–51','transitividad',Implies(And(Implies(pb,qb),Implies(qb,rb)),Implies(pb,rb)),s.true),('58','idempotencia unión',Or(pb,pb),pb),('58','idempotencia intersección',And(pb,pb),pb),('59','conmutar unión',Or(pb,qb),Or(qb,pb)),('59','conmutar intersección',And(pb,qb),And(qb,pb)),('60','asociar unión',Or(Or(pb,qb),rb),Or(pb,Or(qb,rb))),('60','asociar intersección',And(And(pb,qb),rb),And(pb,And(qb,rb))),('61','distribuir intersección',And(pb,Or(qb,rb)),Or(And(pb,qb),And(pb,rb))),('61','dual distributiva',Or(pb,And(qb,rb)),And(Or(pb,qb),Or(pb,rb))),('62','unión vacío',Or(pb,False),pb),('62','intersección universo',And(pb,True),pb),('62','intersección vacío',And(pb,False),s.false),('62','unión universo',Or(pb,True),s.true),('63','unión complemento',Or(pb,Not(pb)),s.true),('63','intersección complemento',And(pb,Not(pb)),s.false),('63','doble complemento',Not(Not(pb)),pb),('64','De Morgan unión',Not(Or(pb,qb)),And(Not(pb),Not(qb))),('65','De Morgan intersección',Not(And(pb,qb)),Or(Not(pb),Not(qb)))]
for l,n,izq,der in laws:check(l,n,s.simplify_logic(Equivalent(izq,der))==s.true,True)
check('67','tres regiones',len(S|T),len(S-T)+len(S&T)+len(T-S))
check('67','intersección contada dos veces',len(S)+len(T),len(S-T)+2*len(S&T)+len(T-S))
check('68','inclusión-exclusión',len(S|T),len(S)+len(T)-len(S&T))
chain('73–74','talleres',18+14-6,32-6,26)
# Valor absoluto: identidades exactas y conjuntos solución.
x,y,h=s.symbols('x y h',real=True);yn=s.symbols('yn',real=True,nonzero=True)
for l,n,izq,der in [('76','opuesto4',s.Abs(-4),4),('76','valor4',s.Abs(4),4),('79','opuesto general',s.Abs(-x),s.Abs(x)),('79','producto',s.Abs(x*y),s.Abs(x)*s.Abs(y)),('80','cociente',s.Abs(x/yn),s.Abs(x)/s.Abs(yn)),('80','raíz principal',s.sqrt(x**2),s.Abs(x))]:check(l,n,izq,der)
for z in (-4,0,4):check('77',f'gráfica en{z}',s.Abs(z),abs(z))
for z in (-2,0,2,6):check('78',f'traslado en{z}',s.Abs(z-2)+1,{ -2:5,0:3,2:1,6:5}[z])
# Prueba por signos de la triangular, incluyendo ceros (casos simbólicos).
for sx,sy in itertools.product((-1,1),repeat=2):
 X,Y=s.symbols('X Y',nonnegative=True)
 check('81–82',f'triangular caso signos{sx},{sy}',s.ask(s.Q.nonnegative(X+Y-s.Abs(sx*X+sy*Y))) if sx==sy else s.simplify((X+Y)**2-(sx*X+sy*Y)**2)>=0,True)
check('83,87–89','ecuación',s.solveset(s.Abs(x-2)-5,x,domain=s.S.Reals),s.FiniteSet(-3,7))
check('89','sustitución7',s.Abs(7-2),5);check('89','sustitución−3',s.Abs(-3-2),5)
check('90–92','desigualdad',s.solve_univariate_inequality(s.Abs(2*x-1)<3,x,relational=False),s.Interval.open(-1,2))
check('93–94','tolerancia',s.solve_univariate_inequality(s.Abs(x-50)<=s.Rational(1,5),x,relational=False),s.Interval(s.Rational(249,5),s.Rational(251,5)))
check('94','extremo inferior',s.Rational('49.8')-50,-s.Rational(1,5));check('94','extremo superior',s.Rational('50.2')-50,s.Rational(1,5))
for r in (-1,0,2):
 for op in ('<','<=','>','>='):
  cond={'<':s.Abs(x)<r,'<=':s.Abs(x)<=r,'>':s.Abs(x)>r,'>=':s.Abs(x)>=r}[op]
  if r<0:expected=s.S.EmptySet if op in ('<','<=') else s.S.Reals
  elif r==0:expected={'<':s.S.EmptySet,'<=':s.FiniteSet(0),'>':s.S.Reals-s.FiniteSet(0),'>=':s.S.Reals}[op]
  else:expected={'<':s.Interval.open(-r,r),'<=':s.Interval(-r,r),'>':s.S.Reals-s.Interval(-r,r),'>=':s.S.Reals-s.Interval.open(-r,r)}[op]
  check('84–86',f'radio{r} operador{op}',s.solve_univariate_inequality(cond,x,relational=False),expected)
fallos=[z for z in R if not z['coincide']]
result=dict(pieza='E-0014-24',comprobaciones=len(R),coinciden=len(R)-len(fallos),discrepancias=len(fallos),nota='Única discrepancia prevista: L16 aplicada sin hipótesis2×2; es correcta en ese caso.',cuentas=R)
Path(__file__).with_name('cuentas.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(len(R),'comprobaciones;',len(fallos),'discrepancias');print([z['cuenta'] for z in fallos])
assert len(fallos)==1 and fallos[0]['cuenta'].startswith('CONTRAEJEMPLO')
