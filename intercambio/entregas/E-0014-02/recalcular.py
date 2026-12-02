"""Recálculo independiente de las 86 láminas JPG del Tomo 2.

Transcripción manual de expresiones vistas; no es extracción OCR.
Python 3 + SymPy. Escribe únicamente cuentas.json al lado de este archivo.
Las comprobaciones simbólicas no certifican animación, tamaño o editabilidad.
"""
from pathlib import Path
import json
import sympy as s

x, n, u, t, h, k = s.symbols('x n u t h k', real=True)
a = s.Symbol('a', real=True, nonzero=True)
b, c, r1, r2 = s.symbols('b c r1 r2', real=True)
A, C = s.symbols('A C', real=True)
B, D = s.symbols('B D', real=True, nonzero=True)
R = s.Rational
rows = []

def check(lam, title, got, expected, kind='cuenta'):
    if got == expected:
        ok = True
    elif isinstance(got, (set, s.Set)) or isinstance(expected, (set, s.Set)):
        ok = got == expected
    elif isinstance(got, (bool, s.logic.boolalg.BooleanAtom)):
        ok = bool(got) == bool(expected)
    else:
        ok = s.simplify(got - expected) == 0
    rows.append(dict(lamina=lam, tipo=kind, cuenta=title,
                     obtenido=str(got), esperado=str(expected), coincide=bool(ok)))

def eq(lam, title, lhs, rhs):
    check(lam, title, lhs, rhs, 'identidad')

def roots(lam, expr, expected, var=x):
    check(lam, str(expr)+' = 0 en R', s.solveset(expr, var, domain=s.S.Reals),
          s.FiniteSet(*expected), 'conjunto solución')

def chain(lam, exprs, title):
    for j in range(len(exprs)-1):
        eq(lam, title+f' · transición {j+1}', exprs[j], exprs[j+1])

f = x*x-4*x+3
for z,y in [(1,0),(2,-1),(3,0),(0,3),(-1,8),(5,8)]:
    check('4–5,11,49', f'f({z})', f.subs(x,z), y)
eq(5, 'Forma de vértice', f, (x-2)**2-1)
eq('6,30', 'Forma general / vértice', a*x*x+b*x+c,
   a*(x+b/(2*a))**2+c-b*b/(4*a))
eq('7,34', 'Expansión de forma factorizada', a*(x-r1)*(x-r2),
   a*x*x-a*(r1+r2)*x+a*r1*r2)
eq(8, 'Diferencia de cuadrados', (x-3)*(x+3), x*x-9)
eq(8, 'Cuadrado de binomio', (x+2)**2, x*x+4*x+4)
chain('9–10', [2*x*x+7*x+3,2*x*x+6*x+x+3,
                2*x*(x+3)+(x+3),(2*x+1)*(x+3)], 'Factorizar por agrupación')
eq(11, 'Factorización y raíces de la figura', f, (x-1)*(x-3))
roots(11, f, [1,3])
chain('12–13', [x*x+6*x+5,x*x+6*x-(-5),
                x*x+6*x+9-(-5+9),(x+3)**2-4], 'Residuos de ecuaciones equivalentes')
roots('12–14', x*x+6*x+5, [-5,-1])
roots(14, (x+3)**2-4, [-5,-1])
check(14, '2−3', s.Integer(2)-3,-1)
check(14, '−2−3', -s.Integer(2)-3,-5)

# Deducción: comparar residuos multiplicados por los factores no nulos
# evita confundir equivalencia de ecuaciones con igualdad literal de residuos.
E=a*x*x+b*x+c
E2=x*x+b/a*x+c/a
E3=x*x+b/a*x-(-c/a)
E4=x*x+b/a*x+b*b/(4*a*a)-(-c/a+b*b/(4*a*a))
E5=(x+b/(2*a))**2-(b*b-4*a*c)/(4*a*a)
E6=(2*a*x+b)**2-(b*b-4*a*c)
eq(15,'Dividir ecuación por a≠0', E/a,E2)
eq(16,'Restar c/a',E2,E3)
eq(16,'Añadir b²/(4a²)',E3,E4)
eq(17,'Reconocer cuadrado / denominador común',E4,E5)
eq(17,'Multiplicar por (2a)²≠0',4*a*a*E5,E6)
Delta=b*b-4*a*c
for sign in [-1,1]:
    rr=(-b+sign*s.sqrt(Delta))/(2*a)
    check('18–19',f'Raíz general, signo {sign}',s.simplify(E.subs(x,rr)),0)
    eq(18,f'Restar b, signo {sign}',
       (2*a*x+b-sign*s.sqrt(Delta))-b,2*a*x-sign*s.sqrt(Delta))
    eq(19,f'Dividir 2a, signo {sign}',
       (2*a*x+b-sign*s.sqrt(Delta))/(2*a),x-rr)

q=2*x*x-7*x+3
check(20,'a=2',q.coeff(x,2),2)
check(20,'b=−7',q.coeff(x,1),-7)
check(20,'c=3',q.subs(x,0),3)
chain('21–22',[(-s.Integer(7))**2-4*2*3,49-4*s.Integer(2)*3,
               s.Integer(49)-24,s.Integer(25)],'Discriminante numérico')
for sign, target in [(1,3),(-1,R(1,2))]:
    chain('23–26',[(-(-s.Integer(7))+sign*s.sqrt(25))/(2*2),
                   (7+sign*s.Integer(5))/4,target], f'Raíz signo {sign}')
check(24,'7+5',s.Integer(7)+5,12)
check(25,'12/4',R(12,4),3)
check(26,'7−5',s.Integer(7)-5,2)
check(26,'2/4',R(2,4),R(1,2))
chain(27,[2*s.Integer(3)**2-7*3+3,s.Integer(18)-21+3,s.Integer(0)],'Comprobación raíz 3')
chain(27,[2*R(1,2)**2-7*R(1,2)+3,R(1,2)-R(7,2)+3,s.Integer(0)],'Comprobación raíz 1/2')
roots('20–27',q,[R(1,2),3])
# Los tres casos se leen también por el signo del cuadrado: aquí ejemplos
# independientes, no una demostración general por muestreo.
for label, poly, expected in [('positivo',q,[R(1,2),3]),
                              ('cero',(x-2)**2,[2]),
                              ('negativo',x*x+1,[])]:
    roots('28–29 / caso adicional '+label,poly,expected)
check(30,'Abscisa del vértice: f(−b/2a)',
      E.subs(x,-b/(2*a)),c-b*b/(4*a))
v=a*(x-h)**2+k
eq(32,'Sustituir h+t',v.subs(x,h+t),a*t*t+k)
eq(32,'Sustituir h−t',v.subs(x,h-t),a*(-t)**2+k)
eq(33,'Simetría',v.subs(x,h-t),v.subs(x,h+t))
p=s.Symbol('p',positive=True)
for aa in [p,-p]:
    check(31,'Signo de f(x)−k con a='+str(aa),
          s.ask(s.Q.nonnegative((v-k).subs(a,aa) if aa==p else -(v-k).subs(a,aa))),True,
          'signo simbólico')
# Identificar los coeficientes de la expansión, antes de despejar Viète.
exp=s.Poly(s.expand(a*(x-r1)*(x-r2)),x)
eq(34,'Suma = −coeficiente lineal/a',r1+r2,-exp.coeff_monomial(x)/a)
eq(34,'Producto = término independiente/a',r1*r2,exp.coeff_monomial(1)/a)
chain('35–36',[n*(n+1)-20,n*n+n-20,(n+5)*(n-4)],'Consecutivos')
roots(37,n*(n+1)-20,[-5,4],n)
check(37,'Filtrar enteros positivos',s.solveset(n*(n+1)-20,n,domain=s.S.Reals).intersect(s.Range(1,s.oo)),s.FiniteSet(4),'dominio')
check(37,'Consecutivo de 4',s.Integer(4)+1,5)
check(37,'4·5',s.Integer(4)*5,20)
chain('38–39',[(x+2)*(x-3),x*x-3*x+2*x-6,x*x-x-6],'Construir desde raíces')
roots(39,x*x-x-6,[-2,3])
check(39,'Sustituir −2',(-s.Integer(2))**2-(-2)-6,0)
check(39,'Sustituir 3',s.Integer(3)**2-3-6,0)
eq('40–41','Dividir 3 conservando residuo',(3*x*x-12)/3,x*x-4)
roots(41,3*x*x-12,[-2,2])
eq(42,'Factor común sin dividir por x',x*x-5*x,x*(x-5))
roots(42,x*x-5*x,[0,5])
eq(43,'u=x² en la ecuación auxiliar',(u*u-5*u+4).subs(u,x*x),x**4-5*x*x+4)
eq(44,'Factorización auxiliar',u*u-5*u+4,(u-1)*(u-4))
roots(44,u*u-5*u+4,[1,4],u)
roots(45,x**4-5*x*x+4,[-2,-1,1,2])
eq(47,'Factorización con raíz principal',u*u-3*u+2,(u-1)*(u-2))
roots(48,u*u-3*u+2,[1,2],u)
roots(48,x-3*s.sqrt(x)+2,[1,4])
for xx in [1,4]:
    check(48,f'Sustituir x={xx}',(x-3*s.sqrt(x)+2).subs(x,xx),0)
check(49,'Inecuación cuadrática',s.solve_univariate_inequality(f<=0,x,relational=False),s.Interval(1,3),'conjunto solución')
eq(51,'Ejercicio A',x*x-5*x+6,(x-2)*(x-3))
roots(52,x*x-5*x+6,[2,3])
eq(54,'Ejercicio B',x*x-4*x+4,(x-2)**2)
roots(55,x*x-4*x+4,[2])
check('54–55','Vértice B: f(2)',(x*x-4*x+4).subs(x,2),0)
check('54–55','Recorrido B',s.calculus.util.function_range((x-2)**2,x,s.S.Reals),s.Interval(0,s.oo),'recorrido')
L,W=s.symbols('L W',real=True)
eq(57,'Dividir perímetro por dos',(2*L+2*W-20)/2,L+W-10)
eq(58,'Despejar ancho',L+W-10,W-(10-L))
chain('58–59',[L*(10-L),10*L-L*L,25-(L-5)**2],'Área del jardín')
check('57–60','Dominio físico L>0,W>0',s.solve_univariate_inequality(L>0,L,relational=False).intersect(s.solve_univariate_inequality(10-L>0,L,relational=False)),s.Interval.open(0,10),'dominio')
for ll,yy in [(0,0),(5,25),(10,0)]:
    check('56–60',f'Figura A({ll})', (L*(10-L)).subs(L,ll),yy)
check(60,'Ancho óptimo',10-s.Integer(5),5)
check(60,'Perímetro óptimo',2*s.Integer(5)+2*5,20)
check(60,'Área óptima',s.Integer(5)*5,25)
check(60,'25−A es un cuadrado',s.expand(25-L*(10-L)),s.expand((L-5)**2))

chain(62,[1/x+1/(x+1),(x+1)/(x*(x+1))+x/(x*(x+1)),(2*x+1)/(x*(x+1))],'Sumar fracciones, x≠0,−1')
check(62,'Exclusiones de suma',s.solveset(x*(x+1),x,domain=s.S.Reals),s.FiniteSet(-1,0),'dominio')
chain('63–64',[(x*x-1)/(x-1),(x-1)*(x+1)/(x-1),x+1],'Cancelar, x≠1')
check('63–64','Dominio original excluye 1',s.solveset(x-1,x,domain=s.S.Reals),s.FiniteSet(1),'dominio')
check('63–64','Hueco en (1,2)',(x+1).subs(x,1),2)
eq(65,'Suma general, B,D≠0',A/B+C/D,(A*D+B*C)/(B*D))
eq(65,'Producto general, B,D≠0',A/B*C/D,A*C/(B*D))
CC=s.Symbol('CC',real=True,nonzero=True)
eq(66,'División general, B,C,D≠0',(A/B)/(CC/D),A/B*D/CC)
chain(67,[CC/D*D/CC,CC*D/(D*CC),s.Integer(1)],'Recíproco C,D≠0')
chain('68–69',[(x*x-1)/(x+2)/((x-1)/(x+3)),
               (x*x-1)/(x+2)*(x+3)/(x-1),
               (x-1)*(x+1)*(x+3)/((x+2)*(x-1)),
               (x+1)*(x+3)/(x+2)],'Cociente; x≠−3,−2,1')
excluded=s.Union(s.solveset(x+2,x,domain=s.S.Reals),s.solveset(x+3,x,domain=s.S.Reals),s.solveset(x-1,x,domain=s.S.Reals))
check('68–69','Exclusiones antes de cancelar',excluded,s.FiniteSet(-3,-2,1),'dominio')
g=1/(x-1)
for xx,yy in [(0,-1),(2,1),(R(9,10),-10),(R(11,10),10)]:
    check(70,f'g({xx})',g.subs(x,xx),yy)
check(70,'Texto «magnitudes diferentes» para las dos muestras',abs(g.subs(x,R(9,10))) != abs(g.subs(x,R(11,10))),True,'afirmación del texto: discrepancia esperada D1')
check(70,'Límite por izquierda',s.limit(g,x,1,dir='-'),-s.oo,'límite')
check(70,'Límite por derecha',s.limit(g,x,1,dir='+'),s.oo,'límite')
for direction in [s.oo,-s.oo]:
    check(71,'Límite 1/(x−1) en '+str(direction),s.limit(g,x,direction),0,'límite')
    check(72,'Límite (2x+1)/(x−1) en '+str(direction),s.limit((2*x+1)/(x-1),x,direction),2,'límite')
eq(71,'Dividir numerador y denominador por x≠0',(2*x+1)/(x-1),(2+1/x)/(1-1/x))
# Casos simbólicos representativos de la regla de grados. No se declara una
# prueba universal a partir de estos ejemplos; la regla general se leyó.
for z,expected,title in [(1/(x*x+1),0,'grado menor'),((a*x*x+b*x+c)/(D*x*x+B),a/D,'grado igual')]:
    for direction in [s.oo,-s.oo]:
        check('73–74',title+' · '+str(direction),s.limit(z,x,direction),expected,'límite adicional')
chain('75–77',[(x*x-4)/(x-2),(x-2)*(x+2)/(x-2),x+2],'Ejercicio A racional: x≠2')
check(76,'Exclusión original',s.solveset(x-2,x,domain=s.S.Reals),s.FiniteSet(2),'dominio')
check(77,'Hueco (2,4)',(x+2).subs(x,2),4)
chain('78–80',[x/(x-1)*(x-1)/(x+2),x*(x-1)/((x-1)*(x+2)),x/(x+2)],'Ejercicio B: x≠1,−2')
check(79,'Exclusiones del producto',s.solveset((x-1)*(x+2),x,domain=s.S.Reals),s.FiniteSet(-2,1),'dominio')
eq(82,'Costo promedio, n≥1',(1200+300*n)/n,1200/n+300)
chain('83–84',[s.Integer(1200)/4+300,s.Integer(300)+300,s.Integer(600)],'Promedio para 4')
check(84,'Costo total para 4 productos',1200+300*s.Integer(4),2400)
check(84,'2400 pesos /4 productos',s.Integer(2400)/4,600)

failures=[r for r in rows if not r['coincide']]
assert len(failures)==1 and failures[0]['lamina']==70, failures
out={'pieza':'E-0014-02','laminas_leidas':86,'comprobaciones':len(rows),
     'coinciden':len(rows)-len(failures),'discrepancias':len(failures),
     'nota':'La única discrepancia es el texto de L70 sobre magnitudes; los valores numéricos son correctos. Identidades racionales solo sobre el dominio declarado. Controles de límites por grados son ejemplos adicionales, no prueba universal por muestreo.',
     'detalle':rows}
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['comprobaciones','coinciden','discrepancias']},ensure_ascii=False))
