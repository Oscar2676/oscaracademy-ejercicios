"""Revisión de 73 JPG. Python 3 + SymPy. Solo escribe cuentas.json."""
from pathlib import Path
import json
import sympy as s

x, y, a, i, h, d, t = s.symbols('x y a i h d t', real=True)
names = dict(x=x, y=y, a=a, i=i, h=h, d=d, t=t)
rows = []

def expr(z):
    return s.sympify(z, locals=names)

def ck(lam, title, obtained, expected, kind='identidad / cuenta'):
    same = obtained == expected
    if not same:
        try:
            same = s.simplify(obtained - expected) == 0
        except (TypeError, AttributeError):
            same = False
    rows.append(dict(lamina=str(lam), tipo=kind, cuenta=title,
                     obtenido=str(obtained), esperado=str(expected), coincide=bool(same)))

def linear(lam, title, equations, variables, target):
    # Se conserva una ecuación original al eliminar la otra: no basta verificar
    # que el par encontrado satisface cada renglón; comparamos conjuntos exactos.
    residuals = [expr(L) - expr(R) for L, R in equations]
    ck(lam, title, s.linsolve(residuals, variables), target, 'conjunto solución exacto')

def sequence(lam, title, pairs, variable, result, companion=None):
    for n, pair in enumerate(pairs, 1):
        equations = [pair] + ([] if companion is None else [companion])
        variables = (variable,) if companion is None else (x, y)
        linear(lam, title + f' paso {n}: {pair[0]} = {pair[1]}', equations, variables, result)

def identities(lam, title, pairs):
    for n, (L, R) in enumerate(pairs, 1):
        ck(lam, title + f' paso {n}: {L} = {R}', expr(L), expr(R))

S43 = s.FiniteSet((s.Integer(4), s.Integer(3)))
linear(4, 'Sistema original x+y=7, x-y=1', [('x+y','7'),('x-y','1')], (x,y), S43)
sequence('5–6', 'Despejar x conservando x+y=7',
         [('x-y','1'),('x-y+y','1+y'),('x','1+y'),('x','y+1')], x, S43, ('x+y','7'))
sequence('7–11', 'Sustituir x=y+1 conservando esa igualdad',
         [('x+y','7'),('(y+1)+y','7'),('2*y+1','7'),('2*y+1-1','7-1'),
          ('2*y','7-1'),('2*y','6'),('2*y/2','6/2'),('y','6/2'),('y','3')], y, S43, ('x','y+1'))
sequence('11–12', 'Recuperar x con y=3', [('x','3+1'),('x','4')], x, S43, ('y','3'))
sequence('13–16', 'Eliminación; se conserva x+y=7',
         [('(x+x)+(y-y)','7+1'),('2*x+(y-y)','7+1'),('2*x','7+1'),('2*x','8'),
          ('2*x/2','8/2'),('x','8/2'),('x','4')], x, S43, ('x+y','7'))
sequence('17–19', 'Recuperar y con x=4',
         [('x+y','7'),('4+y','7'),('4+y-4','7-4'),('y','7-4'),('y','3')], y, S43, ('x','4'))
identities('13–20', 'Cancelación, suma lateral y comprobación',
           [('y-y','0'),('7+1','8'),('4+3','7'),('4-3','1')])
for n, (L,R) in enumerate([('2*x+1','2*x+4'),('2*x+1-2*x','2*x+4-2*x'),
                           ('1','2*x+4-2*x'),('1','4')], 1):
    linear('21–23', f'Paralelas paso {n}; contradicción intencional', [(L,R)], (x,), s.S.EmptySet)
linear('21–23', 'Dos rectas paralelas originales', [('y','2*x+1'),('y','2*x+4')], (x,y), s.S.EmptySet)
same_line = s.FiniteSet((5-y,y))
linear(24, 'Rectas coincidentes originales', [('x+y','5'),('2*x+2*y','10')], (x,y), same_line)
sequence('24–26', 'Dividir segunda ecuación por dos',
         [('(2*x+2*y)/2','10/2'),('2*x/2+2*y/2','10/2'),
          ('x+2*y/2','10/2'),('x+y','10/2'),('x+y','5')], x, same_line, ('x+y','5'))
identities('24–26', 'Puntos rotulados en recta coincidente', [('0+5','5'),('1+4','5')])
S63 = s.FiniteSet((s.Integer(6),s.Integer(3)))
linear(27, 'Ejercicio A sistema original', [('x+y','9'),('x-y','3')], (x,y), S63)
sequence('27–30', 'A eliminar y conservando primera ecuación',
         [('(x+x)+(y-y)','9+3'),('2*x+(y-y)','9+3'),('2*x','9+3'),
          ('2*x','12'),('2*x/2','12/2'),('x','12/2'),('x','6')], x, S63, ('x+y','9'))
sequence('31–32', 'A recuperar y con x=6',
         [('6+y','9'),('6+y-6','9-6'),('y','9-6'),('y','3')], y, S63, ('x','6'))
identities('33–34', 'A comprobaciones', [('6+3','9'),('9','9'),('6-3','3'),('3','3')])
linear('35–36', 'B sistema original', [('y','3*x+2'),('y','3*x-1')], (x,y), s.S.EmptySet)
sequence('35–36', 'B contradicción intencional',
         [('3*x+2','3*x-1'),('3*x+2-3*x','3*x-1-3*x'),('2','3*x-1-3*x'),('2','-1')], x, s.S.EmptySet)
S64 = s.FiniteSet((s.Integer(6),s.Integer(4)))
linear('37–38', 'C sistema de cantidades e ingreso', [('a+i','10'),('4000*a+2000*i','32000')], (a,i), S64)
for n, pair in enumerate([('(4000*a+2000*i)/2000','32000/2000'),
                          ('4000*a/2000+2000*i/2000','32000/2000'),
                          ('2*a+2000*i/2000','32000/2000'),('2*a+i','32000/2000'),('2*a+i','16')], 1):
    linear('38–40', f'C dividir ingreso paso {n}', [pair,('a+i','10')], (a,i), S64)
for n, pair in enumerate([('(-1)*(a+i)','(-1)*10'),('-a-i','(-1)*10'),('-a-i','-10')], 1):
    linear('41–42', f'C multiplicar conteo por menos uno paso {n}', [pair,('2*a+i','16')], (a,i), S64)
linear(42, 'C sistema alineado antes de sumar', [('2*a+i','16'),('-a-i','-10')], (a,i), S64)
for n, pair in enumerate([('(2*a-a)+(i-i)','16+(-10)'),('a+(i-i)','16+(-10)'),('a','16+(-10)'),('a','6')], 1):
    linear('43–44', f'C eliminar i paso {n}', [pair,('a+i','10')], (a,i), S64)
for n, pair in enumerate([('6+i','10'),('6+i-6','10-6'),('i','10-6'),('i','4')], 1):
    linear('45–46', f'C recuperar i paso {n}', [pair,('a','6')], (a,i), S64)
identities('47–49', 'C comprobaciones', [('6+4','10'),('10','10'),
           ('4000*6+2000*4','32000'),('24000+2000*4','32000'),('24000+8000','32000'),('32000','32000')])
ck('49 adicional', 'Cantidades enteras no negativas', all(v.is_integer and v>=0 for v in (s.Integer(6),s.Integer(4))), True, 'dominio')

# Secante: se trabaja exclusivamente en h real distinto de cero. La expresión
# simplificada se extiende a cero, pero el cociente original NO se define allí.
quotient = ((1+h)**2-1)/((1+h)-1)
identities('51–57', 'Cuadrado y pendiente de secante, h≠0',
           [('(1+h)^2','(1+h)*(1+h)'),('(1+h)^2','1*(1+h)+h*(1+h)'),
            ('(1+h)^2','1+h+h+h^2'),('(1+h)^2','1+2*h+h^2'),
            ('((1+h)^2-1)/((1+h)-1)','(1+2*h+h^2-1)/((1+h)-1)'),
            ('(1+2*h+h^2-1)/((1+h)-1)','(1+2*h+h^2-1)/h'),
            ('(1+2*h+h^2-1)/h','(2*h+h^2)/h'),
            ('(2*h+h^2)/h','h*(2+h)/h'),('h*(2+h)/h','2+h')])
identities('51–52', 'Figura declarada h=1', [('1+1','2'),('(1+1)^2','4'),('1^2','1'),('3*1-2','1'),('3*2-2','4')])
ck('58', 'Límite por ambos lados', s.limit(quotient,h,0,dir='+-'), 2, 'límite exacto')
ck('58 adicional', 'Derivada de la parábola en 1', s.diff(x*x,x).subs(x,1),2)
sequence('58 / 64–67', 'Tangente, y variable dependiente',
         [('y-1','2*(x-1)'),('y-1','2*x-2*1'),('y-1','2*x-2'),
          ('y-1+1','2*x-2+1'),('y','2*x-2+1'),('y','2*x-1')], y, s.FiniteSet((2*x-1,)))
identities('58 / 67 adicional', 'Tangente pasa por P y contacto doble', [('2*1-1','1'),('x^2-(2*x-1)','(x-1)^2')])
identities('59', 'Registro de animación en h=1', [('1+1','2'),('(1+1)^2','4'),('(2*1+1^2)/1','3'),('2+1','3')])
identities('59 adicional', 'Triángulo de cambios', [('(1+h)-1','h'),('(1+h)^2-1','2*h+h^2')])
for hh in (s.Rational(-1,2),s.Rational(-1,10),s.Rational(1,10),s.Rational(1,2)):
    ck('59 adicional', f'Comprobación racional h={hh}; no prueba movimiento', quotient.subs(h,hh),2+hh)
identities('60–61', 'Costo en distancia cero', [('800*0+2000','0+2000'),('0+2000','2000')])
ck('60 adicional', 'Dominio declarado d≥0 incluye 0', s.Interval(0,s.oo).contains(0),s.S.true,'dominio')
identities('62–63', 'A secante entre (1,1) y (3,9)',
           [('1^2','1'),('3^2','9'),('(9-1)/(3-1)','8/(3-1)'),('8/(3-1)','8/2'),('8/2','4')])
identities('68–70', 'C potencia constante; cantidades en kW y horas',
           [('(1/2)*6','3'),('500*(6*3600)','10800000'),('3*1000*3600','10800000')])
ck('69 adicional','1 kWh en julios',1000*3600,3600000,'dimensión: W=J/s y h=3600s')
ck('70 adicional','Potencia recuperada 3kWh/6h',s.Rational(3,6),s.Rational(1,2))
ck('71 adicional','Dominio del divisor real: excepto cero',s.S.Reals-s.FiniteSet(0),s.Interval.open(-s.oo,0)|s.Interval.open(0,s.oo),'dominio del divisor')

assert all(r['coincide'] for r in rows), [r for r in rows if not r['coincide']]
out = dict(pieza='E-0014-18', laminas_leidas=73, comprobaciones=len(rows),
           coinciden=sum(r['coincide'] for r in rows), discrepancias=0, detalle=rows,
           nota='Conjuntos solución exactos, identidades y controles adicionales identificados. No son ejercicios distintos. h≠0 se conserva; límite no evalúa cociente original en cero. No certifica animación o edición.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(f"{len(rows)} comprobaciones: {out['coinciden']} coinciden, 0 discrepancias")
