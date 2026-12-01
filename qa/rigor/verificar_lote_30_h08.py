#!/usr/bin/env python3
"""L30 H08 · «Límite de la funciones por trozos» (caja «Límites por sustitución directa»): comprobación exacta de las cuentas.
Aritmética con fractions. Cada función por trozos se declara una sola vez aquí (trozos y condiciones); de esa declaración salen
los valores, los laterales y los límites, y se comparan con lo que dice la hoja. Todas las igualdades numéricas del texto se
recalculan con verificar_tex.py. Las lecturas de las dos escenas se obtienen del código real (node) y se comparan, carácter por
carácter, con las que este programa arma por su cuenta con fracciones: los 7 pasos de «tr-idea» y las 26 posiciones del
deslizador de «tr-vivo» (más posiciones intermedias, para el redondeo).
No se comprueba por código: la demostración del principio local (solo su caso numérico y una rejilla), «para todo ε», la
redacción, y las frases que la escena «tr-vivo» escribe dentro del lienzo (llevan los mismos números que el pie, que sí se revisa)."""
from fractions import Fraction as Fr
import json, pathlib, re, shutil, subprocess, sys, tempfile
err = []; N = [0]
def ok(c, m):
    N[0] += 1
    if not c: err.append(m)
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PARTES = RAIZ/'taller'/'src'/'l30'/'partes'
A = (PARTES/'08.art.html').read_text(encoding='utf-8'); E = (PARTES/'08.scene.js').read_text(encoding='utf-8')
D = lambda s: Fr(s.replace('{,}', '.').replace(',', '.').replace('−', '-'))
def tex(q, dmax=6):
    q = Fr(q); e = q*10**dmax
    assert e.denominator == 1, 'no es decimal exacto: %s' % q
    s = '%d' % abs(e.numerator); s = s.rjust(dmax + 1, '0'); s = s[:-dmax] + '.' + s[-dmax:]; s = s.rstrip('0').rstrip('.')
    return ('-' if q < 0 else '') + s.replace('.', '{,}')
pl = lambda z: tex(z).replace('{,}', ',').replace('-', '−')   # el mismo número como texto plano (pie y lienzo)
par = lambda z: '(%s)' % tex(z) if z < 0 else tex(z)
def esta(s, m=None): ok(s in A, 'falta en la hoja: ' + (m or s))
VTEX = RAIZ/'qa'/'rigor'/'verificar_tex.py'
def vtex(et, ruta, minimo=1):
    r = subprocess.run([sys.executable, str(VTEX), str(ruta)], capture_output=True, text=True).stdout
    m = re.search(r'encontradas: (\d+) · correctas: (\d+) · FALSAS: (\d+) · sin evaluar: (\d+)', r)
    ok(bool(m) and int(m.group(3)) == 0 and int(m.group(4)) == 0 and int(m.group(1)) == int(m.group(2)) >= minimo, et + ': igualdades numéricas falsas, sin evaluar o muy pocas (verificar_tex)')
    return int(m.group(1)) if m else 0
NUMTEX = r'-?\d+(?:\{,\}\d+)?'

# ───────── las funciones de la hoja: lista de trozos (condición, fórmula) y, aparte, sus puntos de unión con la fórmula de cada lado ─────────
class Trozos:
    def __init__(s, trozos, uniones): s.t = trozos; s.u = uniones   # uniones: {a: (fórmula izquierda, fórmula derecha)}
    def __call__(s, x):
        x = Fr(x); c = [f for cond, f in s.t if cond(x)]
        assert len(c) == 1, 'el lugar %s cae en %d trozos' % (x, len(c))
        return c[0](x)
    def lat(s, a):   # laterales en un punto de unión: sustitución directa en la fórmula de cada lado (polinomios)
        P, Q = s.u[Fr(a)]; return P(Fr(a)), Q(Fr(a))
    def lim(s, a):   # límite: None si no existe
        a = Fr(a)
        if a in s.u:
            l, r = s.lat(a); return l if l == r else None
        return s(a)
F = {}
F['f'] = Trozos([(lambda x: x < 2, lambda x: x*x), (lambda x: x >= 2, lambda x: x - 1)], {Fr(2): (lambda x: x*x, lambda x: x - 1)})
F['g'] = Trozos([(lambda x: x < 3, lambda x: x*x - 3), (lambda x: x >= 3, lambda x: 2*x)], {Fr(3): (lambda x: x*x - 3, lambda x: 2*x)})
F['p'] = Trozos([(lambda x: x < 1, lambda x: 4 - x), (lambda x: x == 1, lambda x: Fr(10)), (lambda x: x > 1, lambda x: x + 2)], {Fr(1): (lambda x: 4 - x, lambda x: x + 2)})
F['q'] = Trozos([(lambda x: x <= 1, lambda x: 2*x), (lambda x: x > 1, lambda x: x + 4)], {Fr(1): (lambda x: 2*x, lambda x: x + 4)})
F['h'] = Trozos([(lambda x: x < -1, lambda x: x + 5), (lambda x: -1 <= x <= 2, lambda x: x*x + 3), (lambda x: x > 2, lambda x: 10 - x)], {Fr(-1): (lambda x: x + 5, lambda x: x*x + 3), Fr(2): (lambda x: x*x + 3, lambda x: 10 - x)})
F['m'] = Trozos([(lambda x: x < 1, lambda x: 2*x + 3), (lambda x: x >= 1, lambda x: x*x + 4)], {Fr(1): (lambda x: 2*x + 3, lambda x: x*x + 4)})
F['n'] = Trozos([(lambda x: x < -2, lambda x: x*x - 1), (lambda x: -2 <= x <= 3, lambda x: 1 - x), (lambda x: x > 3, lambda x: 2*x - 5)], {Fr(-2): (lambda x: x*x - 1, lambda x: 1 - x), Fr(3): (lambda x: 1 - x, lambda x: 2*x - 5)})
F['E'] = Trozos([(lambda x: 0 < x <= 5, lambda x: 3000 + 500*x), (lambda x: x > 5, lambda x: 4000 + 400*x)], {Fr(5): (lambda x: 3000 + 500*x, lambda x: 4000 + 400*x)})
F['N'] = Trozos([(lambda x: 0 < x <= 5, lambda x: 3000 + 500*x), (lambda x: x > 5, lambda x: 3500 + 400*x)], {Fr(5): (lambda x: 3000 + 500*x, lambda x: 3500 + 400*x)})   # la tarifa sin salto del ejercicio C d), con c = 3500
FUN = dict(F); FUN['P'] = lambda x: Fr(x)*Fr(x); FUN['Q'] = lambda x: Fr(x) - 1
# las fórmulas de la hoja son las declaradas aquí
for s in (r'\(f(x)=x^{2}\) si \(x\lt 2\) y \(f(x)=x-1\) si \(x\ge 2\)', r'\(g(x)=x^{2}-3\) si \(x\lt 3\) y \(g(x)=2x\) si \(x\ge 3\)',
          r'\(p(x)=4-x\) si \(x\lt 1\), \(p(1)=10\) y \(p(x)=x+2\) si \(x\gt 1\)', r'\(q(x)=2x\) si \(x\le 1\) y \(q(x)=x+4\) si \(x\gt 1\)',
          r'\(h(x)=x+5\) si \(x\lt -1\); \(h(x)=x^{2}+3\) si \(-1\le x\le 2\); \(h(x)=10-x\) si \(x\gt 2\)', r'\(m(x)=2x+3\) si \(x\lt 1\) y \(m(x)=x^{2}+4\) si \(x\ge 1\)',
          r'\(n(x)=x^{2}-1\) si \(x\lt -2\); \(n(x)=1-x\) si \(-2\le x\le 3\); \(n(x)=2x-5\) si \(x\gt 3\)', r'\(E(x)=3000+500x\) si \(0\lt x\le 5\) y \(E(x)=4000+400x\) si \(x\gt 5\)',
          r'f(x)=\begin{cases}x^{2}&\text{si }x\lt 2\\ x-1&\text{si }x\ge 2\end{cases}', r'\(P(x)=x^{2}\) y \(Q(x)=x-1\)'):
    esta(s, 'definición ' + s)
# cada lateral declarado es de verdad el número al que se acercan los valores por ese lado (llegada numérica, 6 escalones), y el trozo de cada lado es el que dice la condición
for nom, fn in F.items():
    for a, (P, Q) in fn.u.items():
        l, r = fn.lat(a); dl = []; dr = []
        for k in range(1, 7):
            e = Fr(1, 10**k); ok(fn(a - e) == P(a - e) and fn(a + e) == Q(a + e), '%s: a distancia 10^-%d de %s no vale la fórmula declarada para ese lado' % (nom, k, a))
            dl.append(abs(fn(a - e) - l)); dr.append(abs(fn(a + e) - r))
        ok(all(dl[i + 1] < dl[i] for i in range(5)) and dl[-1] < Fr(1, 100) and all(dr[i + 1] < dr[i] for i in range(5)) and dr[-1] < Fr(1, 100), '%s: los valores no se acercan a los laterales declarados en %s' % (nom, a))

# ───────── molde de la hoja ─────────
TIT = 'Límite de la funciones por trozos'
ok(A.startswith('<!--file:H08_limite_de_la_funciones_por_trozos.html-->\n<!--title:%s-->\n<!--id:lim-trozos-->\n<!--tab:H08 %s-->\n<article class="sheet" id="lim-trozos" data-hoja="L30 H08">' % (TIT, TIT)), 'encabezado')
ok('<h1>%s</h1>' % TIT in A and '<span class="status">CD-L30-H08 · v002 · Pendiente de APR</span>' in A and '<li>Cursos</li>\n      <li>Cálculo diferencial 1ª parte</li>\n      <li>Límites por sustitución directa</li>\n      <li><b>%s</b></li>' % TIT in A, 'título, ruta y pie')
ESC = ['tr-idea', 'tr-vivo']
ok(re.findall(r'data-scene="([^"]+)"', A) == ESC and re.findall(r"OA\.scene\('([^']+)'", E) == ESC, 'escenas')
for m_ in re.finditer(r'<div class="stage"', A): ok(A[:m_.start()].rstrip().endswith('</ol>'), 'falta «cómo leerla» justo antes de una animación')
ok(A.count('<p><b>Cómo leerla:</b></p>') == 2 and A.count('<ul class="keys">') == 2, 'cómo leerla y claves, una por animación')
ok(E.count('hold:3000') == 2 and E.count('dtQue(S,') == 2 and E.count('dtPasos(') == 4 and E.count('oaReg(S, k, N') == 1, 'hold, franja «Qué muestra», lectura con dtPasos y registro')
ok(all(A.count(z) == 1 for z in ('card k1', 'card k2', 'card k3', 'prop p1', 'prop p2', 'prop p3', 'prop p4')) and A.count('<div class="ex">') == 3 and A.count('<summary>Pista</summary>') == 3 and A.count('<summary>Solución paso a paso</summary>') == 3 and 'De la vida cotidiana' in A and '<b>Modelo:</b>' in A and A.count('class="why"') == 2 and 'Aviso de rigor' in A and 'errores frecuentes' in A and 'Para tener en cuenta' in A, 'recuadros, ejemplos, ejercicios, avisos')
ok(re.findall(r'<span class="n">(\w)</span>', A) == ['A', 'B', 'C'], 'ejercicios A, B y C')
FRL = [x for pr in re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", E[E.index('var TXT'):E.index('return {', E.index('var TXT'))]) for x in pr] + re.findall(r"frase\('([^'(]*)'", E) + re.findall(r"prNota\(S, '([^']*)'", E) + re.findall(r"lmTxt\(S, '([^']*)'", E)
ok(len(FRL) >= 25 and all(len(x) <= 50 for x in FRL), 'frases del lienzo de 50 caracteres o menos: ' + ', '.join(x for x in FRL if len(x) > 50))
QUE = re.findall(r"dtQue\(S, '([^']*)', '([^']*)'\)", E)
ok(len(QUE) == 2 and all(len(a) <= 45 and len(b) <= 50 for a, b in QUE), 'franjas «Qué muestra»')
SINC = re.sub(r'<!--.*?-->', '', A)
ok(not re.search(r'\d\.\d', SINC) and '\\sin' not in A and '\\sin' not in E, 'decimales con coma')
ok(len(re.findall(r'[Tt]ramo', A)) == 1 and '(en la hoja «Límites de funciones definidas por partes» se le llamó «tramo»)' in A and not re.search(r'[Tt]ramo', E), 'se dice «trozo» o «parte»; «tramo» solo en el puente con la hoja anterior')
for s_ in ('(también se le dice punto de corte)', 'también se le dice «hueco»', 'también se le dice «punto lleno»', r'después del signo \(\Longrightarrow\), que se lee «entonces»', 'un <b>borde</b>, es decir, un número donde el dominio empieza o termina', 'El \\(0\\) es un borde del dominio', r'exactamente cuando \(a-c\lt x\lt a+c\) (vale en los dos sentidos)', '(regla avisada)'): esta(s_, 'v002: ' + s_)
ok(A.count('<div class="props">') == 3 and A.count('<p class="lede">') == 1 and len(re.sub(r'<[^>]+>', '', A[A.index('<p class="lede">'):A.index('</p>', A.index('<p class="lede">'))])) < 700, 'v002: entradilla corta y tres recuadros de color')
ok(A.count('\\(') == A.count('\\)') and A.count('\\[') - A.count('\\\\[') == A.count('\\]'), 'delimitadores TeX balanceados')
ok(not re.search(r'\\\([^)]*?[<>][^)]*?\\\)', A), '< o > sueltos dentro de TeX (usar \\lt, \\gt)')
ok('\\\\(' not in A and '\\\\|' not in A and '\\\\[' not in A, 'salto de línea pegado a un paréntesis en un aligned')
for av in ('Se demuestra aquí', 'Se usa sin demostrar el límite de un polinomio', 'Se usa sin demostrar el criterio de los laterales', 'Se usa sin demostrar el principio local por un lado', 'Se usan sin demostrar reglas del orden', 'Alcance'):
    esta('<b>%s' % av, 'aviso de rigor: ' + av)
nv = vtex('hoja', PARTES/'08.art.html', 150)
ARM = RAIZ/'taller'/'src'/'l30'/'08-prop.html'
if ARM.exists():
    ok(ARM.read_text(encoding='utf-8') == A + '<!--SCENE-->\n' + ''.join((PARTES/x).read_text(encoding='utf-8') for x in ('_txt.js', '_det.js', '_lim.js', '_prop.js', '08.scene.js')), 'la hoja armada 08-prop.html no está al día con sus partes')
    vtex('hoja armada', ARM, 150)
else: ok(False, 'no existe la hoja armada taller/src/l30/08-prop.html')

# ───────── cada «nombre(número) = … = número» de las fórmulas de la hoja, contra la función exacta ─────────
MATES = re.findall(r'\\\((.*?)\\\)', A, re.S) + re.findall(r'\\\[(.*?)\\\]', A, re.S)
def valores(et, mates, minimo):
    n = 0
    for mt in mates:
        for m_ in re.finditer(r'(?<![A-Za-z\\])([A-Za-z])\((' + NUMTEX + r')\)(?:&)?=', mt):
            nom, arg = m_.group(1), D(m_.group(2))
            if nom not in FUN: ok(False, '%s: función sin declarar en el verificador: %s' % (et, nom)); continue
            resto = re.split(r';|\\quad|\\qquad|\\ \\ |\\text|\\to|\\ne|\\\\|&&', mt[m_.end():])[0]
            ult = resto.split('=')[-1].strip().rstrip('.,').strip()
            if not re.fullmatch(NUMTEX, ult): ok(False, '%s: no se pudo leer el valor de %s(%s): «%s»' % (et, nom, m_.group(2), ult)); continue
            n += 1; ok(FUN[nom](arg) == D(ult), '%s: %s(%s) no es %s' % (et, nom, m_.group(2), ult))
    ok(n >= minimo, '%s: se esperaban al menos %d valores de función y se hallaron %d' % (et, minimo, n))
    return n
nval = valores('hoja', MATES, 40)

# ───────── encabezado: las dos tablas, con su distancia al candidato ─────────
f = F['f']
for x in ('0.9', '0.99', '1.01', '1.1'):
    x = Fr(x); y = f(x); ok(y == x*x, 'tabla 1'); d = abs(1 - y); gr = y > 1
    esta(r'f(%s)&=%s\cdot %s=%s&&\text{distancia a uno: }%s-%s=%s' % (tex(x), tex(x), tex(x), tex(y), tex(y) if gr else '1', '1' if gr else tex(y), tex(d)))
for x in ('1.9', '1.99'):
    x = Fr(x); y = f(x); esta(r'f(%s)&=%s\cdot %s=%s&&\text{distancia a cuatro: }4-%s=%s' % (tex(x), tex(x), tex(x), tex(y), tex(y), tex(4 - y)))
for x in ('2.01', '2.1'):
    x = Fr(x); y = f(x); esta(r'f(%s)&=%s-1=%s&&\text{distancia a uno: }%s-1=%s' % (tex(x), tex(x), tex(y), tex(y), tex(y - 1)))
ok(f.lat(2) == (4, 1) and f.lim(2) is None and f(2) == 1 and f.lim(1) == 1 and f.lim(3) == 2, 'f: laterales 4 y 1 en 2, sin límite; f(2) = 1; límites 1 y 2 en 1 y 3')
for s in (r'\(1^{2}=1\cdot 1=1\)', r'\(2^{2}=2\cdot 2=4\)', r'\(2-1=1\)', r'los laterales son \(4\) y \(1\)', r'\(f\) no tiene límite en \(2\)', r'\(f(2)=2-1=1\)', r'\(P(1)=1^{2}=1\)', r'\(P(2)=2^{2}=4\) y \(Q(2)=2-1=1\)'):
    esta(s)

# ───────── límites y laterales que la hoja afirma: «\lim_{x\to a}F(x)=valor» contra la declaración ─────────
nl = 0
for m_ in re.finditer(r'\\lim_\{x\\to (' + NUMTEX + r')(\^\{[-+]\})?\}([a-zA-Z])\(x\)=(' + NUMTEX + r')(?=\\\)|\\text|\\quad|\\qquad)', A):
    a, lado, nom, val = D(m_.group(1)), m_.group(2), m_.group(3), D(m_.group(4)); fn = F[nom]; nl += 1
    if lado: ok(a in fn.u and fn.lat(a)[0 if '-' in lado else 1] == val, 'lateral mal: ' + m_.group(0))
    else: ok(fn.lim(a) == val, 'límite mal: ' + m_.group(0))
ok(nl >= 22, 'se esperaban al menos 22 límites escritos con su valor y se hallaron %d' % nl)
# lo que la hoja dice de cada lugar: (función, lugar, límite o None)
LUG = [('f', 1, 1), ('f', 3, 2), ('f', 2, None), ('g', -1, -2), ('g', 5, 10), ('g', 3, 6), ('p', 1, 3), ('q', 1, None), ('h', -3, 2), ('h', 0, 3), ('h', 5, 5), ('h', -1, 4), ('h', 2, None),
       ('m', 0, 3), ('m', 3, 13), ('m', 1, 5), ('n', -4, 15), ('n', 0, 1), ('n', 4, 3), ('n', -2, 3), ('n', 3, None), ('E', 2, 4000), ('E', 5, None)]
for nom, a, L in LUG:
    ok(F[nom].lim(a) == L, 'límite de %s en %s: la declaración da %s y la hoja dice %s' % (nom, a, F[nom].lim(a), L))
    if L is not None: esta(r'\lim_{x\to %s}%s(x)=%s' % (tex(a), nom, tex(L)))
for s in (r'\(f\) no tiene límite en \(2\)', r'\(q\) no tiene límite en \(1\)', r'\(h\) no tiene límite en \(2\)', r'\(n\) no tiene límite en \(3\)', r'\(E\) no tiene límite en \(5\)'): esta(s)
ok(F['g'].lat(3) == (6, 6) and F['p'].lat(1) == (3, 3) and F['p'](1) == 10 and F['q'].lat(1) == (2, 5) and F['q'](1) == 2 and F['h'].lat(-1) == (4, 4) and F['h'].lat(2) == (7, 8) and F['m'].lat(1) == (5, 5) and F['n'].lat(-2) == (3, 3) and F['n'].lat(3) == (-2, 1) and F['n'](3) == -2 and F['E'].lat(5) == (5500, 6000) and F['E'](5) == 5500, 'laterales y valores en los puntos de unión')
# cada lugar «dentro de un trozo»: el intervalo abierto que la hoja escribe está entero en un solo trozo y contiene al lugar
INT = [('f', 1, 0, 2), ('f', 3, 2, 4), ('g', -1, -5, 3), ('g', 5, 3, 7), ('h', -3, -5, -1), ('h', 0, -1, 1), ('h', 5, 2, 8), ('m', 0, -1, 1), ('m', 3, 1, 5), ('E', 2, 0, 4), ('f', Fr(3, 2), 1, 2), ('f', Fr(7, 2), 2, 5)]
for nom, a, lo, hi in INT:
    fn = F[nom]; a = Fr(a); tr = [i for i, (c, _) in enumerate(fn.t) if c(a)]
    ok(lo < a < hi and all(fn.t[tr[0]][0](lo + (hi - lo)*Fr(i, 400)) for i in range(1, 400)) and not any(lo < u < hi for u in fn.u), 'intervalo de %s alrededor de %s' % (nom, a))
    esta(r'\(%s\lt x\lt %s\)' % (tex(lo), tex(hi)), 'intervalo %s < x < %s de %s' % (lo, hi, nom))
# saltos
for s, v in ((r'\(4-1=3\)', 4 - 1 == 3), (r'\(5-2=3\)', F['q'].lat(1)[1] - F['q'].lat(1)[0] == 3), (r'\(8-7=1\)', F['h'].lat(2)[1] - F['h'].lat(2)[0] == 1), (r'\(1-(-2)=1+2=3\)', F['n'].lat(3)[1] - F['n'].lat(3)[0] == 3), (r'\(6000-5500=500\)', F['E'].lat(5)[1] - F['E'].lat(5)[0] == 500)):
    ok(v, 'salto ' + s); esta(s)
# distancias a los puntos de unión que la hoja escribe
for s in (r'\(2-1=1\)', r'\(3-2=1\)', r'\(3-(-1)=3+1=4\)', r'\(5-3=2\)', r'\(-1-(-3)=-1+3=2\)', r'\(0-(-1)=0+1=1\)', r'\(2-0=2\)', r'\(5-2=3\)', r'\(1-0=1\)', r'\(3-1=2\)', r'\(2-1{,}5=0{,}5\)', r'\(3{,}5-2=1{,}5\)', r'\(2-2=0\)'): esta(s)

# ───────── recuadro de la demostración: el caso con números y una rejilla ─────────
eps, dP, r = Fr('0.21'), Fr('0.1'), Fr(1)
ok(min(dP, r) == dP, 'mínimo'); esta(r'\(\delta=\min\{0{,}1;\ 1\}=0{,}1\)')
ok(1 - dP == Fr('0.9') and 1 + dP == Fr('1.1') and Fr('0.9')**2 == Fr('0.81') and Fr('1.1')**2 == Fr('1.21') and Fr('0.81') - 1 == Fr('-0.19') and Fr('1.21') - 1 == Fr('0.21') and Fr('-0.21') < Fr('-0.19'), 'cadena de δ_P')
for i in range(-999, 1000):   # rejilla: todo x con |x − 1| < 0,1 cumple |x² − 1| < 0,21, y ahí f = P
    x = 1 + Fr(i, 10000); ok(abs(x*x - 1) < eps and (x == 1 or f(x) == x*x), 'rejilla: x = %s' % x)
for i in range(1, 2000):      # f y P coinciden en todo 0 < x < 2
    x = Fr(i, 1000); ok(f(x) == x*x, 'f = P en (0, 2)')
x = Fr('1.05'); ok(0 < abs(x - 1) == Fr('0.05') < dP < r and f(x) == x*x == Fr('1.1025') and abs(f(x) - 1) == Fr('0.1025') < eps, 'x = 1,05')
for s in (r'\(1{,}05-1=0{,}05\)', r'\(f(1{,}05)=1{,}05\cdot 1{,}05=1{,}1025\)', r'\(P(1{,}05)=1{,}05\cdot 1{,}05=1{,}1025\)', r'\(|1{,}1025-1|=0{,}1025\)', r'\(1{,}1025-1=0{,}1025\)', r'\(\varepsilon=0{,}21\)', r'\(\delta_{P}=0{,}1\)',
          r'0{,}9&\lt x\lt 1{,}1', r'0{,}81&\lt x^{2}\lt 1{,}21', r'-0{,}19&\lt x^{2}-1\lt 0{,}21', r'-0{,}21&\lt x^{2}-1\lt 0{,}21', r'|x^{2}-1|&\lt 0{,}21',
          r'\(1-0{,}1=0{,}9\) y \(1+0{,}1=1{,}1\)', r'\(0{,}9\cdot 0{,}9=0{,}81\) y \(1{,}1\cdot 1{,}1=1{,}21\)', r'\(0{,}81-1=-0{,}19\) y \(1{,}21-1=0{,}21\)'): esta(s)
x = Fr('2.5'); ok(x - 1 == Fr('1.5') > r and x*x == Fr('6.25') and f(x) == Fr('1.5') != x*x, 'x = 2,5')
for s in (r'\(2{,}5-1=1{,}5\)', r'\(P(2{,}5)=2{,}5\cdot 2{,}5=6{,}25\)', r'\(f(2{,}5)=2{,}5-1=1{,}5\)'): esta(s)
# v002 (corrección 1): f y P coinciden para TODO x < 2 (también en los negativos y en 0) y son distintas para todo x ≥ 2; la frase falsa ya no está
for i in range(-3000, 2000): x = Fr(i, 1000); ok(f(x) == x*x, 'f = P para x < 2: x = %s' % x)
for i in range(2000, 9001): x = Fr(i, 1000); ok(f(x) != x*x, 'f ≠ P para x ≥ 2: x = %s' % x)
ok('Fuera del intervalo' not in A and 'ya no coinciden' not in A, 'v002: sigue la frase falsa sobre el intervalo 0 < x < 2')
esta(r'Las dos funciones coinciden para todo \(x\lt 2\) y dejan de coincidir desde \(2\) hacia la derecha (\(x\ge 2\))'); esta(r'La distancia de \(1\) a \(2\) es \(2-1=1\): por eso \(r=1\)')
esta(r'En el punto de unión de esta \(f\), el \(2\), no existe ningún \(r\) así, porque a cada lado vale una fórmula distinta'); esta('(Si en un lugar valiera la misma fórmula a los dos lados y solo cambiara el valor en el lugar, sí existiría un \\(r\\)')
# v002 (corrección 4): de dónde salen la tolerancia y la distancia del ejemplo
ok(max(abs(Fr('0.81') - 1), abs(Fr('1.21') - 1)) == eps and abs(Fr('0.81') - 1) == Fr('0.19'), 'ε = 0,21 es la mayor de las dos distancias')
esta(r'queda entre \(-0{,}19\) y \(0{,}21\), es decir, \(x^{2}\) queda a menos de \(0{,}19\) por debajo de \(1\) o a menos de \(0{,}21\) por encima. De esas dos distancias se toma la mayor, y esa es la tolerancia del ejemplo: \(\varepsilon=0{,}21\)'); esta(r'una décima (\(\delta_{P}=0{,}1\))')
# v002 (corrección 4): las dos cuentas de los extremos de cada intervalo (lugar − distancia y lugar + distancia)
for a_, d_, fo in ((1, 1, r'x^{2}'), (3, 1, r'x-1'), (-3, 2, r'x+5'), (0, 1, r'x^{2}+3'), (5, 3, r'10-x'), (0, 1, r'2x+3'), (3, 2, r'x^{2}+4'), (2, 2, r'3000+500x')):
    esta(r'\(%s\lt x\lt %s\) vale \(%s\) (las cuentas: \(%s-%s=%s\) y \(%s+%s=%s\))' % (tex(a_ - d_), tex(a_ + d_), fo, tex(a_), tex(d_), tex(a_ - d_), tex(a_), tex(d_), tex(a_ + d_)))
# v002 (correcciones 6 y 8): la curva nace en el borde izquierdo de la ventana y la flecha del salto va de la altura 1 a la 4
ok(E.count("-1, 5, 0, 5);") == 2 and E.count("lmCurva(S, M, f, -1,") == 2 and "trSalto(S, M, A, LD, LI, C.tan, 12)" in E and "trSalto(S, M, A, 2.5 - 1.5*a, 2.5 + 1.5*a, C.tan, 12)" in E and E.count("frase('salto:'") == 2 and (2.5 - 1.5, 2.5 + 1.5) == (1, 4), 'v002: ventana desde −1, curva desde el borde y salto de 1 a 4')

# ───────── recuadro número ↔ figura y «para tener en cuenta» ─────────
ok(f.lim(Fr('1.5')) == Fr('2.25') and f.lim(Fr('3.5')) == Fr('2.5') and f.lim(Fr('1.99')) == Fr('3.9601') and f.lim(Fr('2.01')) == Fr('1.01'), 'posiciones del recuadro k3')
for s in (r'\(1{,}5-0{,}5=1\) y \(1{,}5+0{,}5=2\)', r'\(1{,}5^{2}=1{,}5\cdot 1{,}5=2{,}25\)', r'\(\lim_{x\to 1{,}5}f(x)=2{,}25\)', r'\(3{,}5-1{,}5=2\) y \(3{,}5+1{,}5=5\)', r'\(3{,}5-1=2{,}5\)', r'\(\lim_{x\to 3{,}5}f(x)=2{,}5\)', r'\(1{,}99\cdot 1{,}99=3{,}9601\)', r'\(2{,}01-1=1{,}01\)'): esta(s)

# ───────── ejemplos y ejercicios: cada operación escrita, recalculada ─────────
g, p, q, h, m, n, Ee = F['g'], F['p'], F['q'], F['h'], F['m'], F['n'], F['E']
CU = [  # (lo que debe ser cierto, la cuenta tal como está escrita)
 (f(Fr('2.9')) == Fr('1.9'), r'\(f(2{,}9)=2{,}9-1=1{,}9\)'), (f(Fr('3.1')) == Fr('2.1'), r'\(f(3{,}1)=3{,}1-1=2{,}1\)'), (3 - 1 == 2, r'\(3-1=2\)'),
 ((-1)*(-1) == 1 and 1 - 3 == -2 == g(-1), r'Potencia: \((-1)\cdot(-1)=1\). Resta: \(1-3=-2\)'), (-1 - 4 == -5 and -1 + 4 == 3, r'\(-1-4=-5\) y \(-1+4=3\)'), (5 - 2 == 3 and 5 + 2 == 7, r'\(5-2=3\) y \(5+2=7\)'),
 (2*5 == 10 == g(5), r'\(2\cdot 5=10\)'), (3*3 == 9 and 9 - 3 == 6, r'Potencia: \(3^{2}=3\cdot 3=9\). Resta: \(9-3=6\)'), (2*3 == 6, r'Producto: \(2\cdot 3=6\). El lateral derecho es \(6\)'),
 (Fr('2.9')**2 == Fr('8.41') and Fr('8.41') - 3 == Fr('5.41') == g(Fr('2.9')), r'\(2{,}9\cdot 2{,}9=8{,}41\) y \(8{,}41-3=5{,}41\), así que \(g(2{,}9)=5{,}41\)'), (g(Fr('3.1')) == Fr('6.2'), r'\(g(3{,}1)=2\cdot 3{,}1=6{,}2\)'),
 (4 - 1 == 3 and 1 + 2 == 3, r'\(4-1=3\). A la derecha (\(x\gt 1\)) vale \(x+2\). Se reemplaza \(x\) por \(1\): \(1+2=3\)'), (p(Fr('0.9')) == Fr('3.1') == p(Fr('1.1')), r'\(p(0{,}9)=4-0{,}9=3{,}1\) y \(p(1{,}1)=1{,}1+2=3{,}1\)'),
 (2*1 == 2 and 1 + 4 == 5, r'\(2\cdot 1=2\). A la derecha (\(x\gt 1\)) vale \(x+4\). Se reemplaza \(x\) por \(1\): \(1+4=5\)'), (q(1) == 2, r'\(q(1)=2\cdot 1=2\)'), (q(Fr('0.9')) == Fr('1.8') and q(Fr('1.1')) == Fr('5.1'), r'\(q(0{,}9)=2\cdot 0{,}9=1{,}8\), cerca de \(2\); \(q(1{,}1)=1{,}1+4=5{,}1\)'),
 (h(-3) == 2, r'\(-3+5=2\)'), (h(0) == 3, r'Potencia: \(0\cdot 0=0\). Suma: \(0+3=3\)'), (h(5) == 5, r'\(10-5=5\)'), (-1 + 5 == 4, r'\(-1+5=4\)'), ((-1)*(-1) + 3 == 4, r'Potencia: \((-1)\cdot(-1)=1\). Suma: \(1+3=4\)'), (2*2 + 3 == 7, r'Potencia: \(2^{2}=2\cdot 2=4\). Suma: \(4+3=7\)'), (10 - 2 == 8, r'\(10-2=8\)'),
 (m(0) == 3, r'Producto: \(2\cdot 0=0\). Suma: \(0+3=3\)'), (m(3) == 13, r'Potencia: \(3^{2}=3\cdot 3=9\). Suma: \(9+4=13\)'), (2*1 + 3 == 5, r'Producto: \(2\cdot 1=2\). Suma: \(2+3=5\)'), (1*1 + 4 == 5, r'Potencia: \(1^{2}=1\cdot 1=1\). Suma: \(1+4=5\)'),
 (m(Fr('0.9')) == Fr('4.8') and 5 - Fr('4.8') == Fr('0.2'), r'Producto: \(2\cdot 0{,}9=1{,}8\). Suma: \(1{,}8+3=4{,}8\). Entonces \(m(0{,}9)=4{,}8\), a distancia \(5-4{,}8=0{,}2\)'),
 (m(Fr('1.1')) == Fr('5.21') and Fr('5.21') - 5 == Fr('0.21'), r'Potencia: \(1{,}1\cdot 1{,}1=1{,}21\). Suma: \(1{,}21+4=5{,}21\). Entonces \(m(1{,}1)=5{,}21\), a distancia \(5{,}21-5=0{,}21\)'),
 (n(-4) == 15, r'Potencia: \((-4)\cdot(-4)=16\). Resta: \(16-1=15\)'), (n(0) == 1, r'\(1-0=1\)'), (n(4) == 3, r'Producto: \(2\cdot 4=8\). Resta: \(8-5=3\)'), ((-2)*(-2) - 1 == 3, r'Potencia: \((-2)\cdot(-2)=4\). Resta: \(4-1=3\)'), (1 - (-2) == 3, r'\(1-(-2)=1+2=3\)'),
 (1 - 3 == -2 and 2*3 - 5 == 1, r'\(1-3=-2\). Lateral derecho, con \(2x-5\) (vale para \(x\gt 3\)): \(2\cdot 3-5\). Producto: \(2\cdot 3=6\). Resta: \(6-5=1\)'), (n(3) == -2, r'\(n(3)=1-3=-2\)'),
 (Ee(2) == 4000, r'Producto: \(500\cdot 2=1000\). Suma: \(3000+1000=4000\)'), (3000 + 500*5 == 5500, r'Producto: \(500\cdot 5=2500\). Suma: \(3000+2500=5500\)'), (4000 + 400*5 == 6000, r'Producto: \(400\cdot 5=2000\). Suma: \(4000+2000=6000\)'),
 (Ee(5) == 5500, r'\(E(5)=3000+500\cdot 5=3000+2500=5500\)'), (Ee(Fr('4.9')) == 5450, r'Producto: \(500\cdot 4{,}9=2450\). Suma: \(3000+2450=5450\). Entonces \(E(4{,}9)=5450\)'), (Ee(Fr('5.1')) == 6040, r'Producto: \(400\cdot 5{,}1=2040\). Suma: \(4000+2040=6040\). Entonces \(E(5{,}1)=6040\)'),
 (5 - 2 == 3 and 2 - 0 == 2 and min(3, 2) == 2, r'Distancias: \(5-2=3\) y \(2-0=2\); la menor es \(2\)'), (min(1, 2) == 1, r'\(0-(-1)=0+1=1\) y \(2-0=2\); la menor es \(1\)'),
 (5500 - 2000 == 3500 and 3500 + 400*5 == 5500, r'La cuenta: \(5500-2000=3500\). Comprobación: con \(c=3500\), el lateral derecho es \(3500+400\cdot 5=3500+2000=5500\)'),
 (True, r'c+2000=5500&&\text{los laterales deben coincidir}\\ c=3500&&\text{se resta }2000\text{ a los dos lados}'), (True, r'\(c+400\cdot 5=c+2000\)'), (5500 != 6000 and 7 != 8 and 2 != 5 and -2 != 1, r'\(5500\ne 6000\)')]
for v, s in CU: ok(v, 'cuenta falsa: ' + s); esta(s)
for s in (r'\(4\ne 1\)', r'\(7\ne 8\)', r'\(2\ne 5\)', r'\(-2\ne 1\)', r'\(3\ne 10\)'): esta(s)
# el parámetro c del ejercicio C: único valor que iguala los laterales
ok([c for c in range(0, 10001, 100) if 3000 + 500*5 == c + 400*5] == [3500], 'c = 3500 es el único')

# ───────── escenas: lo que escriben, con su código real (node), contra lo que arma este programa con fracciones ─────────
Q = '\\\\&\\qquad '
def pasos(ls): return '\\begin{aligned}' + '\\\\[5pt]'.join('&\\textbf{%d.}\\ \\ %s' % (i + 1, l) for i, l in enumerate(ls)) + '\\end{aligned}'
ff = lambda x: tex(f(Fr(x)))
IDEA = [
 r'f(x)=x^{2}\text{ si }x\lt 2' + Q + r'f(x)=x-1\text{ si }x\ge 2' + Q + r'\text{punto de unión: }2' + Q + r'\text{pregunta: ¿basta reemplazar }x\text{ por el lugar?}',
 r'\text{lugar: }a=1' + Q + r'\text{distancia al punto de unión: }2-1=%s' % tex(2 - 1) + Q + r'\text{intervalo abierto: }1-1\lt x\lt 1+1' + Q + r'\text{las cuentas: }1-1=%s\text{ y }1+1=%s' % (tex(1 - 1), tex(1 + 1)) + Q + r'\text{queda }0\lt x\lt 2\text{: ahí solo vale }x^{2}' + Q + r'\text{el }1\text{ está dentro del trozo izquierdo}',
 r'\text{sustitución directa, con }x^{2}:' + Q + r'\lim_{x\to 1}f(x)=\lim_{x\to 1}x^{2}' + Q + r'\text{se reemplaza }x\text{ por }1\text{ (polinomio): }1^{2}' + Q + r'\text{potencia: }1^{2}=1\cdot 1=%s' % tex(1*1) + Q + r'\lim_{x\to 1}f(x)=%s' % tex(f.lim(1)) + Q + r'\text{comprobación: }f(0{,}9)=0{,}9\cdot 0{,}9=%s' % ff('0.9') + Q + r'f(1{,}1)=1{,}1\cdot 1{,}1=%s\text{; los dos, cerca de }1' % ff('1.1'),
 r'\text{lugar: }a=2\text{, el punto de unión}' + Q + r'\text{trozo izquierdo (}x\lt 2\text{): vale }x^{2}' + Q + r'\lim_{x\to 2^{-}}f(x)=\lim_{x\to 2^{-}}x^{2}' + Q + r'\text{se reemplaza }x\text{ por }2\text{ (polinomio): }2^{2}' + Q + r'\text{potencia: }2^{2}=2\cdot 2=%s' % tex(2*2) + Q + r'\lim_{x\to 2^{-}}f(x)=%s' % tex(f.lat(2)[0]) + Q + r'\text{comprobación: }f(1{,}9)=1{,}9\cdot 1{,}9=%s' % ff('1.9'),
 r'\text{trozo derecho (}x\gt 2\text{): vale }x-1' + Q + r'\lim_{x\to 2^{+}}f(x)=\lim_{x\to 2^{+}}(x-1)' + Q + r'\text{se reemplaza }x\text{ por }2\text{ (polinomio): }2-1' + Q + r'\text{resta: }2-1=%s' % tex(2 - 1) + Q + r'\lim_{x\to 2^{+}}f(x)=%s' % tex(f.lat(2)[1]) + Q + r'\text{comprobación: }f(2{,}1)=2{,}1-1=%s' % ff('2.1'),
 r'\text{lateral izquierdo: }%s\text{; lateral derecho: }%s' % (tex(f.lat(2)[0]), tex(f.lat(2)[1])) + Q + r'4\ne 1\text{: los laterales son distintos}' + Q + r'\text{tamaño del salto: }4-1=%s' % tex(f.lat(2)[0] - f.lat(2)[1]) + Q + r'\text{criterio de los laterales:}' + Q + r'f\text{ no tiene límite en }2',
 r'\text{valor en }2\text{: como }2\ge 2\text{, vale }x-1' + Q + r'f(2)=2-1=%s\text{ (círculo cerrado)}' % ff(2) + Q + r'\text{reemplazar en }2\text{ da }%s\text{, pero por la}' % ff(2) + Q + r'\text{izquierda los valores van hacia }%s' % tex(f.lat(2)[0]) + Q + r'\text{el valor }f(2)\text{ no decide el límite}' + Q + r'\text{respuesta: en }1\text{ basta reemplazar; en }2\text{, no}']
DAT = lambda a: r'f(x)=x^{2}\text{ si }x\lt 2' + Q + r'f(x)=x-1\text{ si }x\ge 2' + Q + r'\text{punto de unión: }2' + Q + r'\text{lugar: }a=' + tex(a)
def vivo(a):
    a = Fr(a); t = tex
    if a == 2: return pasos([DAT(a),
        r'\text{el lugar es el punto de unión}' + Q + r'\text{distancia al punto de unión: }2-2=%s' % t(2 - 2) + Q + r'\text{a la izquierda de }2\text{ vale }x^{2}' + Q + r'\text{a la derecha de }2\text{ vale }x-1' + Q + r'\text{no hay una sola fórmula alrededor de }2',
        r'\text{lateral izquierdo, con }x^{2}:' + Q + r'\lim_{x\to 2^{-}}f(x)=\lim_{x\to 2^{-}}x^{2}' + Q + r'\text{se reemplaza }x\text{ por }2:\ 2^{2}' + Q + r'\text{potencia: }2^{2}=2\cdot 2=%s' % t(f.lat(2)[0]),
        r'\text{lateral derecho, con }x-1:' + Q + r'\lim_{x\to 2^{+}}f(x)=\lim_{x\to 2^{+}}(x-1)' + Q + r'\text{se reemplaza }x\text{ por }2:\ 2-1' + Q + r'\text{resta: }2-1=%s' % t(f.lat(2)[1]),
        r'\text{comparación: }%s\ne %s' % (t(f.lat(2)[0]), t(f.lat(2)[1])) + Q + r'\text{tamaño del salto: }4-1=%s' % t(f.lat(2)[0] - f.lat(2)[1]) + Q + r'f\text{ no tiene límite en }2',
        r'\text{valor en }2\text{: como }2\ge 2\text{, vale }x-1' + Q + r'f(2)=2-1=%s' % t(f(2)) + Q + r'\text{ese valor no decide el límite}'])
    izq = a < 2; d = abs(2 - a); lo, hi = a - d, a + d; L = f.lim(a); fo = 'x^{2}' if izq else 'x-1'
    ok(-1 <= lo and hi <= 5, 'vivo: el intervalo de a = %s no cabe en la ventana del dibujo' % a)
    ok(all(f(lo + (hi - lo)*Fr(i, 50)) == (lambda x: x*x if izq else x - 1)(lo + (hi - lo)*Fr(i, 50)) for i in range(1, 50)) and (hi == 2 if izq else lo == 2), 'vivo: intervalo de a = %s' % a)
    return pasos([DAT(a),
        (t(a) + r'\lt 2\text{: el lugar está a la izquierda de }2' if izq else t(a) + r'\gt 2\text{: el lugar está a la derecha de }2') + Q + r'\text{distancia al punto de unión: }' + ('2-' + t(a) if izq else t(a) + '-2') + '=' + t(d) + Q + r'\text{intervalo abierto: }%s-%s\lt x\lt %s+%s' % (t(a), t(d), t(a), t(d)) + Q + r'\text{las cuentas: }%s-%s=%s\text{ y }%s+%s=%s' % (t(a), t(d), t(lo), t(a), t(d), t(hi)) + Q + r'\text{queda }%s\lt x\lt %s\text{: ahí solo vale }%s' % (t(lo), t(hi), fo) + Q + r'\text{el lugar está dentro del trozo %s}' % ('izquierdo' if izq else 'derecho'),
        r'\text{sustitución directa, con }%s:' % fo + Q + (r'\lim_{x\to a}f(x)=\lim_{x\to a}x^{2}=a^{2}' if izq else r'\lim_{x\to a}f(x)=\lim_{x\to a}(x-1)=a-1') + Q + r'\text{se reemplaza }a\text{ por }%s:\ %s' % (t(a), t(a) + ('^{2}' if izq else '-1')) + Q + (r'\text{potencia: }%s^{2}=%s\cdot %s=%s' % (t(a), t(a), t(a), t(a*a)) if izq else r'\text{resta: }%s-1=%s' % (t(a), t(a - 1))),
        r'\text{resultado: el límite de }f\text{ en }%s\text{ es }%s' % (t(a), t(L)) + Q + r'\text{qué significa: cerca de }%s\text{, por los dos}' % t(a) + Q + r'\text{lados, los valores de }f\text{ se acercan a }%s' % t(L)])
def pie_vivo(a):
    a = Fr(a)
    if a == 2: return 'El lugar 2 es el punto de unión: por la izquierda la altura va hacia %s y por la derecha hacia %s; como son distintos, no hay límite, aunque el valor en 2 es %s.' % (pl(f.lat(2)[0]), pl(f.lat(2)[1]), pl(f(2)))
    return 'El lugar %s está dentro del trozo %s: basta reemplazar en la fórmula de ese trozo, y el límite es %s.' % (pl(a), 'izquierdo' if a < 2 else 'derecho', pl(f.lim(a)))
ETQ = {'SI': r'\lim_{x\to 1}f(x)=1^{2}=%s' % tex(f.lim(1)), 'SL': '2^{2}=%s' % tex(f.lat(2)[0]), 'SD': '2-1=%s' % tex(f.lat(2)[1]), 'SA': '4-1=%s' % tex(f.lat(2)[0] - f.lat(2)[1]), 'NL': r'4\ne 1\text{: no hay límite en }2', 'NP': r'f(2)=2-1=%s\text{: no decide}' % tex(f(2)),
       'IN': r'0\lt x\lt 2', 'PI': r'(1,\ %s)' % tex(f(1)), 'PA': r'(2,\ %s)' % tex(f.lat(2)[0]), 'PC': r'(2,\ %s)' % tex(f(2)), 'CI': 'y=x^{2}', 'CD': 'y=x-1',
       'R1': r'x\lt 2:\ x^{2};\ \ x\ge 2:\ x-1;\ \ \text{unión: }2', 'R2': r'0\lt x\lt 2:\ \text{solo vale }x^{2}\text{; ahí está el }1', 'R3': r'\lim_{x\to 1}f(x)=1^{2}=%s' % tex(f.lim(1)), 'R4': r'\lim_{x\to 2^{-}}f(x)=2^{2}=%s' % tex(f.lat(2)[0]), 'R5': r'\lim_{x\to 2^{+}}f(x)=2-1=%s' % tex(f.lat(2)[1]), 'R6': r'4\ne 1\text{: no hay límite en }2', 'R7': r'f(2)=2-1=%s\text{: el valor no decide}' % tex(f(2)),
       'XA20': 'a=2', 'VA': r'(2,\ %s)' % tex(f.lat(2)[0]), 'VC': r'(2,\ %s)' % tex(f(2)), 'VS': '4-1=%s' % tex(f.lat(2)[0] - f.lat(2)[1]), 'VI': 'y=x^{2}', 'VD': 'y=x-1'}
for i_ in range(10, 36):   # etiquetas de cada posición del deslizador: lugar, altura (el límite) y coordenadas del punto
    if i_ != 20: a_ = Fr(i_, 10); ETQ['XA%d' % i_] = 'a=' + tex(a_); ETQ['YA%d' % i_] = tex(f.lim(a_)); ETQ['PP%d' % i_] = r'(%s,\ %s)' % (tex(a_), tex(f.lim(a_)))
NODO = r"""
const fs = require('fs'), p = process.argv[process.argv.length - 1];
global.OA = { scenes:{}, scene:function(n, d){ OA.scenes[n] = d; } };
(0, eval)(['_txt.js', '_det.js', '_lim.js', '_prop.js', '08.scene.js'].map(function(a){ return fs.readFileSync(p + '/' + a, 'utf8'); }).join('\n'));
var I = OA.scenes['tr-idea'], V = OA.scenes['tr-vivo'], out = {idea:{lect:[], cap:[]}, vivo:{pos:[], inter:[], anim:[]}}, k, v, a, i;
for (k = 1; k <= 7; k++){ out.idea.lect.push(I.readout({paso:k})[0][1]); out.idea.cap.push(I.caption({paso:k})); }
v = {}; I.anim.apply(0.9999, v); out.idea.fin = v.paso; v = {}; I.anim.apply(0, v); out.idea.ini = v.paso;
['idea', 'vivo'].forEach(function(n){ var S = n === 'idea' ? I : V; out[n].lab = S.labels; out[n].sl = S.sliders; out[n].hold = S.anim.hold; out[n].run = S.anim.run; out[n].asp = S.aspect; out[n].w = S.world; });
for (i = 0; i <= 25; i++){ a = Math.round((1 + i*0.1)*10)/10; out.vivo.pos.push([i, V.readout({a:a})[0][1], V.caption({a:a})]); }
[1.04, 1.26, 1.949, 1.95, 1.96, 2.04, 2.049, 2.05, 2.951, 3.33, 3.46].forEach(function(z){ out.vivo.inter.push([z, V.readout({a:z})[0][1], V.caption({a:z})]); });
for (i = 0; i <= 1000; i++){ v = {}; V.anim.apply(i/1000, v); out.vivo.anim.push(v.a); }
out.vivo.def = [V.readout({})[0][1], V.caption({})];
console.log(JSON.stringify(out));
"""
if shutil.which('node') is None: ok(False, 'no hay node: las lecturas de las escenas no se pudieron evaluar con su código')
else:
    R = json.loads(subprocess.run(['node', '-e', NODO, str(PARTES)], capture_output=True, text=True, check=True).stdout)
    I, V = R['idea'], R['vivo']
    TXT = re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", E[E.index('var TXT'):E.index('return {', E.index('var TXT'))]); ok(len(TXT) == 7, 'siete textos de paso')
    for k in range(7):
        ok(I['lect'][k] == pasos(IDEA[:k + 1]), 'tr-idea: la lectura del paso %d no es la esperada (o no es acumulada)' % (k + 1))
        ok(I['cap'][k] == 'Paso %d. %s %s' % (k + 1, TXT[k][0], TXT[k][1]), 'tr-idea: pie del paso %d' % (k + 1))
    ok((I['ini'], I['fin'], I['hold'], I['sl'][0]['id'], I['sl'][0]['min'], I['sl'][0]['max'], I['sl'][0]['step']) == (1, 7, 3000, 'paso', 1, 7, 1), 'tr-idea: deslizador «paso» de 1 a 7, hold 3000')
    ok(I['run']/7 >= 6500, 'tr-idea: menos de 6,5 segundos por paso')
    for nom, X in (('tr-idea', I), ('tr-vivo', V)):
        ok(abs(X['asp'] - (X['w']['y1'] - X['w']['y0'])/(X['w']['x1'] - X['w']['x0'])) < 1e-9, nom + ': aspect = alto/ancho del mundo')
        ids = [l[0] for l in X['lab']]; ok(len(ids) == len(set(ids)) and all(len(l) == 4 and l[1] and l[2] for l in X['lab']), nom + ': etiquetas con TeX y respaldo, sin repetir')
        for l in X['lab']:
            if l[0] in ETQ: ok(l[1] == ETQ[l[0]], '%s: la etiqueta %s dice «%s» y se esperaba «%s»' % (nom, l[0], l[1], ETQ[l[0]]))
            ok(l[0] in ETQ or l[0] in ('Q', 'F', 'EX', 'EY'), nom + ': etiqueta sin revisar: ' + l[0])
            resp = l[2].replace('−', '-').replace(' ', ''); ok(not re.search(r'\d', l[1]) or sorted(re.findall(r'\d', re.sub(r'\\[a-z]+', '', l[1]))) == sorted(re.findall(r'\d', resp.replace('²', '2').replace('⁻', '').replace('⁺', ''))), '%s: el respaldo de %s no lleva los mismos números' % (nom, l[0]))
    ids = [l[0] for l in I['lab']]; ok(all('R%d' % i in ids for i in range(1, 8)) and 'R8' not in ids and 'Q' in ids and 'F' in ids, 'tr-idea: registro R1…R7, pregunta y respuesta')
    ok(dict((l[0], l[1]) for l in I['lab'])['F'] == r'\Longrightarrow\ \text{en }1\text{, sí; en }2\text{, no}', 'tr-idea: respuesta')
    ok((V['sl'][0]['id'], V['sl'][0]['min'], V['sl'][0]['max'], V['sl'][0]['step'], V['sl'][0]['value'], V['hold']) == ('a', 1, 3.5, 0.1, 1.5, 3000), 'tr-vivo: deslizador a de 1 a 3,5, paso 0,1')
    ok(len(V['lab']) == 7 + 26 + 2*25 and len(V['pos']) == 26, 'tr-vivo: una etiqueta de lugar por posición y, salvo en 2, una de altura y una de coordenadas')
    for i, lect, cap in V['pos']:   # las 26 posiciones del deslizador
        a = 1 + Fr(i, 10); ok(lect == vivo(a), 'tr-vivo: la lectura con a = %s no es la esperada' % pl(a)); ok(cap == pie_vivo(a), 'tr-vivo: el pie con a = %s no es el esperado' % pl(a))
    for z, lect, cap in V['inter']:   # posiciones intermedias (animación): se redondea a un decimal y se calcula con ese
        a = Fr(int(Fr(str(z))*10 + Fr(1, 2)), 10); ok(lect == vivo(a) and cap == pie_vivo(a), 'tr-vivo: con a = %s no se calcula con el lugar redondeado %s' % (z, pl(a)))
    ok(V['def'] == [vivo(Fr(3, 2)), pie_vivo(Fr(3, 2))], 'tr-vivo: valor inicial')
    an = V['anim']; ok(all(1 <= z <= 3.5 for z in an) and an[0] == 1 and abs(an[300] - 1.5) < 1e-9 and abs(an[650] - 3.5) < 1e-9 and an[-1] == 2 and an[950] == 2 and max(abs(an[i + 1] - an[i]) for i in range(1000)) < 0.02, 'tr-vivo: la animación recorre de 1 a 1,5, a 3,5 y termina detenida en 2, sin saltos')
    # todas las líneas de todas las lecturas: largo, y cada igualdad numérica recalculada con verificar_tex
    todas = [z for t in [I['lect'][-1]] + [x[1] for x in V['pos']] for l in t[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]') for z in l.split(Q)]
    largo = lambda z: len(re.sub(r'\\[a-zA-Z]+|[{}&^_ ]', '', re.sub(r'&\\textbf\{\d+\.\}', '', z)))
    ok(all(largo(z) <= 60 for z in todas), 'línea de lectura larga: ' + ' | '.join(z for z in todas if largo(z) > 60))
    lim = [re.sub(r'&\\textbf\{\d+\.\}\\ \\ ', '', z) for z in todas] + [l[1] for l in I['lab'] + V['lab']]
    valores('lecturas', lim, 5)
    with tempfile.TemporaryDirectory() as td:
        tz = [w.strip().rstrip(',.').strip() for z in lim for w in re.split(r'\\text\{[^}]*\}|;|:|\\quad|\\qquad|\\ \\ |\\to|\\Rightarrow|\\Longrightarrow|\\ne|\\lt|\\gt|\\ge|\\ ', z)]
        sinl = lambda w: bool(w.strip()) and not re.search(r'[A-Za-z]', re.sub(r'\\(tfrac|dfrac|cdot)', '', w))
        tz = ['='.join(l for l in w.split('=') if sinl(l)) for w in tz if '=' in w]; tz = [w for w in tz if '=' in w]
        tp = pathlib.Path(td)/'lectura.html'; tp.write_text('\n'.join('<p>\\(%s\\)</p>' % w for w in tz), encoding='utf-8')
        if '--ver' in sys.argv: print(subprocess.run([sys.executable, str(VTEX), str(tp)], capture_output=True, text=True).stdout[-1500:])
        ok(vtex('lecturas de las escenas', tp, 100) >= 100, 'lecturas: pocas igualdades numéricas evaluadas')

print('%d comprobaciones (%d igualdades numéricas del texto con verificar_tex; %d valores de función; %d límites escritos)' % (N[0], nv, nval, nl))
print('L30 H08: sin errores' if not err else 'ERRORES (%d): ' % len(set(err)) + '; '.join(sorted(set(err)))); sys.exit(1 if err else 0)
