#!/usr/bin/env python3
"""L30 H10 · «Límites indefinidos por sustitución directa» (caja «Límites por sustitución directa»): comprobación exacta de las cuentas.
Aritmética con fractions. Cada cociente de la hoja se declara una sola vez aquí (numerador y denominador); de esa declaración salen
las sustituciones, el caso (1: denominador ≠ 0; 2: número ≠ 0 partido por 0; 3: 0/0), los valores y el signo a cada lado, y se
comparan con lo que dice la hoja. Todas las igualdades numéricas del texto se recalculan con verificar_tex.py. Lo que escriben las
tres escenas se obtiene de su código real (node) y se compara, carácter por carácter, con lo que este programa arma por su cuenta
con fracciones: los 7 pasos de «ind-idea», los 5 topes de «ind-tope» y las 15 posiciones de «ind-vivo» (más posiciones intermedias).
Versión v002 de la hoja: se agregan las comprobaciones de lo que corrigió la revisión independiente (frases imprecisas que ya no pueden estar,
lo avisado en el aviso de rigor, cada despeje línea por línea en una rejilla, el ejercicio C y, con un lienzo simulado sobre el código real
de las escenas, que los rótulos con números solo quedan a la vista cuando la figura está detenida en el valor que dicen).
No se comprueba por código: la demostración con letras («para todo K», «para todo ε»; solo su caso numérico y rejillas), los
argumentos de signo escritos en palabras (se revisa el signo en una rejilla), la redacción, y que cada animación se entienda.
Segunda revisión independiente (la versión sigue v002): se agregan las comprobaciones de sus cinco imprecisiones y de P4, P5, P6, P7 y P10
(sección «segunda revisión independiente», al final).
Tercera revisión independiente (0 errores; la versión sigue v002): comprobaciones de sus dos imprecisiones y de P2, P4, P5, P6 y P10
(sección «tercera revisión independiente», al final): frases viejas ausentes, frases nuevas presentes, y δ = mín(600/K, 12) en una rejilla.
Para sembrar errores: la variable de entorno H10_PARTES apunta a una copia de la carpeta de partes."""
from fractions import Fraction as Fr
import json, os, pathlib, re, shutil, subprocess, sys, tempfile
err = []; N = [0]
def ok(c, m):
    N[0] += 1
    if not c: err.append(m)
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PARTES = pathlib.Path(os.environ.get('H10_PARTES', RAIZ/'taller'/'src'/'l30'/'partes'))
A = (PARTES/'10.art.html').read_text(encoding='utf-8'); E = (PARTES/'10.scene.js').read_text(encoding='utf-8')
D = lambda s: Fr(s.replace('{,}', '.').replace(',', '.').replace('−', '-').replace('{', '').replace('}', ''))
def tex(q, dmax=6):
    q = Fr(q); e = q*10**dmax
    assert e.denominator == 1, 'no es decimal exacto: %s' % q
    s = '%d' % abs(e.numerator); s = s.rjust(dmax + 1, '0'); s = s[:-dmax] + '.' + s[-dmax:]; s = s.rstrip('0').rstrip('.')
    return ('-' if q < 0 else '') + s.replace('.', '{,}')
pl = lambda z: tex(z).replace('{,}', ',').replace('-', '−')   # el mismo número como texto plano (respaldos)
def esta(s, m=None): ok(s in A, 'falta en la hoja: ' + (m or s))
VTEX = RAIZ/'qa'/'rigor'/'verificar_tex.py'
def vtex(et, ruta, minimo=1):
    r = subprocess.run([sys.executable, str(VTEX), str(ruta)], capture_output=True, text=True).stdout
    m = re.search(r'encontradas: (\d+) · correctas: (\d+) · FALSAS: (\d+) · sin evaluar: (\d+)', r)
    ok(bool(m) and int(m.group(3)) == 0 and int(m.group(4)) == 0 and int(m.group(1)) == int(m.group(2)) >= minimo, et + ': igualdades numéricas falsas, sin evaluar o muy pocas (verificar_tex)' + ('' if not m else ' [%s]' % m.group(0)))
    return int(m.group(1)) if m else 0
NUMTEX = r'\{?-?\d+(?:\{,\}\d+)?\}?'

# ───────── los cocientes de la hoja: numerador y denominador, una sola vez ─────────
class Coc:
    def __init__(s, num, den): s.num = lambda x: Fr(num(Fr(x))); s.den = lambda x: Fr(den(Fr(x)))   # siempre fracciones exactas
    def __call__(s, x):
        x = Fr(x); d = s.den(x)
        if d == 0: raise ZeroDivisionError('denominador 0 en %s' % x)
        return Fr(s.num(x))/d
    def caso(s, a):   # 1: el denominador no da 0; 2: número ≠ 0 partido por 0; 3: 0/0
        a = Fr(a); return 1 if s.den(a) != 0 else (2 if s.num(a) != 0 else 3)
    def signo(s, a, lado):   # signo de los valores justo a un lado de a (lado = +1 derecha, −1 izquierda): el mismo en 8 escalones, y los tamaños crecen
        vs = [s(Fr(a) + lado*Fr(1, 10**k)) for k in range(1, 9)]
        assert all(v != 0 for v in vs)
        sg = set(1 if v > 0 else -1 for v in vs); assert len(sg) == 1, 'signo no constante'
        return sg.pop(), all(abs(vs[i + 1]) > abs(vs[i]) for i in range(7)) and abs(vs[-1]) > 10**6
F = {}
F['f'] = Coc(lambda x: x + 1, lambda x: x - 2)
F['u'] = Coc(lambda x: 4*x - 8, lambda x: x - 2)
F['w'] = Coc(lambda x: x - 2, lambda x: (x - 2)**2)
F['g'] = Coc(lambda x: x - 4, lambda x: (x - 1)**2)
F['h'] = Coc(lambda x: 3*x - 3, lambda x: x*x - x)
F['k'] = Coc(lambda x: x - 5, lambda x: 2*x - 6)
F['m'] = Coc(lambda x: 2*x + 1, lambda x: x - 3)
F['n'] = Coc(lambda x: x - 6, lambda x: (x + 2)**2)
F['v'] = Coc(lambda x: x + 1, lambda x: x - 3)
F['T'] = Coc(lambda x: Fr(600), lambda x: 12 - x)
F['c7'] = Coc(lambda x: 7*x - 14, lambda x: x - 2)   # el cociente del compañero (ejercicio B c), sin nombre en la hoja
f = F['f']
for s in (r'\(f(x)=\dfrac{x+1}{x-2}\)', r'\(u(x)=\dfrac{4x-8}{x-2}\)', r'\(w(x)=\dfrac{x-2}{(x-2)^{2}}\)', r'\(g(x)=\dfrac{x-4}{(x-1)^{2}}\)', r'\(h(x)=\dfrac{3x-3}{x^{2}-x}\)', r'\(k(x)=\dfrac{x-5}{2x-6}\)',
          r'\(m(x)=\dfrac{2x+1}{x-3}\)', r'\(n(x)=\dfrac{x-6}{(x+2)^{2}}\)', r'\(v(x)=\dfrac{x+1}{x-3}\)', r'\(T(x)=\dfrac{600}{12-x}\)', r'\(\lim_{x\to 2}\dfrac{7x-14}{x-2}\)', r'\(N(x)=x+1\), \(D(x)=x-2\), \(a=2\)'):
    esta(s, 'definición ' + s)

# ───────── molde de la hoja ─────────
TIT = 'Límites indefinidos por sustitución directa'
ok(A.startswith('<!--file:H10_limites_indefinidos_por_sustitucion_directa.html-->\n<!--title:%s-->\n<!--id:lim-indef-->\n<!--tab:H10 %s-->\n<article class="sheet" id="lim-indef" data-hoja="L30 H10">' % (TIT, TIT)), 'encabezado')
ok('<h1>%s</h1>' % TIT in A and A.count('<span class="status">CD-L30-H10 · v002 · Pendiente de APR</span>') == 1 and '<li>Cursos</li>\n      <li>Cálculo diferencial 1ª parte</li>\n      <li>Límites por sustitución directa</li>\n      <li><b>%s</b></li>' % TIT in A, 'título, ruta y pie')
ok(A.rstrip().endswith('<footer>\n  <span class="status">CD-L30-H10 · v002 · Pendiente de APR</span>\n</footer>\n</article>'), 'pie al final de la hoja')
ESC = ['ind-idea', 'ind-tope', 'ind-vivo']
ok(re.findall(r'data-scene="([^"]+)"', A) == ESC and re.findall(r"OA\.scene\('([^']+)'", E) == ESC, 'escenas')
for m_ in re.finditer(r'<div class="stage"', A): ok(A[:m_.start()].rstrip().endswith('</ol>'), 'falta «cómo leerla» justo antes de una animación')
ok(A.count('<p><b>Cómo leerla:</b></p>') == 3 and A.count('<ul class="keys">') == 3, 'cómo leerla y claves, una por animación')
ok(E.count('hold:3000') == 3 and E.count('dtQue(S,') == 3 and E.count('dtPasos(') == 4 and E.count('oaReg(S, k, N') == 1, 'hold, franja «Qué muestra», lectura con dtPasos y registro')
ok(A.count('card k1') == 2 and A.count('card k2') == 1 and A.count('card k3') == 1 and all(A.count(z) == 1 for z in ('prop p1', 'prop p2', 'prop p3', 'prop p4')) and A.count('<div class="ex">') == 3 and A.count('<summary>Pista</summary>') == 3 and A.count('<summary>Solución paso a paso</summary>') == 3 and 'De la vida cotidiana' in A and '<b>Modelo</b> (un modelo es' in A and A.count('class="why"') == 2 and 'Aviso de rigor' in A and 'errores frecuentes' in A and A.count('Para tener en cuenta') == 2, 'recuadros, ejemplos, ejercicios, avisos')
ok(re.findall(r'<span class="n">(\w)</span>', A) == ['A', 'B', 'C'], 'ejercicios A, B y C')
ok(A.count('<div class="props">') == 3 and A.count('<p class="lede">') == 1 and len(re.sub(r'<[^>]+>', '', A[A.index('<p class="lede">'):A.index('</p>', A.index('<p class="lede">'))])) < 800, 'entradilla corta y tres recuadros de color')
FRL = [x for pr in re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", E[E.index('var TXT'):E.index('return {', E.index('var TXT'))]) for x in pr] + re.findall(r"frase\('([^']*)'", E) + re.findall(r"inNota\(S, T, '([^']*)'", E)
ok(len(FRL) >= 30 and all(len(x) <= 50 for x in FRL), 'frases del lienzo de 50 caracteres o menos: ' + ', '.join(x for x in FRL if len(x) > 50))
ok(not any(re.search(r'[=<>+/]|\d\s*[-−]\s*\d|[-−]\d|^tope \d', x) for x in FRL), 'una frase del lienzo lleva una expresión como texto plano: ' + ', '.join(x for x in FRL if re.search(r'[=<>+/]|\d\s*[-−]\s*\d', x)))
ok('lmTxt(S, \'' not in E, 'no hay frases sueltas con lmTxt en las escenas')
QUE = re.findall(r"dtQue\(S, '([^']*)', '([^']*)'\)", E)
ok(len(QUE) == 3 and all(len(a) <= 45 and len(b) <= 50 for a, b in QUE), 'franjas «Qué muestra»')
SINC = re.sub(r'<!--.*?-->', '', A)
ok(not re.search(r'\d\.\d', SINC) and '\\sin' not in A and '\\sin' not in E, 'decimales con coma')
# LaTeX: delimitadores y llaves balanceados, sin < ni > sueltos, sin saltos pegados a un paréntesis
ok(A.count('\\(') == A.count('\\)') and A.count('\\[') - A.count('\\\\[') == A.count('\\]'), 'delimitadores TeX balanceados')
MATES = re.findall(r'\\\((.*?)\\\)', A, re.S) + re.findall(r'\\\[(.*?)\\\]', A, re.S)
ok(len(MATES) > 900, 'pocas fórmulas halladas: %d' % len(MATES))
def llaves(t):
    d = 0
    for i, c in enumerate(t):
        if c in '{}' and not (i and t[i - 1] == '\\'):
            d += 1 if c == '{' else -1
            if d < 0: return False
    return d == 0
for mt in MATES:
    ok(llaves(mt), 'llaves sin balancear en: ' + mt[:60]); ok(mt.count('\\left') == mt.count('\\right') and mt.count('\\begin{') == mt.count('\\end{'), 'left/right o begin/end sin pareja en: ' + mt[:60])
    ok('<' not in mt and '>' not in mt, '< o > sueltos dentro de TeX (usar \\lt, \\gt): ' + mt[:60]); ok('\\(' not in mt and '\\[' not in mt.replace('\\\\[', ''), 'fórmula sin cerrar antes de: ' + mt[:60])
    ok(not re.search(r'(?<![\\a-zA-Z])\\(?:frac|tfrac)\b', mt) and not re.search(r'\d,\d', mt.replace('{,}', '')), 'fracción chica o coma decimal sin llaves en: ' + mt[:60])
ok('\\\\(' not in A and '\\\\|' not in A, 'salto de línea pegado a un paréntesis o a una barra en un aligned')
ok(not re.search(r'\|-\d', A) and not re.search(r';\\ -\d', A), 'número negativo sin llaves después de una barra o de un punto y coma (queda con espacio de resta)')
for av in ('Se demuestra aquí', 'Se usa sin demostrar el límite de un polinomio', 'Se usa sin demostrar la propiedad del cociente', r'Se usan sin demostrar, solo en los ejemplos de la forma \(\dfrac{0}{0}\)', 'Se usan sin demostrar reglas de los números', 'Se usan sin demostrar reglas del orden', 'Se usan sin demostrar reglas de las igualdades', 'Alcance'):
    esta('<b>%s' % av, 'aviso de rigor: ' + av)
for s_ in ('todo número por \\(0\\) da \\(0\\)', 'un producto vale \\(0\\) solo si alguno de sus factores vale \\(0\\)', 'el cuadrado de un número distinto de \\(0\\) es positivo', 'la desigualdad triangular', 'el menor tiene el inverso mayor', 'exactamente cuando \\(a-c\\lt x\\lt a+c\\)',
           'se lee «infinito» y no es un número', 'se leen «más infinito» y «menos infinito»; no son números', 'se leen «entonces»', 'se lee «épsilon»', 'se lee «delta»', 'se lee «delta prima»', 'se lee «\\(x\\) sub cero»', 'se lee «valor absoluto de \\(u\\)»', '<b>forma indeterminada</b>', '<b>indefinida</b>', '<b>asíntota vertical</b>', '<b>por contradicción</b>',
           '<b>factor</b>', '<b>inverso</b>', '<b>opuesto</b>', '<b>Simplificar</b>', '<b>cociente</b>', '<b>numerador</b>', '<b>denominador</b>', '<b>tiende</b>', '<b>límite lateral</b>', '<b>tope</b>', '<b>superan cualquier tope</b>', '<b>acotada</b>', '<b>tolerancia</b>', '<b>vista ampliada</b>', '<b>escala de alturas</b>', '<b>Qué se demuestra.</b>', '<b>Cómo funciona el método de la primera parte.</b>', '<b>Cómo funciona el método de la segunda parte.</b>', '<b>Qué se demuestra:</b>', '<b>Cómo funciona el método:</b>'):
    esta(s_, 'término, lectura o aviso: ' + s_)
nv = vtex('hoja', PARTES/'10.art.html', 255)
ARM = RAIZ/'taller'/'src'/'l30'/'10-prop.html'
if ARM.exists() and 'H10_PARTES' not in os.environ:   # la hoja armada la hace el coordinador; si ya existe, tiene que estar al día con sus partes
    ok(ARM.read_text(encoding='utf-8') == A + '<!--SCENE-->\n' + ''.join((PARTES/x).read_text(encoding='utf-8') for x in ('_txt.js', '_det.js', '_lim.js', '_prop.js', '10.scene.js')), 'la hoja armada 10-prop.html no está al día con sus partes')
    vtex('hoja armada', ARM, 255)

# ───────── cada «nombre(número) = … = número» de las fórmulas, contra el cociente exacto; y cada «nombre(c) = a/b = valor», con su numerador y su denominador ─────────
def valores(et, mates, minimo):
    n = 0
    for mt in mates:
        for m_ in re.finditer(r'(?<![A-Za-z\\])([A-Za-z])\((' + NUMTEX + r')\)(?:&)?=', mt):
            nom, arg = m_.group(1), D(m_.group(2))
            if nom not in F: ok(False, '%s: función sin declarar en el verificador: %s' % (et, nom)); continue
            resto = re.split(r';|:|\\quad|\\qquad|\\ \\ |\\text|\\to|\\ne|\\gt|\\lt|\\\\|&&', mt[m_.end():])[0]
            ult = resto.split('=')[-1].strip().rstrip('.,').strip()
            fr = re.fullmatch(r'\\dfrac\{(' + NUMTEX + r')\}\{(' + NUMTEX + r')\}', ult)
            if fr:   # «f(c) = a/b», sin el resultado: se revisan el numerador y el denominador
                n += 1; ok(F[nom].num(arg) == D(fr.group(1)) and F[nom].den(arg) == D(fr.group(2)), '%s: en %s(%s) el numerador o el denominador escritos no son los de la función' % (et, nom, m_.group(2))); continue
            if not re.fullmatch(NUMTEX, ult): ok(False, '%s: no se pudo leer el valor de %s(%s): «%s»' % (et, nom, m_.group(2), ult)); continue
            n += 1; ok(F[nom].den(arg) != 0 and F[nom](arg) == D(ult), '%s: %s(%s) no es %s' % (et, nom, m_.group(2), ult))
            fr = re.match(r'\\dfrac\{(' + NUMTEX + r')\}\{(' + NUMTEX + r')\}=', resto)
            if fr: ok(F[nom].num(arg) == D(fr.group(1)) and F[nom].den(arg) == D(fr.group(2)), '%s: en %s(%s) el numerador o el denominador escritos no son los de la función' % (et, nom, m_.group(2)))
    ok(n >= minimo, '%s: se esperaban al menos %d valores de función y se hallaron %d' % (et, minimo, n))
    return n
nval = valores('hoja', MATES, 40)

# ───────── encabezado: por qué no se divide por 0, y las dos listas de valores ─────────
for s in (r'\(\dfrac{6}{2}=3\) porque \(3\cdot 2=6\)', r'\(5\cdot 0=0\), \(100\cdot 0=0\), \(-7\cdot 0=0\)', r'\(0\ne 3\)', r'\(1\cdot 0=0\), \(4\cdot 0=0\), \(-9\cdot 0=0\)', r'\(\dfrac{0}{4}=0\) porque \(0\cdot 4=0\)'): esta(s)
ok(not any(c*0 == 3 for c in [Fr(i, 7) for i in range(-700, 701)]) and all(c*0 == 0 for c in [Fr(i, 7) for i in range(-700, 701)]), 'ningún número por 0 da 3; todos dan 0')
ok(f.num(2) == 3 and f.den(2) == 0 and f.caso(2) == 2, 'f en 2: numerador 3 y denominador 0')
esta(r'Numerador: \(2+1=3\). Denominador: \(2-2=0\). Queda \(\dfrac{3}{0}\), que es indefinido: \(f(2)\) no existe')
for x in ('2.1', '2.01', '2.001', '1.9', '1.99', '1.999'):
    x = Fr(x); nu, de, y = f.num(x), f.den(x), f(x); neg = de < 0
    esta(r'En \(%s\). Numerador: \(%s+1=%s\). Denominador: \(%s-2=%s\). Cociente: \(f(%s)=\dfrac{%s}{%s}=%s\). Comprobación%s: \(%s\cdot%s=%s\)' % (tex(x), tex(x), tex(nu), tex(x), tex(de), tex(x), tex(nu), tex(de), tex(y), ' de la división' if x == Fr('2.1') else '', tex(y), '(%s)' % tex(de) if neg else ' ' + tex(de), tex(nu)))
    ok(y*de == nu and abs(nu - 3) <= Fr(1, 10), 'lista del encabezado en %s' % x)
esta(r'A la derecha los valores son \(31\), \(301\), \(3001\)'); esta(r'A la izquierda son \(-29\), \(-299\), \(-2999\)')
ok([f(Fr(x)) for x in ('2.1', '2.01', '2.001', '1.9', '1.99', '1.999')] == [31, 301, 3001, -29, -299, -2999], 'valores del encabezado')
esta(r'el numerador en \(2\) vale \(2+1=3\), y \(3\ne 0\); el denominador en \(2\) vale \(2-2=0\)')

# ───────── lo que la hoja dice de cada lugar: (función, lugar, caso, límite si es un número) ─────────
LUG = [('f', 2, 2, None), ('f', 3, 1, 4), ('f', -1, 1, 0), ('u', 2, 3, 4), ('w', 2, 3, None), ('g', 1, 2, None), ('h', 3, 1, 1), ('h', 0, 2, None), ('h', 1, 3, 3), ('k', 3, 2, None),
       ('m', 3, 2, None), ('m', 4, 1, 9), ('n', -2, 2, None), ('v', 5, 1, 3), ('v', 3, 2, None), ('v', -1, 1, 0), ('c7', 2, 3, 7), ('T', 6, 1, 100), ('T', 12, 2, None)]
RED = {('u', 2): lambda x: Fr(4), ('h', 1): lambda x: Fr(3)/x, ('c7', 2): lambda x: Fr(7), ('w', 2): None}   # formas simplificadas que la hoja usa en los casos 0/0
for nom, a, caso, L in LUG:
    fn = F[nom]; a = Fr(a); ok(fn.caso(a) == caso, '%s en %s: el caso no es el %d' % (nom, a, caso))
    if caso == 1: ok(fn(a) == L, '%s en %s: la sustitución directa no da %s' % (nom, a, L))
    if caso == 3 and RED[(nom, a)]:   # la forma simplificada coincide con la función en todo lugar cercano distinto de a, y su valor en a es el límite que dice la hoja
        r = RED[(nom, a)]; ok(all(fn(a + Fr(i, 1000)) == r(a + Fr(i, 1000)) for i in range(-400, 401) if i) and r(a) == L, '%s en %s: la forma simplificada no coincide o no da %s' % (nom, a, L))
    if caso == 2 and nom != 'T':   # el denominador no vale 0 en los lugares vecinos, y los valores crecen de tamaño a cada lado
        ok(all(fn.den(a + Fr(i, 1000)) != 0 for i in range(-900, 901) if i), '%s: el denominador se anula cerca de %s' % (nom, a)); ok(fn.signo(a, 1)[1] and fn.signo(a, -1)[1], '%s: los valores no crecen de tamaño cerca de %s' % (nom, a))
ok(all(F['w'](2 + Fr(i, 1000)) == 1/Fr(i, 1000) for i in range(-400, 401) if i), 'w(x) = 1/(x − 2) para x ≠ 2')
# límites escritos con su valor o con ±∞
nl = 0; INF = {}
for m_ in re.finditer(r'\\lim_\{x\\to (' + NUMTEX + r')(\^\{[-+]\})?\}([a-zA-Z])\(x\)=(' + NUMTEX + r'|[-+]\\infty)', A):
    a, lado, nom, val = D(m_.group(1)), m_.group(2), m_.group(3), m_.group(4)
    if nom not in F: ok(False, 'límite de una función sin declarar: ' + m_.group(0)); continue
    fn = F[nom]; nl += 1
    if 'infty' in val:
        sg = 1 if val[0] == '+' else -1; lados = [1] if lado and '+' in lado else ([-1] if lado else [1, -1])
        if nom == 'T': lados = [x for x in lados if x == -1]; ok(lado is not None and '-' in lado, 'T solo se estudia por la izquierda de 12')
        ok(fn.caso(a) == 2 and all(fn.signo(a, l) == (sg, True) for l in lados), 'lateral infinito mal: ' + m_.group(0)); INF[(nom, a, lado or '')] = sg
    else:
        v = D(val); ok(lado is None, 'lateral finito inesperado: ' + m_.group(0))
        ok((fn.caso(a) == 1 and fn(a) == v) or ((nom, a) in RED and RED[(nom, a)] and RED[(nom, a)](a) == v), 'límite mal: ' + m_.group(0))
ok(nl >= 27, 'se esperaban al menos 27 límites escritos y se hallaron %d' % nl)
ESP = {('f', 2, '^{+}'): 1, ('f', 2, '^{-}'): -1, ('g', 1, '^{+}'): -1, ('g', 1, '^{-}'): -1, ('g', 1, ''): -1, ('h', 0, '^{+}'): 1, ('h', 0, '^{-}'): -1, ('k', 3, '^{+}'): -1, ('k', 3, '^{-}'): 1,
       ('m', 3, '^{+}'): 1, ('m', 3, '^{-}'): -1, ('n', -2, ''): -1, ('T', 12, '^{-}'): 1}
ok(INF == {(a, Fr(b), c): d for (a, b, c), d in ESP.items()}, 'los laterales infinitos escritos no son los esperados: %s' % sorted((a, str(b), c, d) for (a, b, c), d in INF.items()))
for s in (r'\(\lim_{x\to 3}f(x)=4\)', r'\(\lim_{x\to -1}f(x)=0\)', r'\(\lim_{x\to 2}u(x)=4\)', r'\(\lim_{x\to 3}h(x)=1\)', r'\(\lim_{x\to 1}h(x)=3\)', r'\(\lim_{x\to 4}m(x)=9\)', r'\(\lim_{x\to 5}v(x)=3\)', r'\(\lim_{x\to -1}v(x)=0\)', r'\(\lim_{x\to 6}T(x)=100\)',
          r'\(f\) no tiene límite en \(2\)', r'\(g\) no tiene límite en \(1\)', r'\(h\) no tiene límite en \(0\)', r'\(k\) no tiene límite en \(3\)', r'\(m\) no tiene límite en \(3\)', r'\(n\) no tiene límite en \(-2\)', r'\(v\) no tiene límite en \(3\)', 'El límite existe y es \\(7\\)'): esta(s)
# signos que la hoja afirma en intervalos concretos (rejilla)
def rej(lo, hi, n=400): return [Fr(lo) + (Fr(hi) - Fr(lo))*Fr(i, n) for i in range(1, n)]
ok(all(f(x) > 0 for x in rej(2, 3)) and all(f(x) < 0 and x + 1 > 2 for x in rej(1, 2)), 'signos de f')
ok(all(F['g'](x) < 0 for x in rej(0, 1) + rej(1, 2)) and all(x - 4 < 0 for x in rej(0, 2)), 'signos de g')
ok(all(F['h'](x) > 0 and x*(x - 1) < 0 and 3*x - 3 < 0 for x in rej(0, 1)) and all(F['h'](x) < 0 and x*(x - 1) > 0 and 3*x - 3 < 0 for x in rej(-1, 0)), 'signos de h cerca de 0')
ok(all(F['k'](x) < 0 and x - 5 < 0 and 2*x - 6 > 0 for x in rej(3, 5)) and all(F['k'](x) > 0 and x - 5 < 0 and 2*x - 6 < 0 for x in rej(1, 3)), 'signos de k')
ok(all(F['m'](x) > 0 and 2*x + 1 > 0 for x in rej(3, 4)) and all(F['m'](x) < 0 and 2*x + 1 > 0 for x in rej(2, 3)) and all((2*x + 1 > 0) == (x > Fr(-1, 2)) for x in rej(-3, 3)), 'signos de m')
ok(all(F['n'](x) < 0 and x - 6 < 0 for x in rej(-3, -2) + rej(-2, -1)), 'signos de n')
ok(all(F['T'](x) > 0 for x in rej(0, 12)), 'T positivo en su dominio')
# raíces de los denominadores que la hoja resuelve
ok([x for x in [Fr(i, 4) for i in range(-40, 41)] if x*x - x == 0] == [0, 1] and [x for x in [Fr(i, 4) for i in range(-40, 41)] if 2*x - 6 == 0] == [3] and [x for x in [Fr(i, 4) for i in range(-40, 41)] if (x + 2)**2 == 0] == [-2] and [x for x in [Fr(i, 4) for i in range(-40, 41)] if (x - 1)**2 == 0] == [1], 'lugares donde se anulan los denominadores')
ok(all(x*x - x == x*(x - 1) and 4*x - 8 == 4*(x - 2) and 3*x - 3 == 3*(x - 1) and 7*x - 14 == 7*(x - 2) and (x - 2)**2 == (x - 2)*(x - 2) for x in [Fr(i, 7) for i in range(-70, 71)]), 'factorizaciones (rejilla)')
for s in (r'\(x\cdot x-x\cdot 1=x^{2}-x\)', r'\(4\cdot x-4\cdot 2=4x-8\)', r'\(3\cdot x-3\cdot 1=3x-3\)', r'\(7\cdot x-7\cdot 2=7x-14\)', r'queda \(u(x)=4\) para todo \(x\ne 2\)', r'queda \(w(x)=\dfrac{1}{x-2}\) para todo \(x\ne 2\)', r'queda \(h(x)=\dfrac{3}{x}\)'): esta(s)

# ───────── recuadro de la demostración: el caso con números y rejillas ─────────
b = f.num(2); ok(b == 3, 'b = 3')
def delta(K): return min(Fr(3, 2), b/(2*K), Fr(1))
for K in (10, 15, 20, 25, 30, 100, 1000, 12345):   # primera parte, en rejilla: todo x con 0 < |x − 2| < δ cumple |f(x)| > K
    d = delta(K)
    for i in range(-199, 200):
        if i: x = 2 + d*Fr(i, 200); ok(0 < abs(x - 2) < d and abs(f(x)) > K and abs(f.num(x)) > Fr(3, 2) and 0 < abs(f.den(x)) < b/(2*K) and 1/abs(f.den(x)) > 2*K/b, 'rejilla de la demostración: K = %s, x = %s' % (K, x))
ok(delta(10) == Fr('0.15') and Fr(3, 2*10) == Fr('0.15') and Fr(3, 2) == Fr('1.5') and Fr(3, 2)*Fr(20, 3) == 10 and Fr(1)/Fr('0.1') == 10 > Fr(20, 3), 'números del caso K = 10')
for x in rej('0.5', '3.5'): ok(abs(x - 2) < Fr(3, 2) and x + 1 > Fr(3, 2) and abs((x + 1) - 3) == abs(x - 2), 'δ₁ = 1,5: x = %s' % x)
for s in (r'\(K=10\)', r'La tolerancia es \(\dfrac{3}{2}=1{,}5\)'.replace('La', 'la'), r'\(|(x+1)-3|=|x-2|\), porque \(1-3=-2\)', r'Sirve \(\delta_{1}=1{,}5\)', r'\(x\gt 2-1{,}5\), es decir, \(x\gt 0{,}5\)', r'\(x+1\gt 1{,}5\)', r'producto \(2\cdot 10=20\); la tolerancia es \(\dfrac{3}{20}=0{,}15\)', r'Sirve \(\delta_{2}=0{,}15\)',
          r'\(\delta=\min\{1{,}5;\ 0{,}15;\ 1\}=0{,}15\)', r'Su distancia a \(2\) es \(2{,}1-2=0{,}1\), menor que \(0{,}15\)', r'Numerador: \(2{,}1+1=3{,}1\), mayor que \(1{,}5\)', r'Denominador: \(2{,}1-2=0{,}1\), menor que \(0{,}15\) y distinto de \(0\)',
          r'\(\dfrac{1}{0{,}1}=10\) y \(\dfrac{2\cdot 10}{3}=\dfrac{20}{3}\); como \(10=\dfrac{30}{3}\), se cumple \(10\gt \dfrac{20}{3}\)', r'\(f(2{,}1)=\dfrac{3{,}1}{0{,}1}=31\), y \(31\gt 10\)', r'\(1{,}5\cdot \dfrac{20}{3}=\dfrac{30}{3}=10\)',
          r'<br>\(|b|=|(b-N(x))+N(x)|\) — se resta y se suma \(N(x)\)', r'<br>\(|b|\le |b-N(x)|+|N(x)|\) — desigualdad triangular', r'<br>\(|b|\lt \dfrac{|b|}{2}+|N(x)|\) — se encadenan las líneas segunda y quinta', r'<br>\(\dfrac{|b|}{2}\lt |N(x)|\) — se hace la resta de la izquierda', r'<br>\(|f(x)|=\dfrac{|N(x)|}{|D(x)|}\) — valor absoluto de un cociente', r'<br>\({}=|N(x)|\cdot \dfrac{1}{|D(x)|}\) — dividir es multiplicar por el inverso', r'<br>\({}\gt \dfrac{|b|}{2}\cdot \dfrac{2K}{|b|}\) — se multiplican las dos desigualdades (pasos 6 y 7)', r'<br>\({}=K\) — se simplifica el \(2\)',
          r'<br>\(|f(x)|=|(f(x)-L)+L|\) — se resta y se suma \(L\)', r'<br>\(|f(x)|\le |f(x)-L|+|L|\) — desigualdad triangular', r'<br>\(|f(x)|\lt 1+|L|\) — se encadenan las líneas segunda y cuarta', r'\(\delta=\min\{\delta_{1},\ \delta_{2},\ r\}\)', r'\(x_{0}=a+\dfrac{m}{2}\)', r'\(K=1+|L|\)'): esta(s)
# las identidades con letras de la demostración, en una rejilla de valores (b ≠ 0, K > 0, N cerca de b, D chico y no nulo)
for bb in (Fr(3), Fr(-3), Fr(1, 2), Fr(-7, 3)):
    for KK in (Fr(1, 3), Fr(10), Fr(250)):
        ok(abs(bb)/2*(2*KK/abs(bb)) == KK and abs(bb) - abs(bb)/2 == abs(bb)/2, 'simplificación con letras')
        for i in range(-9, 10):
            Nx = bb + abs(bb)/2*Fr(i, 10)
            ok(abs(bb) <= abs(bb - Nx) + abs(Nx) and abs(Nx) > abs(bb)/2 and (Nx > 0) == (bb > 0) and (Nx > bb/2 if bb > 0 else Nx < bb/2), 'numerador cerca de b: b = %s' % bb)
            for j in (-9, -3, 1, 5, 9):
                Dx = abs(bb)/(2*KK)*Fr(j, 10); ok(abs(Nx/Dx) == abs(Nx)/abs(Dx) == abs(Nx)*(1/abs(Dx)) and 1/abs(Dx) > 2*KK/abs(bb) and abs(Nx/Dx) > KK, 'cadena con letras: b = %s, K = %s' % (bb, KK))
# segunda parte, con números: L = 14
ok(14 - 1 == 13 and 14 + 1 == 15 and 1 + 14 == 15 and delta(15) == Fr('0.1') and f(Fr('2.05')) == 61 and not (13 < 61 < 15), 'caso L = 14')
for L in [Fr(i, 3) for i in range(-90, 91)]:   # ningún candidato L sirve: dentro de la banda del tope 1 + |L| hay valores a distancia 1 o más de L
    d = delta(1 + abs(L)); x = 2 + d/2; ok(abs(f(x)) > 1 + abs(L) and abs(f(x) - L) >= 1, 'candidato L = %s' % L)
for s in (r'entre \(14-1=13\) y \(14+1=15\)', r'\(K=1+14=15\)', r'\(\delta_{2}=\dfrac{3}{2\cdot 15}=\dfrac{3}{30}=0{,}1\)', r'\(\delta=\min\{1{,}5;\ 0{,}1;\ 1\}=0{,}1\)', r'numerador \(2{,}05+1=3{,}05\); denominador \(2{,}05-2=0{,}05\); \(f(2{,}05)=\dfrac{3{,}05}{0{,}05}=61\)'): esta(s)
# los dos topes escritos bajo la animación de la demostración
def tope(K):
    d = Fr(3, 2*K); e = Fr(6, 5*K); return dict(K=K, d=d, lo=2 - d, hi=2 + d, e=e, xr=2 + e, xl=2 - e, nr=3 + e, nl=3 - e, yr=f(2 + e), yl=f(2 - e))
for K in (10, 30):
    o = tope(K); t = tex; ok(0 < abs(o['xr'] - 2) < o['d'] and 0 < abs(o['xl'] - 2) < o['d'] and abs(o['xr'] - 2) == o['e'] == abs(o['xl'] - 2), 'los dos topes: las pruebas no quedan dentro de la banda, K = %d' % K)
    esta(r'\(K=%d\). Producto: \(2\cdot %d=%d\). División: \(\dfrac{3}{%d}=%s\). Entonces \(\delta=%s\) y la banda va de \(2-%s=%s\) a \(2+%s=%s\). Prueba en \(%s\): está dentro de la banda, porque \(|%s-2|=|%s|=%s\) y \(%s\lt %s\); numerador \(%s+1=%s\); denominador \(%s-2=%s\); cociente \(\dfrac{%s}{%s}=%s\), y \(%s\gt %d\). Prueba en \(%s\): está dentro de la banda, porque \(|%s-2|=|{%s}|=%s\) y \(%s\lt %s\); numerador \(%s+1=%s\); denominador \(%s-2=%s\); cociente \(\dfrac{%s}{%s}=%s\); \(|{%s}|=%s\), y \(%s\gt %d\).'
         % (K, K, 2*K, 2*K, t(o['d']), t(o['d']), t(o['d']), t(o['lo']), t(o['d']), t(o['hi']), t(o['xr']), t(o['xr']), t(o['xr'] - 2), t(abs(o['xr'] - 2)), t(abs(o['xr'] - 2)), t(o['d']), t(o['xr']), t(o['nr']), t(o['xr']), t(o['e']), t(o['nr']), t(o['e']), t(o['yr']), t(o['yr']), K, t(o['xl']), t(o['xl']), t(o['xl'] - 2), t(abs(o['xl'] - 2)), t(abs(o['xl'] - 2)), t(o['d']), t(o['xl']), t(o['nl']), t(o['xl']), t(-o['e']), t(o['nl']), t(-o['e']), t(o['yl']), t(o['yl']), t(-o['yl']), t(-o['yl']), K), 'los dos topes con su cuenta: K = %d' % K)
# recuadro de los laterales: caso con números y regla de signos
ok(f(Fr('2.1')) == 31 > 10 and f(Fr('1.9')) == -29 < -10 and 3 - Fr('1.5') == Fr('1.5') and 3 + Fr('1.5') == Fr('4.5'), 'laterales con números')
for s in (r'\(f(2{,}1)=31\), positivo, y \(31\gt 10\)', r'\(f(1{,}9)=-29\), negativo, y \(-29\lt -10\)', r'entre \(3-1{,}5=1{,}5\) y \(3+1{,}5=4{,}5\)', r'si \(a\lt x\lt a+\delta\), entonces \(f(x)\gt K\)', r'si \(a\lt x\lt a+\delta\), entonces \(f(x)\lt -K\)', r'\(a-\delta\lt x\lt a\)', r'\(0\lt |x-a|\lt \delta\)'): esta(s)
for p in (Fr(3), Fr(1, 2)):
    for q in (Fr(5), Fr(1, 7)): ok(p/q > 0 and p/-q < 0 and -p/q < 0 and -p/-q > 0, 'regla de los signos')
# recuadro número ↔ figura: las tres posiciones escritas
for s in (r'\(x=2{,}15\). Distancia al \(2\): \(2{,}15-2=0{,}15\). Numerador: \(2{,}15+1=3{,}15\). Denominador: \(2{,}15-2=0{,}15\). Cociente: \(f(2{,}15)=\dfrac{3{,}15}{0{,}15}=21\). Comprobación: \(21\cdot 0{,}15=3{,}15\)',
          r'\(x=1{,}95\). Distancia al \(2\): \(2-1{,}95=0{,}05\). Numerador: \(1{,}95+1=2{,}95\). Denominador: \(1{,}95-2=-0{,}05\). Cociente: \(f(1{,}95)=\dfrac{2{,}95}{-0{,}05}=-59\). Comprobación: \(-59\cdot(-0{,}05)=2{,}95\). Esta altura no cabe en el dibujo',
          r'Las posiciones son \(1{,}7\); \(1{,}8\); \(1{,}85\); \(1{,}9\); \(1{,}95\); \(1{,}98\); \(1{,}99\); \(2\); \(2{,}01\); \(2{,}02\); \(2{,}05\); \(2{,}1\); \(2{,}15\); \(2{,}2\) y \(2{,}3\)'): esta(s)
ok(f(Fr('2.15')) == 21 and f(Fr('1.95')) == -59 and abs(f(Fr('1.95'))) > 35, 'posiciones del recuadro k3')

# ───────── ejemplos y ejercicios: cada operación escrita, con su valor exacto ─────────
g, h, k, m, n, v, T, u, w = F['g'], F['h'], F['k'], F['m'], F['n'], F['v'], F['T'], F['u'], F['w']
X = Fr
CU = [  # (lo que debe ser cierto, la cuenta tal como está escrita)
 (f.num(3) == 4 and f.den(3) == 1, r'numerador \(3+1=4\); denominador \(3-2=1\); división \(\dfrac{4}{1}=4\)'), (f.num(-1) == 0 and f.den(-1) == -3, r'numerador \(-1+1=0\); denominador \(-1-2=-3\); división \(\dfrac{0}{-3}=0\)'),
 (u.num(2) == 0 and u.den(2) == 0, r'Numerador en \(2\): \(4\cdot 2-8\); producto \(4\cdot 2=8\); resta \(8-8=0\). Denominador en \(2\): \(2-2=0\)'),
 (u.num(X('2.1')) == X('0.4') and u.den(X('2.1')) == X('0.1') and u(X('2.1')) == 4, r'numerador \(4\cdot 2{,}1=8{,}4\) y \(8{,}4-8=0{,}4\); denominador \(2{,}1-2=0{,}1\); cociente \(\dfrac{0{,}4}{0{,}1}=4\)'),
 (w.num(2) == 0 and w.den(2) == 0, r'Numerador en \(2\): \(2-2=0\). Denominador en \(2\): \((2-2)^{2}=0^{2}\), y \(0^{2}=0\cdot 0=0\)'),
 (w.num(X('2.1')) == X('0.1') and w.den(X('2.1')) == X('0.01') and w(X('2.1')) == 10, r'en \(2{,}1\), numerador \(2{,}1-2=0{,}1\); denominador \(0{,}1\cdot 0{,}1=0{,}01\); cociente \(\dfrac{0{,}1}{0{,}01}=10\)'),
 (w.num(X('1.9')) == X('-0.1') and w.den(X('1.9')) == X('0.01') and w(X('1.9')) == -10, r'En \(1{,}9\), numerador \(1{,}9-2=-0{,}1\); denominador \((-0{,}1)\cdot(-0{,}1)=0{,}01\); cociente \(\dfrac{-0{,}1}{0{,}01}=-10\)'),
 (f(X('2.01')) == 301 and f(X('1.99')) == -299, r'\(f(2{,}1)=31\) y \(f(2{,}01)=301\), positivos y cada vez mayores; \(f(1{,}9)=-29\) y \(f(1{,}99)=-299\)'),
 (g.num(1) == -3 and g.den(1) == 0, r'Resta: \(1-4=-3\)'), (True, r'Resta: \(1-1=0\). Potencia: \(0^{2}=0\cdot 0=0\)'), (g.caso(1) == 2, r'Queda \(\dfrac{-3}{0}\): indefinido'),
 (g.num(X('1.1')) == X('-2.9') and g.den(X('1.1')) == X('0.01') and g(X('1.1')) == -290, r'Numerador: \(1{,}1-4=-2{,}9\). Denominador: \(1{,}1-1=0{,}1\) y \(0{,}1\cdot 0{,}1=0{,}01\). Cociente: \(g(1{,}1)=\dfrac{-2{,}9}{0{,}01}=-290\)'),
 (g.num(X('0.9')) == X('-3.1') and g.den(X('0.9')) == X('0.01') and g(X('0.9')) == -310, r'Numerador: \(0{,}9-4=-3{,}1\). Denominador: \(0{,}9-1=-0{,}1\) y \((-0{,}1)\cdot(-0{,}1)=0{,}01\). Cociente: \(g(0{,}9)=\dfrac{-3{,}1}{0{,}01}=-310\)'),
 (g(X('1.01')) == -29900 and g(X('0.99')) == -30100 and g.den(X('1.01')) == X('0.0001') == g.den(X('0.99')), r'\(g(1{,}01)=\dfrac{-2{,}99}{0{,}0001}=-29900\) y \(g(0{,}99)=\dfrac{-3{,}01}{0{,}0001}=-30100\) (las cuentas: en \(1{,}01\), numerador \(1{,}01-4=-2{,}99\); denominador \(1{,}01-1=0{,}01\) y \(0{,}01\cdot 0{,}01=0{,}0001\). En \(0{,}99\), numerador \(0{,}99-4=-3{,}01\); denominador \(0{,}99-1=-0{,}01\) y \((-0{,}01)\cdot(-0{,}01)=0{,}0001\))'),
 (h.num(3) == 6 and h.den(3) == 6, r'Numerador: \(3\cdot 3-3\); producto \(3\cdot 3=9\); resta \(9-3=6\). Denominador: \(3^{2}-3\); potencia \(3^{2}=3\cdot 3=9\); resta \(9-3=6\)'), (h(3) == 1, r'División: \(\dfrac{6}{6}=1\)'),
 (h.num(0) == -3 and h.den(0) == 0, r'Numerador: \(3\cdot 0-3\); producto \(3\cdot 0=0\); resta \(0-3=-3\). Denominador: \(0^{2}-0\); potencia \(0^{2}=0\cdot 0=0\); resta \(0-0=0\)'),
 (h.num(X('0.1')) == X('-2.7') and h.den(X('0.1')) == X('-0.09') and h(X('0.1')) == 30, r'Numerador: \(3\cdot 0{,}1=0{,}3\) y \(0{,}3-3=-2{,}7\). Denominador: \(0{,}1\cdot 0{,}1=0{,}01\) y \(0{,}01-0{,}1=-0{,}09\). Cociente: \(h(0{,}1)=\dfrac{-2{,}7}{-0{,}09}=30\)'),
 (h.num(X('-0.1')) == X('-3.3') and h.den(X('-0.1')) == X('0.11') and h(X('-0.1')) == -30, r'Numerador: \(3\cdot(-0{,}1)=-0{,}3\) y \(-0{,}3-3=-3{,}3\). Denominador: \((-0{,}1)\cdot(-0{,}1)=0{,}01\) y \(0{,}01-(-0{,}1)=0{,}01+0{,}1=0{,}11\). Cociente: \(h(-0{,}1)=\dfrac{-3{,}3}{0{,}11}=-30\)'),
 (h.num(1) == 0 and h.den(1) == 0, r'Numerador: \(3\cdot 1-3\); producto \(3\cdot 1=3\); resta \(3-3=0\). Denominador: \(1^{2}-1\); potencia \(1^{2}=1\cdot 1=1\); resta \(1-1=0\)'), (X(3)/1 == 3, r'División: \(\dfrac{3}{1}=3\)'),
 (h.num(X('1.2')) == X('0.6') and h.den(X('1.2')) == X('0.24') and h(X('1.2')) == X('2.5'), r'En \(1{,}2\): numerador \(3\cdot 1{,}2=3{,}6\) y \(3{,}6-3=0{,}6\); denominador \(1{,}2\cdot 1{,}2=1{,}44\) y \(1{,}44-1{,}2=0{,}24\); \(h(1{,}2)=\dfrac{0{,}6}{0{,}24}=2{,}5\)'),
 (h.num(X('0.8')) == X('-0.6') and h.den(X('0.8')) == X('-0.16') and h(X('0.8')) == X('3.75') and h(X('1.2')) < 3 < h(X('0.8')), r'En \(0{,}8\): numerador \(3\cdot 0{,}8=2{,}4\) y \(2{,}4-3=-0{,}6\); denominador \(0{,}8\cdot 0{,}8=0{,}64\) y \(0{,}64-0{,}8=-0{,}16\); \(h(0{,}8)=\dfrac{-0{,}6}{-0{,}16}=3{,}75\). Los dos valores rodean a \(3\)'),
 (k.num(3) == -2 and k.den(3) == 0, r'Resta: \(3-5=-2\)'), (True, r'Producto: \(2\cdot 3=6\). Resta: \(6-6=0\)'),
 (k.num(X('3.1')) == X('-1.9') and k.den(X('3.1')) == X('0.2') and k(X('3.1')) == X('-9.5'), r'En \(3{,}1\): numerador \(3{,}1-5=-1{,}9\); denominador \(2\cdot 3{,}1=6{,}2\) y \(6{,}2-6=0{,}2\); \(k(3{,}1)=\dfrac{-1{,}9}{0{,}2}=-9{,}5\)'),
 (k.num(X('3.01')) == X('-1.99') and k.den(X('3.01')) == X('0.02') and k(X('3.01')) == X('-99.5'), r'En \(3{,}01\): numerador \(3{,}01-5=-1{,}99\); denominador \(2\cdot 3{,}01=6{,}02\) y \(6{,}02-6=0{,}02\); \(k(3{,}01)=\dfrac{-1{,}99}{0{,}02}=-99{,}5\)'),
 (k.num(X('2.9')) == X('-2.1') and k.den(X('2.9')) == X('-0.2') and k(X('2.9')) == X('10.5'), r'En \(2{,}9\): numerador \(2{,}9-5=-2{,}1\); denominador \(2\cdot 2{,}9=5{,}8\) y \(5{,}8-6=-0{,}2\); \(k(2{,}9)=\dfrac{-2{,}1}{-0{,}2}=10{,}5\)'),
 (k.num(X('2.99')) == X('-2.01') and k.den(X('2.99')) == X('-0.02') and k(X('2.99')) == X('100.5'), r'En \(2{,}99\): numerador \(2{,}99-5=-2{,}01\); denominador \(2\cdot 2{,}99=5{,}98\) y \(5{,}98-6=-0{,}02\); \(k(2{,}99)=\dfrac{-2{,}01}{-0{,}02}=100{,}5\)'),
 (m.num(3) == 7 and m.den(3) == 0, r'\(2\cdot 3+1\). Producto: \(2\cdot 3=6\). Suma: \(6+1=7\). Denominador. Se reemplaza \(x\) por \(3\): \(3-3\). Resta: \(3-3=0\). Queda \(\dfrac{7}{0}\)'),
 (m.num(X('3.1')) == X('7.2') and m.den(X('3.1')) == X('0.1') and m(X('3.1')) == 72, r'Numerador: \(2\cdot 3{,}1=6{,}2\) y \(6{,}2+1=7{,}2\). Denominador: \(3{,}1-3=0{,}1\). Cociente: \(m(3{,}1)=\dfrac{7{,}2}{0{,}1}=72\)'),
 (m.num(X('3.01')) == X('7.02') and m.den(X('3.01')) == X('0.01') and m(X('3.01')) == 702, r'Numerador: \(2\cdot 3{,}01=6{,}02\) y \(6{,}02+1=7{,}02\). Denominador: \(3{,}01-3=0{,}01\). Cociente: \(m(3{,}01)=\dfrac{7{,}02}{0{,}01}=702\)'),
 (m.num(X('2.9')) == X('6.8') and m.den(X('2.9')) == X('-0.1') and m(X('2.9')) == -68, r'Numerador: \(2\cdot 2{,}9=5{,}8\) y \(5{,}8+1=6{,}8\). Denominador: \(2{,}9-3=-0{,}1\). Cociente: \(m(2{,}9)=\dfrac{6{,}8}{-0{,}1}=-68\)'),
 (m.num(X('2.99')) == X('6.98') and m.den(X('2.99')) == X('-0.01') and m(X('2.99')) == -698, r'Numerador: \(2\cdot 2{,}99=5{,}98\) y \(5{,}98+1=6{,}98\). Denominador: \(2{,}99-3=-0{,}01\). Cociente: \(m(2{,}99)=\dfrac{6{,}98}{-0{,}01}=-698\)'),
 (m.num(4) == 9 and m.den(4) == 1 and m(4) == 9, r'\(2\cdot 4+1\). Producto: \(2\cdot 4=8\). Suma: \(8+1=9\). Denominador: \(4-3=1\). No dio \(0\): caso 1. División: \(\dfrac{9}{1}=9\)'),
 (n.num(-2) == -8 and n.den(-2) == 0, r'\(-2-6\). Resta: \(-2-6=-8\). Denominador: \((-2+2)^{2}\). Suma: \(-2+2=0\). Potencia: \(0^{2}=0\cdot 0=0\). Queda \(\dfrac{-8}{0}\)'),
 (n.num(X('-1.9')) == X('-7.9') and n.den(X('-1.9')) == X('0.01') and n(X('-1.9')) == -790, r'Numerador: \(-1{,}9-6=-7{,}9\). Denominador: \(-1{,}9+2=0{,}1\) y \(0{,}1\cdot 0{,}1=0{,}01\). Cociente: \(n(-1{,}9)=\dfrac{-7{,}9}{0{,}01}=-790\)'),
 (n.num(X('-2.1')) == X('-8.1') and n.den(X('-2.1')) == X('0.01') and n(X('-2.1')) == -810, r'Numerador: \(-2{,}1-6=-8{,}1\). Denominador: \(-2{,}1+2=-0{,}1\) y \((-0{,}1)\cdot(-0{,}1)=0{,}01\). Cociente: \(n(-2{,}1)=\dfrac{-8{,}1}{0{,}01}=-810\)'),
 (v.num(5) == 6 and v.den(5) == 2 and v(5) == 3, r'Numerador: \(5+1=6\). Denominador: \(5-3=2\). No dio \(0\): caso 1. División: \(\dfrac{6}{2}=3\)'), (v.num(3) == 4 and v.den(3) == 0, r'Numerador: \(3+1=4\). Denominador: \(3-3=0\). Queda \(\dfrac{4}{0}\): caso 2'),
 (v.num(-1) == 0 and v.den(-1) == -4 and v(-1) == 0, r'Numerador: \(-1+1=0\). Denominador: \(-1-3=-4\). El denominador no dio \(0\): caso 1. División: \(\dfrac{0}{-4}=0\)'),
 (F['c7'].num(2) == 0 and F['c7'].den(2) == 0, r'Numerador en \(2\): \(7\cdot 2-14\); producto \(7\cdot 2=14\); resta \(14-14=0\). Denominador: \(2-2=0\). Queda \(\dfrac{0}{0}\): caso 3'),
 (F['c7'].num(X('2.1')) == X('0.7') and F['c7'](X('2.1')) == 7, r'numerador \(7\cdot 2{,}1=14{,}7\) y \(14{,}7-14=0{,}7\); denominador \(2{,}1-2=0{,}1\); cociente \(\dfrac{0{,}7}{0{,}1}=7\)'),
 (T.den(6) == 6 and T(6) == 100, r'\(12-6\). Resta: \(12-6=6\). No dio \(0\): caso 1. División: \(\dfrac{600}{6}=100\)'), (T.den(12) == 0 and T.num(12) == 600, r'\(12-12\). Resta: \(12-12=0\). Queda \(\dfrac{600}{0}\), indefinido: caso 2, porque \(600\ne 0\)'),
 (T(11) == 600, r'Denominador: \(12-11=1\). Cociente: \(T(11)=\dfrac{600}{1}=600\)'), (T(X('11.9')) == 6000, r'Denominador: \(12-11{,}9=0{,}1\). Cociente: \(T(11{,}9)=\dfrac{600}{0{,}1}=6000\) minutos. Comprobación: \(6000\cdot 0{,}1=600\)'),
 (T(X('11.99')) == 60000, r'Denominador: \(12-11{,}99=0{,}01\). Cociente: \(T(11{,}99)=\dfrac{600}{0{,}01}=60000\) minutos. Comprobación: \(60000\cdot 0{,}01=600\)'),
 (X(600, 1000) == X('0.6') and 12 - X('0.6') == X('11.4'), r'Las cuentas: \(\dfrac{600}{1000}=0{,}6\) y \(12-0{,}6=11{,}4\)'),
 (T(X('11.4')) == 1000 and T(X('11.5')) == 1200 > 1000 > T(11), r'\(12-11{,}4=0{,}6\) y \(T(11{,}4)=\dfrac{600}{0{,}6}=1000\), justo \(1000\). Con una fuga mayor: \(12-11{,}5=0{,}5\) y \(T(11{,}5)=\dfrac{600}{0{,}5}=1200\), más de \(1000\). Con una menor: \(T(11)=600\), menos de \(1000\)'),
 (True, r'<br>\(\dfrac{600}{12-x}\gt 1000\) — lo que se pide' + '\n      ' + r'<br>\(600\gt 1000\cdot(12-x)\) — se multiplica por \(12-x\), positivo' + '\n      ' + r'<br>\(0{,}6\gt 12-x\) — se divide por \(1000\), positivo' + '\n      ' + r'<br>\(x+0{,}6\gt 12\) — se suma \(x\)' + '\n      ' + r'<br>\(x\gt 11{,}4\) — se resta \(0{,}6\)'),
 (True, r'con \(0\le x\lt 12\)'), (True, r'con fugas de más de \(11{,}4\) y menos de \(12\) litros por minuto')]
for vv, s in CU: ok(vv, 'cuenta falsa: ' + s); esta(s)
# ejercicio C: la desigualdad, línea por línea, en una rejilla del dominio; y la versión con un tope K cualquiera
for i in range(0, 1200):
    x = Fr(i, 100); c = [T(x) > 1000, 600 > 1000*(12 - x), Fr('0.6') > 12 - x, x + Fr('0.6') > 12, x > Fr('11.4')]; ok(len(set(c)) == 1, 'ejercicio C d): las líneas no son equivalentes en x = %s' % x)
    for K in (Fr(60), Fr(1000), Fr(6000), Fr(123456, 7)): ok(len(set([T(x) > K, 600 > K*(12 - x), 600/K > 12 - x, 600/K + x > 12, x > 12 - 600/K])) == 1, 'ejercicio C e): tope K = %s, x = %s' % (K, x))

# ───────── escenas: lo que escriben, con su código real (node), contra lo que arma este programa con fracciones ─────────
Q = '\\\\&\\quad '
def pasos(ls): return '\\begin{aligned}' + '\\\\[5pt]'.join('&\\textbf{%d.}\\ \\ %s' % (i + 1, l) for i, l in enumerate(ls)) + '\\end{aligned}'
t = tex
def pt(x, de_n=False):   # las dos líneas «numerador» y «denominador» y la del cociente, para la lectura de ind-idea
    x = Fr(x); return r'\text{numerador: }%s+1=%s' % (t(x), t(f.num(x))) + Q + r'\text{denominador: }%s-2=%s' % (t(x), t(f.den(x))) + Q + r'f(%s)=\dfrac{%s}{%s}=%s' % (t(x), t(f.num(x)), t(f.den(x)), t(f(x)))
IDEA = [
 r'f(x)=\dfrac{x+1}{x-2}' + Q + r'\text{numerador: }x+1' + Q + r'\text{denominador: }x-2' + Q + r'\text{lugar: }2' + Q + r'\text{pregunta: ¿hay límite en }2\text{?}',
 r'\text{sustitución directa:}' + Q + r'\text{se reemplaza }x\text{ por }2' + Q + r'\text{numerador: }2+1=%s' % t(f.num(2)) + Q + r'\text{denominador: }2-2=%s' % t(f.den(2)) + Q + r'\text{queda }\dfrac{%s}{%s}\text{: no es ningún número,}' % (t(f.num(2)), t(f.den(2))) + Q + r'\text{porque todo número por }0\text{ da }0' + Q + r'f(2)\text{ no existe:}' + Q + r'\text{la sustitución queda indefinida}',
 r'\text{a la derecha de }2\text{, en }2{,}2:' + Q + pt('2.2') + Q + r'\text{más cerca, en }2{,}1:' + Q + pt('2.1') + Q + r'\text{más cerca de }2\text{, más alto: sube}',
 r'\text{a la izquierda de }2\text{, en }1{,}8:' + Q + pt('1.8') + Q + r'\text{más cerca, en }1{,}9:' + Q + pt('1.9') + Q + r'\text{más cerca de }2\text{, más abajo: baja}',
 r'\text{se elige un tope: }K=10' + Q + r'\text{distancia: sale de la demostración}' + Q + r'\text{(recuadro de más abajo): }\dfrac{b}{2\cdot K}' + Q + r'b=%s\text{: el número al que}' % t(b) + Q + r'\text{va el numerador (}2+1=%s\text{)}' % t(f.num(2)) + Q + r'\text{se reemplaza: }\dfrac{%s}{2\cdot 10}' % t(b) + Q + r'\text{producto: }2\cdot 10=%d' % (2*10) + Q + r'\text{división: }\dfrac{3}{20}=%s' % t(delta(10)) + Q + r'\text{banda: }0\lt |x-2|\lt %s' % t(delta(10)) + Q + r'\text{desde }2-0{,}15=%s' % t(2 - delta(10)) + Q + r'\text{hasta }2+0{,}15=%s' % t(2 + delta(10)) + Q + r'\text{dentro de la banda: }|f(x)|\gt 10' + Q + r'\text{prueba en }2{,}1:\ 2{,}1-2=%s' % t(Fr('2.1') - 2) + Q + r'%s\lt %s\text{: dentro de la banda}' % (t(Fr('2.1') - 2), t(delta(10))) + Q + r'f(2{,}1)=%s\text{ y }31\gt 10' % t(f(Fr('2.1'))) + Q + r'\text{prueba en }1{,}9:\ 2-1{,}9=%s' % t(2 - Fr('1.9')) + Q + r'%s\lt %s\text{: dentro de la banda}' % (t(2 - Fr('1.9')), t(delta(10))) + Q + r'f(1{,}9)=%s\text{; }|{-29}|=%s' % (t(f(Fr('1.9'))), t(abs(f(Fr('1.9'))))) + Q + r'29\gt 10',
 r'\text{a la derecha de }2:' + Q + r'\text{denominador }x-2\gt 0\text{, positivo}' + Q + r'\text{numerador cerca de }3\text{, positivo}' + Q + r'\text{positivo entre positivo: }f(x)\gt 0' + Q + r'\text{sube sobre todo tope }K:' + Q + r'\lim_{x\to 2^{+}}f(x)=+\infty' + Q + r'\text{a la izquierda de }2\text{, cerca de }2:' + Q + r'\text{denominador }x-2\lt 0\text{, negativo}' + Q + r'\text{numerador cerca de }3\text{, positivo}' + Q + r'\text{positivo entre negativo: }f(x)\lt 0' + Q + r'\text{baja bajo }{-K}\text{, el opuesto}' + Q + r'\text{de todo tope }K:' + Q + r'\lim_{x\to 2^{-}}f(x)=-\infty',
 r'{+\infty}\text{ y }{-\infty}\text{ no son números:}' + Q + r'\text{dicen cómo se comportan los valores}' + Q + r'\text{los valores no se acercan}' + Q + r'\text{a ningún número}' + Q + r'\text{respuesta: no hay límite en }2' + Q + r'\text{la señal: numerador }3\ne 0' + Q + r'\text{sobre denominador }0']
ok(f.signo(2, 1) == (1, True) and f.signo(2, -1) == (-1, True) and 2 - delta(10) == Fr('1.85') and 2 + delta(10) == Fr('2.15') and 0 < abs(Fr('2.1') - 2) < delta(10) and 0 < abs(Fr('1.9') - 2) < delta(10), 'ind-idea: signos, banda y puntos de prueba dentro de la banda')
def ro_tope(K):
    o = tope(K); ok(o['e'] < o['d'] and abs(o['yr']) > K and abs(o['yl']) > K and o['yr'] > 0 > o['yl'] and abs(o['yr']) <= 80 and abs(o['yl']) <= 80 and delta(K) == o['d'], 'ind-tope: K = %d' % K)
    return pasos([
        r'f(x)=\dfrac{x+1}{x-2}' + Q + r'\text{lugar: }2' + Q + r'\text{numerador en }2:\ b=2+1=3' + Q + r'\text{tope elegido: }K=%d' % K,
        r'\text{distancia de la demostración:}' + Q + r'\dfrac{b}{2K}=\dfrac{3}{2\cdot %d}' % K + Q + r'\text{producto: }2\cdot %d=%d' % (K, 2*K) + Q + r'\text{división: }\dfrac{3}{%d}=%s' % (2*K, t(o['d'])) + Q + r'\delta=\min\{1{,}5;\ %s;\ 1\}=%s' % (t(o['d']), t(delta(K))),
        r'\text{banda: }0\lt |x-2|\lt %s' % t(o['d']) + Q + r'\text{desde }2-%s=%s' % (t(o['d']), t(o['lo'])) + Q + r'\text{hasta }2+%s=%s' % (t(o['d']), t(o['hi'])),
        r'\text{prueba a la derecha de }2:' + Q + r'\text{en }x=%s' % t(o['xr']) + Q + r'\text{distancia a }2:\ %s-2=%s' % (t(o['xr']), t(o['xr'] - 2)) + Q + r'%s\lt %s\text{: dentro de la banda}' % (t(o['xr'] - 2), t(delta(K))) + Q + r'\text{numerador: }%s+1=%s' % (t(o['xr']), t(f.num(o['xr']))) + Q + r'\text{denominador: }%s-2=%s' % (t(o['xr']), t(f.den(o['xr']))) + Q + r'f(%s)=\dfrac{%s}{%s}' % (t(o['xr']), t(f.num(o['xr'])), t(f.den(o['xr']))) + Q + r'\text{división: }\dfrac{%s}{%s}=%s' % (t(f.num(o['xr'])), t(f.den(o['xr'])), t(o['yr'])) + Q + r'%s\gt %d\text{: supera el tope}' % (t(o['yr']), K),
        r'\text{prueba a la izquierda de }2:' + Q + r'\text{en }x=%s' % t(o['xl']) + Q + r'\text{distancia a }2:\ 2-%s=%s' % (t(o['xl']), t(2 - o['xl'])) + Q + r'%s\lt %s\text{: dentro de la banda}' % (t(2 - o['xl']), t(delta(K))) + Q + r'\text{numerador: }%s+1=%s' % (t(o['xl']), t(f.num(o['xl']))) + Q + r'\text{denominador: }%s-2=%s' % (t(o['xl']), t(f.den(o['xl']))) + Q + r'f(%s)=\dfrac{%s}{%s}' % (t(o['xl']), t(f.num(o['xl'])), t(f.den(o['xl']))) + Q + r'\text{división: }\dfrac{%s}{%s}=%s' % (t(f.num(o['xl'])), t(f.den(o['xl'])), t(o['yl'])) + Q + r'|{%s}|=%s' % (t(o['yl']), t(abs(o['yl']))) + Q + r'%s\gt %d\text{: supera el tope}' % (t(abs(o['yl'])), K),
        r'\text{qué significa:}' + Q + r'\text{a menos de }%s\text{ de }2\text{,}' % t(o['d']) + Q + r'\text{la gráfica queda fuera}' + Q + r'\text{de la franja del tope}' + Q + r'\text{con un tope mayor,}' + Q + r'\text{la banda se angosta,}' + Q + r'\text{pero siempre hay una banda:}' + Q + r'\text{ningún tope sirve}'])
cap_tope = lambda K: 'Tope \\(K=%d\\): dentro de la banda \\(0\\lt |x-2|\\lt %s\\), todos los valores cumplen \\(|f(x)|\\gt %d\\).' % (K, t(tope(K)['d']), K)
DV = [Fr(0), Fr('0.01'), Fr('0.02'), Fr('0.05'), Fr('0.1'), Fr('0.15'), Fr('0.2'), Fr('0.3')]
def vdat(n_): s = -1 if n_ < 0 else 1; d = DV[abs(n_)]; x = 2 + s*d; return s, d, x
def ro_vivo(n_):
    s, d, x = vdat(n_); DAT = r'f(x)=\dfrac{x+1}{x-2}' + Q + r'\text{lugar: }2' + Q + r'\text{valor elegido: }x=' + t(x)
    if n_ == 0: return pasos([DAT + Q + r'\text{(el lugar mismo)}',
        r'\text{numerador: }2+1=%s' % t(f.num(2)) + Q + r'\text{denominador: }2-2=%s' % t(f.den(2)),
        r'\text{cociente: }\dfrac{3}{0}' + Q + r'\text{sería un número }c\text{ con }c\cdot 0=3' + Q + r'\text{pero todo número por }0\text{ da }0' + Q + r'\text{y }0\ne 3\text{: no hay tal número}',
        r'f(2)\text{ no existe:}' + Q + r'\text{la sustitución queda indefinida}' + Q + r'\text{en la gráfica no hay punto}' + Q + r'\text{sobre }x=2',
        r'\text{el límite mira los valores}' + Q + r'\text{cercanos, no }f(2)' + Q + r'\text{a la derecha suben sin tope}' + Q + r'\text{a la izquierda bajan sin tope}' + Q + r'\text{ningún número sirve:}' + Q + r'\text{no hay límite en }2'])
    nu, de, y = f.num(x), f.den(x), f(x); ok(y*de == nu and nu > 0 and (de > 0) == (s > 0) and abs(de) == d == abs(nu - 3) == abs(x - 2), 'ind-vivo: posición %d' % n_)
    return pasos([DAT,
        (t(x) + r'\gt 2\text{: está a la derecha de }2' + Q + r'\text{distancia a }2:\ %s-2=%s' % (t(x), t(x - 2)) if s > 0 else t(x) + r'\lt 2\text{: está a la izquierda de }2' + Q + r'\text{distancia a }2:\ 2-%s=%s' % (t(x), t(2 - x))),
        r'\text{numerador: }x+1' + Q + r'\text{se reemplaza }x\text{ por }%s:' % t(x) + Q + r'%s+1=%s' % (t(x), t(nu)) + Q + r'\text{distancia a }3:\ ' + (r'%s-3=%s' % (t(nu), t(nu - 3)) if s > 0 else r'3-%s=%s' % (t(nu), t(3 - nu))) + Q + r'\text{es positivo y está cerca de }3',
        r'\text{denominador: }x-2' + Q + r'\text{se reemplaza }x\text{ por }%s:' % t(x) + Q + r'%s-2=%s' % (t(x), t(de)) + Q + r'\text{es %s y está a }%s\text{ de }0' % ('positivo' if de > 0 else 'negativo', t(abs(de))),
        r'\text{cociente: }f(%s)=\dfrac{%s}{%s}' % (t(x), t(nu), t(de)) + Q + r'\text{división: }\dfrac{%s}{%s}=%s' % (t(nu), t(de), t(y)) + Q + r'\text{comprobación:}' + Q + r'%s\cdot %s=%s' % (t(y), t(de) if de > 0 else '(%s)' % t(de), t(y*de)),
        r'\text{qué significa: a }%s\text{ de }2\text{,}' % t(d) + Q + r'\text{la altura es }{%s}' % t(y) + (Q + r'\text{no cabe en el dibujo,}' + Q + r'\text{que llega hasta }%s' % ('35' if s > 0 else '{-35}') if abs(y) > 35 else '') + Q + r'\text{más cerca de }2\text{,}' + Q + (r'\text{el valor sube sin tope}' if s > 0 else r'\text{el valor baja sin tope}')])
def cap_vivo(n_):
    s, d, x = vdat(n_)
    return 'Con \\(x=%s\\), a \\(%s\\) de \\(2\\): numerador \\(%s\\), denominador \\(%s\\) y cociente \\(%s\\).' % (t(x), t(d), t(f.num(x)), t(f.den(x)), t(f(x))) if n_ else 'Con \\(x=2\\): numerador \\(3\\) y denominador \\(0\\). La división por \\(0\\) no está definida: \\(f(2)\\) no existe.'
ETQ = {'Q': r'\text{¿}\lim_{x\to 2}\dfrac{x+1}{x-2}\text{?}', 'F': r'\Longrightarrow\ \text{no existe}', 'EX': 'x', 'EY': 'y', 'XA': 'x=2', 'CF': r'y=\dfrac{x+1}{x-2}',
       'N1': '2+1=%s' % t(f.num(2)), 'N2': '2-2=%s' % t(f.den(2)), 'N3': r'\dfrac{3}{0}\text{: indefinido}', 'PD1': r'(2{,}2;\ %s)' % t(f(Fr('2.2'))), 'PD2': r'(2{,}1;\ %s)' % t(f(Fr('2.1'))), 'PI1': r'(1{,}8;\ {%s})' % t(f(Fr('1.8'))), 'PI2': r'(1{,}9;\ {%s})' % t(f(Fr('1.9'))),
       'BL': t(2 - delta(10)), 'BR': t(2 + delta(10)), 'T10': r'\text{tope }10', 'TM10': '-10', 'N4': r'0\lt |x-2|\lt %s\ \Rightarrow\ |f(x)|\gt 10' % t(delta(10)), 'N5': r'\lim_{x\to 2^{+}}f(x)=+\infty', 'N6': r'\lim_{x\to 2^{-}}f(x)=-\infty', 'N7': r'\text{no hay límite en }2',
       'R1': r'f(x)=\dfrac{x+1}{x-2};\ \ \text{lugar: }2', 'R2': r'2+1=%s;\ \ 2-2=%s;\ \ \dfrac{3}{0}\text{ indefinido}' % (t(f.num(2)), t(f.den(2))), 'R3': r'f(2{,}2)=%s;\ \ f(2{,}1)=%s:\ \text{sube}' % (t(f(Fr('2.2'))), t(f(Fr('2.1')))),
       'R4': r'f(1{,}8)=%s;\ \ f(1{,}9)=%s:\ \text{baja}' % (t(f(Fr('1.8'))), t(f(Fr('1.9')))), 'R5': r'0\lt |x-2|\lt %s\ \Rightarrow\ |f(x)|\gt 10' % t(delta(10)), 'R6': r'\lim_{x\to 2^{+}}f(x)=+\infty;\ \ \lim_{x\to 2^{-}}f(x)=-\infty', 'R7': r'\text{ningún número sirve: no hay límite en }2'}
ETT = {'EX': 'x', 'EY': 'y', 'XA': 'x=2', 'CF': r'y=\dfrac{x+1}{x-2}'}
for K in (10, 15, 20, 25, 30):
    o = tope(K); ETT.update({'TK%d' % K: 'K=%d' % K, 'TM%d' % K: '-K=-%d' % K, 'BL%d' % K: r'2-\delta=' + t(o['lo']), 'BR%d' % K: r'2+\delta=' + t(o['hi']), 'PR%d' % K: r'(%s;\ %s)' % (t(o['xr']), t(o['yr'])), 'PL%d' % K: r'(%s;\ {%s})' % (t(o['xl']), t(o['yl'])), 'CD%d' % K: r'\delta=' + t(delta(K)), 'NB%d' % K: r'0\lt |x-2|\lt ' + t(o['d']), 'NF%d' % K: r'|f(x)|\gt %d' % K})
ETV = {'EX': 'x', 'EY': 'y', 'CF': r'y=\dfrac{x+1}{x-2}'}
for n_ in range(-7, 8):
    s, d, x = vdat(n_); j = n_ + 7
    ETV.update({'XV%d' % j: 'x=' + t(x), 'DI%d' % j: ('%s-2=%s' % (t(x), t(x - 2)) if n_ > 0 else '2-%s=%s' % (t(x), t(2 - x))), 'NU%d' % j: '%s+1=%s' % (t(x), t(f.num(x))), 'DE%d' % j: '%s-2=%s' % (t(x), t(f.den(x))),
                'CO%d' % j: (r'f(%s)=\dfrac{%s}{%s}=%s' % (t(x), t(f.num(x)), t(f.den(x)), t(f(x))) if n_ else r'\dfrac{3}{0}\text{: indefinido; }f(2)\text{ no existe}')})
    if n_: ETV['PP%d' % j] = r'(%s;\ %s)' % (t(x), t(f(x)) if n_ > 0 else '{%s}' % t(f(x)))
ok([vdat(n_)[2] for n_ in range(-7, 8)] == [Fr(z) for z in ('1.7', '1.8', '1.85', '1.9', '1.95', '1.98', '1.99', '2', '2.01', '2.02', '2.05', '2.1', '2.15', '2.2', '2.3')], 'ind-vivo: las quince posiciones son las que dice la hoja')
NODO = r"""
const fs = require('fs'), p = process.argv[process.argv.length - 1];
global.OA = { scenes:{}, scene:function(n, d){ OA.scenes[n] = d; } };
(0, eval)(['_txt.js', '_det.js', '_lim.js', '_prop.js', '10.scene.js'].map(function(a){ return fs.readFileSync(p + '/' + a, 'utf8'); }).join('\n'));
var I = OA.scenes['ind-idea'], P = OA.scenes['ind-tope'], V = OA.scenes['ind-vivo'], out = {idea:{lect:[], cap:[]}, tope:{pos:[], inter:[], anim:[]}, vivo:{pos:[], inter:[], anim:[]}}, k, v, i;
for (k = 1; k <= 7; k++){ out.idea.lect.push(I.readout({paso:k})[0][1]); out.idea.cap.push(I.caption({paso:k})); }
v = {}; I.anim.apply(0.9999, v); out.idea.fin = v.paso; v = {}; I.anim.apply(0, v); out.idea.ini = v.paso;
[['idea', I], ['tope', P], ['vivo', V]].forEach(function(e){ var S = e[1]; out[e[0]].lab = S.labels; out[e[0]].sl = S.sliders; out[e[0]].hold = S.anim.hold; out[e[0]].run = S.anim.run; out[e[0]].asp = S.aspect; out[e[0]].w = S.world; out[e[0]].aria = S.aria; out[e[0]].leg = S.legend; });
[10, 15, 20, 25, 30].forEach(function(K){ out.tope.pos.push([K, P.readout({K:K})[0][1], P.caption({K:K})]); });
[10.1, 12.4, 12.6, 17.4, 22.6, 27.5, 29.9].forEach(function(z){ out.tope.inter.push([z, P.readout({K:z})[0][1], P.caption({K:z})]); });
for (i = 0; i <= 1000; i++){ v = {}; P.anim.apply(i/1000, v); out.tope.anim.push(v.K); }
out.tope.def = [P.readout({})[0][1], P.caption({})];
for (i = -7; i <= 7; i++) out.vivo.pos.push([i, V.readout({n:i})[0][1], V.caption({n:i})]);
[-6.6, -0.6, -0.4, 0.3, 0.6, 3.4, 6.51].forEach(function(z){ out.vivo.inter.push([z, V.readout({n:z})[0][1], V.caption({n:z})]); });
for (i = 0; i <= 1000; i++){ v = {}; V.anim.apply(i/1000, v); out.vivo.anim.push(v.n); }
out.vivo.def = [V.readout({})[0][1], V.caption({})];
/* lienzo simulado: no dibuja nada; solo anota qué rótulos TeX quedan a la vista (S.lab con su último argumento en true) */
function vis(def, v){ var on = [], nada = function(){ return 0; }, ctx = new Proxy({canvas:{clientWidth:340}, measureText:function(t){ return {width:6*String(t).length}; }}, {get:function(o, k){ return k in o ? o[k] : nada; }, set:function(){ return true; }}),
  S = new Proxy({ctx:ctx, C:new Proxy({}, {get:function(){ return '#000'; }}), W:def.world, world:def.world, w:340, h:340*def.aspect, X:function(x){ return (x - def.world.x0)*340/(def.world.x1 - def.world.x0); }, Y:function(y){ return (def.world.y1 - y)*340/(def.world.x1 - def.world.x0); }, lab:function(id, x, y, ax, ay, ver){ if (ver) on.push(id); }}, {get:function(o, k){ return k in o ? o[k] : nada; }});
  def.draw(S, v); return on.sort(); }
out.vis = {idea:[], tope:[], vivo:[], tdes:[], vdes:[]};
for (k = 1; k <= 7; k++) out.vis.idea.push(vis(I, {paso:k, u:1}));
for (i = 0; i <= 1000; i++){ v = {}; P.anim.apply(i/1000, v); out.vis.tope.push([v.K, vis(P, v)]); v = {}; V.anim.apply(i/1000, v); out.vis.vivo.push([v.n, vis(V, v)]); }
[10, 15, 20, 25, 30].forEach(function(K){ var w = {K:K}; P.onInput(w); out.vis.tdes.push([K, vis(P, w)]); });
for (i = -7; i <= 7; i++){ v = {n:i}; V.onInput(v); out.vis.vdes.push([i, vis(V, v)]); }
console.log(JSON.stringify(out));
"""
if shutil.which('node') is None: ok(False, 'no hay node: las lecturas de las escenas no se pudieron evaluar con su código')
else:
    pr = subprocess.run(['node', '-e', NODO, str(PARTES)], capture_output=True, text=True)
    ok(pr.returncode == 0, 'las escenas no se pudieron ejecutar con node: ' + pr.stderr[-300:])
    R = json.loads(pr.stdout) if pr.returncode == 0 else None
if shutil.which('node') is not None and R:
    I, P, V = R['idea'], R['tope'], R['vivo']
    TXT = re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", E[E.index('var TXT'):E.index('return {', E.index('var TXT'))]); ok(len(TXT) == 7, 'siete textos de paso')
    for k_ in range(7):
        ok(I['lect'][k_] == pasos(IDEA[:k_ + 1]), 'ind-idea: la lectura del paso %d no es la esperada (o no es acumulada)' % (k_ + 1))
        ok(I['cap'][k_] == 'Paso %d. %s %s' % (k_ + 1, TXT[k_][0], TXT[k_][1]), 'ind-idea: pie del paso %d' % (k_ + 1))
    ok((I['ini'], I['fin'], I['hold'], I['sl'][0]['id'], I['sl'][0]['min'], I['sl'][0]['max'], I['sl'][0]['step']) == (1, 7, 3000, 'paso', 1, 7, 1), 'ind-idea: deslizador «paso» de 1 a 7, hold 3000')
    ok(I['run']/7 >= 6500, 'ind-idea: menos de 6,5 segundos por paso')
    for nom, X_, ET in (('ind-idea', I, ETQ), ('ind-tope', P, ETT), ('ind-vivo', V, ETV)):
        ok(abs(X_['asp'] - (X_['w']['y1'] - X_['w']['y0'])/(X_['w']['x1'] - X_['w']['x0'])) < 1e-9, nom + ': aspect = alto/ancho del mundo')
        ids = [l[0] for l in X_['lab']]; ok(len(ids) == len(set(ids)) and all(len(l) == 4 and l[1] and l[2] for l in X_['lab']), nom + ': etiquetas con TeX y respaldo, sin repetir')
        ok(set(ids) == set(ET), nom + ': las etiquetas no son las esperadas: ' + ', '.join(sorted(set(ids) ^ set(ET))))
        ok(len(X_['aria']) > 300 and '\\(' in X_['leg'] and not re.search(r'\d\.\d', X_['aria'] + X_['leg']), nom + ': descripción y leyenda')
        for l in X_['lab']:
            if l[0] in ET: ok(l[1] == ET[l[0]], '%s: la etiqueta %s dice «%s» y se esperaba «%s»' % (nom, l[0], l[1], ET[l[0]]))
            ok(llaves(l[1]), '%s: llaves sin balancear en la etiqueta %s' % (nom, l[0]))
            dg = lambda z: sorted(re.findall(r'\d', z)); ok(dg(re.sub(r'\\[a-zA-Z]+', '', l[1])) == dg(l[2].replace('⁻', '').replace('⁺', '')) and ('-' in re.sub(r'\^\{-\}', '', l[1])) == ('−' in l[2]), '%s: el respaldo de %s no lleva los mismos números o signos' % (nom, l[0]))
    ids = [l[0] for l in I['lab']]; ok(all('R%d' % i in ids for i in range(1, 8)) and 'R8' not in ids, 'ind-idea: registro R1…R7')
    # ind-tope
    ok((P['sl'][0]['id'], P['sl'][0]['min'], P['sl'][0]['max'], P['sl'][0]['step'], P['sl'][0]['value'], P['hold']) == ('K', 10, 30, 5, 10, 3000), 'ind-tope: deslizador K de 10 a 30, de 5 en 5')
    for K, lect, cap in P['pos']: ok(lect == ro_tope(K), 'ind-tope: la lectura con K = %d no es la esperada' % K); ok(cap == cap_tope(K), 'ind-tope: el pie con K = %d no es el esperado' % K)
    for z, lect, cap in P['inter']:
        K = max(10, min(30, int(Fr(str(z))/5 + Fr(1, 2))*5)); ok(lect == ro_tope(K) and cap == cap_tope(K), 'ind-tope: con K = %s no se calcula con el tope redondeado %d' % (z, K))
    ok(P['def'] == [ro_tope(10), cap_tope(10)], 'ind-tope: valor inicial')
    an = P['anim']; ok(all(10 <= z <= 30 for z in an) and an[0] == 10 and an[-1] == 30 and all(an[i + 1] >= an[i] for i in range(1000)) and max(an[i + 1] - an[i] for i in range(1000)) < 0.2 and all(sum(1 for z in an if z == K) >= 120 for K in (10, 15, 20, 25, 30)), 'ind-tope: la animación sube de 10 a 30 sin saltos y se detiene en cada tope')
    # ind-vivo
    ok((V['sl'][0]['id'], V['sl'][0]['min'], V['sl'][0]['max'], V['sl'][0]['step'], V['sl'][0]['value'], V['hold']) == ('n', -7, 7, 1, 4, 3000), 'ind-vivo: deslizador de −7 a 7')
    ok(len(V['lab']) == 3 + 15*5 + 14 and len(V['pos']) == 15, 'ind-vivo: etiquetas por posición')
    for i, lect, cap in V['pos']: ok(lect == ro_vivo(i), 'ind-vivo: la lectura de la posición %d no es la esperada' % i); ok(cap == cap_vivo(i), 'ind-vivo: el pie de la posición %d no es el esperado' % i)
    for z, lect, cap in V['inter']:
        i = int(Fr(str(z)) + Fr(1, 2)) if z >= 0 else -int(-Fr(str(z)) + Fr(1, 2)); i = int(round(z)); ok(lect == ro_vivo(i) and cap == cap_vivo(i), 'ind-vivo: con posición %s no se calcula con la posición redondeada %d' % (z, i))
    ok(V['def'] == [ro_vivo(4), cap_vivo(4)], 'ind-vivo: valor inicial')
    an = V['anim']; ok(all(-7 <= z <= 7 for z in an) and an[0] == 7 and an[-1] == 0 and an[350] == 1 and an[500] == -7 and an[860] == -1 and an[970] == 0 and max(abs(an[i + 1] - an[i]) for i in range(1000)) < 0.2, 'ind-vivo: la animación va de 7 a 1, cruza a −7, vuelve a −1 y termina en 0, sin saltos')
    ok(all(sum(1 for z in an if z == q_) >= 25 for q_ in range(-7, 8)) and V['run'] >= 56000 and [z for i, z in enumerate(an[:331]) if z == int(z) and (i == 0 or an[i - 1] != z)] == [7, 6, 5, 4, 3, 2, 1] and [z for i, z in enumerate(an[510:841]) if z == int(z) and (i == 0 or an[510 + i - 1] != z)][-7:] == [-7, -6, -5, -4, -3, -2, -1], 'ind-vivo: la animación no se detiene en cada una de las quince posiciones (al menos 25 milésimas del recorrido en cada una)')
    # todas las líneas de todas las lecturas: largo (para que quepan en un teléfono), valores de función y cada igualdad numérica recalculada
    todas = [z for tx in [I['lect'][-1]] + [x[1] for x in P['pos']] + [x[1] for x in V['pos']] for l in tx[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]') for z in l.split(Q)]
    largo = lambda z: len(re.sub(r'\\[a-zA-Z]+|[{}&^_]', '', re.sub(r'&\\textbf\{\d+\.\}\\ \\ ', '', z)).replace('  ', ' '))
    ok(len(todas) > 500 and all(largo(z) <= 38 for z in todas), 'línea de lectura larga (más de 38 caracteres), o pocas líneas (%d): ' % len(todas) + ' | '.join(z for z in todas if largo(z) > 38))
    lim = [re.sub(r'&\\textbf\{\d+\.\}\\ \\ ', '', z) for z in todas] + [l[1] for l in I['lab'] + P['lab'] + V['lab']]
    for z in lim: ok(llaves(z), 'llaves sin balancear en una línea de lectura: ' + z[:50])
    valores('lecturas', lim, 45)
    with tempfile.TemporaryDirectory() as td:
        tz = [w_.strip().rstrip(',.').strip() for z in lim if '\\min' not in z for w_ in re.split(r'\\text\{[^}]*\}|;|:|\\quad|\\qquad|\\ \\ |\\to|\\Rightarrow|\\Longrightarrow|\\ne|\\lt|\\gt|\\ge|\\ ', z)]
        sinl = lambda w_: bool(w_.strip()) and not re.search(r'[A-Za-z]', re.sub(r'\\(tfrac|dfrac|cdot)', '', w_))
        tz = ['='.join(l for l in w_.split('=') if sinl(l)) for w_ in tz if '=' in w_]; tz = [w_ for w_ in tz if '=' in w_]
        tp = pathlib.Path(td)/'lectura.html'; tp.write_text('\n'.join('<p>\\(%s\\)</p>' % w_ for w_ in tz), encoding='utf-8')
        if '--ver' in sys.argv: print(subprocess.run([sys.executable, str(VTEX), str(tp)], capture_output=True, text=True).stdout[-1500:])
        ok(vtex('lecturas de las escenas', tp, 230) >= 230, 'lecturas: pocas igualdades numéricas evaluadas')

# ───────── v002: lo que corrigió la revisión independiente ─────────
# imprecisiones: las cuatro frases observadas ya no están, y están las que las reemplazan
for s in ('Lo que decide es el numerador', 'se pega a esa recta sin tocarla', 'En ese caso también se dice que la función no está', r'distinto de \(0\), el límite no existe. Si también da'): ok(s not in A, 'sigue en la hoja una frase imprecisa: ' + s)
for s in (r'denominador \(0\) con numerador distinto de \(0\), no hay límite; denominador \(0\) con numerador \(0\), hay que transformar, y puede haber límite o no',
          r'es el caso 3, la forma \(\dfrac{0}{0}\), y la sustitución no decide', 'Esa es la definición: la dan los laterales, no el dibujo', r'porque el denominador vale \(0\) en \(a\) y \(f(a)\) no existe; eso no vale para toda función',
          r'y arriba y abajo hay polinomios (expresiones como \(x+1\) o \(3x-3\); se explican en el tercer recuadro), con el de abajo distinto de \(0\) en los lugares vecinos de \(a\), el límite no existe',
          r'&\text{y }D(x)\ne 0\text{ cerca de }a\text{ (sin contar }a\text{)}\\', 'Pero las dos frases no dicen lo mismo: «no está acotada» pide menos', r'cumplen \(|f(x)|\le K\)', 'En esta hoja se demuestra esto último, que es más fuerte'): esta(s, 'v002, imprecisiones: ' + s)
LED = A[A.index('<p class="lede">'):A.index('</p>', A.index('<p class="lede">'))]
ok('el límite no existe' in LED and LED.index('polinomios') < LED.index('el límite no existe') and LED.index('lugares vecinos') < LED.index('el límite no existe'), 'entradilla: «el límite no existe» va con su condición en la misma frase')
ok(not re.search(r'sin tocarla|nunca la toca|no la toca', A + E), 'asíntota: no se afirma que la gráfica no toca la recta')
# P4: lo usado sin demostrar, avisado
AV = A[A.index('Aviso de rigor'):A.index('</div>', A.index('Aviso de rigor'))]
for s in ('un número positivo es igual a su valor absoluto y un número negativo es el opuesto de su valor absoluto', r'si \(u\gt 0\), \(|u|=u\); si \(u\lt 0\), \(|u|=-u\)', r'\(|u|\gt 0\) si \(u\ne 0\), y \(|L|\ge 0\) para todo número \(L\)',
          'sumar o restar un mismo número a los dos lados de una igualdad la mantiene', r'multiplicar o dividir los dos lados de una igualdad por un mismo número distinto de \(0\) la mantiene', r'\(\dfrac{p}{q}\cdot \dfrac{s}{t}=\dfrac{p\cdot s}{q\cdot t}\)', 'la mitad de un número positivo es positiva y la mitad de un número negativo es negativa'):
    ok(s in AV, 'v002, aviso de rigor: falta ' + s)
for u_ in [Fr(i, 3) for i in range(-30, 31)]:
    ok((abs(u_) == u_ if u_ > 0 else True) and (abs(u_) == -u_ if u_ < 0 else True) and (abs(u_) > 0 if u_ != 0 else abs(u_) == 0) and (u_/2 > 0) == (u_ > 0) and (u_/2 < 0) == (u_ < 0), 'reglas del valor absoluto y de la mitad, en u = %s' % u_)
for p_, q_, s_, t_ in ((Fr(3), Fr(2), Fr(20), Fr(3)), (Fr(-7, 3), Fr(5), Fr(2, 9), Fr(-4))): ok(p_/q_*(s_/t_) == (p_*s_)/(q_*t_), 'producto de fracciones')
# P5: cada prueba con la comparación que la pone dentro de la banda
ok(Fr('2.05') - 2 == Fr('0.05') < delta(15) == Fr('0.1') and Fr('2.1') - 2 == Fr('0.1') == 2 - Fr('1.9') < delta(10), 'P5: comparaciones con la banda')
for s in (r'en \(2{,}05\): su distancia a \(2\) es \(2{,}05-2=0{,}05\), y \(0{,}05\lt 0{,}1\), así que está a menos de \(0{,}1\) de \(2\)', r'los lugares \(2{,}1\) y \(1{,}9\) están a \(0{,}1\) de \(2\), y \(0{,}1\lt 0{,}15\)',
          r'\(|2{,}12-2|=|0{,}12|=0{,}12\) y \(0{,}12\lt 0{,}15\)', r'\(|1{,}88-2|=|{-0{,}12}|=0{,}12\) y \(0{,}12\lt 0{,}15\)', r'\(|2{,}04-2|=|0{,}04|=0{,}04\) y \(0{,}04\lt 0{,}05\)', r'\(|1{,}96-2|=|{-0{,}04}|=0{,}04\) y \(0{,}04\lt 0{,}05\)'): esta(s, 'v002, P5: ' + s)
# P6: una operación por línea
for s in (r'<br>\({}=\dfrac{|b|\cdot 2K}{2\cdot |b|}\) — producto de fracciones' + '\n      ' + r'<br>\({}=\dfrac{2K}{2}\) — se simplifica \(|b|\), que no vale \(0\)' + '\n      ' + r'<br>\({}=K\) — se simplifica el \(2\)',
          r'<br>\(|b|-\dfrac{|b|}{2}\lt |N(x)|\) — se resta \(\dfrac{|b|}{2}\) a los dos lados' + '\n      ' + r'<br>\(\dfrac{|b|}{2}\lt |N(x)|\) — se hace la resta de la izquierda',
          r'\(|b|-\dfrac{|b|}{2}=\dfrac{2|b|}{2}-\dfrac{|b|}{2}\), y \(\dfrac{2|b|}{2}-\dfrac{|b|}{2}=\dfrac{2|b|-|b|}{2}=\dfrac{|b|}{2}\)', r'\(b-\dfrac{b}{2}=\dfrac{2b}{2}-\dfrac{b}{2}=\dfrac{2b-b}{2}=\dfrac{b}{2}\)', r'\(N(x)\lt b+\dfrac{-b}{2}\)',
          r'\(\dfrac{2K}{|b|}\cdot \dfrac{|b|}{2K}=\dfrac{2K\cdot |b|}{|b|\cdot 2K}=1\)', r'\(x_{0}-a=a+\dfrac{m}{2}-a=\dfrac{m}{2}\)',
          r'<br>\(2x-6=0\) — lo que se busca' + '\n      ' + r'<br>\(2x=6\) — se suma \(6\) a los dos lados' + '\n      ' + r'<br>\(x=3\) — se divide por \(2\) a los dos lados',
          r'<br>\(3x-3\lt 0\) — lo que se busca' + '\n      ' + r'<br>\(3x\lt 3\) — se suma \(3\) a los dos lados' + '\n      ' + r'<br>\(x\lt 1\) — se divide por \(3\), positivo',
          r'<br>\(2x-6\gt 0\) — lo que se busca' + '\n      ' + r'<br>\(2x\gt 6\) — se suma \(6\) a los dos lados' + '\n      ' + r'<br>\(x\gt 3\) — se divide por \(2\), positivo',
          r'<br>\(2x+1\gt 0\) — lo que se busca' + '\n      ' + r'<br>\(2x\gt -1\) — se resta \(1\) a los dos lados' + '\n      ' + r'<br>\(x\gt -0{,}5\) — se divide por \(2\), positivo'): esta(s, 'v002, P6: ' + s)
ok(A.count(r'<br>\(x-1=0\) — el factor vale \(0\)' + '\n      ' + r'<br>\(x-1+1=0+1\) — se suma \(1\) a los dos lados' + '\n      ' + r'<br>\(x=0+1\) — suma de la izquierda: \(-1+1=0\), y queda \(x\)' + '\n      ' + r'<br>\(x=1\) — suma de la derecha: \(0+1=1\)') == 2, 'v002, P6: el despeje de x − 1 = 0, línea por línea, en los ejemplos 2 y 3')
ok('se simplifican el' not in A, 'v002, P6: queda una línea con dos simplificaciones')
# cada desarrollo «línea por línea» va como líneas de texto (ecuación — lo que se hizo), que se acomodan al ancho de un teléfono; el único bloque alineado que queda es la regla del encabezado
LIN = re.findall(r'<br>\\\((.*?)\\\) — ([^\n<]+)', A)
ok(A.count('\\begin{aligned}') == 1 and '&&' not in A and len(LIN) == 62 and all(len(b_.strip()) >= 10 for a_, b_ in LIN), 'v002: líneas de desarrollo sin su operación nombrada, o queda un bloque alineado ancho (%d líneas)' % len(LIN))
for x in [Fr(i, 8) for i in range(-80, 81)]:
    ok(len(set([x - 1 == 0, x - 1 + 1 == 0 + 1, x == 0 + 1, x == 1])) == 1 and len(set([2*x - 6 == 0, 2*x == 6, x == 3])) == 1 and len(set([3*x - 3 < 0, 3*x < 3, x < 1])) == 1 and len(set([2*x - 6 > 0, 2*x > 6, x > 3])) == 1 and len(set([2*x + 1 > 0, 2*x > -1, x > Fr(-1, 2)])) == 1 and len(set([x + 2 == 0, x + 2 - 2 == 0 - 2, x == -2])) == 1, 'P6: las líneas de un despeje no son equivalentes en x = %s' % x)
for bb in (Fr(3), Fr(-3), Fr(1, 2), Fr(-7, 3)):
    ok(bb - bb/2 == 2*bb/2 - bb/2 == (2*bb - bb)/2 == bb/2 and bb + (-bb)/2 == bb - bb/2 and abs(bb) - abs(bb)/2 == 2*abs(bb)/2 - abs(bb)/2 == (2*abs(bb) - abs(bb))/2 == abs(bb)/2, 'P6: la resta b − b/2 desarrollada, b = %s' % bb)
    for KK in (Fr(1, 3), Fr(10), Fr(250)): ok(abs(bb)/2*(2*KK/abs(bb)) == (abs(bb)*2*KK)/(2*abs(bb)) == 2*KK/2 == KK and (2*KK/abs(bb))*(abs(bb)/(2*KK)) == (2*KK*abs(bb))/(abs(bb)*2*KK) == 1, 'P6: las simplificaciones del paso 8, una por una')
    for mm in (Fr(1, 5), Fr(3)): ok((bb + mm/2) - bb == mm/2 and 0 < mm/2 < mm, 'P6: distancia de x₀ a a')
# P7 y P8: ejercicio C
for s in (r'<br>\(\dfrac{600}{12-x}\gt K\) — lo que se quiere' + '\n      ' + r'<br>\(600\gt K\cdot(12-x)\) — se multiplica por \(12-x\)' + '\n      ' + r'<br>\(\dfrac{600}{K}\gt 12-x\) — se divide por \(K\)' + '\n      ' + r'<br>\(\dfrac{600}{K}+x\gt 12\) — se suma \(x\)' + '\n      ' + r'<br>\(x\gt 12-\dfrac{600}{K}\) — se resta \(\dfrac{600}{K}\)',
          r'se multiplican los dos lados por \(12-x\), que es positivo porque \(x\lt 12\)', r'se dividen los dos lados por \(K\), que es positivo', r'con \(\delta\) igual al menor entre \(\dfrac{600}{K}\) y \(12\)',
          r'\(\dfrac{600}{6000}=0{,}1\) y \(12-0{,}1=11{,}9\)', r'\(12-11{,}95=0{,}05\) y \(T(11{,}95)=\dfrac{600}{0{,}05}=12000\), y \(12000\gt 6000\)', r'como \(x\lt 12\), se resta \(x\) a los dos lados y queda \(0\lt 12-x\)',
          r'\(\dfrac{600}{12-x}\cdot(12-x)=600\)', 'es lo que cabe en el estanque dividido por lo que el agua aumenta cada minuto',
          r'\(600\) son los litros que caben, \(12\) son los litros por minuto que entrega la manguera y \(x\) son los litros por minuto que se pierden por la fuga',
          r'el agua aumenta en \(12-2=10\) litros por minuto y el estanque se llena en \(\dfrac{600}{10}=60\) minutos, es decir, \(T(2)=60\); comprobación: \(60\cdot 10=600\) litros'): esta(s, 'v002, ejercicio C: ' + s)
ok(T(2) == 60 == Fr(600, 12 - 2) and 60*10 == 600 and Fr(600, 6000) == Fr('0.1') and 12 - Fr('0.1') == Fr('11.9') and T(Fr('11.95')) == 12000 > 6000 and Fr('11.9') < Fr('11.95') < 12, 'ejercicio C: el caso numérico del modelo y el del tope 6000')
for K in (Fr(1, 3), Fr(7), Fr(40), Fr(50), Fr(60), Fr(6000), Fr(123456, 7)):   # la definición de +∞ por la izquierda, con δ = mín(600/K, 12), en una rejilla: todo x con 12 − δ < x < 12 es del modelo y cumple T(x) > K (también con K < 50, donde 600/K > 12)
    dC = min(600/K, Fr(12)); ok(0 < dC <= 12 and dC <= 600/K and 12 - dC >= 0 and 12 - dC >= 12 - 600/K, 'ejercicio C e): δ = mín(600/K, 12) con K = %s' % K)
    for i in range(1, 400):
        x = 12 - dC*Fr(i, 400); ok(12 - dC < x < 12 and 0 <= x < 12 and T(x) > K, 'ejercicio C e): con δ = mín(600/K, 12) y K = %s, x = %s no es del modelo o T(x) no supera K' % (K, x))
# P10: lecturas y términos en su primera aparición
for s in (r'\(\delta_{1}\) y \(\delta_{2}\) se leen «delta sub uno» y «delta sub dos»', r'el <b>valor absoluto</b> de un número es su <b>tamaño</b>, el número sin su signo', 'Una <b>desigualdad</b> son dos expresiones unidas por un signo de comparación', 'Una <b>igualdad</b> son dos expresiones unidas por el signo igual',
          'Una <b>función constante</b> es la que vale lo mismo en todos los lugares', r'\((2{,}2;\ 16)\) se lee «el punto de \(x\) igual a \(2{,}2\) e \(y\) igual a \(16\)»', 'se separan con punto y coma porque la coma ya se usa en los decimales',
          r'\(x^{2}\) se lee «\(x\) al cuadrado» y es la potencia \(x\cdot x\)', r'\(f(x)\) se lee «\(f\) de \(x\)»', r'el signo \(\ne\) se lee «distinto de»', r'\(N(a)\) se lee «\(N\) de \(a\)»', r'\(\ge\), «mayor o igual que»',
          r'\(\lim_{x\to 2^{+}}f(x)=+\infty\) se lee «el límite de \(f\) de \(x\), cuando \(x\) tiende a \(2\) por la derecha, es más infinito»', 'Las barras \\(|\\ \\ |\\) se leen «valor absoluto»', r'un <b>tope</b> es un número positivo que se elige como altura máxima'): esta(s, 'v002, P10: ' + s)
def antes(x, y, m): ok(x in A and y in A and A.index(x) < A.index(y), 'P10: «%s» no queda explicado antes de usarse (%s)' % (m, y[:40]))
antes('se lee «distinto de»', r'\(3\ne 0\); el denominador', '≠'); antes('se leen «valor absoluto»', 'la desigualdad triangular', '| |'); antes('Una <b>desigualdad</b>', 'la desigualdad triangular', 'desigualdad'); antes('Una <b>función constante</b>', 'el límite de una función constante', 'función constante')
antes('se lee «el punto de', r'<li><b>Verde:</b>', 'punto (x; y)'); antes('al cuadrado', r'\(0^{2}=0\cdot 0=0\)', 'exponente 2'); antes('es su <b>tamaño</b>', 'se le pide que su tamaño', 'tamaño'); antes('«delta sub uno»', r'existe \(\delta_{1}\gt 0\)', 'δ₁')
antes(r'\(\ge\) («mayor o igual que»)', r'\(|L|\ge 0\) para todo', '≥'); antes('El <b>inverso</b> de un número', 'el menor tiene el inverso mayor', 'inverso'); antes('El <b>opuesto</b> de un número', 'es el opuesto de su valor absoluto', 'opuesto'); antes('quiere decir «\\(x\\) se acerca a \\(a\\)»', 'si el numerador tiende a un número', 'tiende')
# escenas: los rótulos con números van solo cuando la figura está detenida en el valor que dicen (lienzo simulado con el código real)
if shutil.which('node') is not None and R:
    Z = R['vis']; FIJ_T = {'EX', 'EY', 'XA', 'CF'}; FIJ_V = {'EX', 'EY', 'CF'}
    ok({'T10', 'TM10'} <= set(Z['idea'][6]) and {'T10', 'TM10'} <= set(Z['idea'][4]) and not ({'T10', 'TM10'} & set(Z['idea'][3])), 'ind-idea: «tope 10» y «−10» son rótulos TeX y aparecen en el paso 5')
    ok("frase('tope" not in E and "frase('−" not in E, 'ind-idea: «tope 10» o «−10» siguen como texto plano')
    nt = 0
    for K, on in Z['tope']:
        if abs(K - round(K)) < 1e-9 and round(K) % 5 == 0: K = int(round(K)); ok(set(on) == FIJ_T | {x + str(K) for x in ('TK', 'TM', 'BL', 'BR', 'CD', 'PR', 'PL', 'NB', 'NF')}, 'ind-tope: detenido en K = %s, los rótulos a la vista no son los de ese tope: %s' % (K, on))
        else: nt += 1; ok(set(on) == FIJ_T, 'ind-tope: en la transición (K = %s) queda a la vista un rótulo con números: %s' % (K, on))
    ok(nt >= 150, 'ind-tope: no se probaron transiciones')
    for K, on in Z['tdes']: ok(set(on) == FIJ_T | {x + str(K) for x in ('TK', 'TM', 'BL', 'BR', 'CD', 'PR', 'PL', 'NB', 'NF')}, 'ind-tope con el deslizador en %s: rótulos' % K)
    nt = 0
    def rot_vivo(i): return FIJ_V | {x + str(i + 7) for x in ('XV', 'DI', 'NU', 'DE', 'CO')} | ({'PP' + str(i + 7)} if i else set())
    for n_, on in Z['vivo']:
        if abs(n_ - round(n_)) < 1e-9: ok(set(on) == rot_vivo(int(round(n_))), 'ind-vivo: detenido en la posición %s, los rótulos a la vista no son los de esa posición: %s' % (n_, on))
        else: nt += 1; ok(set(on) == FIJ_V, 'ind-vivo: en la transición (posición %s) queda a la vista un rótulo con números: %s' % (n_, on))
    ok(nt >= 150, 'ind-vivo: no se probaron transiciones')
    for i, on in Z['vdes']: ok(set(on) == rot_vivo(i), 'ind-vivo con el deslizador en %d: rótulos' % i)
    ok("frase('punto fuera del dibujo:'" not in E and E.count("frase('punto fuera'") == 2 and E.count("frase('del dibujo:'") == 2 and "frase('sobre el 2 no hay" not in E, 'frases largas del lienzo partidas en dos líneas')
    ok('inCota(S, M, A, A + dc' in E and "inNumF(S, M, lmT(i/10, 1)" in E, 'ind-tope: cota de δ y eje x numerado')
for s in (r'la cota naranja (una línea fina con una punta de flecha en cada extremo) mide la distancia \(\delta\)', r'la cota de la distancia \(\delta\), bajo el eje \(x\)', 'los rótulos con números se quitan un momento'): esta(s, 'v002, animaciones: ' + s)

# ───────── segunda revisión independiente (la versión sigue v002) ─────────
SINT = re.sub(r'<[^>]+>', '', A)
# frases observadas que ya no pueden estar (en la hoja ni en las escenas)
for s in ('mientras más chico es el divisor', 'por uno muy chico da un resultado muy grande', 'por debajo de cualquier tope', 'bajo todo tope:', 'en los seis lugares cercanos de las listas no valió', 'Las mismas tres líneas', 'se lee igual, con', 'es lo mismo con',
          'Lo mismo vale por la izquierda', 'lo mismo para el producto', 'la resta es la misma de antes', 'lo mismo le pasa a cualquier otro', 'Se hace lo mismo que en d)', 'La cota de la tercera línea', '— por el paso 2', 'de igual modo', 'de igual manera', 'del mismo modo', 'análogamente', 'Análogamente'):
    ok(s not in A and s not in E, '2ª revisión: sigue una frase observada: ' + s)
ok(sorted(set(re.findall(r'[^.;:(«]*\blo mismo\b[^.;:)»]*', SINT))) == sorted(set(re.findall(r'[^.;:(«]*\b(?:vale|valen|dicen|dieron|pierden siempre) lo mismo\b[^.;:)»]*', SINT))), '2ª revisión, P7: queda un «lo mismo» que puede estar reemplazando un desarrollo')
# 1: tamaño del divisor y tamaño del resultado, con las dos listas del encabezado
for s in (r'El <b>tamaño</b> de un número es el número sin su signo: el tamaño de \(-0{,}001\) es \(0{,}001\) y el de \(-2999\) es \(2999\)', r'Dividir un número cercano a \(3\) por uno de tamaño muy chico da un resultado de tamaño muy grande. En los seis lugares de las listas pasa, además, que mientras más chico es el tamaño del divisor, más grande es el tamaño del resultado',
          r'los divisores \(-0{,}1\); \(-0{,}01\) y \(-0{,}001\), de tamaños \(0{,}1\); \(0{,}01\) y \(0{,}001\), dieron \(-29\), \(-299\) y \(-2999\), de tamaños \(29\), \(299\) y \(2999\)', r'los divisores \(0{,}1\); \(0{,}01\) y \(0{,}001\) dieron \(31\), \(301\) y \(3001\)', 'El <b>divisor</b> es el número por el que se divide'): esta(s, '2ª revisión, 1: ' + s)
LD = [Fr(1, 10), Fr(1, 100), Fr(1, 1000)]
ok([f(2 + d) for d in LD] == [31, 301, 3001] and [f(2 - d) for d in LD] == [-29, -299, -2999] and [f.den(2 - d) for d in LD] == [-d for d in LD] and [abs(f(2 - d)) for d in LD] == [29, 299, 2999], '1: las dos listas, con sus divisores y sus tamaños')
ok(not (f.den(2 - LD[2]) < f.den(2 - LD[0])) and f(2 - LD[2]) < f(2 - LD[0]), '1: a la izquierda, el divisor −0,001 no es «más chico» que −0,1 y su resultado es menor: por eso la frase habla de tamaños')
for s_ in (1, -1):
    xs = [2 + s_*Fr(1, k) for k in range(2, 400)]
    ok(all(abs(f.den(xs[i + 1])) < abs(f.den(xs[i])) and abs(f(xs[i + 1])) > abs(f(xs[i])) for i in range(len(xs) - 1)), '1: divisor de tamaño más chico, resultado de tamaño más grande (rejilla)')
# 2: −∞ es «por debajo de −K», con K positivo
for s in (r'los valores bajan por debajo de \(-K\), el opuesto de cualquier tope \(K\) (el opuesto de un número es ese número con el signo cambiado: para el tope \(10\), bajan por debajo de \(-10\))', r'entonces \(f(x)\lt -K\). Los valores bajan por debajo de \(-K\), el opuesto de cualquier tope \(K\)',
          r'se lee «el límite de \(f\) de \(x\), cuando \(x\) tiende a \(2\) por la izquierda, es menos infinito»', 'un tope cualquiera se nombra con la letra \\(K\\)'): esta(s, '2ª revisión, 2: ' + s)
ok(A.count('el opuesto de cualquier tope') == 2 and E.count("'\\\\text{baja bajo }{-K}\\\\text{, el opuesto}' + Q + '\\\\text{de todo tope }K:'") == 1 and E.count("'\\\\text{sube sobre todo tope }K:'") == 1, '2: «por debajo de −K» en las dos frases de la hoja y en la lectura del paso 6 de ind-idea')
for K in (Fr(1, 2), Fr(10), Fr(30), Fr(977, 3)):
    dl = min(Fr(3, 2), Fr(3)/(2*K), Fr(1))
    for i in range(1, 200): ok(f(2 - dl*Fr(i, 200)) < -K and f(2 + dl*Fr(i, 200)) > K, '2: con K = %s, a la izquierda f no queda bajo −K o a la derecha no queda sobre K' % K)
# 3: sentido lógico (cada línea vale exactamente cuando vale la anterior), en el ejemplo 4 y en los ejercicios A d) y C d)
for s in (r'Cada línea vale exactamente cuando vale la anterior (sumar \(6\) se deshace restando \(6\), y dividir por \(2\) se deshace multiplicando por \(2\)): el denominador es positivo exactamente cuando \(x\gt 3\)',
          r'Cada línea vale exactamente cuando vale la anterior: el denominador es negativo exactamente cuando \(x\lt 3\)',
          r'Cada línea vale exactamente cuando vale la anterior (restar \(1\) se deshace sumando \(1\), y dividir por \(2\) se deshace multiplicando por \(2\)): el numerador es positivo exactamente cuando \(x\gt -0{,}5\)',
          r'Por eso la conclusión vale en los dos sentidos: dentro del modelo, el llenado tarda más de \(1000\) minutos exactamente cuando \(x\gt 11{,}4\)', r'multiplicar por \(12-x\), con dividir por \(12-x\); dividir por \(1000\), con multiplicar por \(1000\); sumar \(x\), con restar \(x\); restar \(0{,}6\), con sumar \(0{,}6\)'): esta(s, '2ª revisión, 3: ' + s)
ok(A.count('vale exactamente cuando vale la anterior') == 6, '3: «cada línea vale exactamente cuando vale la anterior» en los seis despejes de desigualdades (ejemplo 3, ejemplo 4 dos veces, A d), C d) y C e))')
for x in [Fr(i, 16) for i in range(0, 192)]:   # el modelo: 0 ≤ x < 12
    ok(len(set([T(x) > 1000, 600 > 1000*(12 - x), Fr(6, 10) > 12 - x, x + Fr(6, 10) > 12, x > Fr(114, 10)])) == 1, '3: C d), las cinco líneas no valen a la vez en x = %s' % x)
for x in [Fr(i, 8) for i in range(-80, 81)]:
    ok(len(set([2*x - 6 < 0, 2*x < 6, x < 3])) == 1 and (2*x - 6 > 0) == (x > 3) and (2*x + 1 > 0) == (x > Fr(-1, 2)) and 2*x - 6 + 6 == 2*x and 2*x/2 == x, '3 y P7: despejes del ejemplo 4 y del ejercicio A, en x = %s' % x)
# 4: la comprobación de «D(x) ≠ 0 cerca de 2» es el despeje, no las listas
for s in (r'y cerca de \(2\) no vale \(0\), porque \(x-2=0\) solo si \(x=2\): se suma \(2\) a los dos lados de \(x-2=0\), queda \(x-2+2=0+2\)', r'a la izquierda, \(-2+2=0\) y queda \(x\); a la derecha, \(0+2=2\)', r'entonces todo \(x\) distinto de \(2\) da un denominador distinto de \(0\)',
          r'(en los seis lugares de las listas dio \(0{,}1\); \(0{,}01\); \(0{,}001\); \(-0{,}1\); \(-0{,}01\) y \(-0{,}001\))'): esta(s, '2ª revisión, 4: ' + s)
for x in [Fr(i, 40) for i in range(-200, 400)]: ok(len(set([x - 2 == 0, x - 2 + 2 == 0 + 2, x == 2])) == 1 and (f.den(x) != 0) == (x != 2), '4: x − 2 = 0 solo si x = 2, en x = %s' % x)
ok([f.den(2 + d) for d in LD] + [f.den(2 - d) for d in LD] == LD + [-d for d in LD], '4: los seis denominadores de las listas')
# 5: el signo del numerador vale a menos de δ₁; r se achica hasta δ₁ si hace falta
for s in (r'El del numerador es el signo de \(b\) para todo \(x\) con \(0\lt |x-a|\lt \delta_{1}\), donde \(\delta_{1}\) es la distancia del paso 2 de la demostración anterior', r'si \(\delta_{1}\) es menor que \(r\), se achica \(r\): se usa como nuevo \(r\) el menor entre \(r\) y \(\delta_{1}\)',
          r'porque todo \(x\) que está a menos del \(r\) nuevo de \(a\) está también a menos del \(r\) de antes', r'Con el \(r\) nuevo, el numerador tiene el signo de \(b\) en todos los \(x\) con \(0\lt |x-a|\lt r\)',
          r'para todo \(x\) con \(0\lt |x-2|\lt 1{,}5\), el numerador queda entre \(3-1{,}5=1{,}5\) y \(3+1{,}5=4{,}5\), positivo; como \(r=1\) es menor que \(\delta_{1}=1{,}5\), no hace falta achicar \(r\)',
          r'Además, como \(\delta\) es menor o igual que \(r\), ese \(x\) está también a menos de \(r\) de \(a\)', r'se multiplican los tres por \(-1\), que es negativo e invierte las desigualdades: \(\delta\gt -(x-a)\gt 0\)', r'Por los dos lados: se toma directamente un \(x\) con \(0\lt |x-a|\lt \delta\)'): esta(s, '2ª revisión, 5: ' + s)
ok('El del numerador, cerca de \\(a\\), es el signo' not in A, '5: sigue «cerca de a» sin su distancia')
for i in range(-299, 300):
    if i: x = 2 + Fr(3, 2)*Fr(i, 300); ok(Fr(3, 2) < f.num(x) < Fr(9, 2) and abs(f.num(x) - 3) < Fr(3, 2), '5: a menos de δ₁ = 1,5 de 2 el numerador no queda entre 1,5 y 4,5 (x = %s)' % x)
ok(min(Fr(1), Fr(3, 2)) == 1, '5: con r = 1 y δ₁ = 1,5 no hace falta achicar r')
# un caso donde sí hace falta: N(x) = 3 − 4(x − 2), b = 3; con tolerancia |b|/2 = 1,5 sirve δ₁ = 0,375, menor que r = 1; entre δ₁ y r el numerador llega a cambiar de signo
Nq = lambda x: 3 - 4*(x - 2)
ok(all(abs(Nq(2 + Fr(3, 8)*Fr(i, 50)) - 3) < Fr(3, 2) and Nq(2 + Fr(3, 8)*Fr(i, 50)) > 0 for i in range(-49, 50)) and Nq(2 + Fr(9, 10)) < 0 and min(Fr(1), Fr(3, 8)) == Fr(3, 8), '5: ejemplo de control en que r tiene que achicarse hasta δ₁')
for bb in (Fr(3), Fr(-3), Fr(5, 7), Fr(-11, 4)):
    for i in range(-99, 100):
        Nx = bb + abs(bb)/2*Fr(i, 100); ok(abs(Nx - bb) < abs(bb)/2 and (Nx > bb/2 > 0 if bb > 0 else Nx < bb/2 < 0) and bb + (-bb)/2 == bb - bb/2 == bb/2, '5: |N − b| < |b|/2 y el signo de N, con b = %s' % bb)
# P4: lo que se agregó al aviso de rigor
AV = A[A.index('Aviso de rigor'):A.index('</div>', A.index('Aviso de rigor'))]
for s in (r'encadenar desigualdades, es decir, unir dos seguidas en una sola: si \(p\le q\) y \(q\lt s\), entonces \(p\lt s\); si \(p\lt q\) y \(q\lt s\), entonces \(p\lt s\); si \(p\gt q\) y \(q\gt s\), entonces \(p\gt s\)',
          r'repartir un factor (propiedad distributiva): \(c\cdot(x-y)=c\cdot x-c\cdot y\), como en \(4\cdot(x-2)=4\cdot x-4\cdot 2\)', r'dividir es multiplicar por el inverso, \(\dfrac{u}{v}=u\cdot \dfrac{1}{v}\), con \(v\ne 0\)',
          r'\(\left|\dfrac{u}{v}\right|=\dfrac{|u|}{|v|}\), con \(v\ne 0\)', r'\(\dfrac{p}{q}\cdot \dfrac{s}{t}=\dfrac{p\cdot s}{q\cdot t}\), con los denominadores \(q\ne 0\) y \(t\ne 0\)', r'\(\dfrac{p\cdot c}{q\cdot c}=\dfrac{p}{q}\), con \(q\ne 0\) y \(c\ne 0\)', r'\(\dfrac{p}{q}-\dfrac{s}{q}=\dfrac{p-s}{q}\), con \(q\ne 0\)',
          'en una igualdad o en una desigualdad se puede reemplazar una expresión por otra que vale lo mismo', r'en una desigualdad doble, como \(p\lt q\lt s\), las reglas que siguen se aplican a los tres términos a la vez',
          'en el producto (positivo por positivo y negativo por negativo dan positivo; positivo por negativo y negativo por positivo dan negativo)', '<b>Se usan sin demostrar reglas del valor absoluto:</b>', '<b>Se usan sin demostrar reglas de las fracciones:</b>',
          r'(se lee «\(x\) es mayor que \(a\) menos \(c\) y menor que \(a\) más \(c\)»)'): ok(s in AV, '2ª revisión, P4: falta en el aviso de rigor: ' + s)
ok(AV.count('<li><b>') == 11 and AV.rstrip().endswith('</ol>') and AV.index('exactamente cuando \\(a-c\\lt x\\lt a+c\\)') > AV.index('entonces \\(p\\cdot s\\gt q\\cdot t\\)'), 'P4: el aviso tiene once ítems y la regla de |x − a| < c sigue siendo la última del orden')
G = [Fr(i, 3) for i in range(-7, 8)]
for p_ in G:
    for q_ in G:
        for s_ in G:
            ok((not (p_ <= q_ and q_ < s_) or p_ < s_) and (not (p_ < q_ and q_ < s_) or p_ < s_) and (not (p_ > q_ and q_ > s_) or p_ > s_) and p_*(q_ - s_) == p_*q_ - p_*s_, 'P4: encadenar desigualdades o distributiva, en (%s, %s, %s)' % (p_, q_, s_))
            if q_ != 0: ok(p_/q_ == p_*(1/q_) and abs(p_/q_) == abs(p_)/abs(q_) and p_/q_ - s_/q_ == (p_ - s_)/q_, 'P4: dividir es multiplicar por el inverso, |u/v| o resta de fracciones, en (%s, %s, %s)' % (p_, q_, s_))
            if q_ != 0 and s_ != 0: ok((p_*s_)/(q_*s_) == p_/q_ and p_/q_*(s_/q_) == (p_*s_)/(q_*q_), 'P4: simplificar un factor o producto de fracciones')
# P5: las dos restas del paso 10 del ejemplo 2
for s in (r'denominador \(1{,}01-1=0{,}01\) y \(0{,}01\cdot 0{,}01=0{,}0001\)', r'denominador \(0{,}99-1=-0{,}01\) y \((-0{,}01)\cdot(-0{,}01)=0{,}0001\)'): esta(s, '2ª revisión, P5: ' + s)
ok(Fr('1.01') - 1 == Fr('0.01') and Fr('0.99') - 1 == Fr('-0.01') and Fr('0.01')**2 == Fr('0.0001') == Fr('-0.01')**2 == F['g'].den(Fr('1.01')) == F['g'].den(Fr('0.99')) and Fr('1.01') - 4 == Fr('-2.99') and Fr('0.99') - 4 == Fr('-3.01'), 'P5: las cuentas del paso 10 del ejemplo 2')
# P6: el paso 3 de la demostración, una operación por línea (ocho líneas)
P3 = [r'\(|b|=|(b-N(x))+N(x)|\) — se resta y se suma \(N(x)\)', r'\(|b|\le |b-N(x)|+|N(x)|\) — desigualdad triangular', r'\(|b-N(x)|=|N(x)-b|\) — regla \(|-u|=|u|\), con \(u=N(x)-b\)', r'\(|b-N(x)|\lt \dfrac{|b|}{2}\) — paso 2, con el reemplazo de la línea anterior',
      r'\(|b-N(x)|+|N(x)|\lt \dfrac{|b|}{2}+|N(x)|\) — se suma \(|N(x)|\) a los dos lados', r'\(|b|\lt \dfrac{|b|}{2}+|N(x)|\) — se encadenan las líneas segunda y quinta', r'\(|b|-\dfrac{|b|}{2}\lt |N(x)|\) — se resta \(\dfrac{|b|}{2}\) a los dos lados', r'\(\dfrac{|b|}{2}\lt |N(x)|\) — se hace la resta de la izquierda']
esta(''.join('\n      <br>' + x for x in P3), '2ª revisión, P6: las ocho líneas del paso 3 de la demostración, seguidas')
for s in (r'el opuesto de \(u=N(x)-b\) es \(-u=-(N(x)-b)\); al repartir el signo menos, \(-(N(x)-b)=-N(x)+b\); y \(-N(x)+b=b-N(x)\)', r'En la sexta se encadenan la segunda línea, \(|b|\le |b-N(x)|+|N(x)|\), y la quinta, \(|b-N(x)|+|N(x)|\lt \dfrac{|b|}{2}+|N(x)|\): si \(p\le q\) y \(q\lt s\), entonces \(p\lt s\)', 'En la séptima, a la derecha queda', 'En la octava, la resta es'): esta(s, '2ª revisión, P6: ' + s)
for bb in (Fr(3), Fr(-3), Fr(5, 7), Fr(-11, 4)):
    for i in range(-99, 100):
        Nx = bb + abs(bb)/2*Fr(i, 100)   # todo N(x) con |N(x) − b| < |b|/2
        ok(abs(bb) == abs((bb - Nx) + Nx) <= abs(bb - Nx) + abs(Nx) and abs(bb - Nx) == abs(Nx - bb) < abs(bb)/2 and abs(bb - Nx) + abs(Nx) < abs(bb)/2 + abs(Nx) and abs(bb) < abs(bb)/2 + abs(Nx) and abs(bb) - abs(bb)/2 < abs(Nx) and abs(bb)/2 < abs(Nx) and -(Nx - bb) == -Nx + bb == bb - Nx, 'P6: una de las ocho líneas del paso 3 falla con b = %s, N = %s' % (bb, Nx))
# P7: lo que estaba comentado, escrito
esta(r'<br>\(2x-6\lt 0\) — lo que se busca' + '\n      ' + r'<br>\(2x\lt 6\) — se suma \(6\) a los dos lados' + '\n      ' + r'<br>\(x\lt 3\) — se divide por \(2\), positivo', '2ª revisión, P7: el despeje de 2x − 6 < 0, línea por línea')
ok(A.count(r'Las operaciones: a la izquierda, \(2x-6+6=2x\) y después \(\dfrac{2x}{2}=x\); a la derecha, \(0+6=6\) y después \(\dfrac{6}{2}=3\).') == 2, 'P7: las operaciones de los dos despejes del paso 5 del ejemplo 4')
for s in (r'\(\lim_{x\to a^{-}}f(x)=+\infty\) quiere decir: para todo \(K\gt 0\) existe \(\delta\gt 0\) tal que, si \(a-\delta\lt x\lt a\), entonces \(f(x)\gt K\)', r'\(\lim_{x\to a^{-}}f(x)=-\infty\) quiere decir: para todo \(K\gt 0\) existe \(\delta\gt 0\) tal que, si \(a-\delta\lt x\lt a\), entonces \(f(x)\lt -K\)',
          r'\(\lim_{x\to a}f(x)=+\infty\) quiere decir: para todo \(K\gt 0\) existe \(\delta\gt 0\) tal que, si \(0\lt |x-a|\lt \delta\), entonces \(f(x)\gt K\)', r'\(\lim_{x\to a}f(x)=-\infty\) quiere decir: para todo \(K\gt 0\) existe \(\delta\gt 0\) tal que, si \(0\lt |x-a|\lt \delta\), entonces \(f(x)\lt -K\)',
          r'Por la izquierda: si \(f(x)\gt 0\) para todo \(x\) con \(a-r\lt x\lt a\), entonces \(\lim_{x\to a^{-}}f(x)=+\infty\); y si \(f(x)\lt 0\) para todos esos \(x\), entonces \(\lim_{x\to a^{-}}f(x)=-\infty\)',
          r'Por los dos lados: si \(f(x)\gt 0\) para todo \(x\) con \(0\lt |x-a|\lt r\), entonces \(\lim_{x\to a}f(x)=+\infty\); y si \(f(x)\lt 0\) para todos esos \(x\), entonces \(\lim_{x\to a}f(x)=-\infty\)',
          r'\(b+\dfrac{-b}{2}=b-\dfrac{b}{2}\). La resta, desarrollada otra vez: \(b-\dfrac{b}{2}=\dfrac{2b}{2}-\dfrac{b}{2}=\dfrac{2b-b}{2}=\dfrac{b}{2}\)', 'es lo que prueba, con letras, la segunda parte (pasos 1 a 6)'): esta(s, '2ª revisión, P7: ' + s)
g_ = F['g']   # las definiciones por los dos lados y por la izquierda, en un caso: g en 1 (−∞ por los dos lados) y k en 3 por la izquierda (+∞)
for K in (Fr(5), Fr(300)):
    dg = min(Fr(1), Fr(3, 2), (Fr(3)/(2*K)))   # con |x − 1| < 1: |x − 4| > 2 ≥ 3/2 y (x − 1)² ≤ |x − 1|
    for i in range(-99, 100):
        if i: ok(g_(1 + dg*Fr(i, 100)) < -K, 'P7: g no queda bajo −K por los dos lados (K = %s)' % K)
    dk = min(Fr(1), 1/(2*K))   # con 3 − 1 < x < 3: |x − 5| > 2 y |2x − 6| = 2(3 − x)
    for i in range(1, 100): ok(F['k'](3 - dk*Fr(i, 100)) > K, 'P7: k no queda sobre K por la izquierda de 3 (K = %s)' % K)
# P10: «cota» y las lecturas agregadas, cada una antes de su primer uso
for s in (r'El producto que queda a la derecha del signo \(\gt\) en la tercera línea, con \(\dfrac{|b|}{2}=\dfrac{3}{2}=1{,}5\) y \(\dfrac{2K}{|b|}=\dfrac{2\cdot 10}{3}=\dfrac{20}{3}\): \(1{,}5\cdot \dfrac{20}{3}=\dfrac{30}{3}=10\) (arriba, \(1{,}5\cdot 20=30\)), que es el tope \(K\)',
          'no hay que confundirlo con la «cota» de la animación de más abajo, que es una línea de medida del dibujo', 'En dibujo técnico, una <b>cota</b> es la línea que marca una medida sobre la figura, con el valor escrito a su lado',
          r'\(\dfrac{6}{2}\) se lee «\(6\) partido por \(2\)»', r'El punto \(\cdot\) se lee «por»: es el signo de multiplicar', r'un número escrito pegado a una letra la multiplica: \(3x\) quiere decir \(3\cdot x\)', r'\(2K\) quiere decir \(2\cdot K\)',
          r'\(a\lt x\lt a+\delta\) se lee «\(x\) es mayor que \(a\) y menor que \(a\) más delta»', 'Eso es lo que en esta hoja se llama «bajar sin tope»'): esta(s, '2ª revisión, P10: ' + s)
ok(Fr(3, 2)*Fr(20, 3) == Fr(30, 3) == 10 and Fr(3, 2)*20 == 30 and Fr(2*10, 3) == Fr(20, 3), 'P10: el producto del paso 8 con números')
ok(len(re.findall(r'\bcotas?\b', SINT)) == 4 and SINT.index('«cota» de la animación') < SINT.index('la cota naranja (una línea fina') < SINT.index('una cota es la línea que marca una medida') < SINT.index('la cota de la distancia'), 'P10: «cota» solo nombra la línea de medida de la animación, y queda explicada donde aparece')
antes('El <b>tamaño</b> de un número es el número sin su signo', 'de tamaño muy chico', 'tamaño'); antes('se lee «\\(6\\) partido por \\(2\\)»', r'\(\dfrac{3}{0}\) habría', 'fracción'); antes('se lee «por»', r'\(c\cdot 0=3\)', '·')
antes('el opuesto de un número es ese número con el signo cambiado', 'El <b>opuesto</b> de un número \\(u\\) es \\(-u\\) (el opuesto de \\(29\\)', 'opuesto'); antes(r'\(3x\) quiere decir \(3\cdot x\)', r'\(u(x)=\dfrac{4x-8}{x-2}\)', 'número pegado a una letra'); antes(r'\(2K\) quiere decir \(2\cdot K\)', r'menor que \(\dfrac{|b|}{2K}\). Dividir', '2K')
antes('un tope cualquiera se nombra con la letra \\(K\\)', 'el opuesto de cualquier tope \\(K\\)', 'K')
# observación: «Palabras que se usan» va en lista (once ítems, con las mismas doce definiciones)
PQ = A[A.index('<p><b>Palabras que se usan.</b></p>'):A.index('<p><b>Cómo se escribe y cómo se lee.</b>')]
ok(PQ.count('<li>') == 11 == PQ.count('</li>') and all(PQ.count(z) == 1 for z in ('<b>cociente</b>', '<b>numerador</b>', '<b>denominador</b>', '<b>tiende</b>', '<b>indefinida</b>', '<b>límite lateral</b>', '<b>tope</b>', '<b>superan cualquier tope</b>', '<b>acotada</b>', '<b>factor</b>', '<b>inverso</b>', '<b>opuesto</b>', '<b>Simplificar</b>')), 'observación: «Palabras que se usan» en lista, sin perder definiciones')

# ───────── tercera revisión independiente (0 errores; la versión sigue v002) ─────────
def no(s, m): ok(s not in A and s not in E, '3ª revisión, %s: sigue una frase observada: %s' % (m, s))
def si(s, m): ok(s in A, '3ª revisión, %s: falta: %s' % (m, s))
# imprecisión 1: «más chico el divisor, más grande el resultado» queda acotada a los seis lugares; con el dividendo que cambia puede fallar
no('da un resultado de tamaño muy grande, y mientras más chico es el tamaño del divisor', '1')
si(r'En los seis lugares de las listas pasa, además, que mientras más chico es el tamaño del divisor, más grande es el tamaño del resultado; se comprueba con los números que siguen', '1')
si(r'(No es una regla para dos divisiones cualesquiera: si el número que se divide también cambia, puede fallar. Por ejemplo, \(\dfrac{3{,}5}{0{,}1}=35\) y \(\dfrac{2{,}7}{0{,}09}=30\): el divisor \(0{,}09\) es más chico que \(0{,}1\), y el resultado \(30\) no es más grande que \(35\).)', '1')
ok(Fr('3.5')/Fr('0.1') == 35 and Fr('2.7')/Fr('0.09') == 30 and Fr('0.09') < Fr('0.1') and not 30 > 35, '1: el contraejemplo 3,5/0,1 = 35 y 2,7/0,09 = 30')
ok(not (Fr('2.5')/Fr('0.09') > Fr('3.5')/Fr('0.1')), '1: el contraejemplo del revisor (2,5/0,09 no supera 35)')
SEIS = sorted([(abs(f.den(2 + s_*d)), abs(f(2 + s_*d))) for d in LD for s_ in (1, -1)])
ok(all(SEIS[i][0] > SEIS[j][0] and SEIS[i][1] < SEIS[j][1] for i in range(6) for j in range(6) if SEIS[i][0] != SEIS[j][0] and i > j), '1: en los seis lugares, divisor de tamaño más chico da resultado de tamaño más grande')
# imprecisión 2: C e), δ = el menor entre 600/K y 12, con su porqué (la rejilla está más arriba, en «P7 y P8: ejercicio C»)
no(r'con \(\delta=\dfrac{600}{K}\)', '2')
for s in (r'Se elige \(\delta\) igual al menor entre \(\dfrac{600}{K}\) y \(12\). Es positivo, porque los dos lo son, y no supera a ninguno de los dos',
          r'Por qué no basta \(\delta=\dfrac{600}{K}\): con un tope chico, como \(K=40\), \(\dfrac{600}{40}=15\) y \(12-15=-3\), y entre \(-3\) y \(12\) hay fugas negativas, que el modelo no acepta',
          r'<br>\(\delta\le 12\) — el menor de dos números no supera a ninguno' + '\n      ' + r'<br>\(-\delta\ge -12\) — se multiplica por \(-1\), negativo: se invierte' + '\n      ' + r'<br>\(12-\delta\ge 0\) — se suma \(12\) a los dos lados' + '\n      ' + r'<br>\(x\gt 12-\delta\) — el \(x\) que se mira' + '\n      ' + r'<br>\(x\gt 0\) — se encadenan las líneas cuarta y tercera',
          r'<br>\(\delta\le \dfrac{600}{K}\) — el menor de dos números no supera a ninguno' + '\n      ' + r'<br>\(-\delta\ge -\dfrac{600}{K}\) — se multiplica por \(-1\), negativo: se invierte' + '\n      ' + r'<br>\(12-\delta\ge 12-\dfrac{600}{K}\) — se suma \(12\) a los dos lados' + '\n      ' + r'<br>\(x\gt 12-\delta\) — el \(x\) que se mira' + '\n      ' + r'<br>\(x\gt 12-\dfrac{600}{K}\) — se encadenan las líneas cuarta y tercera',
          r'Como además \(x\lt 12\), ese \(x\) cumple \(0\le x\lt 12\): es del modelo', r'Es lo que pide la definición de \(+\infty\) por la izquierda, con \(\delta\) igual al menor entre \(\dfrac{600}{K}\) y \(12\)',
          r'el menor entre \(0{,}1\) y \(12\) es \(0{,}1\), así que \(\delta=0{,}1\)', r'Con el tope chico \(K=40\): el menor entre \(15\) y \(12\) es \(12\), así que \(\delta=12\), y \(12-12=0\); toda fuga mayor que \(0\) y menor que \(12\) da un tiempo mayor que \(40\) minutos',
          r'con \(6\): \(12-6=6\) y \(T(6)=\dfrac{600}{6}=100\), y \(100\gt 40\)'): si(s, '2')
ok(Fr(600, 40) == 15 and 12 - 15 == -3 and min(Fr(15), Fr(12)) == 12 and min(Fr(1, 10), Fr(12)) == Fr(1, 10) and T(6) == 100 > 40 and all(T(Fr(i, 50)) > 40 for i in range(1, 600)), '2: los números de los topes 40 y 6000')
ok(any(not (0 <= 12 - Fr(600, 40)*Fr(i, 400) < 12) for i in range(1, 400)), '2: control: con δ = 600/K y K = 40 la banda sí se sale del modelo (por eso hace falta el mínimo)')
for K in (Fr(1, 3), Fr(40), Fr(6000)):
    d_ = min(600/K, Fr(12)); ok(-d_ >= -12 and 12 - d_ >= 0 and -d_ >= -600/K and 12 - d_ >= 12 - 600/K, '2: las líneas con δ, K = %s' % K)
# P2: cada restricción de 0 ≤ x < 12, justificada en el enunciado
si(r'Por qué esas dos restricciones: \(x\) no puede ser menor que \(0\), porque \(x\) es una cantidad de litros que se pierde, y una pérdida no puede ser negativa (\(x=0\) sí se acepta: es el estanque sin fuga); y \(x\) tiene que ser menor que \(12\), porque con \(x=12\) el agua aumenta en \(12-12=0\) litros por minuto, y con \(x\) mayor que \(12\) se pierde más de lo que entra: en los dos casos el agua no aumenta y el estanque, que parte vacío, no se llena', 'P2')
ok(A.index('Por qué esas dos restricciones') < A.index('a) Calcula \\(\\lim_{x\\to 6}T(x)\\)') and all(12 - Fr(i, 10) <= 0 for i in range(120, 200)) and all(12 - Fr(i, 10) > 0 for i in range(0, 120)), 'P2: la justificación va en el enunciado, y 12 − x > 0 exactamente cuando x < 12')
# P4: lo agregado al aviso de rigor y el porqué del punto Dos
for s in (r'si \(p\lt q\) y \(q\le s\), entonces \(p\lt s\); si \(p\gt q\) y \(q\ge s\), entonces \(p\gt s\)', 'un número no puede ser a la vez menor y mayor que otro', r'la mitad de un número positivo es menor que ese número (\(\dfrac{m}{2}\lt m\) si \(m\gt 0\))',
          r'\(p\lt q\) y \(q\gt p\) dicen lo mismo, y también \(p\le q\) y \(q\ge p\)', 'todo número negativo es menor que todo número positivo', 'el menor de dos o de tres números (su mínimo) no supera a ninguno de ellos, y es positivo si todos lo son',
          r'sumar o restar \(0\) no cambia un número (\(u+0=u\) y \(u-0=u\)), y multiplicar por \(1\) tampoco (\(1\cdot u=u\))', r'un número menos sí mismo da \(0\), y un número más su opuesto también (\(u-u=0\) y \(-u+u=0\), como en \(-2+2=0\))',
          r'restar un número es sumar su opuesto, y sumar un opuesto es restar (\(u-v=u+(-v)\))', r'el opuesto del opuesto de un número es ese número (\(-(-u)=u\))', r'el opuesto de una resta se obtiene cambiando el signo de sus dos términos (\(-(u-v)=-u+v\))',
          r'en una suma y en un producto se puede cambiar el orden y agrupar de otra manera (\(-u+v=v-u\) y \(p\cdot q=q\cdot p\))', r'dos veces un número menos ese número da el número (\(2u-u=u\))', r'un número distinto de \(0\) partido por sí mismo da \(1\)', r'la suma de un número positivo y otro mayor o igual que \(0\) es positiva',
          r'deja lo que había: \(\dfrac{u\cdot v}{v}=u\) y \(\dfrac{u}{v}\cdot v=u\), con \(v\ne 0\)', '<b>Se usan sin demostrar reglas del razonamiento:</b>', 'si de una suposición se llega, paso a paso, a algo imposible, la suposición era falsa',
          'queda probado para todos los números que cumplen esas condiciones', 'cada línea vale exactamente cuando vale la línea de antes'): ok(s in AV, '3ª revisión, P4: falta en el aviso de rigor: ' + s)
for p_ in G:
    ok(p_ + 0 == p_ == p_ - 0 == 1*p_ and p_ - p_ == 0 == -p_ + p_ and -(-p_) == p_ and 2*p_ - p_ == p_ and (p_ == 0 or p_/p_ == 1) and (p_ <= 0 or 0 < p_/2 < p_), 'P4 (3ª): reglas de los números, en %s' % p_)
    for q_ in G:
        ok(p_ - q_ == p_ + (-q_) and -(p_ - q_) == -p_ + q_ == q_ - p_ and p_*q_ == q_*p_ and (p_ < q_) == (q_ > p_) and (p_ <= q_) == (q_ >= p_) and not (p_ < q_ and p_ > q_) and (not (p_ < 0 < q_) or p_ < q_) and min(p_, q_) <= p_ and min(p_, q_) <= q_ and (not (p_ > 0 and q_ >= 0) or p_ + q_ > 0) and (q_ == 0 or (p_*q_/q_ == p_ and p_/q_*q_ == p_)), 'P4 (3ª): reglas de los números o del orden, en (%s, %s)' % (p_, q_))
        for s_ in G: ok((not (p_ < q_ and q_ <= s_) or p_ < s_) and (not (p_ > q_ and q_ >= s_) or p_ > s_) and min(p_, q_, s_) <= min(p_, q_), 'P4 (3ª): encadenar con ≤ o ≥, en (%s, %s, %s)' % (p_, q_, s_))
si(r'Por qué: escribir \(+\infty\) para los dos lados pide que los valores superen cada tope \(K\) también a la izquierda, y a la izquierda de \(2\), cerca de \(2\), los valores de \(f\) son negativos (ejemplo 1, más abajo): un número negativo no supera ningún tope \(K\), porque \(K\) es positivo (por ejemplo, \(f(1{,}9)=-29\), y \(-29\) no es mayor que \(10\))', 'P4, punto Dos')
si(r'Escribir \(-\infty\) pide que los valores queden por debajo de \(-K\) también a la derecha, y a la derecha de \(2\) los valores son positivos: un número positivo no baja de \(-K\), porque \(-K\) es negativo (por ejemplo, \(f(2{,}1)=31\), y \(31\) no es menor que \(-10\))', 'P4, punto Dos')
ok(all(f(2 - Fr(i, 100)) < 0 and f(2 + Fr(i, 100)) > 0 for i in range(1, 100)) and not f(Fr('1.9')) > 10 and not f(Fr('2.1')) < -10, 'P4, punto Dos: signos de f a cada lado de 2')
# P4 y P6 en la segunda parte de la demostración: paso 2 en líneas nombradas (una operación por línea), paso 4 con su encadenamiento y paso 5 con su regla
no('— por el paso 1', 'P6'); no(r'<br>\({}\le |f(x)-L|+|L|\)', 'P6'); no('se hacen las dos sumas', 'P6'); no('(es la mitad de \\(m\\), que es positivo), así que es menor', 'P4')
S2 = [r'\(|f(x)|=|(f(x)-L)+L|\) — se resta y se suma \(L\)', r'\(|f(x)|\le |f(x)-L|+|L|\) — desigualdad triangular', r'\(|f(x)-L|\lt 1\) — lo que dice el paso 1', r'\(|f(x)-L|+|L|\lt 1+|L|\) — se suma \(|L|\) a los dos lados', r'\(|f(x)|\lt 1+|L|\) — se encadenan las líneas segunda y cuarta']
si(''.join('\n      <br>' + x for x in S2), 'P6: las cinco líneas del paso 2 de la segunda parte, seguidas')
for s in (r'En la quinta se encadenan la segunda línea, \(|f(x)|\le |f(x)-L|+|L|\), y la cuarta, \(|f(x)-L|+|L|\lt 1+|L|\): si \(p\le q\) y \(q\lt s\), entonces \(p\lt s\) (regla del orden, aviso de rigor)', r'En la primera línea, \((f(x)-L)+L=f(x)\), porque \(-L+L=0\)',
          r"Se encadena (si \(p\lt q\) y \(q\le s\), entonces \(p\lt s\); aviso de rigor): de \(\dfrac{m}{2}\lt m\) y \(m\le \delta\) sale \(\dfrac{m}{2}\lt \delta\); de \(\dfrac{m}{2}\lt m\) y \(m\le \delta'\) sale \(\dfrac{m}{2}\lt \delta'\)", r'la mitad de un número positivo es positiva y menor que ese número: \(0\lt \dfrac{m}{2}\lt m\)',
          'Un número no puede ser menor y mayor que otro a la vez (regla del orden, aviso de rigor): es imposible', r'<br>\({}\gt \dfrac{|b|}{2}\cdot \dfrac{2K}{|b|}\) — se multiplican las dos desigualdades (pasos 6 y 7)', r'antes de simplificar se cambia el orden de los factores de arriba, \(|b|\cdot 2K=2K\cdot |b|\)',
          r'aquí \(p=|N(x)|\), \(q=\dfrac{|b|}{2}\), \(s=\dfrac{1}{|D(x)|}\) y \(t=\dfrac{2K}{|b|}\)',
          r'<br>\(x=0+1\) — suma de la izquierda: \(-1+1=0\), y queda \(x\)', r'Las operaciones: en la segunda línea, a la izquierda, \(3x-3+3=3x\), y a la derecha, \(0+3=3\); en la tercera, a la izquierda, \(\dfrac{3x}{3}=x\), y a la derecha, \(\dfrac{3}{3}=1\)',
          r'Las operaciones: en la segunda línea, a la izquierda, \(2x+1-1=2x\), y a la derecha, \(0-1=-1\); en la tercera, a la izquierda, \(\dfrac{2x}{2}=x\), y a la derecha, la división: \(\dfrac{-1}{2}=-0{,}5\)'): si(s, 'P6')
for L in [Fr(i, 3) for i in range(-30, 31)]:   # las cinco líneas del paso 2, con valores: todo f(x) a menos de 1 de L
    for i in range(-99, 100):
        fx = L + Fr(i, 100); ok(abs(fx) == abs((fx - L) + L) <= abs(fx - L) + abs(L) and abs(fx - L) < 1 and abs(fx - L) + abs(L) < 1 + abs(L) and abs(fx) < 1 + abs(L) and (fx - L) + L == fx and 1 + abs(L) > 0, 'P6 (3ª): una línea del paso 2 de la segunda parte falla con L = %s, f(x) = %s' % (L, fx))
for d1 in (Fr(1, 7), Fr(2), Fr(15, 100)):
    for d2 in (Fr(1, 9), Fr(2), Fr(3)): m_ = min(d1, d2); ok(0 < m_/2 < m_ <= d1 and m_ <= d2 and m_/2 < d1 and m_/2 < d2, 'P4 (3ª): la distancia m/2 del paso 4 de la segunda parte')
for x in [Fr(i, 8) for i in range(-40, 41)]: ok(3*x - 3 + 3 == 3*x and 3*x/3 == x and 2*x + 1 - 1 == 2*x and 2*x/2 == x and x - 1 + 1 == x + 0 == x, 'P6 (3ª): operaciones de los despejes, en x = %s' % x)
# P10: términos sin explicar
no('raíces, logaritmos o funciones trigonométricas', 'P10'); no('logaritmo', 'P10'); no('trigonom', 'P10'); no('Caso límite', 'P10'); no('caso límite', 'P10')
for s in ('con otras funciones que no son polinomios, el límite del numerador y el del denominador no siempre se obtienen reemplazando: cada una tiene sus propias reglas, en sus hojas', r'<b>Caso especial, \(x=2\)</b> (el único de los quince lugares donde la función no tiene valor)',
          r'Una <b>función</b> es una regla que, a partir de un número \(x\) (el lugar), entrega otro número (el valor)', 'Una <b>regularidad</b> es algo que se repite en todos los casos calculados', r'La <b>gráfica</b> de la función es la curva que forman todos los puntos que tienen por lugar un \(x\) y por altura el valor \(f(x)\)',
          r'(despejar \(x\) es dejarla sola a un lado del signo igual)', '(un modelo es una descripción simplificada de una situación real, hecha con una fórmula;'): si(s, 'P10')
ok('caso especial: el único lugar sin valor' in E, 'P10: el comentario de ind-vivo dice «caso especial»')
antes('Una <b>función</b> es una regla', r'La función es \(f(x)', 'función'); antes('La <b>gráfica</b> de la función es', 'La <b>altura</b> de la gráfica', 'gráfica'); antes('(despejar \\(x\\) es dejarla sola', 'En la segunda se despeja', 'despejar'); antes('(un modelo es una descripción', 'El modelo solo acepta', 'modelo')
ok(A.index('despej') == A.index('despeja \\(x\\) (despejar'), 'P10: «despejar» queda explicado en su primera aparición')
# P5 (observación): de dónde sale el 3 de 3/(2·10), en la lectura del paso 5 de ind-idea y en «Cómo leerla»
ok(E.count("'\\\\text{distancia: sale de la demostración}' + Q + '\\\\text{(recuadro de más abajo): }\\\\dfrac{b}{2\\\\cdot K}' + Q + 'b=3\\\\text{: el número al que}' + Q + '\\\\text{va el numerador (}2+1=3\\\\text{)}' + Q + '\\\\text{se reemplaza: }\\\\dfrac{3}{2\\\\cdot 10}'") == 1 and "\\\\dfrac{3}{2\\\\cdot 10}\\\\text{; producto: }" not in E, 'P5: la lectura del paso 5 de ind-idea dice que el 3 es b y que la fórmula sale de la demostración')
si(r'El \(0{,}15\) sale de la demostración de más abajo (paso 4): es \(\dfrac{b}{2\cdot K}\), donde \(b=3\) es el número al que va el numerador (\(2+1=3\)) y \(K=10\) es el tope; con esos números, \(\dfrac{3}{2\cdot 10}=\dfrac{3}{20}=0{,}15\)', 'P5')
ok(b == f.num(2) == 3 and b/(2*10) == Fr(3, 20) == Fr('0.15') == delta(10), 'P5: b/(2·K) con b = 3 y K = 10')

# ───────── cuarta revisión: el traslado del caso 2 a w, y los signos «a la izquierda/derecha de a» acotados a «cerca de a» ─────────
def si4(s, m): ok(A.count(s) == 1, '4ª revisión, %s: falta (o está repetida): %s' % (m, s))
# 1: el caso 2 se aplica a 1/(x−2); la conclusión pasa a w por la regla de las funciones iguales cerca de a (punto 4 del aviso)
si4(r'es el caso 2, y no hay límite. El caso 2 se aplicó a \(\dfrac{1}{x-2}\), cuyo denominador \(x-2\) vale \(0\) solo en \(2\): la que no tiene límite en \(2\) es \(\dfrac{1}{x-2}\). Se pasa a \(w\) así: \(w(x)\) y \(\dfrac{1}{x-2}\) valen lo mismo para todo \(x\ne 2\) (paso 5). Si \(w\) tuviera un límite \(L\) en \(2\), \(\dfrac{1}{x-2}\) tendría ese mismo límite \(L\) en \(2\) (regla de las funciones que valen lo mismo cerca de \(a\), punto 4 del aviso de rigor); y por el caso 2 no tiene ninguno. Luego \(w\) tampoco tiene límite en \(2\). Comprobación:', '1, traslado a w')
si4(r'tienen el mismo límite en \(a\); por eso, si una no tiene límite en \(a\), la otra tampoco (demostrado en la hoja «Límite de la funciones por trozos»)', '1, regla del aviso')
AV4 = A[A.index('<b>Aviso de rigor: qué se demuestra en esta hoja y qué no.</b>'):]; AV4 = AV4[AV4.index('<ol class="steps">'):AV4.index('</ol>')]
ok(AV4.split('<li>')[4].startswith(r'<b>Se usan sin demostrar, solo en los ejemplos de la forma \(\dfrac{0}{0}\):</b> que dos funciones que valen lo mismo') and 'la otra tampoco' in AV4.split('<li>')[4], '4ª revisión, 1: la regla de las funciones iguales cerca de a es el punto 4 del aviso de rigor')
ok(A.index('Aviso de rigor: qué se demuestra') < A.index('Se pasa a \\(w\\) así'), '4ª revisión, 1: el aviso de rigor queda antes del traslado a w')
for x in rej('0.5', '3.5') + rej(-40, 40):
    if x != 2: ok((x - 2)/((x - 2)**2) == 1/(x - 2) and x - 2 != 0, '4ª revisión, 1: w(x) = 1/(x − 2) para x ≠ 2, en x = %s' % x)
ok(Fr(1) != 0 and 2 - 2 == 0 and Fr('0.1')/Fr('0.01') == 10 and Fr('-0.1')/Fr('0.01') == -10, '4ª revisión, 1: 1/(x − 2) en 2 es el caso 2 (numerador 1, denominador 0)')
# 2: cada frase de signo, acotada; y la cota escrita alcanza (rejilla dentro de cada intervalo) y hace falta (control fuera de él)
si4(r'Cerca de \(2\) (en los seis lugares de las listas), el signo del resultado lo pone el divisor, porque el numerador es positivo: positivo a la derecha de \(2\), negativo a la izquierda.', '2b, encabezado')
ok('. El signo del resultado lo pone el divisor' not in A, '4ª revisión, 2b: sigue la frase del signo sin acotar')
ok(all(f.num(2 + s_*d) > 0 and (f(2 + s_*d) > 0) == (s_ > 0) == (f.den(2 + s_*d) > 0) for d in LD for s_ in (1, -1)), '4ª revisión, 2b: en los seis lugares el numerador es positivo y el signo lo pone el divisor')
ok(f(Fr(-2)) > 0 and f.den(Fr(-2)) < 0 and f.num(Fr(-2)) < 0, '4ª revisión, 2: control: lejos de 2, a la izquierda (x = −2), f es positiva (por eso se acota)')
ok(E.count("'\\\\text{a la izquierda de }2\\\\text{, cerca de }2:' + Q + '\\\\text{denominador }x-2\\\\lt 0\\\\text{, negativo}' + Q + '\\\\text{numerador cerca de }3\\\\text{, positivo}' + Q + '\\\\text{positivo entre negativo: }f(x)\\\\lt 0'") == 1 and "'\\\\text{a la izquierda de }2:'" not in E, '4ª revisión, 2a: la lectura del paso 6 de ind-idea acota «a la izquierda de 2, cerca de 2» y dice el signo del numerador')
ok(all(f.den(x) < 0 < f.num(x) and f(x) < 0 and abs(f.num(x) - 3) < 1 for x in rej(1, 2)) and all(f.den(x) > 0 and f.num(x) > 0 and f(x) > 0 for x in rej(2, 40)), '4ª revisión, 2a: signos de f con 1 < x < 2 y a la derecha de 2')
for s in (r'<li>Negativo entre positivo: \(g(x)\lt 0\) a los dos lados de \(1\), cerca de \(1\) (con \(0\lt x\lt 2\) y \(x\ne 1\)). Entonces',
          r'<li>A la derecha de \(0\), cerca de \(0\) (con \(0\lt x\lt 1\)): negativo entre negativo, positivo; \(\lim_{x\to 0^{+}}h(x)=+\infty\). A la izquierda, cerca de \(0\) (con \(-1\lt x\lt 0\)): negativo entre positivo, negativo;',
          r'<li>A la derecha de \(3\), cerca de \(3\) (con \(3\lt x\lt 5\)): negativo entre positivo, negativo. Entonces',
          r'<li>A la izquierda de \(3\), cerca de \(3\) (con \(1\lt x\lt 3\)): negativo entre negativo, positivo. Entonces',
          r'A la derecha de \(3\), cerca de \(3\) (con \(3\lt x\lt 4\)), positivo entre positivo: \(\lim_{x\to 3^{+}}m(x)=+\infty\). A la izquierda, cerca de \(3\) (con \(2\lt x\lt 3\)), positivo entre negativo:',
          r'Negativo entre positivo, negativo, a los dos lados de \(-2\), cerca de \(-2\) (con \(-3\lt x\lt -1\) y \(x\ne -2\)): \(\lim_{x\to -2}n(x)=-\infty\)'): si4(s, '2, otras frases de signo')
for s in (r'\(g(x)\lt 0\) a los dos lados de \(1\). Entonces', r'<li>A la derecha de \(0\): negativo entre negativo', r'A la izquierda: negativo entre positivo', r'<li>A la derecha de \(3\): negativo entre positivo', r'<li>A la izquierda de \(3\): negativo entre negativo', r'A la derecha de \(3\), positivo entre positivo', r'A la izquierda, positivo entre negativo', 'negativo, a los dos lados: '):
    ok(s not in A, '4ª revisión, 2: sigue una frase de signo sin acotar: ' + s)
g4 = lambda x: (x - 4)/((x - 1)**2); h4 = lambda x: (3*x - 3)/(x*x - x); k4 = lambda x: (x - 5)/(2*x - 6); m4 = lambda x: (2*x + 1)/(x - 3); n4 = lambda x: (x - 6)/((x + 2)**2)
ok(all(x - 4 < 0 < (x - 1)**2 and g4(x) < 0 for x in rej(0, 2) if x != 1) and g4(Fr(5)) > 0, '4ª revisión, 2: g < 0 con 0 < x < 2, x ≠ 1 (y control en 5)')
ok(all(3*x - 3 < 0 and x*x - x < 0 and h4(x) > 0 for x in rej(0, 1)) and all(3*x - 3 < 0 < x*x - x and h4(x) < 0 for x in rej(-1, 0)) and h4(Fr(2)) > 0 and 3*2 - 3 > 0, '4ª revisión, 2: signos de h con 0 < x < 1 y con −1 < x < 0 (y control en 2)')
ok(all(x - 5 < 0 < 2*x - 6 and k4(x) < 0 for x in rej(3, 5)) and all(x - 5 < 0 and 2*x - 6 < 0 and k4(x) > 0 for x in rej(1, 3)) and k4(Fr(6)) > 0, '4ª revisión, 2: signos de k con 3 < x < 5 y con 1 < x < 3 (y control en 6)')
ok(all(2*x + 1 > 0 and x - 3 > 0 and m4(x) > 0 for x in rej(3, 4)) and all(2*x + 1 > 0 > x - 3 and m4(x) < 0 for x in rej(2, 3)) and m4(Fr(-1)) > 0, '4ª revisión, 2: signos de m con 3 < x < 4 y con 2 < x < 3 (y control en −1)')
ok(all(x - 6 < 0 < (x + 2)**2 and n4(x) < 0 for x in rej(-3, -1) if x != -2) and n4(Fr(7)) > 0, '4ª revisión, 2: n < 0 con −3 < x < −1, x ≠ −2 (y control en 7)')

print('%d comprobaciones (%d igualdades numéricas del texto con verificar_tex; %d valores de función; %d límites escritos)' % (N[0], nv, nval, nl))
print('Lote 30 H10: sin errores' if not err else 'ERRORES (%d): ' % len(set(err)) + '; '.join(sorted(set(err)))); sys.exit(1 if err else 0)
