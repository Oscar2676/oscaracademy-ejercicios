#!/usr/bin/env python3
"""Lote 30 · H09 «Límite de la función valor absoluto» (v002): comprobación exacta de las cuentas de la hoja.
Aritmética con fractions; identidades y desigualdades en rejilla de racionales; todas las igualdades numéricas del texto
se recalculan (verificar_tex.py y una segunda pasada propia, fila por fila, que también toma la primera columna de los
bloques alineados); las lecturas, el registro y las frases de las tres escenas se obtienen del código real (node) en TODAS
las posiciones de los deslizadores y se comparan, línea por línea, con las que este programa arma por su cuenta con Fraction.
Lo que el código no puede comprobar (que un límite valga para todo épsilon, la redacción) se dice al final."""
from fractions import Fraction as Fr
import importlib.util, json, pathlib, re, shutil, subprocess, sys
err = []; N = [0]
def ok(c, m):
    N[0] += 1
    if not c: err.append(m)
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PARTES = RAIZ/'taller'/'src'/'l30'/'partes'
VTEX = RAIZ/'qa'/'rigor'/'verificar_tex.py'
_sp = importlib.util.spec_from_file_location('vt', VTEX); vt = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(vt)
ACRUDA = (PARTES/'09.art.html').read_text(encoding='utf-8'); E = (PARTES/'09.scene.js').read_text(encoding='utf-8')
# dentro de las barras, un número negativo va entre llaves (|{-3}|) para que el signo se dibuje pegado; para comparar, se quitan esas llaves
NRM = lambda t: re.sub(r'\|\{-(\d+(?:\{,\}\d+)?)\}', r'|-\1', t).replace('|{-x}|', '|-x|').replace('|{-t}|', '|-t|').replace('|{-(-4)}|', '|-(-4)|')
A = NRM(ACRUDA)
ok(not re.search(r'\|-\d', ACRUDA) and not re.search(r'\|-\d', E), 'H09: un negativo dentro de barras sin llaves (se dibujaría con espacio de resta)')
D = lambda s: Fr(s.replace('{,}', '.').replace(',', '.').replace('−', '-'))
def tex(q, dmax=6):
    """número exacto en TeX con coma decimal, sin ceros de relleno"""
    q = Fr(q); e = q*10**dmax
    assert e.denominator == 1, 'no es decimal exacto: %s' % q
    s = '%d' % abs(e.numerator); s = s.rjust(dmax + 1, '0'); s = s[:-dmax] + '.' + s[-dmax:]; s = s.rstrip('0').rstrip('.')
    return ('-' if q < 0 else '') + s.replace('.', '{,}')
par = lambda q: '(' + tex(q) + ')' if Fr(q) < 0 else tex(q)          # entre paréntesis si es negativo
llv = lambda q: '{' + tex(q) + '}' if Fr(q) < 0 else tex(q)          # entre llaves si es negativo (signo pegado)
def va(x):
    """valor absoluto por trozos, como lo define la hoja (no se usa abs() para definirlo)"""
    x = Fr(x); return x if x >= 0 else -x
def dice(*frases):
    for f in frases: ok(f in A, 'la hoja no trae: ' + f)
RJ = [Fr(p, q) for p in range(-12, 13) for q in (1, 2, 3, 4, 5, 10)]   # rejilla de racionales entre −12 y 12

# ───────── 1) molde de la hoja (mismo control que molde() del verificador del lote) ─────────
T9, I9, C9, ESC = 'Límite de la función valor absoluto', 'lim-abs', 'Límites por sustitución directa', ['va-idea', 'va-dist', 'va-vivo']
ok(A.startswith('<!--file:H09_limite_de_la_funcion_valor_absoluto.html-->\n<!--title:%s-->\n<!--id:%s-->\n<!--tab:H09 %s-->\n<article class="sheet" id="%s" data-hoja="L30 H09">' % (T9, I9, T9, I9)), 'H09 encabezado')
ok('<h1>%s</h1>' % T9 in A and '<span class="status">CD-L30-H09 · v002 · Pendiente de APR</span>' in A and 'v001' not in A and '<li>Cursos</li>\n      <li>Cálculo diferencial 1ª parte</li>\n      <li>%s</li>\n      <li><b>%s</b></li>' % (C9, T9) in A, 'H09 título, ruta y pie')
ok(re.findall(r'data-scene="([^"]+)"', A) == ESC and re.findall(r"OA\.scene\('([^']+)'", E) == ESC, 'H09 escenas')
for m in re.finditer(r'<div class="stage"', A): ok(A[:m.start()].rstrip().endswith('</ol>'), 'H09: falta «cómo leerla» justo antes de una animación')
ok(A.count('<p><b>Cómo leerla:</b></p>') == 3 and A.count('<ul class="keys">') == 3, 'H09 cómo leerla y claves')
ok(E.count('hold:3000') == 3 and E.count('dtQue(S,') == 3 and E.count('dtPasos(R.slice(0, k))') == 3 and E.count('oaReg(S, k, N') == 3 and E.count('run:49000') == 2 and E.count('run:42000') == 1, 'H09 hold, franja, lectura acumulada, registro y 7 s por paso')
ok(all(A.count(z) == 1 for z in ('card k1', 'card k2', 'card k3', 'prop p1', 'prop p2', 'prop p3', 'prop p4')) and A.count('<div class="ex">') == 3 and A.count('<summary>Pista</summary>') == 3 and A.count('<summary>Solución paso a paso</summary>') == 3 and 'De la vida cotidiana' in A and '<b>Modelo:</b>' in A and A.count('class="why"') == 2 and 'Aviso de rigor' in A and 'errores frecuentes' in A and all(A.count('prop p%d' % z) == 1 for z in (5, 6, 7, 8)) and A.count('<p class="lede">') == 1 and len(re.search(r'<p class="lede">(.*?)</p>', A, re.S).group(1)) < 900, 'H09 recuadros, ejemplos, ejercicios y avisos')
ok(re.findall(r'<span class="n">(\w)</span>', A) == ['A', 'B', 'C'], 'H09 ejercicios A, B y C')
FR = [x for parx in re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", ''.join(E[m.start():E.index('return {', m.start())] for m in re.finditer(r'var TXT', E))) for x in parx] + re.findall(r"frase\('([^']*)'", E) + re.findall(r"prNota\(S, '([^']*)'", E)
ok(len(FR) >= 40 and all(len(x) <= 50 for x in FR), 'H09 frases del lienzo de 50 caracteres o menos: ' + ', '.join(x for x in FR if len(x) > 50))
ok(not any(re.search(r'[=|<>≤≥]|\bx\b', x) for x in FR), 'H09: una frase del lienzo trae una expresión como texto plano: ' + ', '.join(x for x in FR if re.search(r'[=|<>≤≥]|\bx\b', x)))
QUE = re.findall(r"dtQue\(S, '([^']*)', '([^']*)'\)", E)
ok(len(QUE) == 3 and all(len(a) <= 34 and len(b) <= 50 and not re.search(r'[=|<>]', a + b) for a, b in QUE), 'H09 franjas «Qué muestra»')
ok(not re.search(r'\d\.\d', re.sub(r'<!--.*?-->', '', A)) and '\\sin' not in A and '\\sin' not in E, 'H09 decimales con coma')
ok(A.count('\\(') == A.count('\\)') and A.count('\\[') - A.count('\\\\[') == A.count('\\]'), 'H09 delimitadores TeX balanceados')
ok(not re.search(r'\\\([^)]*?[<>][^)]*?\\\)', A), 'H09: < o > sueltos dentro de TeX (usar \\lt, \\gt)')
ok('\\\\(' not in A and '\\\\|' not in A and '\\\\[' not in A, 'H09: «\\\\» pegado a un paréntesis, a una barra o a un corchete en un bloque alineado')
ok(not re.search(r'\btramos?\b', re.sub(r'por tramos', '', A)) and 'tramo' not in E, 'H09: se dice «trozo» o «trazo», no «tramo»')
ok(A.count('\\begin{aligned}') == 7 and A.count('\\begin{cases}') == 2 and A.count('&&\\text{') >= 20, 'H09 forma: 7 bloques alineados con lo que se hizo a la derecha y dos llaves')

# ───────── 2) todas las igualdades numéricas del texto, recalculadas (dos pasadas independientes) ─────────
r = subprocess.run([sys.executable, str(VTEX), str(PARTES/'09.art.html')], capture_output=True, text=True).stdout
m = re.search(r'encontradas: (\d+) · correctas: (\d+) · FALSAS: (\d+) · sin evaluar: (\d+)', r)
ok(bool(m) and int(m.group(3)) == 0 and int(m.group(4)) == 0 and int(m.group(1)) == int(m.group(2)) >= 150, 'H09 hoja: igualdades numéricas falsas o sin evaluar (verificar_tex): ' + r[:300])
def mates_de(h): return re.findall(r'\\\((.*?)\\\)', h, re.S) + re.findall(r'\\\[(.*?)\\\]', h, re.S)
SINL = lambda w: bool(w.strip()) and not re.search(r'[A-Za-z]', re.sub(r'\\(tfrac|dfrac|frac|cdot|sqrt|big|left|right|,|\s)', '', w))
def cadenas(et, lista, minimo):
    """segunda pasada: cada fila (también la primera columna de los bloques alineados) se parte en lados y los lados
    sin letras de una misma cadena de «=» deben valer lo mismo; los valores absolutos se evalúan"""
    n = 0
    for mt in lista:
        for fila in re.split(r'\\\\(?:\[[^\]]*\])?', mt):
            fila = fila.split('&&')[0].replace('&', '')
            for tz in re.split(r'\\text\{[^}]*\}|;|\\quad|\\qquad|\\ \\ |\\Longrightarrow|\\Rightarrow|\\ne|\\lt|\\gt|\\le|\\ge|:\\ |,\\ ', fila):
                if '\\lim' in tz or '\\to' in tz or '\\rightarrow' in tz or '=' not in tz: continue
                lados = [l for l in tz.split('=') if SINL(l)]
                if len(lados) < 2: continue
                try: v = [vt.evaluar(vt.limpiar(l)) for l in lados]
                except Exception as ex: ok(False, '%s: no se pudo evaluar «%s» (%s)' % (et, tz.strip(), ex)); continue
                n += 1; ok(all(z == v[0] for z in v), '%s: igualdad falsa «%s»' % (et, tz.strip()))
    ok(n >= minimo, '%s: se esperaban al menos %d cadenas numéricas y se hallaron %d' % (et, minimo, n))
    return n
NC = cadenas('H09 hoja (segunda pasada)', mates_de(A), 140)
# cada «nombre(número) = …» de la hoja se compara con la función exacta
def q9(x): x = Fr(x); assert x != 3; return va(x - 3)/(x - 3)           # ejemplo 4
def g9(x): x = Fr(x); assert x != -2; return va(x + 2)/(x + 2)          # ejercicio B
def D9(t): return va(Fr(t) - 21)                                        # ejercicio C: desvío
def s9(t): t = Fr(t); assert t != 21; return va(t - 21)/(t - 21)        # ejercicio C: señal
def c9(x, a=1): x = Fr(x); assert x != a; return va(x - a)/(x - a)      # animación 2
def f9(x): return 2*Fr(x) - 7                                           # demostración, con números
FUN9 = {'q': q9, 'g': g9, 'D': D9, 's': s9, 'f': f9}
NUMTEX = r'-?\d+(?:\{,\}\d+)?'
def valores(et, mates, FUN, minimo):
    n = 0
    for mt in mates:
        for m in re.finditer(r'(?<![A-Za-z\\])([A-Za-z])\((' + NUMTEX + r')\)=', mt):
            nom, arg = m.group(1), D(m.group(2))
            if nom not in FUN: continue
            resto = re.split(r';|\\quad|\\qquad|\\ \\ |\\text|\\to|\\ne|\\\\', mt[m.end():])[0]
            ult = resto.split('=')[-1].strip().rstrip('.,').strip()
            if not re.fullmatch(NUMTEX, ult): continue
            n += 1; ok(FUN[nom](arg) == D(ult), '%s: %s(%s) no es %s' % (et, nom, m.group(2), ult))
    ok(n >= minimo, '%s: se esperaban al menos %d valores de función y se hallaron %d' % (et, minimo, n))
valores('H09 hoja', mates_de(A), FUN9, 6)

# ───────── 3) el valor absoluto y la definición por trozos ─────────
for x in RJ:
    ok(va(x) == abs(x) and va(x) >= 0 and (va(x) == 0) == (x == 0), 'trozos: |x| de la hoja coincide con la distancia al 0')
    ok(va(-x) == va(x), '|−x| = |x| (errores frecuentes y paso 5 de la primera parte)')
    ok(va(x)**2 == x*x and va(x) >= 0, 'raíz de x² es |x|: |x| es el número no negativo cuyo cuadrado es x²')
    ok((x < 0) == (0 - x > 0) and (x >= 0 or va(x) == 0 - x), 'si x es negativo, su distancia al 0 es 0 − x = −x')
ok(va(3) == 3 == va(-3) == -(-3), 'entradilla: |3| = 3 y |−3| = −(−3) = 3'); dice('\\(|3|=3\\)', '\\(|-3|=3\\)', '\\(|-3|=-(-3)=3\\)')
for x, lado in (('-2.1', 1), ('-2.01', 1), ('-1.99', -1), ('-1.9', -1)):   # tabla de la entradilla: cerca de −2
    x = Fr(x); d = va(x) - 2 if lado == 1 else 2 - va(x)
    ok(x < 0 and va(x) == -x and d == va(-2 - x) > 0, 'entradilla, tabla en %s' % x)
    dice('|%s|&=-(%s)=%s&&\\text{distancia a dos: }%s=%s' % (tex(x), tex(x), tex(-x), ('%s-2' % tex(-x)) if lado == 1 else ('2-%s' % tex(-x)), tex(d)))
    dice(('\\(-2-(%s)=%s\\)' % (tex(x), tex(-2 - x))) if lado == 1 else ('\\(%s-(-2)=%s\\)' % (tex(x), tex(x + 2))))
ok(va(-2) == 2, 'entradilla: el límite en −2 es 2 = |−2|'); dice('\\(\\lim_{x\\to -2}|x|=2\\)', '\\[\\lim_{x\\to a}|x|=|a|\\]', '\\[\\lim_{x\\to a}|f(x)|=\\left|\\lim_{x\\to a}f(x)\\right|\\]')
# entradilla: el cociente a cada lado de 3
ok(3 - 3 == 0 and Fr('2.9') - 3 == Fr('-0.1') and va(Fr('-0.1')) == Fr('0.1') and Fr('0.1')/Fr('-0.1') == -1 == q9('2.9') and Fr('3.1') - 3 == Fr('0.1') and va(Fr('0.1')) == Fr('0.1') and Fr('0.1')/Fr('0.1') == 1 == q9('3.1'), 'entradilla: cociente en 2,9 y 3,1')
dice('&2{,}9-3=-0{,}1&&\\text{la resta}', '&|-0{,}1|=-(-0{,}1)=0{,}1&&\\text{el valor absoluto}', '&\\dfrac{0{,}1}{-0{,}1}=-1&&\\text{el cociente}', '&3{,}1-3=0{,}1&&\\text{la resta}', '&|0{,}1|=0{,}1&&\\text{el valor absoluto}', '&\\dfrac{0{,}1}{0{,}1}=1&&\\text{el cociente}', 'el denominador es \\(3-3=0\\)')
# k1: tres valores, la expresión adentro y los tres casos
ok(va(5) == 5 and va(-4) == -(-4) == 4 and va(0) == 0, 'k1: |5|, |−4| y |0|'); dice('\\(|5|=5\\)', '\\(|-4|=-(-4)=4\\)', '\\(|0|=0\\)')
ok(5 - 3 == 2 and va(2) == 2 and 1 - 3 == -2 and va(-2) == 2 and va(5 - 3) == va(1 - 3), 'k1: |x − 3| en 5 y en 1'); dice('\\(5-3=2\\) y \\(|2|=2\\)', '\\(1-3=-2\\) y \\(|-2|=-(-2)=2\\)')
for x in RJ:
    ok((x - 3 >= 0) == (x >= 3) and va(x - 3) == (x - 3 if x >= 3 else -(x - 3)), 'k1: |x − 3| por trozos, con el corte en 3')
    for a in (Fr(3), Fr(-2), Fr(-5), Fr(3, 2), Fr(1, 4), Fr(-7), Fr(9)):
        if a > 0 and 0 < x < 2*a: ok(va(x) == x and 0 < a < 2*a, 'caso 1: entre 0 y 2a vale |x| = x')
        if a < 0 and 2*a < x < 0: ok(va(x) == -x and 2*a < a < 0, 'caso 2: entre 2a y 0 vale |x| = −x')
    if x > 0: ok(va(x) == x, 'caso 3: a la derecha de 0 vale x')
    if x < 0: ok(va(x) == -x, 'caso 3: a la izquierda de 0 vale −x')
ok(2*3 == 6 and 2*(-2) == -4 and -(-2) == 2 == va(-2) and va(3) == 3 and -0 == 0 == va(0), 'k1: los tres casos con números'); dice('\\(2\\cdot 3=6\\)', '\\(2\\cdot(-2)=-4\\)', '\\(\\lim_{x\\to -2}|x|=-(-2)=2\\)', '\\(\\lim_{x\\to 3}|x|=3\\)', '\\lim_{x\\to 0^{-}}|x|&=\\lim_{x\\to 0^{-}}(-x)=-0=0', '\\lim_{x\\to 0^{+}}|x|&=\\lim_{x\\to 0^{+}}x=0', '\\(\\lim_{x\\to 0}|x|=0\\)')
# llegada numérica (no es una demostración): a distancia h del lugar, |x| queda a distancia h o menos de |a|
for a in (Fr(-2), Fr(3), Fr(0), Fr(-5), Fr(3, 2)):
    for k in range(1, 8):
        h = Fr(1, 10**k)
        ok(va(va(a - h) - va(a)) <= h and va(va(a + h) - va(a)) <= h, 'llegada numérica de |x| a |a| en %s' % a)

# v002: la otra mitad del despeje, de dónde sale delta, y la demostración de la raíz de x²
for x in RJ:
    ok((x - 3 < 0) == (x < 3), 'k1 v002: x − 3 < 0 equivale a x < 3')
    ok(va(x) >= 0 and va(x)*va(x) == x*x and (x >= 0 or (-x)*(-x) == x*x) and x*x >= 0, 'raíz de x²: |x| no es negativo y su cuadrado es x² (los dos trozos)')
    for z in RJ[::7]:
        if z >= 0 and z*z == x*x: ok(z == va(x), 'raíz de x²: el único no negativo de la rejilla con cuadrado x² es |x|')
ok(Fr('0.2')/2 == Fr('0.1') and 2*Fr('0.1') == Fr('0.2') and va(4) == 4 and va(-3) == 3 and 4*4 == 16 and 3*3 == 9 == (-3)*(-3) == (-3)**2, 'v002: delta = 0,2 : 2 y números de la raíz')
dice('x-3&\\lt 0&&\\text{lo que se pide}\\\\ x&\\lt 3&&\\text{se suma }3\\text{ a los dos lados}', '\\(\\delta=\\dfrac{0{,}2}{2}=0{,}1\\)', '\\(2\\cdot \\delta=0{,}2\\)', '\\(|4|=4\\) y \\(|-3|=-(-3)=3\\)', '\\(4\\cdot 4=16\\); y \\(3\\cdot 3=9\\), lo mismo que \\((-3)\\cdot(-3)=9\\)', '\\(\\sqrt{(-3)^{2}}=\\sqrt{9}=3\\), y \\(|-3|=3\\)', '\\(|x|\\cdot |x|=(-x)\\cdot(-x)=x\\cdot x=x^{2}\\)', '\\(|x|\\cdot |x|=x\\cdot x=x^{2}\\)',
     'Un <b>polinomio</b> es una suma de términos de la forma', 'se lee «el valor absoluto de \\(p\\) más \\(q\\) es menor o igual que el valor absoluto de \\(p\\) más el valor absoluto de \\(q\\)»', 'Se lee: «el valor absoluto de la resta entre el valor absoluto de \\(u\\) y el valor absoluto de \\(v\\) es menor o igual que el valor absoluto de \\(u\\) menos \\(v\\)»', 'Por el principio local por la izquierda', 'Por el principio local por la derecha', 'tiene una sola raíz cuadrada no negativa')

# ───────── 4) k2: la desigualdad y la propiedad ─────────
for u in RJ[::3]:
    for v in RJ[::5]:
        ok(u == (u - v) + v and va(u) <= va(u - v) + va(v) and va(u) - va(v) <= va(u - v) and va(v) - va(u) <= va(v - u) == va(u - v) and va(va(u) - va(v)) <= va(u - v), 'k2 primera parte en u = %s, v = %s' % (u, v))
        ok(va(u + v) <= va(u) + va(v), 'desigualdad triangular (usada sin demostrar) en la rejilla')
u, v = Fr(-3), Fr(2)
ok(u - v == -5 and -5 + 2 == -3 and va(u) == 3 and va(u - v) == 5 and va(v) == 2 and 5 + 2 == 7 and 3 <= 7 and 3 - 2 == 1 <= 5 and 2 - 3 == -1 and v - u == 5 and va(5) == 5 == va(-5) and -1 <= 5 and va(1) == 1 <= 5, 'k2 primera parte con números')
dice('\\(-3-2=-5\\) y \\(-5+2=-3\\)', '\\(|-3|=3\\), \\(|-5|=5\\) y \\(|2|=2\\); la suma es \\(5+2=7\\), y \\(3\\le 7\\)', '\\(3-2=1\\), y \\(1\\le 5\\)', '\\(2-3=-1\\); \\(2-(-3)=5\\) y \\(|5|=5\\); y \\(-1\\le 5\\)', '\\(|5|=5\\) y \\(|-5|=5\\)', '\\(t=1\\), \\(|1|=1\\), y \\(1\\le 5\\)')
L9 = f9(2); ok(2*2 == 4 and 4 - 7 == -3 == L9, 'k2: L = −3'); dice('\\(L=2\\cdot 2-7=4-7=-3\\)')
for x in RJ + [2 + Fr(p, 1000) for p in range(-99, 100)]:
    ok(va(f9(x) - L9) == va(2*x - 7 + 3) == va(2*x - 4) == va(2*(x - 2)) == 2*va(x - 2) and -7 + 3 == -4, 'k2: |f(x) − L| = 2·|x − 2|')
    if 0 < va(x - 2) < Fr('0.1'): ok(va(f9(x) - L9) < Fr('0.2') and va(va(f9(x)) - va(L9)) <= va(f9(x) - L9) < Fr('0.2'), 'k2: con δ = 0,1 se cumple ε = 0,2 en x = %s' % x)
x = Fr('2.05')
ok(2*Fr('0.1') == Fr('0.2') and va(x - 2) == Fr('0.05') < Fr('0.1') and 2*x == Fr('4.1') and Fr('4.1') - 7 == Fr('-2.9') == f9(x) and va(Fr('-2.9')) == Fr('2.9') and va(-3) == 3 and va(Fr('2.9') - 3) == va(Fr('-0.1')) == Fr('0.1') and va(Fr('-2.9') - (-3)) == va(Fr('0.1')) == Fr('0.1') and Fr('0.1') <= Fr('0.1') < Fr('0.2') and va(L9) == 3, 'k2 segunda parte con números')
dice('\\(2\\cdot |x-2|\\lt 2\\cdot 0{,}1=0{,}2\\)', '\\(|2{,}05-2|=0{,}05\\) y \\(0{,}05\\lt 0{,}1\\)', '\\(2\\cdot 2{,}05=4{,}1\\) y \\(4{,}1-7=-2{,}9\\)', '\\(|-2{,}9|=2{,}9\\) y \\(|-3|=3\\)', '\\(|2{,}9-3|=|-0{,}1|=0{,}1\\)', '\\(|-2{,}9-(-3)|=|0{,}1|=0{,}1\\)', '\\(0{,}1\\le 0{,}1\\)', '\\(0{,}1\\lt 0{,}2\\)', '\\(\\lim_{x\\to 2}|2x-7|=|-3|=3\\)',
     '|f(x)-L|&=|(2x-7)-(-3)|', '&=|2x-7+3|', '&=|2x-4|&&\\text{porque }-7+3=-4', '&=|2\\cdot(x-2)|', '&=2\\cdot |x-2|', '\\(\\big|\\,|u|-|v|\\,\\big|\\le |u-v|\\)', '\\(|p+q|\\le |p|+|q|\\)')

# ───────── 5) k3 y animación 2: el cociente ─────────
for a in RJ[::4]:
    for x in RJ:
        if x == a: continue
        ok((x < a) == (x - a < 0) and (x > a) == (x - a > 0) and c9(x, a) == (-1 if x < a else 1) and va(c9(x, a)) == 1 and (x - a)/(x - a) == 1 and -(x - a)/(x - a) == -1, 'k3: el cociente vale −1 a la izquierda y 1 a la derecha (a = %s, x = %s)' % (a, x))
ok(1 - (-1) == 1 + 1 == 2 and -1 != 1 and va(-1) == 1 == va(1), 'k3: salto y valor absoluto del cociente')
dice('\\(c(x)=\\dfrac{-(x-a)}{x-a}=-1\\)', '\\(c(x)=\\dfrac{x-a}{x-a}=1\\)', '\\(\\lim_{x\\rightarrow a^{-}}c(x)=-1\\)', '\\(\\lim_{x\\rightarrow a^{+}}c(x)=1\\)', '\\(1-(-1)=1+1=2\\)', '\\(|c(x)|=|-1|=1\\)', '\\(|c(x)|=|1|=1\\)', 'definida solo para \\(x\\ne a\\)', '\\(a-a=0\\)', '<b>no existe</b>')

# ───────── 6) ejemplos ─────────
# ejemplo 1
ok(2*(-5) == -10 and -10 < -5 < 0 and -(-5) == 5 == va(-5) and va(Fr('-5.1')) == Fr('5.1') and Fr('5.1') - 5 == Fr('0.1') and va(Fr('-4.9')) == Fr('4.9') and 5 - Fr('4.9') == Fr('0.1') and 2*Fr('1.5') == 3 and 0 < Fr('1.5') < 3 and va(Fr('1.5')) == Fr('1.5') and va(Fr('1.4')) == Fr('1.4') and Fr('1.5') - Fr('1.4') == Fr('0.1') == Fr('1.6') - Fr('1.5') and va(Fr('1.6')) == Fr('1.6'), 'ejemplo 1')
dice('\\(2\\cdot(-5)=-10\\)', '\\(-(-5)=5\\)', '\\(|-5|=-(-5)=5\\)', '\\(|-5{,}1|=-(-5{,}1)=5{,}1\\), a distancia \\(5{,}1-5=0{,}1\\)', '\\(|-4{,}9|=-(-4{,}9)=4{,}9\\), a distancia \\(5-4{,}9=0{,}1\\)', '\\(2\\cdot 1{,}5=3\\)', '\\(|1{,}5|=1{,}5\\)', '\\(|1{,}4|=1{,}4\\), a distancia \\(1{,}5-1{,}4=0{,}1\\)', '\\(|1{,}6|=1{,}6\\), a distancia \\(1{,}6-1{,}5=0{,}1\\)')
# ejemplo 2
u2 = lambda x: 2*Fr(x) - 5
ok(2*1 == 2 and 2 - 5 == -3 == u2(1) and va(-3) == -(-3) == 3 and Fr(5, 2) == Fr('2.5') and 5 - 2 == 3 and 0 < 1 < 2 < Fr('2.5') and 2*Fr('0.9') == Fr('1.8') and Fr('1.8') - 5 == Fr('-3.2') and va(Fr('-3.2')) == Fr('3.2') and Fr('3.2') - 3 == Fr('0.2') and 2*Fr('1.1') == Fr('2.2') and Fr('2.2') - 5 == Fr('-2.8') and va(Fr('-2.8')) == Fr('2.8') and 3 - Fr('2.8') == Fr('0.2'), 'ejemplo 2')
for x in RJ:
    ok((u2(x) < 0) == (2*x < 5) == (x < Fr('2.5')), 'ejemplo 2: 2x − 5 < 0 equivale a x < 2,5')
    if x < Fr('2.5'): ok(va(u2(x)) == -(2*x - 5) == -2*x + 5 == 5 - 2*x, 'ejemplo 2: |2x − 5| = 5 − 2x si x < 2,5')
dice('\\(2\\cdot 1=2\\). Resta: \\(2-5=-3\\)', '\\(|-3|=-(-3)=3\\)', '\\(\\dfrac{5}{2}=2{,}5\\)', '\\(-(2x-5)=-2x+5=5-2x\\)', '\\(5-2=3\\)', '\\(2\\cdot 0{,}9=1{,}8\\); \\(1{,}8-5=-3{,}2\\); \\(|-3{,}2|=3{,}2\\), a distancia \\(3{,}2-3=0{,}2\\)', '\\(2\\cdot 1{,}1=2{,}2\\); \\(2{,}2-5=-2{,}8\\); \\(|-2{,}8|=2{,}8\\), a distancia \\(3-2{,}8=0{,}2\\)')
# ejemplo 3
ok(2**2 == 2*2 == 4 and 4 - 4 == 0 == va(0) and Fr('1.9')**2 == Fr('3.61') and Fr('3.61') - 4 == Fr('-0.39') and va(Fr('-0.39')) == Fr('0.39') and Fr('2.1')**2 == Fr('4.41') and Fr('4.41') - 4 == Fr('0.41') == va(Fr('0.41')) and Fr('1.99')**2 == Fr('3.9601') and Fr('3.9601') - 4 == Fr('-0.0399') and va(Fr('-0.0399')) == Fr('0.0399'), 'ejemplo 3')
dice('\\(2^{2}=2\\cdot 2=4\\). Resta: \\(4-4=0\\)', '\\(\\lim_{x\\to 2}|x^{2}-4|=|0|=0\\)', '\\(1{,}9\\cdot 1{,}9=3{,}61\\); \\(3{,}61-4=-0{,}39\\), negativo; \\(|-0{,}39|=-(-0{,}39)=0{,}39\\)', '\\(2{,}1\\cdot 2{,}1=4{,}41\\); \\(4{,}41-4=0{,}41\\), positivo; \\(|0{,}41|=0{,}41\\)', '\\(1{,}99\\cdot 1{,}99=3{,}9601\\); \\(3{,}9601-4=-0{,}0399\\); \\(|-0{,}0399|=0{,}0399\\)')
for k in range(1, 7):
    h = Fr(1, 10**k); ok(va((2 - h)**2 - 4) < 5*h and va((2 + h)**2 - 4) < 5*h and (2 - h)**2 - 4 < 0 < (2 + h)**2 - 4, 'ejemplo 3: llegada numérica a 0 y signos a cada lado')
# ejemplo 4
for x in RJ:
    if x != 3: ok(q9(x) == (-1 if x < 3 else 1) and (x < 3) == (x - 3 < 0), 'ejemplo 4: q vale −1 a la izquierda de 3 y 1 a la derecha')
ok(Fr('2.99') - 3 == Fr('-0.01') and va(Fr('-0.01')) == Fr('0.01') and Fr('0.01')/Fr('-0.01') == -1 == q9('2.99') and Fr('3.01') - 3 == Fr('0.01') == va(Fr('0.01')) and Fr('0.01')/Fr('0.01') == 1 == q9('3.01') and 5 - 3 == 2 == va(2) and Fr(2, 2) == 1 == q9(5) and 1 - 3 == -2 and va(-2) == 2 and Fr(2, -2) == -1 == q9(1), 'ejemplo 4 con números')
dice('\\(2{,}99-3=-0{,}01\\)', '\\(|-0{,}01|=0{,}01\\)', '\\(\\dfrac{0{,}01}{-0{,}01}=-1\\)', '\\(3{,}01-3=0{,}01\\); \\(|0{,}01|=0{,}01\\); \\(\\dfrac{0{,}01}{0{,}01}=1\\)', '\\(5-3=2\\)', '\\(|5-3|=|2|=2\\). Cociente: \\(\\dfrac{2}{2}=1\\)', '\\(1-3=-2\\)', '\\(|1-3|=|-2|=2\\). Cociente: \\(\\dfrac{2}{-2}=-1\\)', '\\(\\lim_{x\\rightarrow 3^{-}}q(x)=-1\\)', '\\(\\lim_{x\\rightarrow 3^{+}}q(x)=1\\)', '\\(\\lim_{x\\to 5}q(x)=1\\)', '\\(\\lim_{x\\to 1}q(x)=-1\\)')
# errores frecuentes
ok(va(-(-4)) == va(4) == 4 and 4 != -4 and (-3)**2 == 9 and 3*3 == 9 and 3 >= 0 and 3 != -3, 'errores frecuentes con números'); dice('\\(|-(-4)|=|4|=4\\), y \\(4\\ne -4\\)', '\\((-3)^{2}=9\\) y \\(\\sqrt{9}=3\\)', '\\(|-x|=|x|\\)', '\\(\\sqrt{x^{2}}=|x|\\)')

# ───────── 7) ejercicios ─────────
uA = lambda x: 3*Fr(x) - 10
ok(va(-7) == -(-7) == 7 and 3*2 == 6 and 6 - 10 == -4 == uA(2) and va(-4) == -(-4) == 4 and 4 - 4 == 0 == va(0) and 3*Fr('1.9') == Fr('5.7') and Fr('5.7') - 10 == Fr('-4.3') and va(Fr('-4.3')) == Fr('4.3') and Fr('4.3') - 4 == Fr('0.3') and 3*Fr('2.1') == Fr('6.3') and Fr('6.3') - 10 == Fr('-3.7') and va(Fr('-3.7')) == Fr('3.7') and 4 - Fr('3.7') == Fr('0.3'), 'ejercicio A')
dice('\\(|-7|=-(-7)=7\\)', '\\(3\\cdot 2=6\\). Resta: \\(6-10=-4\\)', '\\(\\lim_{x\\to 2}|3x-10|=|-4|=-(-4)=4\\)', '\\(\\lim_{x\\to 4}|x-4|=|0|=0\\)', '\\(3\\cdot 1{,}9=5{,}7\\); \\(5{,}7-10=-4{,}3\\); \\(|-4{,}3|=4{,}3\\), a distancia \\(4{,}3-4=0{,}3\\)', '\\(3\\cdot 2{,}1=6{,}3\\); \\(6{,}3-10=-3{,}7\\); \\(|-3{,}7|=3{,}7\\), a distancia \\(4-3{,}7=0{,}3\\)')
for x in RJ:
    if x != -2: ok(g9(x) == (-1 if x < -2 else 1) and (x < -2) == (x + 2 < 0) and va(g9(x)) == 1 and x + 2 == x - (-2), 'ejercicio B: g vale −1 a la izquierda de −2 y 1 a la derecha; |g| = 1')
ok(Fr('-2.1') + 2 == Fr('-0.1') and va(Fr('-0.1')) == Fr('0.1') and g9('-2.1') == -1 and Fr('-1.9') + 2 == Fr('0.1') and g9('-1.9') == 1 and 1 + 2 == 3 == va(3) and Fr(3, 3) == 1 == g9(1) and -5 + 2 == -3 and va(-3) == 3 and Fr(3, -3) == -1 == g9(-5), 'ejercicio B con números')
dice('\\(-2{,}1+2=-0{,}1\\), \\(|-0{,}1|=0{,}1\\) y \\(\\dfrac{0{,}1}{-0{,}1}=-1\\)', '\\(-1{,}9+2=0{,}1\\), \\(|0{,}1|=0{,}1\\) y \\(\\dfrac{0{,}1}{0{,}1}=1\\)', '\\(1+2=3\\)', '\\(|1+2|=|3|=3\\). Cociente: \\(\\dfrac{3}{3}=1\\)', '\\(-5+2=-3\\)', '\\(|-5+2|=|-3|=3\\). Cociente: \\(\\dfrac{3}{-3}=-1\\)', '\\(\\lim_{x\\rightarrow -2^{-}}g(x)=-1\\)', '\\(\\lim_{x\\rightarrow -2^{+}}g(x)=1\\)', '\\(\\lim_{x\\to -2}|g(x)|=1\\)', '\\(|g(x)|=|-1|=1\\)')
ok(Fr('19.5') - 21 == Fr('-1.5') and D9('19.5') == Fr('1.5') and 23 - 21 == 2 == D9(23) and 21 - 21 == 0 == D9(21) and Fr('20.9') - 21 == Fr('-0.1') and D9('20.9') == Fr('0.1') == D9('21.1') and Fr('21.1') - 21 == Fr('0.1') and 18 - 21 == -3 and D9(18) == 3 and s9('20.9') == Fr('0.1')/Fr('-0.1') == -1 and s9('21.1') == Fr('0.1')/Fr('0.1') == 1, 'ejercicio C con números')
for t in [21 + z for z in RJ if z != 0]: ok(s9(t) == (-1 if t < 21 else 1) and (t < 21) == (t - 21 < 0) and D9(t) == (t - 21 if t > 21 else 21 - t), 'ejercicio C: señal y desvío a cada lado de 21')
dice('\\(19{,}5-21=-1{,}5\\), negativa; \\(|-1{,}5|=-(-1{,}5)=1{,}5\\)', '\\(D(19{,}5)=1{,}5\\)', '\\(23-21=2\\), positiva; \\(|2|=2\\)', '\\(D(23)=2\\)', '\\(21-21=0\\)', '\\(\\lim_{T\\to 21}D(T)=|0|=0\\)', '\\(20{,}9-21=-0{,}1\\) y \\(|-0{,}1|=0{,}1\\), así que \\(D(20{,}9)=0{,}1\\)', '\\(21{,}1-21=0{,}1\\) y \\(|0{,}1|=0{,}1\\), así que \\(D(21{,}1)=0{,}1\\)', '\\(18-21=-3\\)', '\\(\\lim_{T\\to 18}D(T)=|-3|=-(-3)=3\\)', '\\(s(20{,}9)=\\dfrac{0{,}1}{-0{,}1}=-1\\)', '\\(s(21{,}1)=\\dfrac{0{,}1}{0{,}1}=1\\)', '\\(s(T)=\\dfrac{-(T-21)}{T-21}=-1\\)', '\\(s(T)=\\dfrac{T-21}{T-21}=1\\)')

# ───────── 8) las dos escenas, con su código real, en todas las posiciones de los deslizadores ─────────
SEP = '\\\\&\\qquad '
def lect_idea():
    """lo que debe decir la lectura de va-idea, paso por paso, armado aquí con Fraction"""
    a1, a2 = Fr(-2), Fr(3); R = []
    R.append(['|x|=x\\text{ si }x\\ge 0\\text{ (trozo derecho: recta }y=x)', '|x|=-x\\text{ si }x\\lt 0\\text{ (trozo izquierdo: recta }y=-x)', '\\text{vértice: }|0|=%s\\text{, punto }(0,\\ 0)' % tex(va(0)), '\\text{pregunta: ¿límite de }|x|\\text{ en }%s,\\ %s\\text{ y }0\\text{?}' % (llv(a1), tex(a2))])
    R.append(['%s\\lt 0\\text{: se usa }|x|=-x' % llv(a1), '\\text{se reemplaza }x\\text{ por }%s:\\ |%s|=-(%s)=%s' % (llv(a1), llv(a1), tex(a1), tex(va(a1))), '\\text{largo del trazo del }0\\text{ al }%s:\\ 0-(%s)=%s' % (llv(a1), tex(a1), tex(0 - a1)), '\\text{punto de la gráfica: }(%s,\\ %s)' % (llv(a1), tex(va(a1)))])
    xi, xd = a1 - Fr('0.1'), a1 + Fr('0.1')
    R.append(['\\text{cerca de }%s\\text{ todo }x\\text{ es negativo: }|x|=-x' % llv(a1), '|%s|=-(%s)=%s' % (tex(xi), tex(xi), tex(va(xi))), '\\text{distancia a }%s:\\ %s-%s=%s' % (tex(va(a1)), tex(va(xi)), tex(va(a1)), tex(va(xi) - va(a1))), '|%s|=-(%s)=%s' % (tex(xd), tex(xd), tex(va(xd))), '\\text{distancia a }%s:\\ %s-%s=%s' % (tex(va(a1)), tex(va(a1)), tex(va(xd)), tex(va(a1) - va(xd))), '\\lim_{x\\to -2}|x|=\\lim_{x\\to -2}(-x)', '\\text{se reemplaza }x\\text{ por }%s\\text{ (polinomio):}' % llv(a1), '\\lim_{x\\to -2}(-x)=-(%s)=%s' % (tex(a1), tex(-a1))])
    xi, xd = a2 - Fr('0.1'), a2 + Fr('0.1')
    R.append(['%s\\gt 0\\text{: se usa }|x|=x\\text{; entonces }|%s|=%s' % (tex(a2), tex(a2), tex(va(a2))), '\\text{largo del trazo del }0\\text{ al }%s:\\ %s-0=%s' % (tex(a2), tex(a2), tex(a2 - 0)), '\\text{cerca de }%s\\text{ todo }x\\text{ es positivo: }|x|=x' % tex(a2), '|%s|=%s' % (tex(xi), tex(va(xi))), '\\text{distancia a }%s:\\ %s-%s=%s' % (tex(a2), tex(a2), tex(va(xi)), tex(a2 - va(xi))), '|%s|=%s' % (tex(xd), tex(va(xd))), '\\text{distancia a }%s:\\ %s-%s=%s' % (tex(a2), tex(va(xd)), tex(a2), tex(va(xd) - a2)), '\\lim_{x\\to 3}|x|=\\lim_{x\\to 3}x=%s' % tex(a2)])
    z1, z2 = Fr('-0.1'), Fr('-0.01')
    R.append(['\\text{en }0\\text{ cambia la fórmula: se separan los lados}', '\\text{por la izquierda, }x\\lt 0\\text{: se usa }|x|=-x', '|%s|=-(%s)=%s' % (tex(z1), tex(z1), tex(va(z1))), '|%s|=-(%s)=%s' % (tex(z2), tex(z2), tex(va(z2))), '\\lim_{x\\to 0^{-}}|x|=\\lim_{x\\to 0^{-}}(-x)', '\\text{se reemplaza }x\\text{ por }0\\text{ (polinomio): }{-0}=0'])
    R.append(['\\text{por la derecha, }x\\gt 0\\text{: se usa }|x|=x', '|%s|=%s' % (tex(-z1), tex(va(-z1))), '|%s|=%s' % (tex(-z2), tex(va(-z2))), '\\lim_{x\\to 0^{+}}|x|=\\lim_{x\\to 0^{+}}x', '\\text{se reemplaza }x\\text{ por }0\\text{ (polinomio): }0'])
    R.append(['\\text{lateral izquierdo: }0\\text{; lateral derecho: }0', '\\text{laterales: }0\\text{ y }0\\text{, iguales}', '\\text{criterio de los laterales: }\\lim_{x\\to 0}|x|=0', '|0|=0\\text{: también aquí el límite es }|a|', '\\text{en }%s:\\ %s=|%s|;\\ \\ \\text{en }%s:\\ %s=|%s|;\\ \\ \\text{en }0:\\ %s=|0|' % (llv(a1), tex(va(a1)), llv(a1), tex(a2), tex(va(a2)), tex(a2), tex(va(0))), '\\text{en los tres lugares: }\\lim_{x\\to a}|x|=|a|'])
    return R
def lect_dist():
    """lo que debe decir la lectura de va-dist (u = −3, v = 2), armado aquí con Fraction"""
    u, v = Fr(-3), Fr(2); t = va(u) - va(v); R = []
    ok(va(u) == 3 == 0 - u and va(v) == 2 == v - 0 and u - v == -5 and va(u - v) == 5 == v - u and t == 1 and va(t) == 1 == va(u) - v and va(t) <= va(u - v), 'va-dist: las cuatro distancias y la comparación')
    R.append(['\\text{datos: }u=%s\\text{ y }v=%s' % (tex(u), tex(v)), '\\text{pregunta: ¿}\\big|\\,|u|-|v|\\,\\big|\\le |u-v|\\text{?}'])
    R.append(['%s\\lt 0\\text{: se le cambia el signo}' % llv(u), '|u|=|%s|=-(%s)=%s' % (tex(u), tex(u), tex(va(u))), '\\text{largo del trazo burdeo, del }0\\text{ al }%s:\\ 0-(%s)=%s' % (llv(u), tex(u), tex(0 - u))])
    R.append(['%s\\gt 0\\text{: se deja igual}' % tex(v), '|v|=|%s|=%s' % (tex(v), tex(va(v))), '\\text{largo del trazo verde, del }0\\text{ al }%s:\\ %s-0=%s' % (tex(v), tex(v), tex(v - 0))])
    R.append(['\\text{resta de los números: }u-v=%s-%s=%s' % (tex(u), tex(v), tex(u - v)), '|u-v|=|%s|=-(%s)=%s' % (tex(u - v), tex(u - v), tex(va(u - v))), '\\text{largo del trazo azul, de }%s\\text{ a }%s:\\ %s-(%s)=%s' % (llv(u), tex(v), tex(v), tex(u), tex(v - u))])
    R.append(['\\text{resta de los largos: }|u|-|v|=%s-%s=%s' % (tex(va(u)), tex(va(v)), tex(t)), '\\big|\\,|u|-|v|\\,\\big|=|%s|=%s' % (tex(t), tex(va(t))), '\\text{largo del trazo naranjo, de }%s\\text{ a }%s:\\ %s-%s=%s' % (tex(va(v)), tex(va(u)), tex(va(u)), tex(va(v)), tex(va(u) - va(v)))])
    R.append(['\\text{comparación: }%s\\le %s' % (tex(va(t)), tex(va(u - v))), '\\big|\\,|u|-|v|\\,\\big|\\le |u-v|\\text{ con }u=%s\\text{ y }v=%s' % (tex(u), tex(v)), '\\text{entre los números hay }%s\\text{; entre sus valores absolutos, }%s' % (tex(va(u - v)), tex(va(t)))])
    return R
def lect_vivo(a):
    """lo que debe decir la lectura de va-vivo para el lugar a, armado aquí con Fraction"""
    a = Fr(a); dt = Fr('1.2'); xi, xd, xn, xm = a - dt, a + dt, a - Fr('0.1'), a + Fr('0.1'); XA = 'x-' + par(a); R = []
    ok(xi - a == -dt < 0 and va(xi - a) == -(-dt) == dt and c9(xi, a) == dt/(-dt) == -1 and xn - a == Fr('-0.1') and va(xn - a) == Fr('0.1') and c9(xn, a) == Fr('0.1')/Fr('-0.1') == -1, 'va-vivo, lado izquierdo, a = %s' % a)
    ok(xd - a == dt > 0 and va(xd - a) == dt and c9(xd, a) == dt/dt == 1 and xm - a == Fr('0.1') == va(xm - a) and c9(xm, a) == 1 and a - a == 0 and (xi - a)/(xi - a) == 1 == (xd - a)/(xd - a) and 1 - (-1) == 2, 'va-vivo, lado derecho y salto, a = %s' % a)
    R.append(['\\text{dato: }a=%s' % tex(a), 'c(x)=\\dfrac{|x-a|}{x-a}=\\dfrac{|%s|}{%s}\\text{ si }x\\ne %s' % (XA, XA, tex(a)), '\\text{en }x=%s\\text{ la resta es }%s-%s=%s' % (tex(a), tex(a), par(a), tex(a - a)), '\\text{no se divide por }0\\text{: ahí }c\\text{ no tiene valor}', '\\text{pregunta: ¿tiene límite }c\\text{ en }%s\\text{?}' % llv(a)])
    R.append(['\\text{a la izquierda, a distancia }%s:\\ x=%s' % (tex(dt), tex(xi)), '\\text{resta: }x-a=%s-%s=%s' % (tex(xi), par(a), tex(xi - a)), '%s\\lt 0\\text{: se le cambia el signo}' % llv(xi - a), '|%s|=-(%s)=%s' % (llv(xi - a), tex(xi - a), tex(va(xi - a))), 'c(%s)=\\dfrac{|%s|}{%s}=\\dfrac{%s}{%s}=%s' % (tex(xi), tex(xi - a), tex(xi - a), tex(va(xi - a)), tex(xi - a), tex(c9(xi, a))), '\\text{más cerca: }x=%s' % tex(xn), '\\text{resta: }%s-%s=%s' % (llv(xn), par(a), tex(xn - a)), '|%s|=-(%s)=%s' % (llv(xn - a), tex(xn - a), tex(va(xn - a))), 'c(%s)=\\dfrac{%s}{%s}=%s' % (tex(xn), tex(va(xn - a)), tex(xn - a), tex(c9(xn, a)))])
    R.append(['\\text{para todo }x\\lt %s\\text{ se resta }%s\\text{ a los dos lados:}' % (tex(a), par(a)), XA + '\\lt 0\\text{: la resta es negativa}', '|%s|=-(%s)' % (XA, XA), 'c(x)=\\dfrac{-(%s)}{%s}=-1' % (XA, XA), '\\text{trozo izquierdo: recta }y=-1', '\\text{límite de la constante }{-1}\\text{: lateral izquierdo }{-1}'])
    R.append(['\\text{a la derecha, a distancia }%s:\\ x=%s' % (tex(dt), tex(xd)), '\\text{resta: }x-a=%s-%s=%s' % (tex(xd), par(a), tex(xd - a)), '%s\\gt 0\\text{: se deja igual}' % tex(xd - a), '|%s|=%s' % (tex(xd - a), tex(va(xd - a))), 'c(%s)=\\dfrac{|%s|}{%s}=\\dfrac{%s}{%s}=%s' % (tex(xd), tex(xd - a), tex(xd - a), tex(va(xd - a)), tex(xd - a), tex(c9(xd, a))), '\\text{más cerca: }x=%s' % tex(xm), '\\text{resta: }%s-%s=%s' % (llv(xm), par(a), tex(xm - a)), '|%s|=%s' % (tex(xm - a), tex(va(xm - a))), 'c(%s)=\\dfrac{%s}{%s}=%s' % (tex(xm), tex(va(xm - a)), tex(xm - a), tex(c9(xm, a)))])
    R.append(['\\text{para todo }x\\gt %s\\text{ se resta }%s\\text{ a los dos lados:}' % (tex(a), par(a)), XA + '\\gt 0\\text{: la resta es positiva}', '|%s|=%s' % (XA, XA), 'c(x)=\\dfrac{%s}{%s}=1' % (XA, XA), '\\text{trozo derecho: recta }y=1', '\\text{límite de la constante }1\\text{: lateral derecho }1'])
    R.append(['\\text{lateral izquierdo: }{-1}\\text{; lateral derecho: }1', '{-1}\\ne 1\\text{: laterales distintos}', '\\text{tamaño del salto: }1-(-1)=1+1=%s' % tex(Fr(1) - (-1)), '\\text{criterio de los laterales:}', '\\text{el límite de }c\\text{ en }%s\\text{ no existe}' % llv(a)])
    R.append(['\\text{sin valor absoluto: }s(x)=\\dfrac{%s}{%s}\\text{ si }x\\ne %s' % (XA, XA, tex(a)), 's(%s)=\\dfrac{%s}{%s}=%s' % (tex(xi), tex(xi - a), tex(xi - a), tex((xi - a)/(xi - a))), 's(%s)=\\dfrac{%s}{%s}=%s' % (tex(xd), tex(xd - a), tex(xd - a), tex((xd - a)/(xd - a))), '\\text{a los dos lados vale }1\\text{: su límite es }1', '\\text{con valor absoluto no hay límite:}', '\\text{el valor absoluto cambió el resultado}'])
    return R
NODO = r"""
const fs = require('fs'), p = process.argv[process.argv.length - 1];
global.OA = { scenes:{}, scene:function(n, d){ OA.scenes[n] = d; }, num:function(v, d){ var s = v.toFixed(d); if (Number(s) === 0) s = (0).toFixed(d); return s.replace('.', '{,}'); } };
(0, eval)(['_txt.js', '_det.js', '_lim.js', '_prop.js', '09.scene.js'].map(function(a){ return fs.readFileSync(p + '/' + a, 'utf8'); }).join('\n'));
var out = {};
Object.keys(OA.scenes).forEach(function(n){ var S = OA.scenes[n], N = S.sliders[0].max, k, L = {}, C = [], v, pos = [null], s2 = S.sliders[1], a;
  if (s2){ pos = []; for (a = s2.min; a <= s2.max + 1e-9; a += s2.step) pos.push(a); }
  pos.forEach(function(a){ var l = []; for (k = 1; k <= N; k++){ v = {paso: k}; if (a !== null) v[s2.id] = a; l.push(S.readout(v)[0][1]); } L[a === null ? 'x' : String(a)] = l; });
  for (k = 1; k <= N; k++) C.push(S.caption({paso: k}));
  var sindato = []; for (k = 1; k <= N; k++) sindato.push(S.readout({paso: k})[0][1]);
  v = {}; S.anim.apply(0.999, v); var v0 = {}; S.anim.apply(0, v0);
  out[n] = {n: N, sl: S.sliders, hold: S.anim.hold, run: S.anim.run, lect: L, sindato: sindato, cap: C, fin: v.paso, ini: v0.paso, lab: S.labels, asp: S.aspect, w: S.world, leg: S.legend, aria: S.aria}; });
console.log(JSON.stringify(out));
"""
SIN_NODO = shutil.which('node') is None
NL = 0
if not SIN_NODO:
    R2 = json.loads(subprocess.run(['node', '-e', NODO, str(PARTES)], capture_output=True, text=True, check=True).stdout)
    ok(sorted(R2) == sorted(ESC), 'escenas definidas: %s' % sorted(R2))
    POS = ['-1.5', '-1', '-0.5', '0', '0.5', '1', '1.5']
    ESPER = {'va-idea': {'x': lect_idea()}, 'va-dist': {'x': lect_dist()}, 'va-vivo': {a: lect_vivo(Fr(a)) for a in POS}}
    for esc in ESC:
        S9 = R2[esc]; et = 'escena ' + esc; n = 6 if esc == 'va-dist' else 7; S9['lect'] = {kk: [NRM(z) for z in vv] for kk, vv in S9['lect'].items()}; S9['lab'] = [[l[0], NRM(l[1]), l[2], l[3]] for l in S9['lab']]
        ok((S9['n'], S9['sl'][0]['id'], S9['sl'][0]['min'], S9['sl'][0]['step'], S9['hold'], S9['run'], S9['fin'], S9['ini']) == (n, 'paso', 1, 1, 3000, 7000*n, n, 1), et + ': deslizador «paso», 7 s por paso, hold 3000, parte en el paso 1 y termina en el último')
        ok(abs(S9['asp'] - (S9['w']['y1'] - S9['w']['y0'])/(S9['w']['x1'] - S9['w']['x0'])) < 1e-9, et + ': aspect = alto/ancho del mundo')
        ids = [l[0] for l in S9['lab']]; ok(all('R%d' % (i + 1) in ids for i in range(n)) and 'R%d' % (n + 1) not in ids and 'Q' in ids and 'F' in ids and len(ids) == len(set(ids)), et + ': registro R1…RN, pregunta y respuesta')
        ok(all(len(l) == 4 and l[1] and l[2] for l in S9['lab']) and not any('.' in re.sub(r'\\[a-zA-Z]+', '', l[1]) or re.search(r'\d\.\d', l[2]) for l in S9['lab']), et + ': etiquetas con TeX y respaldo, decimales con coma')
        ok(sorted(S9['lect']) == sorted(ESPER[esc]), et + ': posiciones del deslizador evaluadas: %s' % sorted(S9['lect']))
        for pos, esp in ESPER[esc].items():
            lect = S9['lect'].get(pos, [''] * n); todas = []
            for k in range(n):
                t = lect[k]; ok(t.startswith('\\begin{aligned}') and t.endswith('\\end{aligned}'), et + ' lectura: bloque aligned')
                L = t[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]'); ok(len(L) == k + 1, et + ': la lectura del paso %d no es acumulada (posición %s)' % (k + 1, pos))
                if k: ok(t[:-len('\\end{aligned}')].startswith(lect[k - 1][:-len('\\end{aligned}')]), et + ': el paso %d borra algo del anterior' % (k + 1))
                lin = [re.sub(r'^&\\textbf\{\d+\.\}\\ \\ ', '', z) for z in L[-1].split(SEP)] if L else []
                ok(L[-1].startswith('&\\textbf{%d.}\\ \\ ' % (k + 1)) and lin == [NRM(z) for z in esp[k]], '%s, posición %s, paso %d: la lectura no es la esperada.\n   escena:   %s\n   esperada: %s' % (et, pos, k + 1, lin, esp[k]))
                NL += len(lin)
                if k == n - 1: todas = [re.sub(r'^&\\textbf\{\d+\.\}\\ \\ ', '', z) for l in L for z in l.split(SEP)]
            largo = lambda z: len(re.sub(r'\\[a-zA-Z]+|[{}&^_ ]', '', z))
            ok(all(largo(z) <= 60 for z in todas), et + ' línea larga: ' + ' | '.join(z for z in todas if largo(z) > 60))
            cadenas('%s, lectura en la posición %s' % (et, pos), todas, 8)
            if esc == 'va-vivo': valores('%s, posición %s' % (et, pos), todas, {'c': lambda x, a=Fr(pos): c9(x, a), 's': lambda x: Fr(1)}, 6)
        ok(all(S9['cap'][k].startswith('Paso %d. ' % (k + 1)) for k in range(n)), et + ': pie de cada paso')
        cadenas(et + ', etiquetas', [l[1] for l in S9['lab']], 0 if esc == 'va-vivo' else 3)
    # sin dato del segundo deslizador, la lectura de va-vivo es la de a = 1 (así la evalúa el verificador del lote)
    ok([NRM(z) for z in R2['va-vivo']['sindato']] == R2['va-vivo']['lect']['1'] and R2['va-vivo']['sl'][1] == {'id': 'a', 'tex': 'a', 'min': -1.5, 'max': 1.5, 'step': 0.5, 'value': 1}, 'va-vivo: deslizador a de −1,5 a 1,5, de 0,5 en 0,5, parte en 1')
    # etiquetas: lo que cada una afirma, recalculado
    LB = {esc: {l[0]: l[1] for l in R2[esc]['lab']} for esc in ESC}; I, V, W = LB['va-idea'], LB['va-vivo'], LB['va-dist']
    ok(W['PU'] == 'u=-3' and W['PV'] == 'v=2' and W['DU'] == '|u|=|-3|=%s' % tex(va(-3)) and W['DV'] == '|v|=|2|=%s' % tex(va(2)) and W['DW'] == '|u-v|=|-3-2|=|-5|=%s' % tex(va(-3 - 2)) and W['DF'] == '\\big|\\,|u|-|v|\\,\\big|=|3-2|=%s' % tex(va(va(-3) - va(2))) and W['F'].endswith('1\\le 5') and W['R2'] == '|u|=|-3|=-(-3)=3' and W['R5'].endswith('=|3-2|=|1|=1') and W['R6'].startswith('1\\le 5') and 'var N = 6' in E and 'UU = -3, VV = 2' in E and 'cota(0, UU, 0.95' in E and 'cota(0, VV, 0.95' in E and 'cota(UU, VV, 2.25' in E and 'cota(VV, -UU, -1.05' in E, 'va-dist: rótulos, registro y trazos dibujados con los mismos números')
    ok(I['P1'] == '({-2},\\ %s)' % tex(va(-2)) and I['P2'] == '(3,\\ %s)' % tex(va(3)) and I['V0'] == '(0,\\ %s)' % tex(va(0)) and I['D1'] == '\\text{largo }|-2|=%s' % tex(va(-2)) and I['D2'] == '\\text{largo }|3|=%s' % tex(va(3)), 'va-idea: coordenadas de los puntos y largos de los trazos')
    ok(I['L1'] == '\\lim_{x\\to -2}|x|=-(-2)=%s' % tex(va(-2)) and I['L2'] == '\\lim_{x\\to 3}|x|=%s' % tex(va(3)) and I['L3'] == '\\lim_{x\\to 0^{-}}|x|=-0=0' and I['L4'] == '\\lim_{x\\to 0^{+}}|x|=0' and I['LG'] == '\\lim_{x\\to a}|x|=|a|' and I['CI'] == 'y=-x\\text{ si }x\\lt 0' and I['CD'] == 'y=x\\text{ si }x\\ge 0' and I['F'] == '\\Longrightarrow\\ 2,\\ 3\\text{ y }0', 'va-idea: límites, fórmulas de los trozos y respuesta')
    ok(I['R1'] == '|x|=x\\text{ si }x\\ge 0;\\ \\ |x|=-x\\text{ si }x\\lt 0' and I['R2'].startswith('|-2|=-(-2)=2') and I['R3'] == '\\lim_{x\\to -2}|x|=\\lim_{x\\to -2}(-x)=-(-2)=2' and I['R4'] == '|3|=3;\\ \\ \\lim_{x\\to 3}|x|=\\lim_{x\\to 3}x=3' and I['R5'] == '\\lim_{x\\to 0^{-}}|x|=\\lim_{x\\to 0^{-}}(-x)=-0=0' and I['R6'] == '\\lim_{x\\to 0^{+}}|x|=\\lim_{x\\to 0^{+}}x=0' and I['R7'] == '\\lim_{x\\to 0}|x|=0=|0|;\\ \\ \\lim_{x\\to a}|x|=|a|', 'va-idea: registro')
    for i, a in enumerate(Fr(z) for z in POS):
        ok(V['A%d' % i] == 'a=' + tex(a) and V['PI%d' % i] == '(%s,\\ {%s})' % (llv(a - Fr('1.2')), tex(c9(a - Fr('1.2'), a))) and V['PD%d' % i] == '(%s,\\ %s)' % (llv(a + Fr('1.2')), tex(c9(a + Fr('1.2'), a))) and a - Fr('1.2') != 0 != a + Fr('1.2') and Fr('-3.9') < a - Fr('1.2') and a + Fr('1.2') < Fr('4.5'), 'va-vivo: rótulos del lugar y de los dos puntos para a = %s (dentro de la ventana y fuera del eje y)' % a)
    ok(V['DI'] == V['DD'] == '|x-a|=' + tex(Fr('1.2')) and V['SL'] == '\\text{salto: }%s' % tex(Fr(1) - (-1)) and V['LI'] == '\\lim_{x\\to a^{-}}c(x)=-1' and V['LD'] == '\\lim_{x\\to a^{+}}c(x)=1' and V['CI'] == 'y=-1\\text{ si }x\\lt a' and V['CD'] == 'y=1\\text{ si }x\\gt a' and V['F'] == '\\Longrightarrow\\ \\text{no}' and V['R3'].endswith('\\lim_{x\\to a^{-}}c(x)=-1') and V['R5'].endswith('\\lim_{x\\to a^{+}}c(x)=1') and 'no existe' in V['R6'], 'va-vivo: distancia, salto, laterales y respuesta')
    # el dibujo usa los mismos números: constantes de las escenas
    ok('var A1 = -2, A2 = 3;' in E and 'DT = 1.2' in E and "function f(x){ return x < 0 ? -x : x; }" in E and 'lmPunto(S, M, A - DT, -1, C.sec, false, 3)' in E and 'lmPunto(S, M, A + DT, 1, C.alt, false, 3)' in E and 'lmPunto(S, M, A, -1, C.sec, true, 3.6)' in E and 'lmPunto(S, M, A, 1, C.alt, true, 3.6)' in E and 'lmSeg(S, M, -3.9, -1, -3.9 + (A + 3.9)*a, -1, C.sec, 2, 0)' in E and 'lmSeg(S, M, A, 1, A + (4.5 - A)*a, 1, C.alt, 2, 0)' in E and 'lmFlecha(S, M, A, 0, A, 0.91*a, C.tan, 1.6, 0, 0); lmFlecha(S, M, A, 0, A, -0.91*a, C.tan, 1.6, 0, 0);' in E and 'U = 5.95/8.4' in E and 'lmMarco(-0.85, 3.4, 5.95, 3.9*U, -3.9, 4.5, -1.95, 1.95)' in E and abs(5.95/8.4 - 3.9*(5.95/8.4)/3.9) < 1e-12, 'escenas: puntos llenos, círculos vacíos, trozos y cota del salto (de −1 a 1, sobre la vertical) donde dicen los rótulos; misma escala en los dos ejes de va-vivo')

print('%d comprobaciones (%d cadenas numéricas de la hoja en la segunda pasada; %d líneas de lectura comparadas una a una)%s' % (N[0], NC, NL, '; SIN node: las lecturas de las escenas no se evaluaron con su código' if SIN_NODO else '; lecturas de las tres escenas evaluadas con su código real en todas las posiciones'))
print('No comprobado por código: que cada límite valga «para todo épsilon» (solo rejilla y llegadas numéricas), los argumentos con letras de las demostraciones, la posición de los rótulos en el lienzo (se miró en capturas) y la redacción.')
print('Lote 30 H09: sin errores' if not err else 'ERRORES (%d):\n- ' % len(set(err)) + '\n- '.join(sorted(set(err)))); sys.exit(1 if err else 0)
