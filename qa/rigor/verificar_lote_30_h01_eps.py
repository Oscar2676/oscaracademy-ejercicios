#!/usr/bin/env python3
"""L30 H01 v008 · «Propiedades de límites»: comprobación exacta de la definición de límite (ε–δ) del encabezado, con sus dos
animaciones sobre la curva y = √x («prop-eps», por pasos, y «prop-eps-vivo», con deslizador) y el ejemplo escrito con la recta.
Aritmética con fractions; las raíces se comprueban por cuadrados (nunca con decimales de máquina). Los datos de cada escena se
leen de su código real y se comparan con lo declarado aquí; las lecturas, los pies y los rótulos se obtienen del código real
(node) y se comparan, carácter por carácter, con los que este programa arma por su cuenta: los 7 pasos de «prop-eps» y las 51
centésimas que recorre «prop-eps-vivo» (entre ellas, las 11 posiciones del deslizador), más valores intermedios y fuera de rango.
El resto de la hoja (H01 v002) lo revisaba qa/rigor/verificar_lote_30.py, cuyo molde ya no corresponde a la forma de H01.
No se comprueba por código: «para todo ε» (solo rejilla), que la raíz cuadrada es creciente (se usa y se avisa), la redacción,
y lo que cada escena dibuja dentro del lienzo (posiciones de bandas, cotas y rótulos: se revisó en capturas a 820 y 390 px).
v006: en las dos escenas con curva el lienzo lleva solo el gráfico (apaisado, a todo el ancho); el pie y la cuenta numerada van fuera.
v007: lectura de ⇒, ≥ y ≠ en su primer uso; corte 4,84 con su número; en pantalla angosta (lienzo < 500 px) se omiten los rótulos redundantes, y el texto lo dice.
v008: nada se oculta en pantalla angosta; «L = 2» a 6 px o más del punto naranjo; cajas de rótulos comprobadas en el navegador (qa/rigor/cajas_l30_h01.py)."""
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
def raiz2(q):
    """raíz cuadrada de q con 2 decimales, por cuadrados: devuelve (valor, exacta)"""
    q = Fr(q); r = Fr(math.isqrt(int(q*10**4)), 100)
    while (r + Fr(1, 100))**2 <= q: r += Fr(1, 100)
    if r*r == q: return r, True
    r = r if q < (r + Fr(1, 200))**2 else r + Fr(1, 100)
    assert (r - Fr(1, 200))**2 < q < (r + Fr(1, 200))**2
    return r, False
RJ = [Fr(p, q) for p in range(-12, 13) for q in (1, 2, 3, 4, 5, 10)]
TS = [Fr(j, 40) for j in range(-39, 40) if j]

# ═════════ 1. la curva: f(x) = √x (x ≥ 0, x ≠ 4), a = 4, L = 2 ═════════
AA = Fr(4); LL = Fr(2)
ok(LL*LL == AA, 'L = 2 porque 2 · 2 = 4')
def cuenta(e):
    """para la tolerancia e: cortes de la curva con los bordes (cuadrados), las dos distancias a 4, δ (la menor) y el borde derecho"""
    lo, hi = LL - e, LL + e; xi, xs = lo*lo, hi*hi; dl, dr = AA - xi, xs - AA; d = min(dl, dr)
    return dict(lo=lo, hi=hi, xi=xi, xs=xs, dl=dl, dr=dr, d=d, xd=AA + d)
def revisa(e, et):
    k = cuenta(e)
    ok(0 < e < 2 and k['lo'] > 0 and k['xi'] == (2 - e)*(2 - e) == 4 - 2*e - 2*e + e*e == 4 - 4*e + e*e and k['xs'] == (2 + e)*(2 + e) == 4 + 2*e + 2*e + e*e == 4 + 4*e + e*e, et + ': los dos cuadrados, término por término')
    ok(k['dl'] == 4 - (4 - 4*e + e*e) == 4*e - e*e and k['dr'] == (4 + 4*e + e*e) - 4 == 4*e + e*e and k['dl'] < k['dr'] and k['d'] == k['dl'] > 0, et + ': las dos distancias; la izquierda es la menor')
    ok(AA - k['d'] == k['xi'] and k['xd'] == 8 - k['xi'] and k['xd'] < k['xs'], et + ': a − δ es el corte de abajo y a + δ queda antes del corte de arriba (√(4 + δ) < 2 + ε, por cuadrados)')
    for t in TS:   # todo lugar de la banda azul (x ≠ 4) está entre los dos cortes: lo² < x < hi², es decir lo < √x < hi (raíz creciente, avisado)
        x = AA + t*k['d']; ok(0 < abs(x - AA) < k['d'] and k['lo']**2 < x < k['hi']**2, et + ': un lugar de la banda azul queda fuera de los cortes (x = %s)' % x)
    x = AA - k['dr']*Fr(39, 40) if k['dr']*Fr(39, 40) > k['dl'] else None   # con la distancia mayor entrarían lugares que fallan
    if x is not None and x >= 0: ok(abs(x - AA) < k['dr'] and x < k['lo']**2, et + ': con la distancia mayor hay lugares bajo el borde de abajo')
    return k
EPS = [Fr(1, 2), Fr(1, 5)]; K0, K1 = revisa(EPS[0], 'ε = 0,5'), revisa(EPS[1], 'ε = 0,2'); XP = Fr(529, 100)
ok((K0['lo'], K0['hi'], K0['xi'], K0['xs'], K0['dl'], K0['dr'], K0['d'], K0['xd']) == (Fr('1.5'), Fr('2.5'), Fr('2.25'), Fr('6.25'), Fr('1.75'), Fr('2.25'), Fr('1.75'), Fr('5.75')), 'ε = 0,5: 1,5² = 2,25; 2,5² = 6,25; 4 − 2,25 = 1,75; 6,25 − 4 = 2,25; mín = 1,75; 4 − 1,75 = 2,25; 4 + 1,75 = 5,75')
ok((K1['lo'], K1['hi'], K1['xi'], K1['xs'], K1['dl'], K1['dr'], K1['d'], K1['xd']) == (Fr('1.8'), Fr('2.2'), Fr('3.24'), Fr('4.84'), Fr('0.76'), Fr('0.84'), Fr('0.76'), Fr('4.76')), 'ε = 0,2: 3,24; 4,84; 0,76; 0,84; δ = 0,76; 4,76')
ok(Fr('5.75') < Fr('6.25') and Fr('2.5')**2 == Fr('6.25') and raiz2(Fr('5.75')) == (Fr('2.4'), False) and Fr('2.395')**2 < Fr('5.75') < Fr('2.405')**2 and Fr('2.4') < Fr('2.5') and Fr('2.4')**2 == Fr('5.76'), '√5,75 < 2,5 por cuadrados (5,75 < 6,25) y su redondeo, 2,40')
ok(raiz2(2) == (Fr('1.41'), False) and Fr('1.405')**2 < 2 < Fr('1.415')**2 and abs(2 - AA) == abs(Fr(-2)) == 2 < Fr('2.25') and 2 < Fr('1.5')**2, 'con la distancia mayor entraría el lugar 2, y √2 ≈ 1,41 queda bajo 1,5 (2 < 2,25)')
ok(Fr('2.3')**2 == XP and raiz2(XP) == (Fr('2.3'), True) and abs(XP - AA) == Fr('1.29') < K0['d'] and abs(Fr('2.3') - 2) == Fr('0.3') < EPS[0] and K0['xi'] < XP < K0['xd'], 'prueba con 5,29: √5,29 = 2,3 exacta; |5,29 − 4| = 1,29 < 1,75; |2,3 − 2| = 0,3 < 0,5')
ok(not Fr('0.3') < EPS[1] and not abs(XP - AA) < K1['d'], 'con ε = 0,2 el lugar 5,29 queda fuera')
ok(4*Fr('0.5') - Fr('0.5')**2 == 2 - Fr('0.25') == Fr('1.75') and 4*Fr('0.1') - Fr('0.1')**2 == Fr('0.39') and all(4*e - e*e > 0 for e in (Fr(1, 10**k) for k in range(0, 7))) and all((4*e - e*e > 0) == (e < 4) for e in RJ if e > 0), 'δ = 4ε − ε² con números, y es positivo para todo ε menor que 4')
# el código de «prop-eps» declara lo mismo
m = re.search(r"var A = 4, L = 2, EPS = \[([^\]]*)\], XI = \[([^\]]*)\], XS = \[([^\]]*)\], DEL = \[([^\]]*)\], XP = ([0-9.]+);", E)
ok(bool(m), 'escena prop-eps: declaración de a, L, tolerancias, cortes, distancias y lugar de prueba')
if m:
    lee = lambda s: [Fr(z.strip()) for z in s.split(',')]
    ok(lee(m.group(1)) == EPS and lee(m.group(2)) == [K0['xi'], K1['xi']] and lee(m.group(3)) == [K0['xs'], K1['xs']] and lee(m.group(4)) == [K0['d'], K1['d']] and Fr(m.group(5)) == XP, 'escena prop-eps: los valores declarados no son los de este programa')
ok(E.count('function f(x){ return Math.sqrt(x); }') == 2 and E.count('function f(x){ return x/2 + 1; }') == 1 and E.count("OA.scene('") == 3, 'las dos escenas ε–δ usan √x; la recta queda solo en prop-idea')

# ═════════ 2. el ejemplo escrito con la recta: f(x) = x/2 + 1 (x ≠ 2), a = 2, L = 2, δ = 2ε ═════════
def fr(x): x = Fr(x); assert x != 2; return x/2 + 1
for x in RJ:
    if x == 2: continue
    ok(abs(fr(x) - 2) == abs(x/2 + 1 - 2) == abs(x/2 - 1) == abs(x/2 - Fr(2, 2)) == abs((x - 2)/2) == abs(x - 2)/2, 'recta: |f(x) − 2| línea por línea en x = %s' % x)
for e in [Fr(1, 2), Fr(1, 4), Fr(1), Fr(3, 10), Fr(1, 100), Fr(7, 3), Fr(1, 10**6)]:
    d = 2*e; ok(d > 0 and d/2 == e, 'recta: δ = 2ε')
    for t in TS:
        x = 2 + t*d; ok(0 < abs(x - 2) < d and abs(fr(x) - 2) == abs(x - 2)/2 < e and fr(2 - t*d) - 2 == -(fr(x) - 2), 'recta: δ = 2ε sirve para ε = %s, y los dos lados piden lo mismo' % e)
    ok(not abs(fr(2 + d*Fr(21, 20)) - 2) < e, 'recta: con una distancia mayor que 2ε hay lugares que no cumplen')
ok(abs(Fr('2.8') - 2) == Fr('0.8') < 1 and fr(Fr('2.8')) == Fr('2.4') and abs(Fr('2.4') - 2) == Fr('0.4') < Fr('0.5') and not Fr('0.4') < Fr('0.25') and abs(Fr('1.6') - 2) == Fr('0.4') < Fr('0.5') and fr(Fr('1.6')) == Fr('1.8') and abs(Fr('1.8') - 2) == Fr('0.2') < Fr('0.25') and Fr('0.5')*2 == 1 and Fr('0.25')*2 == Fr('0.5'), 'recta: las dos pruebas del ejemplo')
ok(all(abs(fr(2 + t*Fr('0.7')) - 2) < Fr('0.5') for t in TS), 'recta: la distancia 0,7 también sirve para ε = 0,5')
for u in RJ:
    for c_ in (Fr(1, 3), Fr(1), Fr(2)): ok(abs(u/c_) == abs(u)/c_ and (abs(u - 2) < c_) == (-c_ < u - 2 < c_) == (2 - c_ < u < 2 + c_), 'reglas avisadas del valor absoluto, línea por línea')
    ok(abs(u) >= 0 and (abs(u) == 0 or not abs(u) < abs(u)/2) and (abs(u) == 0) == (u == 0), 'una distancia nunca es negativa; si es positiva no es menor que su mitad: la única distancia menor que todos los positivos es 0')
for d in (Fr(1), Fr(1, 2), Fr(1, 1000)):   # el orden importa: fijado δ, ningún lugar x ≠ 2 cumple con todas las tolerancias
    for t in TS[::5]: x = 2 + t*d; e = abs(fr(x) - 2); ok(e > 0 and not abs(fr(x) - 2) < e, 'el orden de «para todo» y «existe»')

# ═════════ 3. la hoja ═════════
ok('<span class="status">CD-L30-H01 · v008 · APR de Óscar, 1-dic-2026</span>' in A and not re.search(r'v00[1-7]', A), 'pie v008 con el APR de Óscar')
ESC_A = ['prop-eps', 'prop-eps-vivo', 'prop-idea']; ESC_E = ['prop-idea', 'prop-eps', 'prop-eps-vivo']
ok(re.findall(r'<div class="stage" data-scene="([^"]+)"', A) == ESC_A and re.findall(r"OA\.scene\('([^']+)'", E) == ESC_E, 'escenas de la hoja y del código')
for m_ in re.finditer(r'<div class="stage"', A): ok(A[:m_.start()].rstrip().endswith('</ol>'), 'falta «cómo leerla» justo antes de una animación')
ok(A.count('<p><b>Cómo leerla:</b></p>') == 3 and A.count('<ul class="keys">') == 3, 'cómo leerla y claves, una por animación')
ok(E.count('hold:3000') == 3 and E.count('dtPasos(') == 3 and A.count('<b>Qué muestra la animación:</b>') == 2, 'hold, «Qué muestra» (fuera del lienzo en las dos escenas con curva) y lectura numerada con dtPasos')
NUEVO = E[E.index('/* L30 H01 v003'):]
ok('dtQue(' not in NUEVO and 'oaReg(' not in NUEVO and 'lmTxt(S' not in NUEVO and NUEVO.count('world:{x0:0, x1:100, y0:0, y1:66}, aspect:0.66,') == 2, 'v006: el lienzo de las dos escenas con curva lleva solo el gráfico, apaisado (0,66)')
ok('#prop-lim .stage[data-scene^="prop-eps"] .plot{max-width:none}' in A and '#prop-lim .stage[data-scene^="prop-eps"] .lab{font-size:.94rem}' in A and '#prop-lim .stage[data-scene="prop-eps-vivo"] .controls{order:1}' in A and A.count('<style>') == 1, 'v006: estilo propio de las dos escenas (ancho completo, letra de 15 px, deslizador junto al gráfico)')
ok('fs:big ? 15 : 13' in NUEVO and "lmCurva(S, M, f, 0, 7, C.tan, 3)" in NUEVO and "C.tan, 3);" in NUEVO and NUEVO.count('C.tan, true, 5.5)') == 2 and NUEVO.count('1.6, [6, 4]') == 8, 'v006: números de 15 px (13 en teléfono), curva de 3 px, bordes de banda de 1,6 px y círculo abierto de radio 5,5 px')
TXT_ESC = re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", NUEVO[NUEVO.index('var TXT'):NUEVO.index('return {', NUEVO.index('var TXT'))])
FRL = [x for pr in TXT_ESC for x in pr] + re.findall(r"peT\(S, '([^']*)'", NUEVO)
ok(len(FRL) == 14 and all(len(x) <= 50 for x in FRL), 'frases del lienzo de 50 caracteres o menos: ' + ', '.join(x for x in FRL if len(x) > 50))
ok(not re.search(r"(?:peFrase\(S, M|lmTxt\(S|dtQue\(S|peT\(S|peNX\(S, G|peNY\(S, G), '[^']*[=<>|εδ√a-zA-Z][^']*'", NUEVO) and not re.search(r'\b[fgxL]\b', ' '.join(FRL)), 'ninguna expresión algebraica ni letra como texto plano en el lienzo (solo números)')
LEDE = re.sub(r'<[^>]+>', '', A[A.index('<p class="lede">'):A.index('</p>', A.index('<p class="lede">'))])
ok(len(LEDE) < 520 and A.index('<p class="lede">') < A.index('<h3>Cómo se lee y dos palabras de esta hoja</h3>') < A.index('<h3>La definición exacta de límite</h3>') < A.index('<b>La idea.</b>') < A.index('<b>«Cerca» se mide con distancias.</b>') < A.index('<p><b>La fórmula.</b>') < A.index('<b>En el gráfico.</b>') < A.index('class="stage" data-scene="prop-eps"') < A.index('<h3>Para tener en cuenta: el orden importa</h3>') < A.index('<h3>Cómo se lee cada símbolo</h3>') < A.index('<h3>Otro ejemplo con números, ahora con una recta:') < A.index('class="stage" data-scene="prop-eps-vivo"') < A.index('<b>De dónde sale, con números.</b>') < A.index('class="stage" data-scene="prop-idea"'), 'entradilla corta y orden de los recuadros del encabezado')
ok(A.index('<b>lugar</b>') < A.index('<h3>La definición exacta de límite</h3>') and A.index('<b>altura</b>') < A.index('<h3>La definición exacta de límite</h3>') and A.index('<b>tolerancia</b>') < A.index('<p><b>La fórmula.</b>') and A.index('<b>distancia</b>') < A.index('<p><b>La fórmula.</b>') and A.index('<b>banda</b>') < A.index('class="stage" data-scene="prop-eps"'), '«lugar», «altura», «tolerancia», «distancia» y «banda» se definen antes de usarse')
ok(A.count('\\(') == A.count('\\)') and not re.search(r'\\\([^)]*?[<>][^)]*?\\\)', A) and '\\\\(' not in A and '\\\\|' not in A, 'delimitadores TeX, < y > dentro de TeX, saltos de aligned')
ok(not re.search(r'\d\.\d', re.sub(r'<!--.*?-->', '', A)) and '\\sin' not in A, 'decimales con coma')
# sin la metáfora del desafío (nota de Óscar): ni en la hoja ni en las escenas ε–δ
ok(not re.search(r'desaf[ií]o|[Aa]lguien|\bjuego\b|retador|[Ll]e responde|que responde|que le responda|\b[Rr]esponde la distancia|\b[Rr]esponde \\\(|tiene respuesta|\bresponde con', A) and not re.search(r'desaf[ií]o|[Aa]lguien|juego|[Rr]espond', NUEVO), 'queda algo de la metáfora del desafío')
ok(not re.search(r'infinitamente|llega a \\\(a\\\)', A) and 'vací' not in A and A.count('círculo abierto (hueco)') >= 8, 'ni «se acerca infinitamente» ni «llega a»; un solo nombre: círculo abierto (hueco)')
ok(not re.search(r'[Ss]i \\\(\|x', A) and 'si }|x' not in NUEVO, 'toda condición sobre x lleva el «0 <»')
# el párrafo «La fórmula» (prop-lim/8) queda carácter por carácter como en la v004
PARR = A[A.index('    <p><b>La fórmula.</b>'):]; PARR = PARR[:PARR.index('</p>') + 4]
V004 = "    <p><b>La fórmula.</b> La tolerancia se llama \\(\\varepsilon\\) y la distancia, \\(\\delta\\). Se supone que \\(f\\) está definida en todos los \\(x\\) cercanos a \\(a\\), a los dos lados, salvo quizá en \\(a\\) mismo.\n    \\[\\begin{aligned}&\\lim_{x\\to a}f(x)=L\\quad\\text{significa:}\\\\ &\\text{para todo }\\varepsilon\\gt 0\\\\ &\\text{existe }\\delta\\gt 0\\text{ tal que,}\\\\ &\\text{si }0\\lt |x-a|\\lt \\delta\\text{,}\\\\ &\\text{entonces }|f(x)-L|\\lt \\varepsilon\\end{aligned}\\]\n    En una línea: \\(\\lim_{x\\to a}f(x)=L\\) cuando para todo \\(\\varepsilon\\gt 0\\) existe \\(\\delta\\gt 0\\) tal que, si \\(0\\lt |x-a|\\lt \\delta\\), entonces \\(|f(x)-L|\\lt \\varepsilon\\). Se lee: «para todo épsilon mayor que cero existe un delta mayor que cero tal que, si la distancia de \\(x\\) a \\(a\\) es mayor que cero y menor que delta, entonces la distancia de \\(f\\) de \\(x\\) a \\(L\\) es menor que épsilon».</p>"
ok(PARR == V004, 'el párrafo «La fórmula» no es el de la v004')
PUB = RAIZ/'limites'/'lote30'/'H01_propiedades_de_limites.html'
if PUB.exists() and 'CD-L30-H01 · v004' in PUB.read_text(encoding='utf-8'): ok(V004 in PUB.read_text(encoding='utf-8'), 'el párrafo «La fórmula» no coincide con la v004 publicada en limites/lote30/')
k = K0
for s in ('«\\(f(x)\\) tiende a \\(L\\) cuando \\(x\\) tiende a \\(a\\)» quiere decir: los valores \\(f(x)\\) quedan tan cerca de \\(L\\) como se quiera, con solo tomar \\(x\\) suficientemente cerca de \\(a\\), sin que \\(x\\) sea \\(a\\).',
          '«\\(f(x)\\) cerca de \\(L\\)» se escribe \\(|f(x)-L|\\lt \\varepsilon\\)', '«\\(x\\) cerca de \\(a\\), sin ser \\(a\\)» se escribe \\(0\\lt |x-a|\\lt \\delta\\)', 'Va de \\(L-\\varepsilon\\) a \\(L+\\varepsilon\\).', 'Va de \\(a-\\delta\\) a \\(a+\\delta\\).',
          '\\(f(x)\\) se lee «\\(f\\) de \\(x\\)»', 'se lee «el límite de \\(f\\) de \\(x\\), cuando \\(x\\) tiende a \\(a\\), es \\(L\\)»', '«lím» abrevia «límite»; la flecha \\(\\to\\) se lee «tiende a» y quiere decir «se acerca a»', 'Un valor de \\(x\\) se llama aquí <b>lugar</b>', 'Un valor de \\(f(x)\\) se llama aquí <b>altura</b>',
          'si ya se conocen el límite de \\(f\\) y el de \\(g\\) en \\(a\\), ¿cuánto vale el límite de su suma, de su resta, de su producto o de su cociente?', '\\(\\varepsilon\\) se elige primero y es cualquiera; \\(\\delta\\) viene después y depende de \\(\\varepsilon\\)',
          'Una distancia nunca es negativa, y la única distancia menor que todos los números positivos es \\(0\\)', '\\(\\sqrt{x}\\) se lee «raíz cuadrada de \\(x\\)»', 'con \\(x\\ge 0\\) y \\(x\\ne 4\\)', 'porque \\(2\\cdot 2=4\\)',
          # la cuenta de la curva, armada con los valores declarados
          '\\(L-\\varepsilon=2-%s=%s\\) y \\(L+\\varepsilon=2+%s=%s\\). Se quiere \\(%s\\lt \\sqrt{x}\\lt %s\\).' % (tex(EPS[0]), tex(k['lo']), tex(EPS[0]), tex(k['hi']), tex(k['lo']), tex(k['hi'])),
          'en el lugar \\(%s^{2}=%s\\cdot %s=%s\\)' % (tex(k['lo']), tex(k['lo']), tex(k['lo']), tex(k['xi'])), 'en el lugar \\(%s^{2}=%s\\cdot %s=%s\\)' % (tex(k['hi']), tex(k['hi']), tex(k['hi']), tex(k['xs'])),
          'A la izquierda: \\(4-%s=%s\\). A la derecha: \\(%s-4=%s\\).' % (tex(k['xi']), tex(k['dl']), tex(k['xs']), tex(k['dr'])), 'se elige la <b>menor</b>, \\(\\delta=%s\\)' % tex(k['d']),
          'de \\(a-\\delta=4-%s=%s\\) a \\(a+\\delta=4+%s=%s\\), sin el \\(%s\\), el \\(4\\) ni el \\(%s\\)' % (tex(k['d']), tex(AA - k['d']), tex(k['d']), tex(k['xd']), tex(AA - k['d']), tex(k['xd'])),
          'Si \\(0\\lt |x-4|\\lt %s\\), entonces \\(%s\\lt x\\lt %s\\) y \\(x\\ne 4\\)' % (tex(k['d']), tex(AA - k['d']), tex(k['xd'])), '\\(\\sqrt{5{,}75}\\approx 2{,}40\\) (el signo «≈» se lee «aproximadamente igual a»: el valor está redondeado a 2 decimales; \\(2{,}40\\cdot 2{,}40=5{,}76\\)), que es menor que \\(2{,}5\\) porque \\(5{,}75\\) es menor que \\(6{,}25\\)',
          'porque \\(|2-4|=|-2|=2\\), menor que \\(2{,}25\\). Pero \\(\\sqrt{2}\\approx 1{,}41\\), que queda bajo \\(1{,}5\\)',
          '\\(x=5{,}29\\): \\(|5{,}29-4|=1{,}29\\), menor que \\(1{,}75\\). Su altura es \\(\\sqrt{5{,}29}=2{,}3\\), porque \\(2{,}3\\cdot 2{,}3=5{,}29\\). Y \\(|2{,}3-2|=0{,}3\\), menor que \\(0{,}5\\)',
          'Bordes: \\(2-%s=%s\\) y \\(2+%s=%s\\). El lugar \\(5{,}29\\) ya no sirve: \\(0{,}3\\) no es menor que \\(%s\\). Cortes: \\(%s^{2}=%s\\cdot %s=%s\\) y \\(%s^{2}=%s\\cdot %s=%s\\). Distancias a \\(4\\): \\(4-%s=%s\\) y \\(%s-4=%s\\). La menor: \\(\\delta=%s\\). Lugares permitidos: de \\(4-%s=%s\\) a \\(4+%s=%s\\); y \\(%s\\) es menor que \\(%s\\).' % tuple(tex(z) for z in (EPS[1], K1['lo'], EPS[1], K1['hi'], EPS[1], K1['lo'], K1['lo'], K1['lo'], K1['xi'], K1['hi'], K1['hi'], K1['hi'], K1['xs'], K1['xi'], K1['dl'], K1['xs'], K1['dr'], K1['d'], K1['d'], K1['xi'], K1['d'], K1['xd'], K1['xd'], K1['xs'])),
          'Esto revisa dos tolerancias: ilustra la definición, no demuestra el límite.', 'los dos ejes no tienen la misma escala',
          # deslizador: la cuenta con letras
          r'(2-\varepsilon)^{2}&=(2-\varepsilon)\cdot(2-\varepsilon)&&', r'&=4-2\,\varepsilon-2\,\varepsilon+\varepsilon^{2}&&', r'&=4-4\,\varepsilon+\varepsilon^{2}&&', r'&=4+2\,\varepsilon+2\,\varepsilon+\varepsilon^{2}&&', r'&=4+4\,\varepsilon+\varepsilon^{2}&&',
          r'\text{izquierda: }4-(4-4\,\varepsilon+\varepsilon^{2})&=4-4+4\,\varepsilon-\varepsilon^{2}&&\text{el menos cambia los tres signos}\\ &=4\,\varepsilon-\varepsilon^{2}&&\text{se cancela el cuatro}', r'\text{derecha: }(4+4\,\varepsilon+\varepsilon^{2})-4&=4\,\varepsilon+\varepsilon^{2}&&', '\\(4\\cdot 0{,}5-0{,}5^{2}=2-0{,}25=1{,}75\\)', 'entre \\(0{,}1\\) y \\(0{,}6\\)', '<b>Caso más exigente del deslizador, \\(\\varepsilon=0{,}1\\):</b> \\(\\delta=0{,}39\\)', 'es positivo para los \\(\\varepsilon\\) del deslizador (en general, para \\(\\varepsilon\\) menor que \\(2\\))', 'Para los \\(\\varepsilon\\) del deslizador (en general, para \\(\\varepsilon\\) menor que \\(2\\)), la curva los corta en los lugares \\((2-\\varepsilon)^{2}\\) y \\((2+\\varepsilon)^{2}\\).', 'las dos rectas de «La idea, en una animación»', 'la recta \\(f\\) de «La idea, en una animación» (\\(L=2\\))', 'En este dibujo, igual que en el anterior, el eje \\(y\\) va ampliado: los dos ejes no tienen la misma escala.',
          # la recta
          r'|f(x)-2|&=\left|\frac{x}{2}+1-2\right|&&\text{se reemplaza }f(x)\\ &=\left|\frac{x}{2}-1\right|&&\text{porque }1-2=-1\\ &=\left|\frac{x}{2}-\frac{2}{2}\right|&&\text{porque }1=\tfrac{2}{2}\\ &=\left|\frac{x-2}{2}\right|&&\text{resta de fracciones de igual denominador}\\ &=\frac{|x-2|}{2}&&\text{el dos de abajo es positivo}',
          'Se toma la tolerancia \\(\\varepsilon=0{,}5\\). Se quiere \\(\\dfrac{|x-2|}{2}\\lt 0{,}5\\). Se multiplican los dos lados por \\(2\\), que es positivo: \\(|x-2|\\lt 1\\), porque \\(0{,}5\\cdot 2=1\\). Sirve la distancia \\(\\delta=1\\): si \\(0\\lt |x-2|\\lt 1\\), entonces \\(|f(x)-2|\\lt 0{,}5\\).',
          'va siempre, porque lo que pasa en \\(a\\) no participa del límite; aquí, además, la función no está definida en \\(2\\).', 'sin el \\(1\\), el \\(2\\) ni el \\(3\\)', 'y las alturas \\(1{,}5\\) y \\(2{,}5\\) tampoco entran',
          '\\(f(2{,}8)=\\dfrac{2{,}8}{2}+1=1{,}4+1=2{,}4\\)', '\\(f(1{,}6)=\\dfrac{1{,}6}{2}+1=0{,}8+1=1{,}8\\)', 'Sirve \\(\\delta=0{,}5\\): si \\(0\\lt |x-2|\\lt 0{,}5\\), entonces \\(|f(x)-2|\\lt 0{,}25\\)',
          r'|f(x)-2|&=\frac{|x-2|}{2}&&\text{paso 1}\\ &\lt \frac{2\,\varepsilon}{2}&&\text{porque }0\lt |x-2|\lt 2\,\varepsilon\text{, dividido por dos}\\ &=\varepsilon&&\text{se simplifica el dos}',
          '<b>Por qué aquí \\(\\delta\\) es el doble de \\(\\varepsilon\\), y en la curva no hay una regla tan simple.</b>', 'cada lado pide una distancia distinta, hay que calcular las dos y quedarse con la menor',
          r'|x-a|&\lt \delta&&\text{lo que está escrito}\\ -\delta\lt x-a&\lt \delta&&\text{propiedad del valor absoluto (avisada)}\\ a-\delta\lt x&\lt a+\delta&&\text{se suma }a\text{ en los tres lados}', r'|f(x)-L|&\lt \varepsilon&&\text{lo que está escrito}\\ -\varepsilon\lt f(x)-L&\lt \varepsilon&&\text{propiedad del valor absoluto (avisada)}\\ L-\varepsilon\lt f(x)&\lt L+\varepsilon&&\text{se suma }L\text{ en los tres lados}',
          # aviso de rigor
          'la definición exacta del encabezado (recuadro «La definición exacta de límite»)', 'ilustran la definición, no la demuestran, y no prueban que el límite de \\(\\sqrt{x}\\) en \\(4\\) sea \\(2\\)', 'que la raíz cuadrada es creciente (si \\(0\\le u\\lt v\\), entonces \\(\\sqrt{u}\\lt \\sqrt{v}\\))', 'los valores \\(\\sqrt{5{,}75}\\approx 2{,}40\\) y \\(\\sqrt{2}\\approx 1{,}41\\), que son aproximados (redondeados a 2 decimales)',
          'que \\(\\left|\\dfrac{u}{c}\\right|=\\dfrac{|u|}{c}\\) para \\(c\\) positivo', 'que una distancia (un valor absoluto) nunca es negativa, y que el único número que no es negativo y es menor que todos los números positivos es \\(0\\)', 'que \\(|u|\\lt c\\) dice lo mismo que \\(-c\\lt u\\lt c\\), para \\(c\\) positivo'): esta(s)
nv = vtex('hoja', PARTES/'01.art.html', 220)
ARM = RAIZ/'taller'/'src'/'l30'/'01-prop.html'
if ARM.exists():
    ok(ARM.read_text(encoding='utf-8') == A + '<!--SCENE-->\n' + ''.join((PARTES/x).read_text(encoding='utf-8') for x in ('_txt.js', '_det.js', '_lim.js', '01.scene.js')), 'la hoja armada 01-prop.html no está al día con sus partes')
    vtex('hoja armada', ARM, 220)
else: ok(False, 'no existe la hoja armada taller/src/l30/01-prop.html')
ENC = A[:A.index('<b>De dónde sale, con números.</b>')]; nf = 0
for mt in re.findall(r'\\\((.*?)\\\)', ENC, re.S) + re.findall(r'\\\[(.*?)\\\]', ENC, re.S):
    for m_ in re.finditer(r'(?<![A-Za-z\\])f\((-?\d+(?:\{,\}\d+)?)\)=', mt):
        nf += 1; ult = mt[m_.end():].split('=')[-1].strip(); ok(re.fullmatch(r'-?\d+(?:\{,\}\d+)?', ult) is not None and fr(Fr(m_.group(1).replace('{,}', '.'))) == Fr(ult.replace('{,}', '.')), 'encabezado: f(%s) no es %s' % (m_.group(1), ult))
    for m_ in re.finditer(r'\\sqrt\{(\d+(?:\{,\}\d+)?)\}(=|\\approx )(\d+(?:\{,\}\d+)?)', mt):   # cada raíz con número del encabezado, por cuadrados
        q = Fr(m_.group(1).replace('{,}', '.')); v_ = Fr(m_.group(3).replace('{,}', '.')); r_, ex = raiz2(q); nf += 100
        ok(r_ == v_ and ex == (m_.group(2) == '='), 'encabezado: √%s %s %s' % (m_.group(1), m_.group(2), m_.group(3)))
ok(nf % 100 == 2 and nf >= 300, 'encabezado: 2 valores de la recta y al menos 3 raíces con número (%d)' % nf)

# v007: cada símbolo lleva su lectura la primera vez que aparece; en pantalla angosta los rótulos redundantes se omiten y el texto lo dice
i_ = A.index('\\ge'); ok(A.index('«mayor o igual que»') - i_ < 120 and A.index('«distinto de»') - A.index('\\ne') < 140, 'v007: lectura de ≥ y ≠ en su primer uso')
ok('\\Rightarrow' not in A and A.count('\\Longrightarrow') == 1 and 'que se lee «entonces» (o «implica»)' in A[A.index('\\Longrightarrow'):A.index('\\Longrightarrow') + 80] and A.index('\\Longrightarrow') < A.index('data-scene="prop-idea"') and 'implies' not in E and 'se lee «entonces» o «implica»' in E[E.index('Rightarrow'):E.index('\n', E.index('Rightarrow'))], 'v007: lectura de ⇒ junto a su primer uso (paso 1 de la cuenta)')
ok(NUEVO.count('ang = G.w < 500') == 2 and A.count('<b>En una pantalla angosta</b> (teléfono) no se omite ningún rótulo') == 1 and A.count('<b>En una pantalla angosta</b> (teléfono) se omite un solo rótulo, \\((a,\\ L)=(4,\\ 2)\\)') == 1 and NUEVO.count('if (!ang)') == 1 and "if (!ang) peEtq(S, T, M, 'PA'" in NUEVO and NUEVO.count('peIzq(S, T, G, ') == 5, 'v008: en pantalla angosta solo se omite (a, L) = (4, 2) en prop-eps, y el texto lo dice (L ± ε al margen izquierdo, a ± δ en un tercer renglón)')
ok("peNX(S, G, lmT(XS[1], 2), XS[1], C.tan, 'left', 2)" in NUEVO and "[0.1, 5]" in NUEVO, 'v007: el corte 4,84 con su número y su punteada de puntos redondos')

# ═════════ 4. lo que este programa espera de las escenas ═════════
Q = '\\\\&\\qquad '
def pasos(R): return '\\begin{aligned}' + '\\\\[5pt]'.join('&\\textbf{%d.}\\ \\ %s' % (i + 1, Q.join(l)) for i, l in enumerate(R)) + '\\end{aligned}'
e0, e1 = EPS; r575, _ = raiz2(K0['xd']); r2, _ = raiz2(2); rp, _ = raiz2(XP)
t2 = lambda q: tex(q) if Fr(q)*10 != int(Fr(q)*10) else tex(q) + '0'   # 2 decimales fijos (2,40)
R = [[r'\text{datos: }f(x)=\sqrt{x}\text{ si }x\ge 0\text{ y }x\ne 4', r'\text{lugar: }a=4', r'\text{candidato a límite: }L=2\text{, porque }2\cdot 2=4', r'\text{hay que revisar la definición:}', r'\text{para todo }\varepsilon\gt 0\text{ existe }\delta\gt 0\text{ tal que}', r'0\lt |x-4|\lt \delta\ \Rightarrow\ |f(x)-2|\lt \varepsilon', r'\text{(}\Rightarrow\text{ se lee «entonces» o «implica»)}'],
     [r'\text{se elige una tolerancia: }\varepsilon=' + tex(e0), r'L-\varepsilon=2-%s=%s' % (tex(e0), tex(K0['lo'])), r'L+\varepsilon=2+%s=%s' % (tex(e0), tex(K0['hi'])), r'\text{se quiere }%s\lt \sqrt{x}\lt %s' % (tex(K0['lo']), tex(K0['hi']))],
     [r'\text{¿en qué lugar tiene la curva cada altura?}', r'\text{altura }%s:\ x=%s^{2}=%s\cdot %s=%s' % ((tex(K0['lo']),)*4 + (tex(K0['xi']),)), r'\text{altura }%s:\ x=%s^{2}=%s\cdot %s=%s' % ((tex(K0['hi']),)*4 + (tex(K0['xs']),)), r'\text{la raíz es creciente (se usa sin demostrar):}', r'\text{entre esos dos lugares, la altura está}', r'\text{entre }%s\text{ y }%s' % (tex(K0['lo']), tex(K0['hi']))],
     [r'\text{distancias de esos lugares al lugar }4:', r'\text{a la izquierda: }4-%s=%s' % (tex(K0['xi']), tex(K0['dl'])), r'\text{a la derecha: }%s-4=%s' % (tex(K0['xs']), tex(K0['dr'])), r'\text{no son iguales: la curva no es recta}'],
     [r'\delta\text{ no puede pasar de ninguna de las dos}', r'\text{se elige la menor: }\delta=' + tex(K0['d']), r'a-\delta=4-%s=%s' % (tex(K0['d']), tex(AA - K0['d'])), r'a+\delta=4+%s=%s' % (tex(K0['d']), tex(K0['xd'])), r'%s\text{ es menor que }%s\text{: a la derecha}' % (tex(K0['xd']), tex(K0['xs'])), r'\text{la curva no llega al borde: }\sqrt{%s}\approx %s' % (tex(K0['xd']), t2(r575)),
      r'\text{prueba con el lugar }%s\text{ (no es }4\text{):}' % tex(XP), r'|%s-4|=%s\text{, menor que }%s' % (tex(XP), tex(abs(XP - AA)), tex(K0['d'])), r'\sqrt{%s}=%s\text{, porque }%s\cdot %s=%s' % (tex(XP), tex(rp), tex(rp), tex(rp), tex(rp*rp)), r'|%s-2|=%s\text{, menor que }%s' % (tex(rp), tex(abs(rp - 2)), tex(e0)),
      r'\text{con la distancia mayor, }%s\text{, fallaría:}' % tex(K0['dr']), r'\text{entraría el lugar }2:\ |2-4|=|-2|=2', r'\sqrt{2}\approx %s\text{, que queda bajo }%s' % (tex(r2), tex(K0['lo']))],
     [r'\text{otra tolerancia, más chica: }\varepsilon=' + tex(e1), r'L-\varepsilon=2-%s=%s;\ \ L+\varepsilon=2+%s=%s' % (tex(e1), tex(K1['lo']), tex(e1), tex(K1['hi'])), r'\text{el lugar }%s\text{ ya no sirve:}' % tex(XP), r'%s\text{ no es menor que }%s' % (tex(abs(rp - 2)), tex(e1)),
      r'\text{cortes: }%s^{2}=%s\cdot %s=%s' % ((tex(K1['lo']),)*3 + (tex(K1['xi']),)), r'%s^{2}=%s\cdot %s=%s' % ((tex(K1['hi']),)*3 + (tex(K1['xs']),)), r'\text{distancias: }4-%s=%s' % (tex(K1['xi']), tex(K1['dl'])), r'%s-4=%s' % (tex(K1['xs']), tex(K1['dr'])), r'\text{la menor: }\delta=' + tex(K1['d']),
      r'a-\delta=4-%s=%s' % (tex(K1['d']), tex(AA - K1['d'])), r'a+\delta=4+%s=%s' % (tex(K1['d']), tex(K1['xd'])), r'%s\text{ es menor que }%s\text{: cabe}' % (tex(K1['xd']), tex(K1['xs']))],
     [r'\text{cada tolerancia tuvo su distancia:}', r'\varepsilon=%s:\ \ \delta=%s' % (tex(e0), tex(K0['d'])), r'\varepsilon=%s:\ \ \delta=%s' % (tex(e1), tex(K1['d'])), r'\delta\text{ fue la menor de las dos distancias}', r'\text{la definición lo pide para todo }\varepsilon\gt 0:', r'0\lt |x-4|\lt \delta\ \Rightarrow\ |\sqrt{x}-2|\lt \varepsilon', r'\text{aquí se revisaron dos tolerancias:}', r'\text{es una ilustración, no una demostración}']]
TXT = [['La curva es la gráfica de la función. Círculo', 'abierto (hueco) sobre el 4: ese valor no cuenta.'],
       ['Se elige épsilon: %s. Banda verde: alturas' % pl(e0), 'entre %s y %s. Cada cota verde mide épsilon.' % (pl(K0['lo']), pl(K0['hi']))],
       ['La curva corta el borde de abajo en el lugar', '%s y el borde de arriba en el lugar %s.' % (pl(K0['xi']), pl(K0['xs']))],
       ['Distancias de esos lugares al 4: %s a la' % pl(K0['dl']), 'izquierda y %s a la derecha. No son iguales.' % pl(K0['dr'])],
       ['Delta es la menor, %s: banda azul, de %s' % (pl(K0['d']), pl(AA - K0['d'])), 'a %s. Trozo naranjo y prueba con %s.' % (pl(K0['xd']), pl(XP))],
       ['Épsilon más chico, %s: la altura %s queda' % (pl(e1), pl(rp)), 'fuera. Nuevos cortes; delta pasa a ser %s.' % pl(K1['d'])],
       ['Cada épsilon tuvo su delta: la menor de las', 'dos distancias. Eso pide la definición.']]
LAB = {'EX': 'x', 'EY': 'y', 'CF': r'y=\sqrt{x}', 'PA': r'(a,\ L)=(4,\ 2)', 'LA': 'a', 'LL': 'L=2', 'TU': r'L+\varepsilon', 'TD': r'L-\varepsilon', 'EA': r'\varepsilon', 'EB': r'\varepsilon',
       'K1': tex(K0['dl']), 'K2': tex(K0['dr']), 'AI': r'a-\delta', 'AD': r'a+\delta', 'DA': r'\delta', 'DB': r'\delta', 'P1': r'(%s,\ %s)' % (tex(XP), tex(rp)), 'E2': r'\varepsilon=' + tex(e1), 'K3': r'\delta=' + tex(K1['d']), 'K4': tex(K1['dr'])}
largo = lambda z: len(re.sub(r'\\[a-zA-Z]+|[{}&^_ ]', '', re.sub(r'&\\textbf\{\d+\.\}', '', z)))
ok(all(largo(z) <= 60 for l in R for z in l), 'prop-eps: línea de lectura larga')
def vivo(I):   # I = 100·ε, entero entre 10 y 60
    e = Fr(I, 100); k = revisa(e, 'vivo ε = %s' % e); xt = AA + e; rt, ex = raiz2(xt)
    ok(xt != 4 and abs(xt - AA) == e < k['d'] and k['xi'] < xt < k['xs'] and k['lo']**2 < xt < k['hi']**2 and k['lo'] <= rt <= k['hi'], 'vivo ε = %s: el lugar de prueba' % e)
    E_, LO, HI, XL, XR, DL, DR, XD, XT, HT = (tex(z) for z in (e, k['lo'], k['hi'], k['xi'], k['xs'], k['dl'], k['dr'], k['xd'], xt, rt))
    lect = pasos([[r'\text{datos: }f(x)=\sqrt{x}\text{ si }x\ge 0\text{ y }x\ne 4', r'a=4;\ \ L=2', r'\text{tolerancia elegida: }\varepsilon=' + E_],
        [r'\text{banda verde, alturas entre}', r'L-\varepsilon=2-%s=%s' % (E_, LO), r'L+\varepsilon=2+%s=%s' % (E_, HI)],
        [r'\text{lugares donde la curva corta cada borde:}', r'\text{abajo: }%s^{2}=%s\cdot %s=%s' % (LO, LO, LO, XL), r'\text{arriba: }%s^{2}=%s\cdot %s=%s' % (HI, HI, HI, XR)],
        [r'\text{distancias de esos lugares al lugar }4:', r'\text{a la izquierda: }4-%s=%s' % (XL, DL), r'\text{a la derecha: }%s-4=%s' % (XR, DR), r'%s\text{ es menor que }%s' % (DL, DR)],
        [r'\text{se elige la menor: }\delta=' + DL, r'\text{banda azul, lugares entre}', r'a-\delta=4-%s=%s' % (DL, XL), r'a+\delta=4+%s=%s' % (DL, XD), r'%s\text{ es menor que }%s\text{:}' % (XD, XR), r'\text{a la derecha la curva no llega al borde}'],
        [r'\text{prueba con el lugar }%s\text{ (no es }4\text{):}' % XT, r'|%s-4|=%s\text{, menor que }%s' % (XT, E_, DL), r'\text{altura: }\sqrt{%s}%s%s' % (XT, '=' if ex else r'\approx ', HT), r'\text{como }%s\lt %s\lt %s\text{,}' % (XL, XT, XR), r'\text{y la raíz es creciente (avisado):}', r'%s\lt \sqrt{%s}\lt %s' % (LO, XT, HI)]])
    cap = 'Con épsilon %s, las distancias son %s a la izquierda y %s a la derecha; delta es la menor, %s: todo lugar entre %s y %s, salvo 4, tiene su altura entre %s y %s.' % tuple(pl(z) for z in (e, k['dl'], k['dr'], k['dl'], k['xi'], k['xd'], k['lo'], k['hi']))
    lab = {'TE%d' % I: r'\varepsilon=' + E_, 'TG%d' % I: r'\delta=' + DL, 'PV%d' % I: r'(%s,\ %s%s)' % (XT, '' if ex else r'\approx ', HT)}
    return lect, cap, lab, ex
CENT = list(range(10, 61)); POS = list(range(10, 61, 5))
ok(sum(vivo(I)[3] for I in CENT) == 1 and vivo(41)[3], 'vivo: la única raíz exacta del recorrido es √4,41 = 2,1')
red5 = lambda z: max(10, min(60, int(math.floor(float(z)*20 + 0.5))*5)); red1 = lambda z: max(10, min(60, int(math.floor(float(z)*100 + 0.5))))
MANO = ['%.2f' % (i/100) for i in POS] + ['0.12', '0.13', '0.31', '0.44', '0.58', '0', '0.04', '1', '0.64']; SOLA = ['%.2f' % (i/100) for i in CENT] + ['0.123', '0.4561', '0.5999', '0.05', '0.93']

# ═════════ 5. las dos escenas con su código real (node) ═════════
NODO = r"""
const fs = require('fs'), p = process.argv[process.argv.length - 2], PR = JSON.parse(process.argv[process.argv.length - 1]);
global.OA = { scenes:{}, scene:function(n, d){ OA.scenes[n] = d; }, num:function(v, d){ var s = v.toFixed(d); if (Number(s) === 0) s = (0).toFixed(d); return s.replace('.', '{,}'); } };
(0, eval)(['_txt.js', '_det.js', '_lim.js', '01.scene.js'].map(function(a){ return fs.readFileSync(p + '/' + a, 'utf8'); }).join('\n'));
var S = OA.scenes['prop-eps'], V = OA.scenes['prop-eps-vivo'], k, L = [], C = [], v = {}, o = {nombres: Object.keys(OA.scenes)};
for (k = 1; k <= S.sliders[0].max; k++){ L.push(S.readout({paso: k})[0][1]); C.push(S.caption({paso: k})); }
S.anim.apply(0.999, v);
o.eps = {sl: S.sliders, hold: S.anim.hold, run: S.anim.run, lect: L, cap: C, fin: v.paso, lab: S.labels, asp: S.aspect, w: S.world, n1: S.readout({})[0][1] === L[0]};
o.vivo = {sl: V.sliders, hold: V.anim.hold, lab: V.labels, asp: V.aspect, w: V.world, m: {}, s: {}, sin: V.readout({})[0][1], anim: [0, 0.2, 0.36, 0.6, 0.9, 0.999].map(function(q){ var z = {}; V.anim.apply(q, z); return z.eps; })};
PR[0].forEach(function(t){ o.vivo.m[t] = [V.readout({eps: +t})[0][1], V.caption({eps: +t}), peI({eps: +t})]; });
PR[1].forEach(function(t){ o.vivo.s[t] = [V.readout({eps: +t, q: 0.5})[0][1], V.caption({eps: +t, q: 0.5}), peI({eps: +t, q: 0.5})]; });
console.log(JSON.stringify(o));
"""
if shutil.which('node') is None: ok(False, 'SIN node: las lecturas de las escenas no se pudieron evaluar con su código')
else:
    J = json.loads(subprocess.run(['node', '-e', NODO, str(PARTES), json.dumps([MANO, SOLA])], capture_output=True, text=True, check=True).stdout)
    ok(J['nombres'] == ESC_E, 'escenas definidas: %s' % J['nombres'])
    P = J['eps']; sl = P['sl'][0]
    ok(len(P['sl']) == 1 and (sl['id'], sl['min'], sl['max'], sl['step'], sl['value']) == ('paso', 1, 7, 1, 1) and P['hold'] == 3000 and P['fin'] == 7 and P['n1'] and P['run']/7 == 7000, 'prop-eps: deslizador «paso» de 1 a 7, hold 3000, 7 segundos por paso')
    ok(abs(P['asp'] - (P['w']['y1'] - P['w']['y0'])/(P['w']['x1'] - P['w']['x0'])) < 1e-9 and 0.62 <= P['asp'] <= 0.70, 'prop-eps: aspect = alto/ancho del mundo, apaisado')
    for k in range(7):
        ok(P['lect'][k] == pasos(R[:k + 1]), 'prop-eps: la lectura del paso %d no es la esperada' % (k + 1))
        if k: ok(P['lect'][k][:-len('\\end{aligned}')].startswith(P['lect'][k - 1][:-len('\\end{aligned}')]), 'prop-eps: el paso %d borra algo del anterior' % (k + 1))
        ok(P['cap'][k] == 'Paso %d de 7. %s %s' % (k + 1, TXT[k][0], TXT[k][1]), 'prop-eps: pie del paso %d' % (k + 1))
    lab = {l[0]: l for l in P['lab']}
    ok(sorted(lab) == sorted(LAB) and len(lab) == len(P['lab']) and all(len(l) == 4 and l[1] and l[2] for l in P['lab']), 'prop-eps: etiquetas del gráfico, todas con TeX y respaldo')
    for i_, t_ in LAB.items(): ok(i_ in lab and lab[i_][1] == t_, 'prop-eps: la etiqueta %s no es la esperada' % i_)
    limpia = lambda t: re.sub(r'\\sqrt\{([^{}]*)\}', r'√\1', re.sub(r'\^\{2\}', '²', re.sub(r'\\text\{([^}]*)\}', r'\1', t)).replace('{,}', ',')).replace('\\lt ', '< ').replace('\\ne ', '≠ ').replace('\\varepsilon', 'ε').replace('\\delta', 'δ').replace('\\Longrightarrow', '⟹').replace('\\Rightarrow', '⟹').replace('\\approx ', '≈ ').replace('\\,', '').replace('\\ ', ' ').replace('-', '−')
    norm = lambda t: re.sub(r'\s+', '', t)
    for l in P['lab'] + J['vivo']['lab']: ok(len(l) == 4 and norm(limpia(l[1])) == norm(l[2]), 'el respaldo de la etiqueta %s no dice lo mismo que su TeX: «%s» / «%s»' % (l[0], limpia(l[1]), l[2]))
    Vv = J['vivo']; sl = Vv['sl'][0]
    ok(len(Vv['sl']) == 1 and (sl['id'], sl['min'], sl['max'], sl['step'], sl['value']) == ('eps', 0.1, 0.6, 0.05, 0.4) and Vv['hold'] == 3000, 'prop-eps-vivo: deslizador ε de 0,1 a 0,6, paso 0,05')
    ok(abs(Vv['asp'] - (Vv['w']['y1'] - Vv['w']['y0'])/(Vv['w']['x1'] - Vv['w']['x0'])) < 1e-9 and 0.62 <= Vv['asp'] <= 0.70, 'prop-eps-vivo: aspect = alto/ancho del mundo, apaisado')
    ok(all(0.1 - 1e-12 <= z <= 0.6 + 1e-12 for z in Vv['anim']) and abs(Vv['anim'][0] - 0.4) < 1e-12 and abs(Vv['anim'][2] - 0.6) < 1e-12 and abs(Vv['anim'][-1] - 0.1) < 1e-12, 'prop-eps-vivo: el recorrido automático va de 0,4 a 0,6 y termina en 0,1, sin salirse del deslizador')
    ok(cuenta(Fr(6, 10))['xs'] < 7 and cuenta(Fr(6, 10))['lo'] > 0, 'prop-eps-vivo: con ε = 0,6 todo cabe en el marco (2,6² = 6,76 < 7)')
    vlab = {l[0]: l[1] for l in Vv['lab']}; esperadas = {'EX': 'x', 'EY': 'y', 'CF': r'y=\sqrt{x}', 'LA': 'a=4', 'LL': 'L=2', 'TU': r'L+\varepsilon', 'TD': r'L-\varepsilon', 'AI': r'a-\delta', 'AD': r'a+\delta'}
    for I in CENT: esperadas.update(vivo(I)[2])
    ok(vlab == esperadas and len(vlab) == len(Vv['lab']) == 9 + 3*51, 'prop-eps-vivo: etiquetas, una terna por centésima')
    VD = E[E.index("OA.scene('prop-eps-vivo'"):]; VD = VD[VD.index('draw:function'):VD.index('caption:function')]
    ok('v.eps' not in VD and 'I = peI(v), K = peC(I)' in VD and 'e = I/100, lo = L - e, hi = L + e, xl = K.xl/10000, xr = K.xr/10000, d = K.dl/10000, xd = K.xd/10000, xt = A + e' in VD, 'prop-eps-vivo: la figura se dibuja con los mismos valores (de I) que muestran los números, la lectura y el pie')
    for t in MANO:
        I = red5(t); lect, cap, _, _ = vivo(I); ok(Vv['m'][t] == [lect, cap, I], 'prop-eps-vivo, a mano: lectura, pie o valor con ε = %s' % t)
        ok(all(largo(z) <= 60 for l in lect[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]') for z in l.split(Q)), 'prop-eps-vivo: línea de lectura larga con ε = %s' % t)
    for t in SOLA:
        I = red1(t); lect, cap, _, _ = vivo(I); ok(Vv['s'][t] == [lect, cap, I], 'prop-eps-vivo, corriendo sola: lectura, pie o valor con ε = %s' % t)
    ok(Vv['sin'] == vivo(40)[0], 'prop-eps-vivo: sin valor, parte en ε = 0,4')

print('%d comprobaciones; lecturas, pies y rótulos de «prop-eps» (7 pasos) y «prop-eps-vivo» (11 posiciones del deslizador, las 51 centésimas del recorrido automático y %d valores más) evaluados con su código real' % (N[0], len(MANO) - 11 + len(SOLA) - 51))
print('L30 H01 v008 (definición ε–δ): sin errores' if not err else 'ERRORES: ' + '; '.join(sorted(set(err)))); sys.exit(1 if err else 0)
