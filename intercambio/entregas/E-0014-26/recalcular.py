"""Revisión independiente de los JPG de Sumatoria a integral v4.

Ejecutar con Python 3 y SymPy: python recalcular.py
Los desacuerdos se conservan como evidencia, nunca se ocultan con un assert.
Los ensayos simbólicos no prueban por sí solos los teoremas generales.
"""
import json
from pathlib import Path
import sympy as s

R = s.Rational
rows = []

def check(lamina, objeto, obtenido, esperado, clase="cuenta de la pieza"):
    obtenido, esperado = s.sympify(obtenido), s.sympify(esperado)
    rows.append(dict(lamina=lamina, objeto=objeto, obtenido=str(obtenido),
                     esperado=str(esperado), coincide=s.simplify(obtenido-esperado)==0,
                     clase=clase))

def red3(q):
    # Todos los valores redondeados de esta pieza son no negativos.
    return s.floor(s.sympify(q)*1000 + R(1,2))/1000

x = s.symbols('x', real=True)
check('3', '1²+2²+3²+4²', sum(i*i for i in range(1,5)), 30)
alturas = [2,5,9,14,20]
for i, v in enumerate([3,4,5,6],1):
    check('4–5', f'subida {i}', alturas[i]-alturas[i-1], v)
check('4–5', 'suma de subidas', sum(alturas[i]-alturas[i-1] for i in range(1,5)), 18)
check('4–5', 'altura final menos inicial', 20-2, 18)
# Telescópica genérica: símbolos independientes, no una sola lista de números.
b = s.symbols('b0:5')
check('6', 'telescópica con cuatro diferencias simbólicas', sum(b[i]-b[i-1] for i in range(1,5)), b[4]-b[0])
F = x**3/3
check('9,12,18', 'derivada de x³/3', s.diff(F,x), x*x)
xs = [R(i,2) for i in range(5)]
fv = [0,R(1,24),R(1,3),R(9,8),R(8,3)]
for i,t in enumerate(xs):
    check('7–8', f'F({t})', F.subs(x,t), fv[i])
for t, rotulo in [(1,R(333,1000)),(R(3,2),R(1125,1000)),(2,R(2667,1000))]:
    check('7–8', f'rótulo F({t}) redondeado a 3 decimales', red3(F.subs(x,t)), rotulo,
          'aproximación correctamente redondeada')
deltas = [R(1,24),R(7,24),R(19,24),R(37,24)]
crot = [R(289,1000),R(764,1000),R(1258,1000),R(1756,1000)]
frot = [R(83,1000),R(583,1000),R(1583,1000),R(3083,1000)]
drot = [R(42,1000),R(292,1000),R(792,1000),R(1542,1000)]
for i,(a,z) in enumerate(zip(xs,xs[1:])):
    delta=s.expand(F.subs(x,z)-F.subs(x,a))
    ci=s.sqrt((a*a+a*z+z*z)/3)
    check('8,12', f'peldaño exacto {i+1}', delta, deltas[i])
    check('8,12', f'peldaño {i+1} redondeado', red3(delta), drot[i], 'aproximación correctamente redondeada')
    check('12', f'c{i+1} redondeado', red3(ci), crot[i], 'aproximación correctamente redondeada')
    check('12', f'f(c{i+1}) exacta', ci**2, R(3*i*i+3*i+1,12))
    check('12', f'f(c{i+1}) redondeada', red3(ci**2), frot[i], 'aproximación correctamente redondeada')
    check('11–12', f'f(c{i+1}) Δx exacto', ci**2*(z-a), delta)
    check('12', f'c{i+1} pertenece al interior (positivo)', int(bool(a<ci<z)), 1,
          'restricción del ejemplo')
check('8,13', 'suma exacta de peldaños', sum(deltas), R(8,3))
check('8', 'igualdad literal 8/3 = 2,667', R(8,3), R(2667,1000), 'desacuerdo literal de la pieza')
check('8', 'suma de las cuatro cifras impresas frente al total impreso', sum(drot), R(2667,1000), 'desacuerdo literal de la pieza')
check('8', 'resta de las dos cifras impresas del tercer tramo', R(1125,1000)-R(333,1000), R(792,1000))
check('12', 'igualdad literal 3,083 × 0,5 = 1,542', R(3083,1000)*R(1,2), R(1542,1000), 'desacuerdo literal de la pieza')
# F genérica no se presupone cúbica en el paso algebraico del TVM.
u,v,p = s.symbols('u v p', real=True)
check('11', 'multiplicación de la igualdad por ancho no nulo', ((u-v)/p)*p, u-v)
check('13', 'suma de cuatro identidades del TVM', sum(fv[i]-fv[i-1] for i in range(1,5)), fv[-1]-fv[0])
N=s.symbols('N', positive=True, integer=True)
i=s.symbols('i', integer=True)
right=s.simplify(s.summation((2*i/N)**2*2/N,(i,1,N)))
check('14', 'fórmula exacta de suma derecha', right, R(8,3)+4/N+R(4,3)/N**2)
for n, impreso in [(2,5),(4,R(3750,1000)),(8,R(3188,1000)),(16,R(2922,1000))]:
    check('14', f'suma derecha n={n}, redondeada', red3(right.subs(N,n)), impreso,
          'aproximación correctamente redondeada')
    # Los c_i del TVM no son los puntos medios del intervalo.
    exacta=sum(((R(2*j,n)**2+R(2*j,n)*R(2*(j-1),n)+R(2*(j-1),n)**2)/3)*R(2,n) for j in range(1,n+1))
    check('14', f'suma con c_i del TVM, n={n}', exacta, R(8,3))
check('15', 'límite de la suma derecha del ejemplo', s.limit(right,N,s.oo), R(8,3))
C=s.symbols('C', real=True)
check('15', 'límite de constante', s.limit(C,N,s.oo), C)
check('18', 'integral de x² en [0,2]', s.integrate(x*x,(x,0,2)), R(8,3))
check('18', 'evaluación en extremos', F.subs(x,2)-F.subs(x,0), R(8,3))
check('19', 'derivada de x²', s.diff(x*x,x), 2*x)
check('19', 'F(3)', 3**2, 9)
check('19', 'F(1)', 1**2, 1)
check('19', 'Barrow', s.integrate(2*x,(x,1,3)), 8)
check('19', 'ancho del trapecio', 3-1, 2)
check('19', 'lados paralelos', 2*1+2*3, 2+6)
check('19', 'área del trapecio', R(2+6,2)*2, 8)
r,h=s.symbols('r h', positive=True)
y=r*x/h
check('20', 'radio en vértice', y.subs(x,0), 0)
check('20', 'radio en base', y.subs(x,h), r)
check('20', 'factor del integrando', s.pi*y*y, s.pi*r*r*x*x/(h*h))
check('20', 'integral de x² de 0 a h', s.integrate(x*x,(x,0,h)), h**3/3)
check('20', 'volumen por discos', s.integrate(s.pi*y*y,(x,0,h)), s.pi*r*r*h/3)
check('20', 'simplificación final', s.pi*r*r/(h*h)*h**3/3, s.pi*r*r*h/3)
# Comprobaciones adicionales del revisor: no son cuentas impresas.
check('11,21', 'ejemplo f=-1: integral con signo', s.integrate(-1,(x,0,1)), -1,
      'contraejemplo al área geométrica sin f≥0')
check('11,21', 'ejemplo f=-1: área geométrica', s.integrate(s.Abs(-1),(x,0,1)), 1,
      'contraejemplo al área geométrica sin f≥0')

result=dict(total=len(rows), coinciden=sum(q['coincide'] for q in rows),
            no_coinciden=[q for q in rows if not q['coincide']], comprobaciones=rows,
            limites='Código exacto del ejemplo; TVM, integrabilidad por continuidad y teorema de volumen se contrastan con fuentes. No demuestra animación, edición ni el teorema general.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='comprobaciones'},ensure_ascii=False,indent=2))
