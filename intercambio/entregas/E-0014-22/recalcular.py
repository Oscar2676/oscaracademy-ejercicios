"""Revisión independiente de las 89 imágenes, P-0014 pieza 22.

Python 3 + SymPy. No lee ni modifica producción. Solo escribe cuentas.json
junto a este archivo. Identidades generales: álgebra exacta; pruebas de
Viète/Pascal/Euclides se revisaron además a mano en informe.md.
"""
import json
from functools import reduce
from pathlib import Path
import sympy as s

x, a, b, r, t, u, y = s.symbols('x a b r t u y')
checks = []

def eq(lamina, nombre, lhs, rhs):
    lhs, rhs = s.sympify(lhs), s.sympify(rhs)
    delta = s.simplify(s.expand(lhs - rhs))
    checks.append(dict(lamina=lamina, cuenta=nombre, izquierda=str(lhs),
                       derecha=str(rhs), residuo=str(delta), coincide=bool(delta == 0)))

def ok(lamina, nombre, condicion, evidencia):
    checks.append(dict(lamina=lamina, cuenta=nombre, evidencia=evidencia,
                       coincide=bool(condicion)))

def cadena(lamina, nombre, *valores):
    for j, (izq, der) in enumerate(zip(valores, valores[1:]), 1):
        eq(lamina, f'{nombre}, transición {j}', izq, der)

# L4–10: términos, exponentes y distribución.
eq('4', 'grado de 4x³', s.degree(4*x**3, x), 3)
eq('4', 'grado de 3x²−5x+2', s.degree(3*x**2-5*x+2, x), 2)
eq('4', 'número de términos de P', len(s.Poly(3*x**2-5*x+2, x).terms()), 3)
cadena('5', 'términos semejantes', 3*x**2+5*x**2, (3+5)*x**2, 8*x**2)
ok('6', '2x y 3x² no son semejantes', s.degree(2*x, x) != s.degree(3*x**2, x), 'grados 1 y 2')
cadena('7–8', 'producto monomios', (2*x**2)*(3*x**3), (2*3)*(x**2*x**3), 6*(x**2*x**3), 6*x**5)
cadena('8–10', 'distribución', 2*x*(x**2+3*x-1), 2*x*x**2+2*x*3*x-2*x*1,
       2*x**3+2*x*3*x-2*x*1, 2*x**3+6*x**2-2*x*1, 2*x**3+6*x**2-2*x)

# L11–18: cada desarrollo visible y áreas del modelo, no solo el resultado.
cadena('11–12', 'cuadrado de binomio', (a+b)**2, (a+b)*(a+b),
       a*(a+b)+b*(a+b), a**2+a*b+b*a+b**2, a**2+2*a*b+b**2)
eq('11–12', 'modelo a=3,b=2: área total', (3+2)**2, 9+6+6+4)
eq('13', 'pieza 1', 4*4, 16)
eq('13', 'pieza 2, control del revisor', 4*1, 4)
eq('13', 'pieza 3, control del revisor', 1*4, 4)
eq('13', 'pieza 4, control del revisor', 1*1, 1)
eq('13', 'áreas suman cuadrado, control del revisor', 16+4+4+1, (4+1)**2)
cadena('14–15', 'suma por diferencia', (a+b)*(a-b), a*(a-b)+b*(a-b),
       a**2-a*b+a*b-b**2, a**2-b**2)
cadena('16', 'término común', (x+r)*(x+t), x**2+t*x+r*x+r*t, x**2+(r+t)*x+r*t)
cadena('17', 'suma de cubos', (a+b)*(a**2-a*b+b**2),
       a**3-a**2*b+a*b**2+a**2*b-a*b**2+b**3, a**3+b**3)
cadena('18', 'diferencia de cubos', (a-b)*(a**2+a*b+b**2),
       a**3+a**2*b+a*b**2-a**2*b-a*b**2-b**3, a**3-b**3)

# L19–30: factorización, completar cuadrado, variable auxiliar y Viète.
eq('19', 'factor común', 6*x**3-9*x**2, 3*x**2*(2*x-3))
cadena('19–20', 'agrupación', a*x+a*y+b*x+b*y, a*(x+y)+b*(x+y), (a+b)*(x+y))
cadena('21', 'aspa', (2*x+3)*(x+2), 2*x**2+4*x+3*x+6, 2*x**2+7*x+6)
cadena('22–24', 'completar cuadrado', x**2+6*x+5, x**2+6*x+9-9+5,
       (x+3)**2-9+5, (x+3)**2-4, (x+3-2)*(x+3+2), (x+1)*(x+5))
eq('25', 'u=x²', x**4-5*x**2+4, (u**2-5*u+4).subs(u,x**2))
eq('25', 'factorizar en u', u**2-5*u+4, (u-1)*(u-4))
eq('26', 'volver a x', ((u-1)*(u-4)).subs(u,x**2), (x**2-1)*(x**2-4))
eq('26', 'cuatro factores', x**4-5*x**2+4, (x-1)*(x+1)*(x-2)*(x+2))
for raiz in (1,-1,2,-2):
    eq('26', f'raíz {raiz}', (x**4-5*x**2+4).subs(x,raiz), 0)
P = a*(x-r)*(x-t)
eq('27', 'desarrollo de factores', P, a*x**2-a*(r+t)*x+a*r*t)
eq('27', 'raíz r', P.subs(x,r), 0)
eq('27', 'raíz s, llamada t en código', P.subs(x,t), 0)
eq('27', 'suma de raíces con a≠0', -s.expand(P).coeff(x,1)/a, r+t)
eq('27', 'producto de raíces con a≠0', s.expand(P).coeff(x,0)/a, r*t)
for n in range(1,7):
    rs = s.symbols(f'r1:{n+1}')
    pn = s.Poly(a*s.prod(x-ri for ri in rs), x)
    eq('28–30', f'Viète coeficiente subprincipal, control n={n}', pn.coeff_monomial(x**(n-1)), -a*sum(rs))
    eq('28–30', f'Viète constante, control n={n}', pn.coeff_monomial(1), (-1)**n*a*s.prod(rs))
# Multiplicidad y raíces complejas: ejemplos adicionales, no prueba del TFA.
ok('28–30', 'multiplicidad en ejemplo adicional', s.roots((x-2)**3*(x+1),x)=={s.Integer(2):3,s.Integer(-1):1}, 'raíz 2 triple y −1 simple')
ok('28–30', 'raíces complejas, control adicional', s.roots(x**2+1,x)=={-s.I:1,s.I:1}, 'i y −i')

# L31–34: factoriales, coeficiente combinatorio, Pascal y cubo.
for n, valor in enumerate((1,1,2,6)):
    eq('31–33', f'{n}!', s.factorial(n), valor)
cadena('31–32', 'elegir uno de tres', s.binomial(3,1), s.factorial(3)/(s.factorial(1)*s.factorial(2)), s.Rational(6,2), 3)
n, k = s.symbols('n k', integer=True, nonnegative=True)
eq('31', 'fórmula combinatoria para 0≤k≤n', s.combsimp(s.factorial(n)/(s.factorial(k)*s.factorial(n-k))), s.binomial(n,k))
eq('33', 'extremo inferior', s.binomial(n,0), 1)
eq('33', 'extremo superior', s.binomial(n,n), 1)
eq('34', 'cubo de binomio', (a+b)**3, a**3+3*a**2*b+3*a*b**2+b**3)
eq('34', 'Pascal, interior 1+2', 1+2, 3)
eq('34', 'Pascal, interior 2+1', 2+1, 3)
ok('34', 'recurrencia simbólica de Pascal, 1≤k≤n',
   s.combsimp(s.binomial(n,k-1)+s.binomial(n,k)-s.binomial(n+1,k))==0,
   'binomial(n,k−1)+binomial(n,k)=binomial(n+1,k)')

# L35–41: los tres ejercicios de factorización.
cadena('35–36', 'A factor común', 8*x**3+12*x**2, 4*x**2*(2*x)+4*x**2*3, 4*x**2*(2*x+3))
eq('37–38', 'B suma buscada', -4+3, -1)
eq('37–38', 'B producto buscado', (-4)*3, -12)
eq('37–38', 'B factorización', x**2-x-12, (x-4)*(x+3))
for raiz in (4,-3):
    eq('38', f'B raíz {raiz}', (x**2-x-12).subs(x,raiz), 0)
cadena('39–41', 'C jardín', (x+2)*(x+5), x**2+5*x+2*x+10, x**2+7*x+10)

# L43–69: primos, mcm, MCD, divisibilidad, Euclides y aplicaciones.
for numero, fact in [(12,2**2*3),(18,2*3**2),(8,2**3),(6,2*3),
                     (9,3**2),(10,2*5),(24,2**3*3),(30,2*3*5)]:
    eq('43,48,52,57,63', f'descomposición prima de {numero}', numero, fact)
    ok('43,48,52,57,63', f'factores de {numero} son primos',
       all(s.isprime(p) for p in s.factorint(numero)), str(s.factorint(numero)))
for valores, esperado, factor, laminas in [([12,18],36,2**2*3**2,'43–46'),
        ([8,12],24,2**3*3,'47–49'),([6,8,9],72,2**3*3**2,'51'),
        ([6,8,9,10],360,2**3*3**2*5,'50–53')]:
    cadena(laminas, f'mcm{tuple(valores)}', s.ilcm(*valores), factor, esperado)
    ok(laminas, 'mínimo positivo por búsqueda exacta independiente',
       next(m for m in range(1,esperado+1) if all(m%v==0 for v in valores))==esperado,
       f'primer entero positivo divisible por {valores}: {esperado}')
for valores, esperado, laminas in [([12,18],6,'57–58'),([18,24,30],6,'62–64'),
                                 ([252,105],21,'65–67'),([24,36],12,'68–69')]:
    eq(laminas, f'MCD{tuple(valores)}', s.igcd(*valores), esperado)
    ok(laminas, 'máximo divisor positivo por búsqueda independiente',
       max(d for d in range(1,min(valores)+1) if all(v%d==0 for v in valores))==esperado,
       f'mayor divisor compartido por {valores}: {esperado}')
eq('57', 'factores mínimos', 2*3, 6)
eq('63', 'factores mínimos de tres números', 2*3, 6)
eq('55', 'intervalos primer bus', s.Rational(36,12), 3)
eq('55', 'intervalos segundo bus', s.Rational(36,18), 2)
eq('59', 'resto a−qb cuando a=qb+r', ((a-2*b).subs(a,2*b+r)), r)
eq('60', 'reconstrucción qb+r', (2*b+r)-(2*b), r)
ok('59–60', 'mismos divisores en ejemplo 252,105→105,42',
   set(s.divisors(252))&set(s.divisors(105))==set(s.divisors(105))&set(s.divisors(42)),
   'argumento general revisado a mano: divisor de a,b divide a−qb y recíprocamente')
up,vp=s.symbols('u v', real=True)
eq('61', 'min+max mediante fórmula exacta con valor absoluto',
   (s.Min(up,vp)+s.Max(up,vp)).rewrite(s.Abs), up+vp)
for aa,bb in ((12,18),(8,12),(252,105),(24,36)):
    eq('61', f'MCD·mcm={aa}·{bb}, control adicional', s.igcd(aa,bb)*s.ilcm(aa,bb), aa*bb)
for aa,bb,qq,rr in ((252,105,2,42),(105,42,2,21),(42,21,2,0)):
    eq('66–67', f'{aa}={qq}·{bb}+{rr}', aa, qq*bb+rr)
    ok('66–67', f'cociente y resto de {aa}÷{bb}', divmod(aa,bb)==(qq,rr), f'{qq}, {rr}; 0≤{rr}<{bb}')
eq('69', 'lápices por paquete', s.Rational(24,12), 2)
eq('69', 'cuadernos por paquete', s.Rational(36,12), 3)

# L71–87: expresiones, fracciones exactas, exclusión x=2 y compra.
cadena('71–72', 'evaluar x=4', (3*x+5).subs(x,4), 12+5, 17)
cadena('73–75', 'equivalencia distributiva', 4*(x+2), 4*x+4*2, 4*x+8)
cadena('74–75', 'evaluación x=3', 4*(3+2), 4*3+8, 12+8, 20)
cadena('76', 'medios y cuartos', s.Rational(1,2)*x+s.Rational(3,4)*x,
       (s.Rational(1,2)+s.Rational(3,4))*x, s.Rational(5,4)*x)
cadena('77', 'coeficientes negativos', -5*x+2*x, (-5+2)*x, -3*x)
cadena('78', 'cancelación con x≠2', (x**2-4)/(x-2), (x-2)*(x+2)/(x-2), x+2)
eq('78', 'valor de simplificada en 2', (x+2).subs(x,2), 4)
ok('78', 'denominador original se anula en 2', (x-2).subs(x,2)==0, 'el original no está definido; no se amplía el dominio')
eq('79–80', 'doble y luego siete', 2*x+7, x+x+7)
eq('80', 'paréntesis cambia expresión en siete', 2*(x+7)-(2*x+7), 7)
cadena('81–84', 'B coeficientes racionales', s.Rational(2,3)*x-s.Rational(1,6)*x+4*x,
       (s.Rational(2,3)-s.Rational(1,6)+4)*x,
       (s.Rational(4,6)-s.Rational(1,6)+s.Rational(24,6))*x,
       s.Rational(4-1+24,6)*x, s.Rational(27,6)*x, s.Rational(9,2)*x)
cadena('85–87', 'C costo T(4)', (1800*x+1200).subs(x,4), 1800*4+1200, 7200+1200, 8400)

fallos = [c for c in checks if not c['coincide']]
resultado = dict(pieza='E-0014-22', laminas=89, comprobaciones=len(checks),
                 coinciden=len(checks)-len(fallos), discrepancias=len(fallos),
                 alcance='Identidades, resultados, dominios y controles adicionales; no equivalen a ejercicios distintos ni demuestran TFA o unicidad prima.',
                 cuentas=checks)
Path(__file__).with_name('cuentas.json').write_text(json.dumps(resultado,ensure_ascii=False,indent=2)+'\n')
print(f"{len(checks)} comprobaciones; {len(fallos)} discrepancias")
assert not fallos, fallos
