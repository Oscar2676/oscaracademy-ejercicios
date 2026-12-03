"""P-0014/25, Python3+SymPy. Solo genera cuentas.json junto al script.
Los casos finitos de inducción/reindexación son controles adicionales;
la prueba general se revisa a mano en informe.md.
"""
import sympy as s
import itertools,json,math
from pathlib import Path
a,b,x=s.symbols('a b x',real=True);R=[]
def eq(l,n,A,B):
 A,B=s.sympify(A),s.sympify(B);z=s.simplify(s.expand(A-B))
 R.append(dict(lamina=l,cuenta=n,izquierda=str(A),derecha=str(B),residuo=str(z),coincide=bool(z==0)))
def ok(l,n,test,ev):R.append(dict(lamina=l,cuenta=n,evidencia=ev,coincide=bool(test)))
def chain(l,n,*xs):
 for j,(A,B) in enumerate(zip(xs,xs[1:]),1):eq(l,f'{n}, paso{j}',A,B)
chain('3–12','cuadrado',(a+b)**2,a*a+a*b+b*a+b*b,a**2+2*a*b+b**2)
for n,A,B in [('pieza1',a*a,a**2),('pieza2',b*a,a*b),('pieza3',a*b,a*b),('pieza4',b*b,b**2),('doblecruzado',a*b+a*b,2*a*b)]:eq('5–8',n,A,B)
chain('3,10','cuadrado numérico',(3+2)**2,9+6+6+4,25)
for fac in [(a,a,a),(a,a,b),(a,b,a),(b,a,a),(a,b,b),(b,a,b),(b,b,a),(b,b,b)]:
 nb=fac.count(b);eq('14–18','pieza'+str(fac),s.prod(fac),a**(3-nb)*b**nb)
chain('19–21','cubo',(a+b)**3,(a*a+2*a*b+b*b)*(a+b),a**3+a*a*b+2*a*a*b+2*a*b*b+a*b*b+b**3,a**3+3*a*a*b+3*a*b*b+b**3)
chain('13,19','cubo numérico',(2+1)**3,8+12+6+1,27)
for n in (3,4):
 words=list(itertools.product('ab',repeat=n))
 for r in range(n+1):
  group=[w for w in words if w.count('b')==r]
  eq('23–29,33,36,42',f'conteo n{n} r{r}',len(group),s.binomial(n,r))
  for w in group:ok('23–28',f'palabra {w}',w.count('a')==n-r and w.count('b')==r,'producto a^(n−r)b^r')
chain('30–32','elegir2de4',s.Rational(12,2),6,s.binomial(4,2))
for n,v in ((0,1),(1,1),(2,2),(4,24)):eq('31',f'{n}!',s.factorial(n),v)
for n in range(5):
 for r in range(n+1):eq('33',f'Pascal fila{n} entrada{r}',s.binomial(n,r),[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]][n][r])
chain('34','Pascal ejemplo',s.binomial(4,2),s.binomial(3,1)+s.binomial(3,2),3+3,6)
for n in range(1,7):
 terms=[s.binomial(n,r)*a**(n-r)*b**r for r in range(n+1)]
 eq('37–43',f'binomio y extremos n{n}',(a+b)**n,sum(terms))
 eq('40–41',f'extremos separados n{n}',(a+b)**n,a**n+sum(terms[1:-1])+b**n)
 eq('41,79',f'a0 n{n}',((a+b)**n).subs(a,0),b**n)
 eq('41,79',f'b0 n{n}',((a+b)**n).subs(b,0),a**n)
 eq('44–46',f'resta n{n}',(a-b)**n,sum(s.binomial(n,r)*a**(n-r)*(-1)**r*b**r for r in range(n+1)))
 eq('64–65',f'suma coeficientes n{n}',sum(s.binomial(n,r) for r in range(n+1)),2**n)
 for r in range(1,n+1):eq('74–78',f'Pascal general n{n}r{r}',s.binomial(n,r)+s.binomial(n,r-1),s.binomial(n+1,r))
 left=sum(s.binomial(n,r)*a**(n-r)*b**(r+1) for r in range(n+1))
 right=sum(s.binomial(n,j-1)*a**(n+1-j)*b**j for j in range(1,n+2))
 eq('75',f'reindexación n{n}',left,right)
 eq('74–78',f'paso inductivo n{n}',(a+b)*sum(terms),a**(n+1)+sum((s.binomial(n,r)+s.binomial(n,r-1))*a**(n+1-r)*b**r for r in range(1,n+1))+b**(n+1))
chain('46','resta numérica',(2-1)**3,8-12+6-1,1)
chain('50–51','T3',s.binomial(5,2)*(2*x)**3*(-1)**2,10*8*x**3,80*x**3)
eq('52','central6',s.binomial(6,3)*a**3*b**3,20*a**3*b**3)
eq('53','central5a',s.binomial(5,2)*a**3*b**2,10*a**3*b**2);eq('53','central5b',s.binomial(5,3)*a**2*b**3,10*a**2*b**3)
for r in range(7):eq('54–56',f'potencias independientes r{r}',(x**2)**(6-r)*(2/x)**r,2**r*x**(12-3*r))
eq('56','índice independiente',s.solve(12-3*x,x)[0],4)
chain('57','T5 constante',s.binomial(6,4)*2**4,15*16,240)
eq('57','verificación por expansión',s.expand((x**2+2/x)**6).coeff(x,0),240)
chain('58–59','coeficiente x3',s.binomial(7,3)*2**3,35*8,280)
eq('59','verificación coeficiente',s.expand((1+2*x)**7).coeff(x,3),280)
Q=s.Rational
vals=['1','0.1','0.004','0.00008','0.0000008','0.0000000032']
for r,v in enumerate(vals):eq('62',f'fila decimal{r}',s.binomial(5,r)*Q(1,50)**r,Q(v))
chain('61–63','factor exacto',Q(51,50)**5,sum(Q(v) for v in vals),Q('1.1040808032'))
chain('63','aproximación lineal',1+Q('0.1'),Q('1.1'))
chain('63','aproximación cuadrática',Q('1.1')+Q('0.004'),Q('1.104'))
eq('63','resto exacto',Q(51,50)**5-Q('1.104'),Q('0.0000808032'))
p=Q(1,3)
for w in set(itertools.permutations('EEFF')):
 eq('67','orden'+''.join(w),s.prod(p if c=='E' else 1-p for c in w),Q(4,81))
chain('68','exactamente2',s.binomial(4,2)*p**2*(1-p)**2,6*Q(4,81),Q(24,81),Q(8,27))
eq('69','suma de distribución',sum(s.binomial(4,r)*p**r*(1-p)**(4-r) for r in range(5)),1)
alpha=s.symbols('alpha',real=True);r=s.symbols('r',integer=True,nonnegative=True)
eq('84','recurrencia por producto',s.prod(alpha-j for j in range(4))/s.factorial(4),((alpha-3)/4)*(s.prod(alpha-j for j in range(3))/s.factorial(3)))
eq('85','límite razón coeficientes',s.limit(s.Abs((alpha-r)/(r+1)),r,s.oo),1)
cs=[s.binomial(Q(1,2),j) for j in range(5)]
for j,v in enumerate([1,Q(1,2),-Q(1,8),Q(1,16),-Q(5,128)]):eq('93–95',f'coeficiente raíz{j}',cs[j],v)
for j in range(3):eq('93–94',f'recurrencia raíz{j}',cs[j+1],(Q(1,2)-j)/(j+1)*cs[j])
f=s.Function('f')(x);g=f*(1+x)**(-alpha)
eq('91','derivada auxiliar',s.diff(g,x),(1+x)**(-alpha-1)*((1+x)*s.diff(f,x)-alpha*f))
eq('90–92','potencia satisface ecuación', (1+x)*s.diff((1+x)**alpha,x)-alpha*(1+x)**alpha,0)
chain('95–97','S2',1+Q(1,8)-Q(1,128),Q(143,128))
eq('95–97','primer omitido',Q(1,4)**3/16,Q(1,1024))
err=s.sqrt(Q(5,4))-Q(143,128)
ok('96–97','cota exacta del error',bool(err>0) and bool(err<Q(1,1024)),str(err))
# Magnitudes estrictamente decrecientes: razón para r≥1 es (r−1/2)/(4(r+1))<1/4.
for j in range(1,6):ok('95–96',f'decrecimiento adicional r{j}',abs(cs[j] if j<5 else s.binomial(Q(1,2),j))*Q(1,4)**j>abs(s.binomial(Q(1,2),j+1))*Q(1,4)**(j+1),'control de magnitud; argumento general en informe')
fallos=[z for z in R if not z['coincide']]
result=dict(pieza='E-0014-25',comprobaciones=len(R),coinciden=len(R)-len(fallos),discrepancias=len(fallos),cuentas=R)
Path(__file__).with_name('cuentas.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(len(R),'comprobaciones;',len(fallos),'discrepancias');assert not fallos,fallos
