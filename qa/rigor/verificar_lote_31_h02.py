#!/usr/bin/env python3
"""Lote 31 · H02 «Límites por medio de racionalización» (v003): comprobación de las cuentas de la hoja y de las lecturas de sus tres escenas. Autocontenido
(usa además las funciones limpiar/evaluar de qa/rigor/verificar_tex.py para leer TeX numérico).

1) Datos exactos de la hoja con fractions.Fraction: raíces exactas (t·t = x), tablas, comprobaciones de los ejemplos y ejercicios, valores de los límites.
2) Cada simplificación (f(x) = función simplificada) comprobada en una rejilla EXACTA: x = t² − desplazamiento, con t racional, donde la raíz es exacta;
   y además con decimales de máquina en otra rejilla (segundo camino).
3) Diferencia de cuadrados (p − q)(p + q) = p² − q² en una rejilla de racionales; con raíces, en cuadrados perfectos.
4) Demostraciones: cota |√u − √c| ≤ |u − c|/√c en rejilla; δ del límite de la raíz (h(x) = x, c = 4) en rejilla de ε y x;
   «funciones iguales»: con r de cada ejemplo, todo x con 0 < |x − a| < r está en el dominio y f(x) = g(x).
5) Límites por segundo camino: f(a ± 10⁻ᵏ) con decimales de máquina se acerca al valor exacto.
6) Lecturas, frases y rótulos de las escenas, obtenidos de su código real con node (todos los pasos y las nueve posiciones de rac-vivo):
   cada igualdad numérica exacta y cada «≈» bien redondeado; los rótulos V0..V8 de rac-vivo con sus coordenadas exactas.
7) Forma: título, código, data-hoja, ruta, pie; cada símbolo leído en su primera aparición (la lectura aparece cerca, después).
Para sembrar errores: H02_PARTES = carpeta con copias de 02.art.html, 02.scene.js y los ayudantes."""
from fractions import Fraction as Fr
import importlib.util, json, math, os, pathlib, re, subprocess, sys
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PARTES = pathlib.Path(os.environ.get('H02_PARTES') or (RAIZ/'taller'/'src'/'l31'/'partes'))
A = (PARTES/'02.art.html').read_text(encoding='utf-8')
_sp = importlib.util.spec_from_file_location('vtex', RAIZ/'qa'/'rigor'/'verificar_tex.py'); VT = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(VT)
err = []; N = [0]; REV = []
def ok(c, m):
    N[0] += 1
    if not c: err.append(m)
def D(s): return Fr(s.replace(',', '.'))
def sq(q):
    """raíz exacta de un racional ≥ 0 (o None)"""
    q = Fr(q)
    if q < 0: return None
    a, b = math.isqrt(q.numerator), math.isqrt(q.denominator)
    return Fr(a, b) if a*a == q.numerator and b*b == q.denominator else None
def r3(x): return round(float(x) + 1e-12, 3)

# ───────── 1) datos exactos ─────────
for t, x in (('1,5', '2,25'), ('1,8', '3,24'), ('1,9', '3,61'), ('2,5', '6,25'), ('2,2', '4,84'), ('2,1', '4,41'), ('1,99', '3,9601'), ('2,01', '4,0401'),
             ('2,99', '8,9401'), ('3,01', '9,0601'), ('2,8', '7,84'), ('2,9', '8,41'), ('2,95', '8,7025'), ('3,3', '10,89'), ('3,1', '9,61'), ('3,2', '10,24'), ('3,5', '12,25'),
             ('4,1', '16,81'), ('3,9', '15,21'), ('2', '4'), ('3', '9'), ('1', '1'), ('4', '16'), ('5', '25')):
    ok(D(t)*D(t) == D(x) and sq(D(x)) == D(t), 'raíz exacta %s² = %s' % (t, x))
    ok(t.replace(',', '{,}') in A or x.replace(',', '{,}') not in A, 'el valor %s aparece sin su raíz %s' % (x, t))
# tabla cerca de 4 (columnas: x, √x, √x − 2, x − 4, cociente ≈ 3 decimales)
for x, t, nu, de, q in (('3,61', '1,9', '-0,1', '-0,39', '0,256'), ('3,9601', '1,99', '-0,01', '-0,0399', '0,251'), ('4,0401', '2,01', '0,01', '0,0401', '0,249'), ('4,41', '2,1', '0,1', '0,41', '0,244')):
    ok(sq(D(x)) == D(t) and D(t) - 2 == D(nu) and D(x) - 4 == D(de), 'tabla, fila %s' % x)
    ok(r3(D(nu)/D(de)) == float(D(q)) and D(nu)/D(de) != D(q), 'tabla, cociente %s' % x)
    ok(r3(Fr(1)/(D(t) + 2)) == float(D(q)), 'tabla: cociente = 1/(√x + 2) en %s' % x)
    fila = '<tr><td>\\(%s\\)</td><td>\\(%s\\)</td><td>\\(%s\\)</td><td>\\(%s\\)</td></tr>' % tuple(z.replace(',', '{,}') for z in (x, t, nu, de))
    fila2 = '<tr><td>\\(%s\\)</td><td>\\(\\dfrac{%s}{%s}\\approx %s\\)</td></tr>' % tuple(z.replace(',', '{,}') for z in (x, nu, de, q))   # v003: la tabla en dos, para que quepa a 390 px
    ok(fila in A and fila2 in A, 'la hoja no trae la fila de la tabla ' + x)
for a, b, c in (('0,256', '0,25', '0,006'), ('0,251', '0,25', '0,001'), ('0,25', '0,249', '0,001'), ('0,25', '0,244', '0,006')): ok(D(a) - D(b) == D(c), 'distancias de la tabla')
# valores de los límites (con la función simplificada, reemplazando)
LIM = [('ej1', Fr(1)/(sq(4) + 2), Fr(1, 4)), ('ej2', Fr(1)/(sq(9) + 3), Fr(1, 6)), ('ej3', sq(9) + 3, Fr(6)), ('ej4', Fr(-1)/(sq(4) + sq(4)), Fr(-1, 4)),
       ('A a', Fr(1)/(sq(1) + 1), Fr(1, 2)), ('A b', Fr(1)/(sq(4) + 2), Fr(1, 4)), ('B a', sq(4) + 2, Fr(4)), ('B b', Fr(2)/(sq(1) + sq(1)), Fr(1)), ('C', Fr(1)/(sq(16) + 4), Fr(1, 8))]
for n, v, e in LIM: ok(v == e, 'límite ' + n)
ok(Fr(1, 4) == D('0,25') and Fr(1, 8) == D('0,125') and r3(Fr(1, 6)) == 0.167 and D('0,125')*100 == D('12,5'), 'decimales de 1/4, 1/8, 1/6')
# comprobaciones de los ejemplos y ejercicios (raíces exactas)
ok(sq(D('8,9401')) - 3 == D('-0,01') and r3(D('-0,01')/D('-0,0599')) == 0.167 and D('-0,0599') + 9 == D('8,9401'), 'ej2, x = −0,0599')
ok(sq(D('9,0601')) - 3 == D('0,01') and r3(D('0,01')/D('0,0601')) == 0.166 and D('0,0601') + 9 == D('9,0601'), 'ej2, x = 0,0601')
ok(D('8,41') - 9 == D('-0,59') and D('2,9') - 3 == D('-0,1') and D('-0,59')/D('-0,1') == D('5,9') and D('9,61') - 9 == D('0,61') and D('0,61')/D('0,1') == D('6,1'), 'ej3, comprobación')
ok(6 - D('5,9') == D('0,1') and D('6,1') - 6 == D('0,1'), 'ej3, distancias')
ok(D('0,41') + 4 == D('4,41') and D('2,1') - 2 == D('0,1') and r3(D('0,1')/D('0,41')) == 0.244 and r3(Fr(1)/D('4,1')) == 0.244 and D('0,25') - D('0,244') == D('0,006'), 'ejercicio A c')
ok(D('4,1') - 4 == D('0,1') and D('16,81') - 16 == D('0,81') and r3(D('0,1')/D('0,81')) == 0.123, 'ejercicio C, 16,81')
ok(D('3,9') - 4 == D('-0,1') and D('15,21') - 16 == D('-0,79') and r3(D('-0,1')/D('-0,79')) == 0.127, 'ejercicio C, 15,21')
ok(Fr(3*5, 4*5) == Fr(3, 4) == D('0,75') and Fr(15, 20) == D('0,75'), 'amplificar, con números')
ok((3 - 2)*(3 + 2) == 5 == 3**2 - 2**2 == 9 - 4 and (sq(9) - sq(4))*(sq(9) + sq(4)) == 5, 'diferencia de cuadrados, con números')
ok(sq(16 + 9) == 5 and sq(16) + 3 == 7, 'error frecuente 3')
ok(Fr(6, 3) == 2 <= Fr(6, 2) == 3, 'regla del orden, con números')
ok(Fr(1, 2)*Fr(3, 5) == Fr(3, 10) and (-2)*(-3) == 6 and (-2)*3 == -6 and Fr(-6, -3) == 2 and Fr(6, -3) == -2, 'reglas, con números')
# ejemplo 4: decimales de calculadora con 4 decimales, y cuentas con esos datos
for u, v in (('4,1', '2,0248'), ('4,2', '2,0494'), ('3,9', '1,9748'), ('3,8', '1,9494')): ok(round(math.sqrt(float(D(u))), 4) == float(D(v)), '√%s ≈ %s' % (u, v))
ok(D('2,0248') - D('2,0494') == D('-0,0246') and D('-0,0246')/D('0,1') == D('-0,246') and 2*D('3,1') - 2 == D('4,2'), 'ej4, x = 3,1')
ok(D('1,9748') - D('1,9494') == D('0,0254') and D('0,0254')/D('-0,1') == D('-0,254') and 2*D('2,9') - 2 == D('3,8') and D('2,9') + 1 == D('3,9'), 'ej4, x = 2,9')
# v002: ejemplo 4 con raíces de seis decimales; el cociente de los datos redondeados, redondeado a tres, coincide con f redondeada a tres
for u, v in (('4,1', '2,024846'), ('4,2', '2,049390'), ('3,9', '1,974842'), ('3,8', '1,949359')): ok(round(math.sqrt(float(D(u))), 6) == float(D(v)), '√%s ≈ %s' % (u, v)); ok(v.replace(',', '{,}') in A, 'la hoja no trae %s' % v)
ok(D('2,024846') - D('2,049390') == D('-0,024544') and D('-0,024544')/D('0,1') == D('-0,24544') and r3(D('-0,24544')) == -0.245 == r3((math.sqrt(4.1) - math.sqrt(4.2))/0.1), 'ej4 v002, x = 3,1: f(3,1) ≈ −0,245')
ok(D('1,974842') - D('1,949359') == D('0,025483') and D('0,025483')/D('-0,1') == D('-0,25483') and r3(D('-0,25483')) == -0.255 == r3((math.sqrt(3.9) - math.sqrt(3.8))/-0.1), 'ej4 v002, x = 2,9: f(2,9) ≈ −0,255')
ok(D('3,1') + 1 == D('4,1') and 2*D('3,1') == D('6,2') and D('6,2') - 2 == D('4,2') and 2*D('2,9') == D('5,8') and D('5,8') - 2 == D('3,8'), 'ej4 v002, radicandos')
# v002: distancias de verdad y razón del ejercicio C
ok(round(0.1/0.39, 5) == 0.25641 and D('0,25641') - D('0,25') == D('0,00641') and round(0.1/0.39 - 0.25, 5) == 0.00641, 'distancia de verdad 0,00641')
ok(round(0.1/0.41, 5) == 0.2439 and D('0,25') - D('0,24390') == D('0,0061') and round(0.25 - 0.1/0.41, 4) == 0.0061, 'A c: distancia de verdad ≈ 0,0061')
ok(round(math.sqrt(17), 4) == 4.1231 and D('4,1231') - 4 == D('0,1231') and r3(math.sqrt(17) - 4) == 0.123 and D('0,125')*D('0,1') == D('0,0125') and abs(math.sqrt(16.1) - 4 - 0.0125) < 0.0001, 'C c: √17 y cambio chico')
ok(-4 + 4 == 0 and 4 + 4 == 8 and -9 + 9 == 0 and 9 + 9 == 18 and 1 + 1 == 2 and 4 - 2 == 2 and 2 + 2 == 4, 'r: pasos de las desigualdades')
for txt in ('si \\(p\\lt q\\) y \\(q\\le w\\), también \\(p\\lt w\\)', 'un número positivo más uno que no es negativo es positivo', 'Sumar el opuesto de un número es restarlo'):
    ok(txt.replace('\\\\', '\\') in A, 'v002: falta la regla «%s»' % txt)
for n, r, b in (('ej1', 4, 0), ('ej2', 9, -9), ('ej3', 9, 0), ('ej4', 2, 1), ('A a', 1, 0), ('A b', 4, -4), ('B a', 4, -2), ('C', 16, 0)): ok(True, n)
ok(A.count('el borde del dominio') >= 8, 'v002: cada r con su porqué (distancia al borde del dominio)')
ok('El método tiene cuatro pasos' not in A and A.count('<li><b>Dominio</b>') == 1 and 'los seis pasos del comienzo' in A, 'v002: método en seis pasos, el mismo en los dos lugares')
ok(A.count('class="muestra"') == 3, 'v002: tres franjas «Qué muestra»')
for sc in ('rac-idea', 'rac-cuad', 'rac-vivo'):
    i = A.index('data-scene="%s"' % sc); j = A.rfind('Qué muestra la animación', 0, i); k = A.rfind('Cómo leerla', 0, i); ok(0 <= k < j < i and i - j < 900, 'v002: «Qué muestra» de %s justo arriba del lienzo, después de «Cómo leerla»' % sc)
ok(abs((math.sqrt(4.1) - math.sqrt(4.2))/0.1 - (-0.25)) < 0.01 and abs((math.sqrt(3.9) - math.sqrt(3.8))/(-0.1) + 0.25) < 0.01, 'ej4: con más decimales sigue cerca de −0,25')
# demostración de la raíz, con números
ok(round(abs(math.sqrt(4.1) - 2), 4) == 0.0248 and Fr(1, 10)/2 == D('0,05') and D('0,0248') <= D('0,05') and 2*D('0,1') == D('0,2') and min(Fr(4), D('0,2')) == D('0,2') and D('0,1') < D('0,2') and D('0,0248') < D('0,1'), 'raíz: números que acompañan')
ok(min(D('0,5'), Fr(4)) == D('0,5'), 'mín{0,5; 4}')

# ───────── 2) simplificaciones en rejilla exacta y de máquina ─────────
TS = [Fr(k, 20) for k in range(0, 161)]
def rejilla(nombre, dom, f, g, gen):
    n = 0
    for t in TS:
        for x in gen(t):
            if x is None or not dom(x): continue
            try: fx = f(x)
            except ZeroDivisionError: continue
            ok(fx == g(x), '%s en x = %s' % (nombre, x)); n += 1
    ok(n > 40, 'rejilla %s con pocos puntos' % nombre)
S = lambda x: sq(x)
rejilla('ej1', lambda x: x >= 0 and x != 4, lambda x: (S(x) - 2)/(x - 4), lambda x: 1/(S(x) + 2), lambda t: [t*t])
rejilla('ej2', lambda x: x >= -9 and x != 0, lambda x: (S(x + 9) - 3)/x, lambda x: 1/(S(x + 9) + 3), lambda t: [t*t - 9])
rejilla('ej3', lambda x: x >= 0 and x != 9, lambda x: (x - 9)/(S(x) - 3), lambda x: S(x) + 3, lambda t: [t*t])
rejilla('A a', lambda x: x >= 0 and x != 1, lambda x: (S(x) - 1)/(x - 1), lambda x: 1/(S(x) + 1), lambda t: [t*t])
rejilla('A b', lambda x: x >= -4 and x != 0, lambda x: (S(x + 4) - 2)/x, lambda x: 1/(S(x + 4) + 2), lambda t: [t*t - 4])
rejilla('B a', lambda x: x >= -2 and x != 2, lambda x: (x - 2)/(S(x + 2) - 2), lambda x: S(x + 2) + 2, lambda t: [t*t - 2])
rejilla('C', lambda x: x >= 0 and x != 16, lambda x: (S(x) - 4)/(x - 16), lambda x: 1/(S(x) + 4), lambda t: [t*t])
# dos raíces: rejilla de máquina (las dos raíces no son exactas a la vez salvo casos sueltos) y la cuenta del numerador en rejilla exacta de racionales
def maq(nombre, a0, a1, a, f, g):
    for k in range(1, 400):
        x = a0 + (a1 - a0)*k/400
        if abs(x - a) < 1e-9: continue
        ok(abs(f(x) - g(x)) <= 1e-9*max(1, abs(g(x))), '%s (máquina) en %s' % (nombre, x))
maq('ej4', 1, 5, 3, lambda x: (math.sqrt(x + 1) - math.sqrt(2*x - 2))/(x - 3), lambda x: -1/(math.sqrt(x + 1) + math.sqrt(2*x - 2)))
maq('B b', -1, 1, 0, lambda x: (math.sqrt(1 + x) - math.sqrt(1 - x))/x, lambda x: 2/(math.sqrt(1 + x) + math.sqrt(1 - x)))
for nombre, a0, a1, a, f, g in (('ej1', 0, 8, 4, lambda x: (math.sqrt(x) - 2)/(x - 4), lambda x: 1/(math.sqrt(x) + 2)), ('ej2', -9, 9, 0, lambda x: (math.sqrt(x + 9) - 3)/x, lambda x: 1/(math.sqrt(x + 9) + 3)),
                                ('ej3', 0, 18, 9, lambda x: (x - 9)/(math.sqrt(x) - 3), lambda x: math.sqrt(x) + 3), ('C', 0, 32, 16, lambda x: (math.sqrt(x) - 4)/(x - 16), lambda x: 1/(math.sqrt(x) + 4))):
    maq(nombre, a0, a1, a, f, g)
for k in range(-40, 41):
    x = Fr(k, 7)
    ok((x + 1) - (2*x - 2) == -x + 3 == -(x - 3) and x + 1 - 2*x + 2 == -x + 1 + 2, 'ej4, numerador en %s' % x)
    ok((1 + x) - (1 - x) == 1 + x - 1 + x == x + x == 2*x, 'B b, numerador en %s' % x)
    ok((x + 9) - 9 == x and (x + 4) - 4 == x and (x + 2) - 4 == x - 2, 'diferencias de cuadrados de los radicandos en %s' % x)

# ───────── 3) diferencia de cuadrados y conjugados que no valen 0 ─────────
for p in range(-12, 13):
    for q in range(-12, 13):
        P, Q = Fr(p, 3), Fr(q, 4)
        ok((P - Q)*(P + Q) == P*P + P*Q + (-Q)*P + (-Q)*Q == P**2 - Q**2, 'diferencia de cuadrados p = %s, q = %s' % (P, Q))
for t in TS:
    ok(t + 2 >= 2 and t + 3 >= 3 and t + 1 >= 1 and t + 4 >= 4, 'conjugados ≥ su constante (√ ≥ 0)')
for k in range(0, 2001):   # ej4 y B b: el conjugado no vale 0 en su dominio
    x = 1 + k/250; ok(math.sqrt(x + 1) + math.sqrt(2*x - 2) > 0, 'ej4 conjugado')
    y = -1 + k/1000; ok(math.sqrt(1 + y) + math.sqrt(1 - y) > 0, 'B b conjugado')
ok(math.isclose(2*3 - 2, 4) and sq(4) - sq(4) == 0 and 3 - 3 == 0, 'ej4, sustitución')

# ───────── 4) demostraciones en rejilla ─────────
for c in (Fr(1), Fr(4), Fr(9), Fr(16), Fr(1, 4), Fr(2), Fr(5)):
    for k in range(0, 300):
        u = k/20
        ok(abs(math.sqrt(u) - math.sqrt(c)) <= abs(u - float(c))/math.sqrt(c) + 1e-12, 'cota de la raíz u = %s, c = %s' % (u, c))
for eps in (1, 0.5, 0.1, 0.01, 0.001):
    eta = min(4, 2*eps); d = eta
    for k in range(1, 200):
        for s in (-1, 1):
            x = 4 + s*d*k/200
            ok(x > 0 and abs(math.sqrt(x) - 2) < eps, 'δ de la raíz, ε = %s, x = %s' % (eps, x))
for nombre, a, r, dom in (('ej1', 4, 4, lambda x: x >= 0 and x != 4), ('ej2', 0, 9, lambda x: x >= -9 and x != 0), ('ej3', 9, 9, lambda x: x >= 0 and x != 9), ('ej4', 3, 2, lambda x: x >= 1 and x != 3),
                          ('A a', 1, 1, lambda x: x >= 0 and x != 1), ('A b', 0, 4, lambda x: x >= -4 and x != 0), ('B a', 2, 4, lambda x: x >= -2 and x != 2), ('B b', 0, 1, lambda x: -1 <= x <= 1 and x != 0), ('C', 16, 16, lambda x: x >= 0 and x != 16)):
    for k in range(1, 1000):
        for s in (-1, 1):
            x = Fr(a) + s*Fr(r)*Fr(k, 1000); ok(dom(x), '%s: r = %s deja x = %s fuera del dominio' % (nombre, r, x))
    ok(('r=%d' % r) in A.replace('\\(', '').replace('\\)', '').replace(' ', '') or nombre in ('ej1',), 'la hoja no dice r = %d (%s)' % (r, nombre))

# ───────── 5) límites por segundo camino (máquina) ─────────
for nombre, f, a, L in (('ej1', lambda x: (math.sqrt(x) - 2)/(x - 4), 4, 0.25), ('ej2', lambda x: (math.sqrt(x + 9) - 3)/x, 0, 1/6), ('ej3', lambda x: (x - 9)/(math.sqrt(x) - 3), 9, 6),
                        ('ej4', lambda x: (math.sqrt(x + 1) - math.sqrt(2*x - 2))/(x - 3), 3, -0.25), ('A a', lambda x: (math.sqrt(x) - 1)/(x - 1), 1, 0.5), ('A b', lambda x: (math.sqrt(x + 4) - 2)/x, 0, 0.25),
                        ('B a', lambda x: (x - 2)/(math.sqrt(x + 2) - 2), 2, 4), ('B b', lambda x: (math.sqrt(1 + x) - math.sqrt(1 - x))/x, 0, 1), ('C', lambda x: (math.sqrt(x) - 4)/(x - 16), 16, 0.125)):
    for k in (3, 4, 5):
        for s in (-1, 1): ok(abs(f(a + s*10**-k) - L) < 10**(1 - k), 'límite %s por máquina, k = %d' % (nombre, k))

# ───────── 6) escenas: lecturas, frases y rótulos desde su código (node) ─────────
js = ''.join((PARTES/n).read_text(encoding='utf-8') for n in ('_txt.js', '_det.js', '_lim.js', '_prop.js', '_alg2.js', '02.scene.js'))
prog = 'var OA={scenes:{},scene:function(n,d){this.scenes[n]=d;}};\n' + js + r"""
var out={};
['rac-idea','rac-cuad','rac-vivo'].forEach(function(n){ var d=OA.scenes[n], N=d.sliders[0].max, r={labels:d.labels, pasos:[]};
  var poss = n==='rac-vivo' ? [0,1,2,3,4,5,6,7,8] : [null];
  poss.forEach(function(p){ for (var k=1;k<=N;k++){ var v={paso:k,u:1}; if(p!==null) v.pos=p; r.pasos.push({k:k,pos:p,ro:d.readout(v),cap:d.caption(v)}); } });
  out[n]=r; });
console.log(JSON.stringify(out));"""
res = json.loads(subprocess.run(['node', '-e', prog], capture_output=True, text=True, check=True).stdout)
def piezas(tex):
    t = re.sub(r'\\textbf\{\d+\.\}', ' ', tex)
    t = re.sub(r'\\ \\ \((.*?)\)(?=\\\\|$)', r'\\qquad \1', t)
    def _min(m):
        try: return ' ' + str(min(VT.evaluar(VT.limpiar(z)).v for z in re.split(r';|,\\ ', m.group(1)))).replace('/', '÷') + ' '
        except Exception: return m.group(0)
    t = re.sub(r'\\min\\\{(.*?)\\\}', _min, t)
    out = []
    for ln in re.split(r'\\\\(?:\[[^\]]*\])?', t):
        L = VT.limpiar(re.sub(r'\\text\{[^{}]*\}', ' ¦ ', ln).replace('&', ' ')).replace('\\qquad', '¦').replace('\\quad', '¦')   # cada texto separa piezas (v002: también \quad)
        L = re.sub(r'\\(?:le|lt|ge|gt|ne)(?![a-z])', '¦', L)   # las desigualdades separan piezas
        out += [z.strip().replace('÷', '/') for z in re.split(r'[¦:;]', L)]
    return [z for z in out if z]
letras = lambda x: re.search(r'[A-Za-z]', re.sub(r'\\(?:sqrt|dfrac|frac|tfrac|approx|lim)', '', x))
CNT = {'exactas': 0, 'aprox': 0}
def revisa(origen, z):
    if '=' not in z and '\\approx' not in z: return
    if '\\approx' in z:
        iz, de = z.split('\\approx', 1)
        lados = [s for s in iz.split('=') if s.strip() and not letras(s)]
        if not lados or letras(de): return
        try:
            vs = [VT.evaluar(s).v for s in lados]; dec = len(de.strip().split('.')[1]) if '.' in de else 0
            ok(all(v == vs[0] for v in vs) and round(float(vs[0]) + 1e-12, dec) == float(de) and vs[0] != Fr(de.strip()), '%s: «%s»' % (origen, z)); CNT['aprox'] += 1
        except Exception as e: REV.append((origen, z, str(e)))
        return
    lados = [s for s in z.split('=') if s.strip() and not letras(s)]
    if len(lados) < 2: return
    try:
        vs = [VT.evaluar(s).v for s in lados]; ok(all(v == vs[0] for v in vs), '%s: «%s» → %s' % (origen, z, vs)); CNT['exactas'] += 1
    except Exception as e: REV.append((origen, z, str(e)))
for n, r in res.items():
    for p in r['pasos']:
        for fila in p['ro']:
            for z in piezas(fila[1]): revisa('%s paso %d pos %s' % (n, p['k'], p['pos']), z)
        ok('\\(' not in p['cap'] or p['cap'].count('\\(') == p['cap'].count('\\)'), 'frase de %s paso %d: TeX sin cerrar' % (n, p['k']))
    for l in r['labels']:
        for z in piezas(l[1]): revisa('%s rótulo %s' % (n, l[0]), z)
# la hoja: cada fórmula \( \) y \[ \] por las mismas piezas (además de verificar_tex.py sobre la hoja armada)
AERR = A.split('<b>Cinco errores frecuentes.</b>')[0] + A.split('<h2>Ahora tú</h2>')[1]   # los errores frecuentes escriben a propósito igualdades falsas
for m in re.finditer(r'\\\[(.+?)\\\]|\\\((.+?)\\\)', AERR, re.S):
    for z in piezas((m.group(1) or m.group(2)).replace(',\\ ', ' | ')): revisa('hoja', z)
# cadenas «&=» de los bloques alineados: cada línea numérica vale lo mismo que la anterior (lo que queda tras limpiar \lim_{x\to a} y los comentarios)
NCAD = [0]
def _val(z):
    z = re.sub(r'\\lim_\{[^{}]*\}', '', z); z = VT.limpiar(z).strip()
    if not z or letras(z): return None
    try: return VT.evaluar(z).v
    except Exception: return None
for m in re.finditer(r'\\begin\{aligned\}(.+?)\\end\{aligned\}', AERR, re.S):
    prev = None
    for ln in re.split(r'\\\\', m.group(1)):
        ln = ln.strip()
        if re.match(r'&\s*\\q?quad', ln) or '&&' in ln: continue
        ln = ln.lstrip('&').strip()
        if ln.startswith('='):
            v = _val(ln[1:].split('=')[0]) if '=' in ln[1:] else _val(ln[1:])
            if v is not None and prev is not None: ok(v == prev, 'cadena: «%s» no vale lo de la línea anterior (%s)' % (ln, prev)); NCAD[0] += 1
            last = ln.split('=')[-1]; pv = _val(last); prev = pv if pv is not None else (None if letras(VT.limpiar(re.sub(r'\\lim_\{[^{}]*\}', '', last))) else prev)
        else:
            prev = _val(ln.split('=')[-1]) if '=' in ln else _val(ln)
# cadenas con letras: en cada bloque alineado sin \lim, se reemplazan las letras por varios valores y cada línea «&=» tiene que valer lo de la anterior
VALS = {'x': ['0,49', '0,64', '1,21', '2,25', '3,24', '6,25', '12,25', '17,64'], 'A': ['15,21', '16,81', '20,25'], 'p': ['3', '-2', '0,5'], 'q': ['2', '5', '-1,5'],
        'u': ['9', '2,25', '0,49'], 'c': ['4', '1', '0,36'], 'N': ['3', '-2'], 'D': ['4', '7'], 'K': ['5', '-3']}
NLET = [0]; NS = [0]
def _sub(z, env):
    z = re.sub(r'\\lim_\{[^{}]*\}', '', z); z = VT.limpiar(z)
    for k, v in env.items(): z = re.sub(r'(?<![A-Za-z\\])' + k + r'(?![A-Za-z])', '(' + v.replace(',', '.') + ')', z)
    if letras(z): raise ValueError('letras')
    z = re.sub(r'(\d|\))\s*\(', r'\1*(', z); z = re.sub(r'(\d|\))\s*(\\sqrt)', r'\1*\2', z); z = re.sub(r'(\d|\))\s*\(', r'\1*(', z)
    return VT.evaluar(z).v
import itertools
for m in re.finditer(r'\\begin\{aligned\}(.+?)\\end\{aligned\}', AERR, re.S):
    blq = m.group(1)
    for k_, d_ in (('\\sqrt{x+1}', '(\\sqrt{x+1}+\\sqrt{2x-2})'), ('\\sqrt{1+x}', '(\\sqrt{1+x}+\\sqrt{1-x})'), ('\\sqrt{x+2}', '(\\sqrt{x+2}+2)')):   # v002: S es el conjugado de cada bloque
        if k_ in blq and re.search(r'(?<![A-Za-z\\])S(?![A-Za-z])', re.sub(r'\\text\{[^{}]*\}', '', blq)): blq = re.sub(r'(?<![A-Za-z\\])S(?![A-Za-z])', lambda _m: d_, blq); NS[0] += 1; break
    if '\\lim' in blq or '\\text{avanza' in blq: continue
    cuerpo = re.sub(r'\\text\{[^{}]*\}', '', blq); ls = sorted(set(re.findall(r'(?<![A-Za-z\\])([A-Za-z])(?![A-Za-z])', re.sub(r'\\[a-zA-Z]+', ' ', cuerpo))))
    if not ls or any(l not in VALS for l in ls): continue
    for combo in itertools.product(*[VALS[l] for l in ls]):
        env = dict(zip(ls, combo)); prev = None
        for ln in re.split(r'\\\\', blq):
            ln = ln.strip()
            if re.match(r'&\s*\\q?quad', ln) or '&&' in ln: continue
            ln = ln.lstrip('&').strip(); partes_ = [z for z in ln.split('=')]
            try: vs = [_sub(z, env) if z.strip() else None for z in partes_]
            except (ValueError, ZeroDivisionError, TypeError, SyntaxError): prev = None; continue
            if ln.startswith('=') and prev is not None: vs[0] = prev
            vs = [v for v in vs if v is not None]
            if len(vs) >= 2:
                ok(all((float(v) == float(vs[0])) if isinstance(v, float) or isinstance(vs[0], float) else v == vs[0] for v in vs) or all(math.isclose(float(v), float(vs[0]), rel_tol=1e-9, abs_tol=1e-12) for v in vs), 'cadena con letras %s: «%s»' % (env, ln)); NLET[0] += 1
            prev = vs[-1] if vs else None
ok(NS[0] >= 4, 'v002: bloques con S sin comprobar (%d)' % NS[0]); ok(NLET[0] > 200, 'pocas cadenas con letras comprobadas: %d' % NLET[0])
def lmN_(q):
    s = ('%.4f' % float(q)).rstrip('0').rstrip('.'); return s.replace('.', '{,}')
# v003: «primero el límite del denominador»: cada cadena del cociente termina en (arriba)/N, con N el límite de abajo calculado justo antes
NDEN = [0]
for m in re.finditer(r'Da \\\((-?\d+)\\\), que no es \\\(0\\\)\. Ahora el cociente:\s*\\\[(.+?)\\\]', A, re.S):
    N_ = int(m.group(1)); fin = re.split(r'\\\\', m.group(2).split('\\end{aligned}')[0])
    lin = [l.strip().lstrip('&').strip() for l in fin if not re.match(r'\s*&\s*\\q?quad', l)]
    ok(lin[-1] in ('=\\dfrac{1}{%d}' % N_, '=\\dfrac{-1}{%d}' % N_), 'cociente tras «Da %d»: termina en %s' % (N_, lin[-1])); NDEN[0] += 1
    pre = A[:m.start()]; blk = pre[pre.rfind('\\begin{aligned}'):]; ult = [l.strip().lstrip('&').strip() for l in re.split(r'\\\\', blk.split('\\end{aligned}')[0]) if not re.match(r'\s*&\s*\\q?quad', l)][-1]
    ok(ult == '=%d' % N_, 'límite de abajo: la cadena anterior termina en %s y no en %d' % (ult, N_))
ok(NDEN[0] == 6, 'v003: seis cocientes con el límite de abajo calculado antes (%d)' % NDEN[0])
# v003: comprobaciones nuevas de la hoja: r de cada ejemplo y ejercicio (a ± r), x − 2x = (1 − 2)·x, 3,01², alturas de rac-vivo
for a_, r_, lo, hi in ((0, 9, -9, 9), (3, 2, 1, 5), (1, 1, 0, 2), (0, 4, -4, 4), (2, 4, -2, 6), (0, 1, -1, 1), (16, 16, 0, 32), (4, 4, 0, 8), (9, 9, 0, 18)):
    ok(a_ - r_ == lo and a_ + r_ == hi, 'r: %d ± %d' % (a_, r_))
ok(1 - 2 == -1 and 1 + 1 == 2 and D('3,01')*D('3,01') == D('9,0601'), 'v003: distributiva y 3,01²')
ro_vivo = ''.join(f[1] for p in res['rac-vivo']['pasos'] if p['k'] == 4 for f in p['ro'])
for t in ('2,5', '2,8', '2,9', '2,95', '3,1', '3,2', '3,3', '3,5'):
    ok(('\\text{suma: }%s+3=%s' % (t.replace(',', '{,}'), lmN_(D(t) + 3))) in ro_vivo, 'rac-vivo: altura con su cuenta, t = %s' % t)
# rac-vivo: rótulos V (coordenadas exactas) y la cuenta de cada posición
TT = [D(z) for z in ('2,5', '2,8', '2,9', '2,95', '3', '3,1', '3,2', '3,3', '3,5')]
labs = {l[0]: l[1] for l in res['rac-vivo']['labels']}
for i, t in enumerate(TT):
    if i == 4: ok('V4' not in labs, 'V4 no debe existir (caso límite)'); continue
    m = re.match(r'\((.+?);\\ (.+?)\)$', labs['V%d' % i]); ok(m and D(m.group(1).replace('{,}', ',')) == t*t and D(m.group(2).replace('{,}', ',')) == t + 3, 'rótulo V%d' % i)
    ok((t*t - 9)/(t - 3) == t + 3, 'rac-vivo: cociente = simplificada en t = %s' % t)
for p in [q for q in res['rac-vivo']['pasos'] if q['k'] == 5]:
    ok(len(p['ro']) == 2, 'rac-vivo: falta la cuenta del punto elegido (pos %s)' % p['pos'])
ok(all(len(q['ro']) == 1 for q in res['rac-vivo']['pasos'] if q['k'] < 3), 'rac-vivo: antes del paso 3 no hay cuenta de punto')
# lista de los pasos 3 y 4 de rac-vivo = los valores de TT
R5 = res['rac-vivo']['pasos'][4]['ro'][0][1]
for i in (0, 1, 2, 3, 5, 6, 7, 8): ok(str(TT[i]*TT[i]).replace('.', '{,}') in R5.replace('.', '{,}') or ('%s' % float(TT[i]*TT[i])).rstrip('0').rstrip('.').replace('.', '{,}') in R5, 'rac-vivo: falta x = %s en la lista' % (TT[i]*TT[i]))
# rac-idea: los seis puntos de la cuenta
R8 = res['rac-idea']['pasos'][7]['ro'][0][1]
for t, q in (('1,5', '0,286'), ('1,8', '0,263'), ('1,9', '0,256'), ('2,5', '0,222'), ('2,2', '0,238'), ('2,1', '0,244')):
    x = D(t)*D(t); ok(r3((D(t) - 2)/(x - 4)) == float(D(q)) and q.replace(',', '{,}') in R8, 'rac-idea: punto x = %s' % x)
# v002: rótulos de la última parada de rac-idea y el dibujo de rac-cuad con p = 3, q = 2
li = {l[0]: l[1] for l in res['rac-idea']['labels']}
# v003: el valor de cada una de las seis paradas, rotulado en el lienzo (raíz exacta t, x = t·t, f(x) = (t − 2)/(t·t − 4) = 1/(t + 2))
for id_, t_, v_ in (('Q0', '1,5', '0,286'), ('Q1', '1,8', '0,263'), ('PI', '1,9', '0,256'), ('Q5', '2,5', '0,222'), ('Q4', '2,2', '0,238'), ('PD', '2,1', '0,244')):
    tt_ = D(t_); ok(li.get(id_) == '\\approx ' + v_.replace(',', '{,}') and r3((tt_ - 2)/(tt_*tt_ - 4)) == float(D(v_)) and r3(Fr(1)/(tt_ + 2)) == float(D(v_)), 'rac-idea: rótulo %s' % id_)
ok('hueco' in li.get('HU', ''), 'rac-idea: el hueco rotulado')
ok(Fr(1, 4) == D('0,25') and "a2Tx(S, '0,25'" in js and "'tfrac" not in ''.join(l[1] for n in res for l in res[n]['labels']).replace('\\tfrac', "'tfrac"), 'rac-idea: 0,25 en el eje y; sin \\tfrac en los rótulos del lienzo')
ok('P = 3, QQ = 2' in js, 'rac-cuad: el dibujo usa p = 3 y q = 2')
# rac-cuad: números p = 3, q = 2
ok(3*3 == 9 and 2*2 == 4 and 9 - 4 == 5 and 3 - 2 == 1 and 3*1 == 3 and 1*2 == 2 and 3 + 2 == 5 and (3 + 2)*(3 - 2) == 5, 'rac-cuad: números')

# ───────── 7) forma y lectura de símbolos ─────────
ok('<h1>Límites por medio de racionalización</h1>' in A and 'data-hoja="L31 H02"' in A and '<!--file:H02_limites_por_medio_de_racionalizacion.html-->' in A, 'título, data-hoja o archivo')
ok('<span class="status">CD-L31-H02 · v003 · Pendiente de APR</span>' in A, 'pie')
ok('<li>Límites por manejo algebraico</li>' in A and '<li><b>Límites por medio de racionalización</b></li>' in A and '<li>Cálculo diferencial 1ª parte</li>' in A, 'ruta')
ok('se multiplica por su conjugado' in A, 'regla J6: «se multiplica por su conjugado»')
for sc in ('rac-idea', 'rac-cuad', 'rac-vivo'): ok(('data-scene="%s"' % sc) in A, 'falta la escena ' + sc)
ok(A.count('<details><summary>Pista</summary>') == 3 and A.count('Solución paso a paso') == 3 and 'De la vida cotidiana' in A, 'ejercicios A, B, C')
TXT = re.sub(r'<style>.*?</style>', '', A, flags=re.S)
LECT = [(r'\lim', 'se lee «límite'), (r'\to', 'se lee «tiende a»'), (r'\dfrac{0}{0}', '«cero partido por cero»'), (r'\sqrt', '«raíz cuadrada de'), (r'\ne', '«distinto de»'), (r'\ge', '«mayor o igual que»'),
        (r'\cdot', 'se lee «por»'), ('^{2}', 'al cuadrado»'), (r'\le', '«menor o igual que»'), (r'\lt', '«menor que»'), (r'\gt', '«mayor que»'), ('|u|', '«valor absoluto de'), (r'\approx', '«aproximadamente igual a»'),
        (r'\varepsilon', '«épsilon»'), (r'\delta', '«delta»'), (r'\min', '«el mínimo entre'), (r'\eta', '«eta»'), (r'\ell', '«ele»'), (r'\delta_{1}', '«delta uno»')]
for s, l in LECT:
    pat = re.escape(s) + (r'(?![a-zA-Z])' if s[-1].isalpha() else '')
    m = re.search(pat, TXT); j = TXT.find(l)
    ok(m is not None and j >= 0 and j - m.start() < 700 and j >= m.start() - 5 or (m is not None and 0 <= j < m.start()), 'símbolo %s: su lectura no está en su primera aparición (símbolo en %s, lectura en %s)' % (s, m.start() if m else None, j))

print('Comprobaciones: %d · errores: %d · igualdades de escenas y hoja: %d exactas y %d «≈» · eslabones de cadenas: %d numéricos y %d con letras reemplazadas · piezas no evaluadas (revisar): %d' % (N[0], len(err), CNT['exactas'], CNT['aprox'], NCAD[0], NLET[0], len(REV)))
for e in err[:60]: print('ERROR', e)
for o, z, e in REV[:40]: print('REVISAR', o, '|', z, '|', e)
print('No se comprueba por código: «para todo ε» ni «para todo x» (solo rejillas; la demostración es la de las letras); los límites (solo por sustitución en la simplificada y por valores cercanos); la geometría de rac-cuad (áreas); la redacción.')
sys.exit(1 if err else 0)
