#!/usr/bin/env python3
"""L30 H01 v004 · «Propiedades de límites»: comprobación exacta de lo que agrega la corrección de Óscar del 1-dic-2026
(la definición exacta de límite, ε–δ, en el encabezado, con las escenas «prop-eps» y «prop-eps-vivo»).
Aritmética con fractions. La función, el lugar, el límite, las tolerancias y los lugares de prueba se leen del código real de
la escena y se comparan con lo declarado aquí; las lecturas, los pies y los rótulos de las dos escenas se obtienen del código
real (node) y se comparan, carácter por carácter, con los que este programa arma por su cuenta con fracciones: los 6 pasos de
«prop-eps» y las 61 centésimas que recorre «prop-eps-vivo» cuando corre sola (entre ellas, las 13 posiciones del deslizador), más valores intermedios y fuera de rango, para el redondeo.
El resto de la hoja (H01 v002) lo revisa qa/rigor/verificar_lote_30.py.
No se comprueba por código: «para todo ε» (solo rejilla de tolerancias y de lugares), la redacción, y lo que la escena dibuja
dentro del lienzo (posiciones de bandas, cotas y rótulos: se revisó en capturas)."""
from fractions import Fraction as Fr
import json, math, pathlib, re, shutil, subprocess, sys
err = []; N = [0]
def ok(c, m):
    N[0] += 1
    if not c: err.append(m)
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PARTES = RAIZ/'taller'/'src'/'l30'/'partes'
A = (PARTES/'01.art.html').read_text(encoding='utf-8'); E = (PARTES/'01.scene.js').read_text(encoding='utf-8')
def tex(q, dmax=6):
    q = Fr(q); e = q*10**dmax
    assert e.denominator == 1, 'no es decimal exacto: %s' % q
    s = '%d' % abs(e.numerator); s = s.rjust(dmax + 1, '0'); s = s[:-dmax] + '.' + s[-dmax:]; s = s.rstrip('0').rstrip('.')
    return ('-' if q < 0 else '') + s.replace('.', '{,}')
pl = lambda z: tex(z).replace('{,}', ',').replace('-', '−')
def esta(s, m=None): ok(s in A, 'falta en la hoja: ' + (m or s))
VTEX = RAIZ/'qa'/'rigor'/'verificar_tex.py'
def vtex(et, ruta, minimo=1):
    r = subprocess.run([sys.executable, str(VTEX), str(ruta)], capture_output=True, text=True).stdout
    m = re.search(r'encontradas: (\d+) · correctas: (\d+) · FALSAS: (\d+) · sin evaluar: (\d+)', r)
    ok(bool(m) and int(m.group(3)) == 0 and int(m.group(4)) == 0 and int(m.group(1)) == int(m.group(2)) >= minimo, et + ': igualdades numéricas falsas, sin evaluar o muy pocas (verificar_tex)')
    return int(m.group(1)) if m else 0

# ───────── lo declarado: función, lugar, límite, tolerancias, distancias y lugares de prueba ─────────
def f(x): x = Fr(x); assert x != 2; return x/2 + 1
AA = Fr(2); LL = Fr(2); EPS = [Fr(1, 2), Fr(1, 4), Fr(1, 10)]; DEL = [2*e for e in EPS]; XP = [Fr(14, 5), Fr(8, 5)]
# el código de la escena declara lo mismo
ok(E.count('function f(x){ return x/2 + 1; }') == 3, 'las tres escenas usan f(x) = x/2 + 1')
m = re.search(r"var A = 2, L = 2, EPS = \[([^\]]*)\], DEL = \[([^\]]*)\], XP = \[([^\]]*)\];", E)
ok(bool(m), 'escena prop-eps: declaración de a, L, tolerancias, distancias y lugares de prueba')
if m:
    ok([Fr(z.strip()) for z in m.group(1).split(',')] == EPS and [Fr(z.strip()) for z in m.group(2).split(',')] == DEL and [Fr(z.strip()) for z in m.group(3).split(',')] == XP, 'escena prop-eps: los valores declarados no son los de este programa')
ok("var Q = '\\\\\\\\&\\\\qquad ', A = 2, L = 2, i, PZ;" in E and 'lmMarco(-0.6, 1, 5.5, 5.5, 0, 4, 0, 4)' in E and E.count('lmMarco(-0.6, 1, 5.5, 5.5, 0, 4, 0, 4)') == 2, 'escenas: a = 2, L = 2 y marco cuadrado 0–4 en los dos ejes (misma escala)')

# ───────── la cuenta central: |f(x) − 2| = |x − 2|/2, línea por línea, y δ = 2ε responde a todo ε (rejilla) ─────────
RJ = [Fr(p, q) for p in range(-12, 13) for q in (1, 2, 3, 4, 5, 10)]
for x in RJ:
    if x == 2: continue
    ok(abs(f(x) - 2) == abs(x/2 + 1 - 2) == abs(x/2 - 1) == abs((x - 2)/2) == abs(x - 2)/2, '|f(x) − 2| línea por línea en x = %s' % x)
    ok((abs(x - 2) == 0) == (x == 2), '|x − 2| = 0 solo si x = 2')
ok(1 - 2 == -1 and Fr(2, 2) == 1, 'porqués de la cadena')
ES = EPS + [Fr(1), Fr(3, 10), Fr(1, 100), Fr(7, 3), Fr(4), Fr(1, 10**6), Fr(7, 10), Fr(3, 20)]
TS = [Fr(j, 40) for j in range(-39, 40) if j]
for e in ES:
    d = 2*e; ok(d > 0 and d/2 == e, 'δ = 2ε es positivo y 2ε/2 = ε')
    for t in TS:
        x = 2 + t*d; ok(0 < abs(x - 2) < d and abs(f(x) - 2) == abs(x - 2)/2 < d/2 == e, 'δ = 2ε no responde a ε = %s en x = %s' % (e, x))
        ok(AA - d < x < AA + d and LL - e < f(x) < LL + e, '|x − a| < δ es a − δ < x < a + δ, y |f(x) − L| < ε es L − ε < f(x) < L + ε')
    ok(f(AA - d) == LL - e and f(AA + d) == LL + e, 'la gráfica pasa por las esquinas del rectángulo (a ± δ, L ± ε)')
    # un δ más chico también sirve; uno más grande que 2ε, no
    for t in TS[::6]:
        x = 2 + t*d*Fr(7, 10); ok(abs(f(x) - 2) < e, 'un δ más chico también responde')
    x = 2 + d*Fr(21, 20); ok(not abs(f(x) - 2) < e, 'con una distancia mayor que 2ε hay lugares que no cumplen')
# el orden importa: fijado un δ, ningún lugar x ≠ 2 cumple con TODAS las tolerancias (falla con ε = |f(x) − 2|, que es positivo)
for d in (Fr(1), Fr(1, 2), Fr(1, 1000)):
    for t in TS[::5]:
        x = 2 + t*d; e = abs(f(x) - 2); ok(e > 0 and not abs(f(x) - 2) < e, 'el orden de «para todo» y «existe»')
# ejemplos del valor absoluto y de la distancia
ok(abs(-3) == 3 == abs(3) and abs(Fr('2.8') - 2) == Fr('0.8') and abs(Fr('1.6') - 2) == abs(Fr('-0.4')) == Fr('0.4'), 'ejemplos de |u| y |x − a|')

# ───────── los números del ejemplo (hoja y escena por pasos) ─────────
e0, e1, e2 = EPS; d0, d1, d2 = DEL; x0, x1 = XP
ok((e0, d0, e1, d1, e2, d2) == (Fr('0.5'), 1, Fr('0.25'), Fr('0.5'), Fr('0.1'), Fr('0.2')) and e0*2 == d0 and e1*2 == d1 and 2*e2 == d2, 'tolerancias y distancias')
ok((AA - d0, AA + d0, LL - e0, LL + e0) == (1, 3, Fr('1.5'), Fr('2.5')) and (AA - d1, AA + d1, LL - e1, LL + e1) == (Fr('1.5'), Fr('2.5'), Fr('1.75'), Fr('2.25')), 'bordes de las bandas')
ok(x0 != 2 and abs(x0 - 2) == Fr('0.8') < d0 and x0/2 == Fr('1.4') and f(x0) == Fr('2.4') and abs(f(x0) - 2) == Fr('0.4') < e0, 'prueba con 2,8 y ε = 0,5')
ok(not abs(f(x0) - 2) < e1 and not abs(x0 - 2) < d1, 'con ε = 0,25 el lugar 2,8 queda fuera (de la banda verde y de la azul)')
ok(x1 != 2 and x1 - 2 == Fr('-0.4') and abs(x1 - 2) == Fr('0.4') < d1 and x1/2 == Fr('0.8') and f(x1) == Fr('1.8') and f(x1) - 2 == Fr('-0.2') and abs(f(x1) - 2) == Fr('0.2') < e1, 'prueba con 1,6 y ε = 0,25')
ok(-d0 + 2 == AA - d0 == 1 and d0 + 2 == AA + d0 == 3 and -e0 + 2 == LL - e0 == Fr('1.5') and e0 + 2 == LL + e0 == Fr('2.5') and (LL - e2, LL + e2, AA - d2, AA + d2) == (Fr('1.9'), Fr('2.1'), Fr('1.8'), Fr('2.2')), 'bordes: sumas de los tres lados y tercera pareja')
for u in RJ:
    for c_ in (Fr(1), Fr(1, 2)): ok((abs(u - 2) < c_) == (-c_ < u - 2 < c_) == (2 - c_ < u < 2 + c_), '|x − a| < δ, línea por línea')
    ok(abs(u) >= 0 and (abs(u) == 0 or not abs(u) < abs(u)/2), 'una distancia nunca es negativa; si es positiva, no es menor que su mitad, que también es positiva: la única distancia menor que todos los positivos es 0')
ok(not (AA - d0 < 1 < AA + d0) and not (AA - d0 < 3 < AA + d0) and not (LL - e0 < Fr('1.5') < LL + e0) and not (LL - e0 < Fr('2.5') < LL + e0), 'los bordes no entran (desigualdades estrictas)')
ok('vací' not in A and A.count('círculo abierto (hueco)') >= 8 and "peFrase(S, M, 'círculo abierto', A, L, 8, 12, C.tan); peFrase(S, M, '(hueco)', A, L, 8, 25, C.tan);" in E, 'un solo nombre: círculo abierto (hueco)')
ok(not re.search(r'[Ss]i \\\(\|x', A) and 'si }|x' not in E[E.index('/* L30 H01 v003'):], 'toda condición sobre x lleva el «0 <»')
ok(Fr('0.7') < 1 and all(abs(f(2 + t*Fr('0.7')) - 2) < e0 for t in TS), 'la distancia 0,7 también responde a ε = 0,5')

# ───────── molde de lo nuevo ─────────
ok('<span class="status">CD-L30-H01 · v004 · Pendiente de APR</span>' in A and 'v003' not in A and 'v002' not in A and 'v001' not in A, 'pie v004')
ESC_A = ['prop-eps', 'prop-eps-vivo', 'prop-idea']; ESC_E = ['prop-idea', 'prop-eps', 'prop-eps-vivo']
ok(re.findall(r'data-scene="([^"]+)"', A) == ESC_A and re.findall(r"OA\.scene\('([^']+)'", E) == ESC_E, 'escenas: las dos nuevas y la que ya había (ninguna se borró)')
for m_ in re.finditer(r'<div class="stage"', A): ok(A[:m_.start()].rstrip().endswith('</ol>'), 'falta «cómo leerla» justo antes de una animación')
ok(A.count('<p><b>Cómo leerla:</b></p>') == 3 and A.count('<ul class="keys">') == 3, 'cómo leerla y claves, una por animación')
ok(E.count('hold:3000') == 3 and E.count('dtQue(S,') == 3 and E.count('dtPasos(') == 3 and E.count('oaReg(S, k, N') == 2, 'hold, franja «Qué muestra», lectura con dtPasos y registro')
QUE = re.findall(r"dtQue\(S, '([^']*)', '([^']*)'\)", E)
ok(len(QUE) == 3 and all(len(a) <= 31 and len(b) <= 44 for a, b in QUE[1:]), 'franjas «Qué muestra» de las escenas nuevas: caben a 390 px')
NUEVO = E[E.index('/* L30 H01 v003'):]
TXT_ESC = re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", NUEVO[NUEVO.index('var TXT'):NUEVO.index('return {', NUEVO.index('var TXT'))])
FRL = [x for pr in re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", NUEVO[NUEVO.index('var TXT'):NUEVO.index('return {', NUEVO.index('var TXT'))]) for x in pr] + re.findall(r"peFrase\(S, M, '([^']*)'", NUEVO) + re.findall(r"lmTxt\(S, '([^']*)'", NUEVO)
ok(len(FRL) >= 18 and all(len(x) <= 50 for x in FRL), 'frases del lienzo de 50 caracteres o menos: ' + ', '.join(x for x in FRL if len(x) > 50))
ok(not re.search(r"(?:peFrase\(S, M|lmTxt\(S|dtQue\(S), '[^']*[=<>|εδ][^']*'", NUEVO) and not re.search(r'\b[fgxL]\b', ' '.join(z for par_ in TXT_ESC for z in par_)), 'ninguna expresión algebraica como texto plano en el lienzo (frases solo con palabras y números)')
ok(A.count('<div class="props">') == 4 and A.count('<div class="card">') == 2 and A.count('<p class="lede">') == 3 and len(re.sub(r'<[^>]+>', '', A[A.index('<p class="lede">'):A.index('</p>', A.index('<p class="lede">'))])) < 1100, 'entradilla, cuatro recuadros de color y dos recuadros con animación')
ok('más abajo, en el aviso de rigor' not in A and 'lo que fija la hoja' not in A and A.count('para todo \\(\\varepsilon\\gt 0\\) existe \\(\\delta\\gt 0\\) tal que, si \\(0\\lt |x-a|\\lt \\delta\\), entonces \\(|f(x)-L|\\lt \\varepsilon\\)') == 1, 'la definición se enuncia una sola vez, en el encabezado; el aviso de rigor remite a ella')
ok(A.index('<h3>La definición exacta de límite</h3>') < A.index('<h3>Para tener en cuenta: el orden importa</h3>') < A.index('<h3>Cómo se lee cada símbolo</h3>') < A.index('<h3>Un ejemplo con números:') < A.index('data-scene="prop-eps"') < A.index('data-scene="prop-eps-vivo"') < A.index('<b>De dónde sale, con números.</b>') < A.index('data-scene="prop-idea"'), 'orden de los recuadros del encabezado')
ok(A.count('\\(') == A.count('\\)') and A.count('\\[') - A.count('\\\\[') == A.count('\\]') and not re.search(r'\\\([^)]*?[<>][^)]*?\\\)', A) and '\\\\(' not in A and '\\\\|' not in A, 'delimitadores TeX, < y > dentro de TeX, saltos de aligned')
ok(not re.search(r'\d\.\d', re.sub(r'<!--.*?-->', '', A)) and '\\sin' not in A, 'decimales con coma')
# lo que el párrafo anterior enseñaba sigue en la hoja
for s in ('un valor de \\(x\\) se llama <b>lugar</b> (se marca en el eje \\(x\\)) y un valor de \\(f(x)\\) se llama <b>altura</b> (se marca en el eje \\(y\\))', 'Una <b>función</b> \\(f\\) es una regla que a cada número \\(x\\) le asigna un solo número, \\(f(x)\\), que se lee «\\(f\\) de \\(x\\)»', 'se lee «el límite de \\(f\\) de \\(x\\), cuando \\(x\\) tiende a \\(a\\), es \\(L\\)»', '«lím» abrevia «límite»; la flecha \\(\\to\\) se lee «tiende a» y quiere decir «se acerca a»',
          'si ya se conocen el límite de \\(f\\) y el de \\(g\\) en \\(a\\), ¿cuánto vale el límite de su suma, de su resta, de su producto o de su cociente?', 'cuando \\(x\\) se acerca a \\(a\\) por sus dos lados, sin llegar a \\(a\\)'): esta(s, 'del párrafo anterior: ' + s)
# la definición, su lectura y cada símbolo
for s in (r'\[\begin{aligned}&\lim_{x\to a}f(x)=L\quad\text{significa:}\\ &\text{para todo }\varepsilon\gt 0\\ &\text{existe }\delta\gt 0\text{ tal que,}\\ &\text{si }0\lt |x-a|\lt \delta\text{,}\\ &\text{entonces }|f(x)-L|\lt \varepsilon\end{aligned}\]',
          'Se lee: «para todo épsilon mayor que cero existe un delta mayor que cero tal que, si la distancia de \\(x\\) a \\(a\\) es mayor que cero y menor que delta, entonces la distancia de \\(f\\) de \\(x\\) a \\(L\\) es menor que épsilon»',
          'Se supone que \\(f\\) está definida en todos los \\(x\\) cercanos a \\(a\\), a los dos lados, salvo quizá en \\(a\\) mismo', '\\(\\varepsilon\\) se lee «épsilon» y \\(\\delta\\) se lee «delta»', '\\(|u|\\) se lee «valor absoluto de \\(u\\)»', '\\(|-3|=3\\) y \\(|3|=3\\)',
          '\\(|x-a|\\) es la distancia de \\(x\\) a \\(a\\)', '\\(|%s-2|=%s\\)' % (tex(x0), tex(abs(x0 - 2))), '\\(|%s-2|=|%s|=%s\\)' % (tex(x1), tex(x1 - 2), tex(abs(x1 - 2))), '\\(0\\lt |x-a|\\) dice que \\(x\\) no es \\(a\\)', r'|x-a|&\lt \delta&&\text{lo que está escrito}\\ -\delta\lt x-a&\lt \delta&&\text{propiedad del valor absoluto (avisada)}\\ a-\delta\lt x&\lt a+\delta&&\text{se suma }a\text{ en los tres lados}', r'|f(x)-L|&\lt \varepsilon&&\text{lo que está escrito}\\ -\varepsilon\lt f(x)-L&\lt \varepsilon&&\text{propiedad del valor absoluto (avisada)}\\ L-\varepsilon\lt f(x)&\lt L+\varepsilon&&\text{se suma }L\text{ en los tres lados}',
          'Con \\(a=2\\) y \\(\\delta=%s\\): \\(|x-2|\\lt %s\\); \\(-%s\\lt x-2\\lt %s\\); \\(%s\\lt x\\lt %s\\), porque \\(-%s+2=%s\\) y \\(%s+2=%s\\)' % (tex(d0), tex(d0), tex(d0), tex(d0), tex(AA - d0), tex(AA + d0), tex(d0), tex(AA - d0), tex(d0), tex(AA + d0)),
          'Con \\(L=2\\) y \\(\\varepsilon=%s\\): \\(|f(x)-2|\\lt %s\\); \\(-%s\\lt f(x)-2\\lt %s\\); \\(%s\\lt f(x)\\lt %s\\), porque \\(-%s+2=%s\\) y \\(%s+2=%s\\)' % (tex(e0), tex(e0), tex(e0), tex(e0), tex(LL - e0), tex(LL + e0), tex(e0), tex(LL - e0), tex(e0), tex(LL + e0)),
          'Una distancia nunca es negativa, y la única distancia menor que todos los números positivos es \\(0\\)', 'que una distancia (un valor absoluto) nunca es negativa, y que el único número que no es negativo y es menor que todos los números positivos es \\(0\\)',
          '\\(\\varepsilon\\) se elige primero y es cualquiera; \\(\\delta\\) viene después y depende de \\(\\varepsilon\\)', 'Quien se acerca a \\(a\\) es \\(x\\)', '«Para todo» quiere decir', '«Existe» quiere decir', '«Si…, entonces…» quiere decir'): esta(s)
# el ejemplo, armado con los valores declarados
for s in (r'|f(x)-2|&=\left|\frac{x}{2}+1-2\right|&&\text{se reemplaza }f(x)\\ &=\left|\frac{x}{2}-1\right|&&\text{porque }1-2=-1\\ &=\left|\frac{x}{2}-\frac{2}{2}\right|&&\text{porque }1=\tfrac{2}{2}\\ &=\left|\frac{x-2}{2}\right|&&\text{resta de fracciones de igual denominador}\\ &=\frac{|x-2|}{2}&&\text{el dos de abajo es positivo}',
          'Alguien elige la tolerancia \\(\\varepsilon=%s\\). Se quiere \\(\\dfrac{|x-2|}{2}\\lt %s\\). Se multiplican los dos lados por \\(2\\), que es positivo: \\(|x-2|\\lt %s\\), porque \\(%s\\cdot 2=%s\\). Responde la distancia \\(\\delta=%s\\): si \\(0\\lt |x-2|\\lt %s\\), entonces \\(|f(x)-2|\\lt %s\\).' % (tex(e0), tex(e0), tex(d0), tex(e0), tex(d0), tex(d0), tex(d0), tex(e0)),
          'van de \\(a-\\delta=2-%s=%s\\) a \\(a+\\delta=2+%s=%s\\), sin el \\(%s\\), el \\(2\\) ni el \\(%s\\). Las alturas aceptadas van de \\(L-\\varepsilon=2-%s=%s\\) a \\(L+\\varepsilon=2+%s=%s\\), y las alturas \\(%s\\) y \\(%s\\) tampoco entran.' % (tex(d0), tex(AA - d0), tex(d0), tex(AA + d0), tex(AA - d0), tex(AA + d0), tex(e0), tex(LL - e0), tex(e0), tex(LL + e0), tex(LL - e0), tex(LL + e0)),
          'Prueba con el lugar \\(x=%s\\): \\(|%s-2|=%s\\), menor que \\(%s\\). Su altura: \\(f(%s)=\\dfrac{%s}{2}+1=%s+1=%s\\). Y \\(|%s-2|=%s\\), menor que \\(%s\\). Cumple.' % (tex(x0), tex(x0), tex(abs(x0 - 2)), tex(d0), tex(x0), tex(x0), tex(x0/2), tex(f(x0)), tex(f(x0)), tex(abs(f(x0) - 2)), tex(e0)),
          'una tolerancia más chica, \\(\\varepsilon=%s\\). El lugar \\(%s\\) ya no sirve: \\(%s\\) no es menor que \\(%s\\). Se quiere \\(\\dfrac{|x-2|}{2}\\lt %s\\). Se multiplican los dos lados por \\(2\\): \\(|x-2|\\lt %s\\), porque \\(%s\\cdot 2=%s\\). Responde \\(\\delta=%s\\): si \\(0\\lt |x-2|\\lt %s\\), entonces \\(|f(x)-2|\\lt %s\\)' % (tex(e1), tex(x0), tex(abs(f(x0) - 2)), tex(e1), tex(e1), tex(d1), tex(e1), tex(d1), tex(d1), tex(d1), tex(e1)),
          'Prueba con el lugar \\(x=%s\\): \\(|%s-2|=|%s|=%s\\), menor que \\(%s\\). Su altura: \\(f(%s)=\\dfrac{%s}{2}+1=%s+1=%s\\). Y \\(|%s-2|=|%s|=%s\\), menor que \\(%s\\). Cumple.' % (tex(x1), tex(x1), tex(x1 - 2), tex(abs(x1 - 2)), tex(d1), tex(x1), tex(x1), tex(x1/2), tex(f(x1)), tex(f(x1)), tex(f(x1) - 2), tex(abs(f(x1) - 2)), tex(e1)),
          '(\\(%s=2\\cdot %s\\) y \\(%s=2\\cdot %s\\))' % (tex(d0), tex(e0), tex(d1), tex(e1)), 'se elige \\(\\delta=2\\,\\varepsilon\\), que es positivo. Si \\(0\\lt |x-2|\\lt 2\\,\\varepsilon\\):',
          r'|f(x)-2|&=\frac{|x-2|}{2}&&\text{paso 1}\\ &\lt \frac{2\,\varepsilon}{2}&&\text{porque }0\lt |x-2|\lt 2\,\varepsilon\text{, dividido por dos}\\ &=\varepsilon&&\text{se simplifica el dos}',
          'si \\(\\delta=%s\\) sirve para \\(\\varepsilon=%s\\), también sirve cualquier distancia positiva más chica, como \\(0{,}7\\)' % (tex(d0), tex(e0)),
          # «cómo leerla» y claves, con los mismos números
          'entre \\(L-\\varepsilon=%s\\) y \\(L+\\varepsilon=%s\\)' % (tex(LL - e0), tex(LL + e0)), 'mide \\(\\varepsilon=%s\\): va de la altura \\(%s\\) a la altura \\(2\\)' % (tex(e0), tex(LL - e0)), 'entre \\(a-\\delta=%s\\) y \\(a+\\delta=%s\\)' % (tex(AA - d0), tex(AA + d0)),
          'mide \\(\\delta=%s\\): va del lugar \\(2\\) al lugar \\(%s\\)' % (tex(d0), tex(AA + d0)), 'se toma el lugar \\(%s\\), dentro de la banda azul' % tex(x0), 'al punto \\((%s,\\ %s)\\)' % (tex(x0), tex(f(x0))),
          'con \\(\\varepsilon=%s\\) la banda verde va de \\(%s\\) a \\(%s\\), y la altura \\(%s\\) queda fuera. La banda azul se angosta: \\(\\delta=%s\\), de \\(%s\\) a \\(%s\\). Se prueba el lugar \\(%s\\): punto \\((%s,\\ %s)\\)' % (tex(e1), tex(LL - e1), tex(LL + e1), tex(f(x0)), tex(d1), tex(AA - d1), tex(AA + d1), tex(x1), tex(x1), tex(f(x1))),
          'más fina: \\(\\varepsilon=%s\\), alturas entre \\(%s\\) y \\(%s\\) (números en el borde derecho del marco), y \\(\\delta=%s\\), lugares entre \\(%s\\) y \\(%s\\) (números en el borde de arriba), cada una con su cota' % (tex(e2), tex(LL - e2), tex(LL + e2), tex(d2), tex(AA - d2), tex(AA + d2)), 'después del signo \\(\\Longrightarrow\\), que se lee «entonces»', 'entre \\(0{,}1\\) y \\(0{,}7\\)', '<b>Caso más exigente del deslizador, \\(\\varepsilon=0{,}1\\):</b> \\(\\delta=0{,}2\\)',
          'Los dos ejes tienen la misma escala', 'Un <b>círculo abierto (hueco)</b>', 'Una <b>cota</b>', 'Una <b>banda</b>', 'Un <b>lugar</b>', 'La <b>altura</b>',
          # aviso de rigor
          'la definición exacta del encabezado (recuadro «La definición exacta de límite»)', 'ilustran la definición, no la demuestran', 'que \\(\\left|\\dfrac{u}{c}\\right|=\\dfrac{|u|}{c}\\) para \\(c\\) positivo', 'que \\(|u|=0\\) solo cuando \\(u=0\\)', 'que \\(|u|\\lt c\\) dice lo mismo que \\(-c\\lt u\\lt c\\), para \\(c\\) positivo', '(Repaso: está completo en el encabezado.)'): esta(s)
for u in RJ:
    for c_ in (Fr(1, 3), Fr(2), Fr(5)): ok(abs(u/c_) == abs(u)/c_ and (abs(u) < c_) == (-c_ < u < c_), 'reglas avisadas del valor absoluto')
nv = vtex('hoja', PARTES/'01.art.html', 200)
ARM = RAIZ/'taller'/'src'/'l30'/'01-prop.html'
if ARM.exists():
    ok(ARM.read_text(encoding='utf-8') == A + '<!--SCENE-->\n' + ''.join((PARTES/x).read_text(encoding='utf-8') for x in ('_txt.js', '_det.js', '_lim.js', '01.scene.js')), 'la hoja armada 01-prop.html no está al día con sus partes')
    vtex('hoja armada', ARM, 200)
else: ok(False, 'no existe la hoja armada taller/src/l30/01-prop.html')
# cada «f(número) = … = número» del encabezado, contra la función exacta
ENC = A[:A.index('<b>De dónde sale, con números.</b>')]; nf = 0
for mt in re.findall(r'\\\((.*?)\\\)', ENC, re.S) + re.findall(r'\\\[(.*?)\\\]', ENC, re.S):
    for m_ in re.finditer(r'(?<![A-Za-z\\])f\((-?\d+(?:\{,\}\d+)?)\)=', mt):
        nf += 1; ult = mt[m_.end():].split('=')[-1].strip(); ok(re.fullmatch(r'-?\d+(?:\{,\}\d+)?', ult) is not None and f(Fr(m_.group(1).replace('{,}', '.'))) == Fr(ult.replace('{,}', '.')), 'encabezado: f(%s) no es %s' % (m_.group(1), ult))
ok(nf == 2, 'encabezado: se esperaban 2 valores de f y se hallaron %d' % nf)

# ───────── lo que este programa espera de las escenas, armado con fracciones ─────────
Q = '\\\\&\\qquad '
def pasos(R): return '\\begin{aligned}' + '\\\\[5pt]'.join('&\\textbf{%d.}\\ \\ %s' % (i + 1, Q.join(l)) for i, l in enumerate(R)) + '\\end{aligned}'
def dist(v):   # |v − 2| con su paso intermedio cuando la resta es negativa
    v = Fr(v); return '|%s-2|=%s' % (tex(v), tex(abs(v - 2))) if v > 2 else '|%s-2|=|%s|=%s' % (tex(v), tex(v - 2), tex(abs(v - 2)))
R = [[r'\text{datos: }f(x)=\tfrac{x}{2}+1\text{ si }x\ne 2', r'\text{lugar: }a=2\text{ (ahí }f\text{ no está definida)}', r'\text{candidato a límite: }L=2', r'\text{hay que revisar la definición:}', r'\text{para todo }\varepsilon\gt 0\text{ existe }\delta\gt 0\text{ tal que}', r'0\lt |x-2|\lt \delta\ \Rightarrow\ |f(x)-2|\lt \varepsilon'],
     [r'\text{se elige una tolerancia: }\varepsilon=' + tex(e0), r'\text{banda verde, alturas entre}', r'L-\varepsilon=2-%s=%s' % (tex(e0), tex(LL - e0)), r'L+\varepsilon=2+%s=%s' % (tex(e0), tex(LL + e0)), r'\text{se quiere }|f(x)-2|\lt ' + tex(e0)],
     [r'\text{distancia de }f(x)\text{ a }2\text{, línea por línea:}', r'|f(x)-2|=\left|\tfrac{x}{2}+1-2\right|', r'=\left|\tfrac{x}{2}-1\right|\quad\text{porque }1-2=-1', r'=\left|\tfrac{x}{2}-\tfrac{2}{2}\right|\quad\text{porque }1=\tfrac{2}{2}', r'=\left|\tfrac{x-2}{2}\right|\quad\text{resta de fracciones}', r'=\tfrac{|x-2|}{2}\quad\text{el divisor es positivo}',
      r'\text{se quiere }\tfrac{|x-2|}{2}\lt ' + tex(e0), r'\text{se multiplican los dos lados por }2:', r'|x-2|\lt %s\quad\text{porque }%s\cdot 2=%s' % (tex(d0), tex(e0), tex(e0*2)), r'\text{sirve }\delta=%s:' % tex(d0), r'0\lt |x-2|\lt %s\ \Rightarrow\ |f(x)-2|\lt %s' % (tex(d0), tex(e0)), r'\text{banda azul, lugares entre}', r'a-\delta=2-%s=%s' % (tex(d0), tex(AA - d0)), r'a+\delta=2+%s=%s' % (tex(d0), tex(AA + d0))],
     [r'\text{prueba con el lugar }%s\text{ (no es }2\text{):}' % tex(x0), r'%s\text{, menor que }%s' % (dist(x0), tex(d0)), r'f(%s)=\tfrac{%s}{2}+1=%s+1=%s' % (tex(x0), tex(x0), tex(x0/2), tex(f(x0))), r'%s\text{, menor que }%s' % (dist(f(x0)), tex(e0)), r'\text{la altura cae dentro de la banda verde}'],
     [r'\text{otra tolerancia, más chica: }\varepsilon=' + tex(e1), r'L-\varepsilon=2-%s=%s' % (tex(e1), tex(LL - e1)), r'L+\varepsilon=2+%s=%s' % (tex(e1), tex(LL + e1)), r'\text{el lugar }%s\text{ ya no sirve:}' % tex(x0), r'%s\text{ no es menor que }%s' % (tex(abs(f(x0) - 2)), tex(e1)),
      r'\text{se quiere }\tfrac{|x-2|}{2}\lt ' + tex(e1), r'|x-2|\lt %s\quad\text{porque }%s\cdot 2=%s' % (tex(d1), tex(e1), tex(e1*2)), r'\text{sirve }\delta=%s:' % tex(d1), r'0\lt |x-2|\lt %s\ \Rightarrow\ |f(x)-2|\lt %s' % (tex(d1), tex(e1)), r'a-\delta=2-%s=%s' % (tex(d1), tex(AA - d1)), r'a+\delta=2+%s=%s' % (tex(d1), tex(AA + d1)),
      r'\text{prueba con el lugar }%s:' % tex(x1), r'%s\text{, menor que }%s' % (dist(x1), tex(d1)), r'f(%s)=\tfrac{%s}{2}+1=%s+1=%s' % (tex(x1), tex(x1), tex(x1/2), tex(f(x1))), r'%s\text{, menor que }%s' % (dist(f(x1)), tex(e1))],
     [r'\text{con cualquier }\varepsilon\gt 0\text{ se elige }\delta=2\,\varepsilon', r'\text{ejemplo: }\varepsilon=%s\text{ da }\delta=2\cdot %s=%s' % (tex(e2), tex(e2), tex(2*e2)), r'L-\varepsilon=2-%s=%s;\ \ L+\varepsilon=2+%s=%s' % (tex(e2), tex(LL - e2), tex(e2), tex(LL + e2)), r'a-\delta=2-%s=%s;\ \ a+\delta=2+%s=%s' % (tex(d2), tex(AA - d2), tex(d2), tex(AA + d2)), r'\text{si }0\lt |x-2|\lt 2\,\varepsilon:', r'|f(x)-2|=\tfrac{|x-2|}{2}\lt \tfrac{2\,\varepsilon}{2}=\varepsilon', r'\text{todo }\varepsilon\text{ tiene su }\delta\text{. Eso significa:}', r'\lim_{x\to 2}f(x)=2', r'\text{(un }\delta\text{ más chico también sirve)}']]
TXT = [['La recta es la gráfica de la función. Círculo', 'abierto (hueco) sobre el 2: ahí no hay valor.'],
       ['Se elige una tolerancia, épsilon: %s. Banda' % pl(e0), 'verde: las alturas entre %s y %s.' % (pl(LL - e0), pl(LL + e0))],
       ['Se busca una distancia, delta: sirve %s. Banda' % pl(d0), 'azul: los lugares entre %s y %s, salvo el 2.' % (pl(AA - d0), pl(AA + d0))],
       ['Prueba: el lugar %s está en la banda azul.' % pl(x0), 'Su altura, %s, cae dentro de la banda verde.' % pl(f(x0))],
       ['Épsilon más chico, %s: la altura %s queda' % (pl(e1), pl(f(x0))), 'fuera. Delta responde: %s. Prueba con %s.' % (pl(d1), pl(x1))],
       ['Con cualquier épsilon, delta es su doble.', 'Todo épsilon tiene su delta: el límite es 2.']]
LAB = {'CF': r'y=\tfrac{x}{2}+1', 'LA': 'a=2', 'LL': 'L=2', 'P0': r'(2,\ 2)', 'TU': r'L+\varepsilon', 'TD': r'L-\varepsilon', 'AI': r'a-\delta', 'AD': r'a+\delta', 'E1': r'\varepsilon=' + tex(e0), 'E2': r'\varepsilon=' + tex(e1), 'D1': r'\delta=' + tex(d0), 'D2': r'\delta=' + tex(d1),
       'P1': r'(%s,\ %s)' % (tex(x0), tex(f(x0))), 'P2': r'(%s,\ %s)' % (tex(x1), tex(f(x1))), 'E3': r'\varepsilon=' + tex(e2), 'D3': r'\delta=' + tex(d2), 'GEN': r'\text{regla: }\delta=2\,\varepsilon',
       'R1': r'f(x)=\tfrac{x}{2}+1,\ x\ne 2;\ \ a=2;\ \ L=2', 'R2': r'\text{se elige }\varepsilon=%s:\ \ %s\lt y\lt %s' % (tex(e0), tex(LL - e0), tex(LL + e0)), 'R3': r'\text{se busca }\delta:\ \ \delta=%s;\ \ %s\lt x\lt %s,\ x\ne 2' % (tex(d0), tex(AA - d0), tex(AA + d0)),
       'R4': r'f(%s)=%s;\ \ |%s-2|=%s\lt %s' % (tex(x0), tex(f(x0)), tex(f(x0)), tex(abs(f(x0) - 2)), tex(e0)), 'R5': r'\varepsilon=%s:\ \ \delta=%s;\ \ f(%s)=%s' % (tex(e1), tex(d1), tex(x1), tex(f(x1))), 'R6': r'0\lt |x-2|\lt 2\,\varepsilon\ \Rightarrow\ |f(x)-2|\lt \varepsilon',
       'Q': r'\text{¿qué pide la definición?}', 'F': r'\Longrightarrow\ \text{cada }\varepsilon\text{, su }\delta', 'EX': 'x', 'EY': 'y'}
def vivo(I):   # I = 100·ε, entero
    e = Fr(I, 100); d = 2*e; xt = 2 + e; ft = f(xt)
    ok(d == 2*e and abs(xt - 2) == e < d and xt/2 == 1 + e/2 and ft == 2 + e/2 and abs(ft - 2) == e/2 < e and d/2 == e and xt != 2, 'vivo ε = %s: la cuenta' % e)
    lect = pasos([[r'\text{datos: }f(x)=\tfrac{x}{2}+1\text{ si }x\ne 2', r'a=2;\ \ L=2', r'\text{tolerancia elegida: }\varepsilon=' + tex(e)],
        [r'\text{banda verde, alturas entre}', r'L-\varepsilon=2-%s=%s' % (tex(e), tex(2 - e)), r'L+\varepsilon=2+%s=%s' % (tex(e), tex(2 + e))],
        [r'\text{distancia que responde: }\delta=2\,\varepsilon', r'\delta=2\cdot %s=%s' % (tex(e), tex(d)), r'\text{banda azul, lugares entre}', r'a-\delta=2-%s=%s' % (tex(d), tex(2 - d)), r'a+\delta=2+%s=%s' % (tex(d), tex(2 + d))],
        [r'\text{prueba con el lugar }%s\text{ (no es }2\text{):}' % tex(xt), r'|%s-2|=%s\text{, menor que }%s' % (tex(xt), tex(abs(xt - 2)), tex(d)), r'f(%s)=\tfrac{%s}{2}+1=%s+1=%s' % (tex(xt), tex(xt), tex(xt/2), tex(ft)), r'|%s-2|=%s\text{, menor que }%s' % (tex(ft), tex(abs(ft - 2)), tex(e))],
        [r'\text{por qué sirve con todos los lugares:}', r'|f(x)-2|=\tfrac{|x-2|}{2}', r'\text{si }0\lt |x-2|\lt %s:' % tex(d), r'\tfrac{|x-2|}{2}\lt \tfrac{%s}{2}=%s' % (tex(d), tex(d/2)), r'\text{el trozo naranjo de la gráfica queda}', r'\text{entero dentro de la banda verde}']])
    cap = 'Con épsilon %s, delta es %s: todo lugar entre %s y %s, salvo 2, tiene su altura entre %s y %s.' % (pl(e), pl(d), pl(2 - d), pl(2 + d), pl(2 - e), pl(2 + e))
    lab = {'TE%d' % I: r'\varepsilon=' + tex(e), 'TG%d' % I: r'\delta=' + tex(d), 'PV%d' % I: r'(%s,\ %s)' % (tex(xt), tex(ft))}
    return lect, cap, lab
POS = list(range(10, 71, 5)); CENT = list(range(10, 71))
def redondeo(z):   # con el deslizador (a mano): al múltiplo de 0,05 más cercano, entre 0,1 y 0,7
    return max(10, min(70, int(math.floor(float(z)*20 + 0.5))*5))
def redondeo100(z):   # cuando corre sola: a la centésima más cercana, entre 0,1 y 0,7
    return max(10, min(70, int(math.floor(float(z)*100 + 0.5))))
SOLA = ['%.2f' % (i/100) for i in CENT] + ['0.123', '0.4561', '0.6999', '0.05', '0.93']
PRUEBAS = ['%.2f' % (i/100) for i in POS] + ['0.12', '0.13', '0.31', '0.44', '0.68', '0', '0.04', '1', '0.74']
largo = lambda z: len(re.sub(r'\\[a-zA-Z]+|[{}&^_ ]', '', re.sub(r'&\\textbf\{\d+\.\}', '', z)))
ok(all(largo(z) <= 60 for l in R for z in l), 'prop-eps: línea de lectura larga')

# ───────── las dos escenas con su código real (node) ─────────
NODO = r"""
const fs = require('fs'), p = process.argv[process.argv.length - 2], PR = JSON.parse(process.argv[process.argv.length - 1]);
global.OA = { scenes:{}, scene:function(n, d){ OA.scenes[n] = d; }, num:function(v, d){ var s = v.toFixed(d); if (Number(s) === 0) s = (0).toFixed(d); return s.replace('.', '{,}'); } };
(0, eval)(['_txt.js', '_det.js', '_lim.js', '01.scene.js'].map(function(a){ return fs.readFileSync(p + '/' + a, 'utf8'); }).join('\n'));
var S = OA.scenes['prop-eps'], V = OA.scenes['prop-eps-vivo'], k, L = [], C = [], v = {}, o = {nombres: Object.keys(OA.scenes)};
for (k = 1; k <= S.sliders[0].max; k++){ L.push(S.readout({paso: k})[0][1]); C.push(S.caption({paso: k})); }
S.anim.apply(0.999, v);
o.eps = {sl: S.sliders, hold: S.anim.hold, run: S.anim.run, lect: L, cap: C, fin: v.paso, lab: S.labels, asp: S.aspect, w: S.world, n1: S.readout({})[0][1] === L[0]};
o.vivo = {sl: V.sliders, hold: V.anim.hold, lab: V.labels, asp: V.aspect, w: V.world, r: {}, c: {}, I: {}, sin: V.readout({})[0][1], anim: [0, 0.2, 0.36, 0.6, 0.9, 0.999].map(function(q){ var z = {}; V.anim.apply(q, z); return z.eps; })};
PR[0].forEach(function(t){ o.vivo.r[t] = V.readout({eps: +t})[0][1]; o.vivo.c[t] = V.caption({eps: +t}); o.vivo.I[t] = peI({eps: +t}); });
o.vivo.s = {}; PR[1].forEach(function(t){ o.vivo.s[t] = [V.readout({eps: +t, q: 0.5})[0][1], V.caption({eps: +t, q: 0.5}), peI({eps: +t, q: 0.5})]; });
console.log(JSON.stringify(o));
"""
if shutil.which('node') is None: ok(False, 'SIN node: las lecturas de las escenas no se pudieron evaluar con su código')
else:
    J = json.loads(subprocess.run(['node', '-e', NODO, str(PARTES), json.dumps([PRUEBAS, SOLA])], capture_output=True, text=True, check=True).stdout)
    ok(J['nombres'] == ESC_E, 'escenas definidas: %s' % J['nombres'])
    P = J['eps']; sl = P['sl'][0]
    ok(len(P['sl']) == 1 and (sl['id'], sl['min'], sl['max'], sl['step'], sl['value']) == ('paso', 1, 6, 1, 1) and P['hold'] == 3000 and P['fin'] == 6 and P['n1'], 'prop-eps: deslizador «paso» de 1 a 6, hold 3000, último paso')
    ok(P['run']/6 == 7000, 'prop-eps: 7 segundos por paso')
    ok(abs(P['asp'] - (P['w']['y1'] - P['w']['y0'])/(P['w']['x1'] - P['w']['x0'])) < 1e-9, 'prop-eps: aspect = alto/ancho del mundo')
    for k in range(6):
        ok(P['lect'][k] == pasos(R[:k + 1]), 'prop-eps: la lectura del paso %d no es la esperada' % (k + 1))
        if k: ok(P['lect'][k][:-len('\\end{aligned}')].startswith(P['lect'][k - 1][:-len('\\end{aligned}')]), 'prop-eps: el paso %d borra algo del anterior' % (k + 1))
        ok(P['cap'][k] == 'Paso %d. %s %s' % (k + 1, TXT[k][0], TXT[k][1]), 'prop-eps: pie del paso %d' % (k + 1))
    lab = {l[0]: l for l in P['lab']}
    ok(sorted(lab) == sorted(LAB) and len(lab) == len(P['lab']) and all(len(l) == 4 and l[1] and l[2] for l in P['lab']), 'prop-eps: etiquetas (registro R1…R6, pregunta, respuesta y rótulos), todas con TeX y respaldo')
    for i_, t_ in LAB.items(): ok(i_ in lab and lab[i_][1] == t_, 'prop-eps: la etiqueta %s no es la esperada' % i_)
    limpia = lambda t: re.sub(r'\\tfrac\{([^{}]*)\}\{([^{}]*)\}', r'\1/\2', re.sub(r'\\text\{([^}]*)\}', r'\1', t)).replace('{,}', ',').replace('\\lt ', '< ').replace('\\ne ', '≠ ').replace('\\varepsilon', 'ε').replace('\\delta', 'δ').replace('\\Longrightarrow', '⟹').replace('\\Rightarrow', '⟹').replace('\\,', '').replace('\\ ', ' ').replace('-', '−')
    norm = lambda t: re.sub(r'\s+', '', t).replace('·', '')
    for l in P['lab']: ok(norm(limpia(l[1])) == norm(l[2]), 'prop-eps: el respaldo de la etiqueta %s no dice lo mismo que su TeX: «%s» / «%s»' % (l[0], limpia(l[1]), l[2]))
    Vv = J['vivo']; sl = Vv['sl'][0]
    ok(len(Vv['sl']) == 1 and (sl['id'], sl['min'], sl['max'], sl['step'], sl['value']) == ('eps', 0.1, 0.7, 0.05, 0.5) and Vv['hold'] == 3000, 'prop-eps-vivo: deslizador ε de 0,1 a 0,7, paso 0,05')
    ok(abs(Vv['asp'] - (Vv['w']['y1'] - Vv['w']['y0'])/(Vv['w']['x1'] - Vv['w']['x0'])) < 1e-9, 'prop-eps-vivo: aspect = alto/ancho del mundo')
    ok(all(0.1 - 1e-12 <= z <= 0.7 + 1e-12 for z in Vv['anim']) and abs(Vv['anim'][0] - 0.5) < 1e-12 and abs(Vv['anim'][2] - 0.7) < 1e-12 and abs(Vv['anim'][-1] - 0.1) < 1e-12 and abs(Vv['anim'][-2] - 0.1) < 1e-12, 'prop-eps-vivo: el recorrido automático va de 0,5 a 0,7 y termina en 0,1, sin salirse del deslizador')
    vlab = {l[0]: l[1] for l in Vv['lab']}; esperadas = {'EX': 'x', 'EY': 'y', 'CF': r'y=\tfrac{x}{2}+1', 'LA': 'a=2', 'LL': 'L=2', 'TU': r'L+\varepsilon', 'TD': r'L-\varepsilon', 'AI': r'a-\delta', 'AD': r'a+\delta'}
    for I in CENT: esperadas.update(vivo(I)[2])
    ok(vlab == esperadas and len(vlab) == len(Vv['lab']) == 9 + 3*61, 'prop-eps-vivo: etiquetas, una terna por centésima')
    VD = E[E.index("dtQue(S, 'al mover épsilon cambian las'"):]; VD = VD[:VD.index('caption:function')]
    ok('e = I/100, d = 2*e, xt = A + e,' in E and 'v.eps' not in VD, 'prop-eps-vivo: la figura se dibuja con el mismo valor (I/100) que muestran los números, la lectura y el pie')
    for t in SOLA:
        I = redondeo100(t); lect, cap, _ = vivo(I)
        ok(Vv['s'][t] == [lect, cap, I], 'prop-eps-vivo, corriendo sola: lectura, pie o valor con ε = %s' % t)
    for l in Vv['lab']: ok(len(l) == 4 and norm(limpia(l[1])) == norm(l[2]), 'prop-eps-vivo: el respaldo de la etiqueta %s no dice lo mismo que su TeX' % l[0])
    for t in PRUEBAS:
        I = redondeo(t); lect, cap, _ = vivo(I)
        ok(Vv['I'][t] == I, 'prop-eps-vivo: ε = %s no se redondea a %d centésimas' % (t, I))
        ok(Vv['r'][t] == lect, 'prop-eps-vivo: la lectura con ε = %s no es la esperada' % t); ok(Vv['c'][t] == cap, 'prop-eps-vivo: el pie con ε = %s no es el esperado' % t)
        ok(all(largo(z) <= 60 for l in lect[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]') for z in l.split(Q)), 'prop-eps-vivo: línea de lectura larga con ε = %s' % t)
    ok(Vv['sin'] == vivo(50)[0], 'prop-eps-vivo: sin valor, parte en ε = 0,5')

print('%d comprobaciones; lecturas, pies y rótulos de «prop-eps» (6 pasos) y «prop-eps-vivo» (13 posiciones del deslizador, las 61 centésimas del recorrido automático y %d valores más) evaluados con su código real' % (N[0], len(PRUEBAS) - 13 + len(SOLA) - 61))
print('L30 H01 v004 (definición ε–δ): sin errores' if not err else 'ERRORES: ' + '; '.join(sorted(set(err)))); sys.exit(1 if err else 0)
