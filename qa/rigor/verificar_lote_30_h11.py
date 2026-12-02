#!/usr/bin/env python3
"""Lote 30 · H11 «Límites de funciones trigonométricas» (v002, con las correcciones del segundo revisor, sección 2 ter, y del tercero, sección 2 quáter): comprobación de las cuentas de la hoja. Autocontenido.

EXACTO (sin decimales de máquina):
  · racionales con fractions.Fraction;
  · radicales en el cuerpo Q(√2, √3) (clase K: a + b√2 + c√3 + d√6 con a, b, c, d racionales, con producto e inverso);
  · múltiplos racionales de π llevados como fracción (π/6 + π/3 = π/2 se comprueba con fracciones);
  · valores notables de seno, coseno y tangente en los múltiplos de π/6 y π/4 (tabla propia, armada por simetrías y
    validada con sen² + cos² = 1 en K), con los que se recalcula CADA igualdad «=» de la hoja, de los rótulos y de las
    lecturas de las tres escenas. Toda igualdad «=» tiene que salir exacta; si no se puede comprobar exactamente es error
    (debió escribirse «≈», regla B5).
NUMÉRICO (math, con tolerancia):
  · cada «≈»: el decimal escrito tiene que ser el redondeo del valor a esa cantidad de decimales (y no ser exacto);
  · senos, cosenos y tangentes de ángulos decimales (sen 0,72, tan 1,56, …);
  · las desigualdades de las demostraciones en rejilla: |sen x| ≤ |x|, |1 − cos x| ≤ |x|, cateto ≤ cuerda ≤ arco,
    |sen x − sen a| ≤ 2|x − a|, |cos x − cos a| ≤ 2|x − a|, las fórmulas de la suma, y δ = ε/2;
  · la tabla exacta de valores notables se contrasta además con math.sin y math.cos (segundo camino).
Las lecturas, el registro y los rótulos de las escenas se obtienen de su código real (node), en todos los pasos y en las
nueve posiciones del deslizador. Lo que el código no puede comprobar se dice al final.
v002 (corrección tras el revisor independiente): además se comprueba la continuación de cada cadena «&=» de los bloques
alineados (cada línea contra la anterior), el orden «símbolo → se lee» en la primera aparición, las dos imprecisiones
corregidas (sen² + cos² = 1 sobre los ejes; el pie H en la mitad de OA, por cuenta), los despejes del ejercicio C y la
tabla de posiciones de los rótulos de la escena 3.
v003 (pregunta 6 y reglas H17 y 26): sección 7: cada línea de las lecturas de trig-vivo es una sola operación y lleva su nombre
en la línea de arriba; las trece reglas de las cuentas del aviso, con sus condiciones (q y w distintos de 0; 0 dividido por un
número distinto de 0; resta de fracciones de igual denominador; amplificar); el lienzo lleva solo el gráfico (sin franja, sin
pregunta, sin registro, sin pie) y su letra es de 15 px (13 px en teléfono).
Para sembrar errores: variable de entorno H11_PARTES = carpeta con copias de 11.art.html, 11.scene.js y los ayudantes."""
from fractions import Fraction as Fr
import json, math, os, pathlib, re, shutil, subprocess, sys
err = []; N = [0]; CNT = {'exactas': 0, 'aprox': 0, 'orden': 0, 'sin_evaluar': 0}
def ok(c, m):
    N[0] += 1
    if not c: err.append(m)
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PARTES = pathlib.Path(os.environ.get('H11_PARTES') or (RAIZ/'taller'/'src'/'l30'/'partes'))
A = re.sub(r'<style>.*?</style>\n?', '', (PARTES/'11.art.html').read_text(encoding='utf-8'), flags=re.S); E = (PARTES/'11.scene.js').read_text(encoding='utf-8')
def _nr(z): return re.sub(r'^(y )?que,? ', '', z).lower()
def dice(*frases):
    for f in frases: ok(f in A or _nr(f) in A.lower(), 'la hoja no trae: ' + f)   # v004: las reglas del aviso van en lista (empiezan con mayúscula, sin «que»)
def _esq(t):
    """esqueleto de una fórmula alineada: sin los comentarios (a la derecha o en línea aparte), sin marcas de alineación y sin espacios"""
    t = re.sub(r'&&.*?(?=\\\\|\\end\{aligned\}|$)', '', t, flags=re.S)
    t = re.sub(r'\\\\\s*&\\q?quad\s*\\text.*?(?=\\\\|\\end\{aligned\}|$)', '', t, flags=re.S)
    return re.sub(r'\\q?quad|\s|&|\\\\', '', t)
def dice2(*frases):
    for f in frases: ok(f in A or _esq(f) in ESQ_A, 'la hoja no trae (sin contar comentarios ni alineación): ' + f)
ESQ_A = _esq(A)

# ───────── 0) aritmética exacta: el cuerpo Q(√2, √3) ─────────
class K:
    """a + b√2 + c√3 + d√6, con coeficientes racionales exactos"""
    __slots__ = ('c',)
    def __init__(self, a=0, b=0, c=0, d=0): self.c = (Fr(a), Fr(b), Fr(c), Fr(d))
    def __add__(s, o): return K(*[x + y for x, y in zip(s.c, o.c)])
    def __sub__(s, o): return K(*[x - y for x, y in zip(s.c, o.c)])
    def __neg__(s): return K(*[-x for x in s.c])
    def __mul__(s, o):
        a, b, c, d = s.c; e, f, g, h = o.c
        return K(a*e + 2*b*f + 3*c*g + 6*d*h, a*f + b*e + 3*c*h + 3*d*g, a*g + c*e + 2*b*h + 2*d*f, a*h + d*e + b*g + c*f)
    def conj3(s): a, b, c, d = s.c; return K(a, b, -c, -d)      # √3 → −√3
    def conj2(s): a, b, c, d = s.c; return K(a, -b, c, -d)      # √2 → −√2
    def inv(s):
        n = s*s.conj3(); assert n.c[2] == 0 and n.c[3] == 0     # queda en Q(√2)
        m = n*n.conj2(); assert m.c[1] == m.c[2] == m.c[3] == 0 # queda en Q
        if m.c[0] == 0: raise ZeroDivisionError('división por 0')
        r = s.conj3()*n.conj2(); return K(*[x/m.c[0] for x in r.c])
    def __truediv__(s, o): return s*o.inv()
    def __eq__(s, o): return s.c == o.c
    def __hash__(s): return hash(s.c)
    def rac(s): return s.c[1] == s.c[2] == s.c[3] == 0
    def __float__(s): a, b, c, d = s.c; return float(a) + float(b)*math.sqrt(2) + float(c)*math.sqrt(3) + float(d)*math.sqrt(6)
    def __repr__(s): return 'K%s' % (tuple(str(x) for x in s.c),)
UNO, CERO, R2, R3 = K(1), K(0), K(0, 1), K(0, 0, 1)
ok(R2*R2 == K(2) and R3*R3 == K(3) and R2*R3 == K(0, 0, 0, 1) and (UNO/R2) == K(0, Fr(1, 2)) and (UNO/R3) == K(0, 0, Fr(1, 3)) and (K(1, 1, 1, 1)*K(1, 1, 1, 1).inv()) == UNO, 'K: producto e inverso')
def raizK(k):
    """raíz cuadrada exacta de un racional no negativo, si cae en Q(√2, √3); si no, None"""
    if not k.rac() or k.c[0] < 0: return None
    q = k.c[0]; n = q.numerator*q.denominator
    for base, e in ((1, UNO), (2, R2), (3, R3), (6, R2*R3)):
        if n % base == 0:
            r = math.isqrt(n//base)
            if r*r*base == n: return e*K(Fr(r, q.denominator))
    return None
# valores notables exactos: sen y cos de k·π/12 para k múltiplo de 2 o de 3 (ángulos de 30° y de 45°), por simetrías
S1 = {0: CERO, 2: K(Fr(1, 2)), 3: K(0, Fr(1, 2)), 4: K(0, 0, Fr(1, 2)), 6: UNO}     # sen en el I cuadrante: 0, 1/2, √2/2, √3/2, 1
def senK(k):
    k %= 24
    if k > 12: return -senK(24 - k)          # sen(2π − t) = −sen t
    if k > 6: return senK(12 - k)            # sen(π − t) = sen t
    return S1.get(k)
def cosK(k): return senK(k + 6)              # cos t = sen(t + π/2)
for k in range(-48, 49):
    if k % 2 == 0 or k % 3 == 0:
        s, c = senK(k), cosK(k)
        ok(s is not None and c is not None and s*s + c*c == UNO, 'tabla: sen² + cos² = 1 exacto en %dπ/12' % k)
        ok(abs(float(s) - math.sin(k*math.pi/12)) < 1e-12 and abs(float(c) - math.cos(k*math.pi/12)) < 1e-12, 'tabla: valor exacto contra math en %dπ/12' % k)
        ok(senK(-k) == -s and cosK(-k) == c and senK(12 - k) == s and cosK(12 - k) == -c, 'tabla: reflejos (−t y π − t) en %dπ/12' % k)

class V:
    """valor con tres caras: exacto en K (k), múltiplo racional de π (pim) y decimal de máquina (f)"""
    def __init__(s, k=None, pim=None, f=None):
        s.k, s.pim = k, pim
        if pim is not None and pim == 0: s.k, s.pim = CERO, None
        s.f = float(s.k) if s.k is not None else (float(s.pim)*math.pi if s.pim is not None else f)
    def exacto(s): return s.k is not None or s.pim is not None
    def __add__(s, o):
        if s.k is not None and o.k is not None: return V(k=s.k + o.k)
        if s.pim is not None and o.pim is not None: return V(pim=s.pim + o.pim)
        if s.k is not None and s.k == CERO and o.pim is not None: return V(pim=o.pim)
        if o.k is not None and o.k == CERO and s.pim is not None: return V(pim=s.pim)
        return V(f=s.f + o.f)
    def __neg__(s): return V(k=-s.k) if s.k is not None else (V(pim=-s.pim) if s.pim is not None else V(f=-s.f))
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        if s.k is not None and o.k is not None: return V(k=s.k*o.k)
        if s.k is not None and s.k.rac() and o.pim is not None: return V(pim=s.k.c[0]*o.pim)
        if o.k is not None and o.k.rac() and s.pim is not None: return V(pim=o.k.c[0]*s.pim)
        return V(f=s.f*o.f)
    def __truediv__(s, o):
        if o.f == 0: raise ZeroDivisionError('división por 0')
        if s.k is not None and o.k is not None: return V(k=s.k/o.k)
        if s.pim is not None and o.k is not None and o.k.rac(): return V(pim=s.pim/o.k.c[0])
        if s.pim is not None and o.pim is not None: return V(k=K(s.pim/o.pim))
        return V(f=s.f/o.f)
    def pot(s, n):
        r = V(k=UNO)
        for _ in range(n): r = r*s
        return r
    def igual(s, o): return (s.k == o.k) if (s.k is not None and o.k is not None) else ((s.pim == o.pim) if (s.pim is not None and o.pim is not None) else None)
def trig(nom, v):
    """seno, coseno, tangente, secante, cosecante y cotangente: exactos en los ángulos notables; si no, de máquina"""
    p = Fr(0) if (v.k is not None and v.k == CERO) else v.pim
    if p is not None and (p*12).denominator == 1 and ((p*12) % 2 == 0 or (p*12) % 3 == 0):
        k = int(p*12); s, c = V(k=senK(k)), V(k=cosK(k))
    else: s, c = V(f=math.sin(v.f)), V(f=math.cos(v.f))
    uno = V(k=UNO)
    return {'sen': lambda: s, 'cos': lambda: c, 'tan': lambda: s/c, 'sec': lambda: uno/c, 'cosec': lambda: uno/s, 'cot': lambda: c/s}[nom]()

# ───────── analizador de expresiones numéricas en TeX ─────────
class NoNum(Exception): pass
TOK = re.compile(r'\s+|(?P<num>\d+(?:\{,\}\d+)?)|(?P<frac>\\[dt]?frac)|(?P<sqrt>\\sqrt)|(?P<pi>\\pi(?![a-zA-Z]))|(?P<mul>\\cdot(?![a-zA-Z]))|\\operatorname\{(?P<op>sen|cosec)\}|\\(?P<fn>cos|tan|sec|cot)(?![a-zA-Z])|(?P<sym>[-+(){}^|])')
def tokens(t):
    t = re.sub(r'\\left|\\right|\\big|\\!|\\,|\\ ', ' ', t); out = []; i = 0
    while i < len(t):
        m = TOK.match(t, i)
        if not m or m.end() == i: raise NoNum(t[i:i + 12])
        i = m.end()
        if m.lastgroup is None: continue
        g = m.lastgroup; out.append(('fn', m.group(g)) if g in ('op', 'fn') else (g, m.group(g)))
    return out
class P:
    def __init__(s, toks): s.t = toks; s.i = 0
    def ve(s): return s.t[s.i] if s.i < len(s.t) else (None, None)
    def toma(s, sym=None):
        tk = s.ve()
        if tk[0] is None or (sym is not None and tk != ('sym', sym)): raise NoNum('se esperaba %s' % sym)
        s.i += 1; return tk
    def expr(s):
        v = s.term()
        while s.ve() in (('sym', '+'), ('sym', '-')):
            o = s.toma()[1]; w = s.term(); v = v + w if o == '+' else v - w
        return v
    def term(s):
        v = s.unario()
        while True:
            tk = s.ve()
            if tk[0] == 'mul': s.toma(); v = v*s.unario()
            elif tk[0] in ('pi', 'sqrt', 'fn') or tk == ('sym', '('): v = v*s.potencia()     # producto sin signo: 2π, 2√3, (…)(…)
            else: return v
    def unario(s):
        if s.ve() == ('sym', '-'): s.toma(); return -s.unario()
        return s.potencia()
    def exponente(s):
        s.toma('^'); tk = s.toma()
        if tk == ('sym', '{'): n = s.toma(); s.toma('}')
        else: n = tk
        if n[0] != 'num' or '{' in n[1]: raise NoNum('exponente')
        return int(n[1])
    def potencia(s):
        v = s.atomo()
        if s.ve() == ('sym', '^'): v = v.pot(s.exponente())
        return v
    def grupo(s): s.toma('{'); v = s.expr(); s.toma('}'); return v
    def atomo(s):
        g, x = s.toma()
        if g == 'num': return V(k=K(Fr(x.replace('{,}', '.'))))
        if g == 'pi': return V(pim=Fr(1))
        if g == 'frac': a = s.grupo(); b = s.grupo(); return a/b
        if g == 'sqrt':
            a = s.grupo()
            if a.f < 0: raise NoNum('raíz de negativo')
            r = raizK(a.k) if a.k is not None else None
            return V(k=r) if r is not None else V(f=math.sqrt(a.f))
        if g == 'fn':
            n = s.exponente() if s.ve() == ('sym', '^') else 1
            return trig(x, s.unario()).pot(n)
        if (g, x) == ('sym', '('): v = s.expr(); s.toma(')'); return v
        if (g, x) == ('sym', '{'): v = s.expr(); s.toma('}'); return v
        if (g, x) == ('sym', '|'):
            v = s.expr(); s.toma('|')
            return (v if v.f >= 0 else -v)
        raise NoNum(x)
def valor(t):
    p = P(tokens(t)); v = p.expr()
    if p.i != len(p.t): raise NoNum('sobra')
    return v
def K_de(t):
    v = valor(t); assert v.k is not None, 'no exacto: ' + t; return v.k
# pruebas del analizador
ok(K_de('\\dfrac{\\frac{1}{2}}{\\frac{\\sqrt{3}}{2}}') == UNO/R3 == K_de('\\dfrac{\\sqrt{3}}{3}') and K_de('\\sqrt{\\dfrac{3}{4}}') == K_de('\\dfrac{\\sqrt{3}}{2}') and K_de('|{-0{,}78}|') == K(Fr('0.78')) and K_de('1-\\left(\\dfrac{1}{2}\\right)^{2}') == K(Fr(3, 4)) and K_de('\\operatorname{sen}^{2}\\dfrac{\\pi}{6}') == K(Fr(1, 4)) and K_de('\\cos\\dfrac{3\\pi}{2}') == CERO and K_de('\\tan\\dfrac{\\pi}{3}') == R3 and valor('\\dfrac{\\pi}{6}+\\dfrac{2\\pi}{6}').pim == Fr(1, 2) and valor('\\operatorname{sen}0{,}72').k is None and K_de('\\dfrac{2}{-\\sqrt{3}}') == -K(2)/R3 and K_de('0{,}78^{2}') == K(Fr('0.6084')), 'analizador de TeX: casos de prueba')
for malo in ('x+1', '\\tan\\dfrac{\\pi}{2}', '2\\,3', 'h(0)'):
    try: valor(malo); ok(False, 'analizador: debió rechazar ' + malo)
    except (NoNum, ZeroDivisionError): ok(True, '')

LIT = re.compile(r'\s*\{?(-?)\s*(\d+)(?:\{,\}(\d+))?\}?\s*$')
REL = re.compile(r'(=|\\approx(?![a-zA-Z])|\\le(?![a-zA-Z])|\\ge(?![a-zA-Z])|\\lt(?![a-zA-Z])|\\gt(?![a-zA-Z])|\\ne(?![a-zA-Z]))')
SEP = re.compile(r'\\\\(?:\[[^\]]*\])?|&|;|\\qquad|\\quad|\\Longrightarrow|\\to(?![a-zA-Z])|\\ldots|:|(?<!\{),|\\ \\ ')
def piezas(t):
    t = re.sub(r'\\(?:begin|end)\{[a-z]+\}', ' ; ', t)
    t = re.sub(r'\\lim_\{[^{}]*\}', ' LIM ', t)
    t = re.sub(r'&(?=\s*(?:=|\\approx|\\le(?![a-zA-Z])|\\ge(?![a-zA-Z])|\\lt|\\gt))', ' ', t)   # la marca de alineación antes de un signo no separa
    t = re.sub(r'\\text(?:bf)?\{[^{}]*\}', ' ; ', t)
    return [p for p in SEP.split(t) if p.strip()]
def relaciones(et, formulas, minimo=0):
    """recorre las fórmulas; en cada pieza compara los lados numéricos vecinos según el signo que los une"""
    n0 = sum(CNT[z] for z in ('exactas', 'aprox', 'orden'))
    for mt in formulas:
        for pz in piezas(mt):
            part = REL.split(pz)
            if len(part) < 3: continue
            lados, ops = part[0::2], part[1::2]; vals = []
            for l in lados:
                try: vals.append(valor(l))
                except (NoNum, ZeroDivisionError, AssertionError): vals.append(None)
            idx = [i for i, v in enumerate(vals) if v is not None]
            if len(idx) < 2:
                if not lados[0].strip(): continue      # celda de tabla que empieza con el signo: se comprueba aparte, fila por fila
                if len(idx) == 1 and len(lados) == 2 and '\\approx' in ops and not re.search(r'[A-Za-z]', re.sub(r'\\[a-zA-Z]+(\{[a-z]+\})?', '', pz)): CNT['sin_evaluar'] += 1; ok(False, '%s: aproximación que no se pudo evaluar «%s»' % (et, pz.strip()))
                continue
            for a, b in zip(idx, idx[1:]):
                entre = ops[a:b]; L, Rr = vals[a], vals[b]; txt = pz.strip()
                if b - a > 1 and any(o not in ('=', '\\approx') for o in entre): continue      # hay letras en medio de una cadena de orden: no se compara
                op = '\\approx' if '\\approx' in entre else entre[0]
                if op == '=':
                    ig = L.igual(Rr); CNT['exactas'] += 1
                    ok(ig is True, '%s: igualdad %s «%s» (izquierda ≈ %.6g, derecha ≈ %.6g)' % (et, 'FALSA' if (ig is False or abs(L.f - Rr.f) > 1e-9) else 'no exacta: debió escribirse con ≈', txt, L.f, Rr.f))
                elif op == '\\approx':
                    CNT['aprox'] += 1; m = LIT.match(lados[b])
                    if m:
                        nd = len(m.group(3) or ''); lim = Fr(1, 2*10**nd); q = Rr.k.c[0]
                        if L.k is not None and L.k.rac(): bien = abs(L.k.c[0] - q) <= lim and L.k.c[0] != q
                        else: bien = abs(L.f - float(q)) < float(lim) - 1e-9 and (L.igual(Rr) is not True)
                        ok(bien, '%s: aproximación mal redondeada o que debió ser «=»: «%s» (el valor es %.8g)' % (et, txt, L.f))
                    else: ok(abs(L.f - Rr.f) <= 0.01*max(1.0, abs(L.f)) and L.igual(Rr) is not True, '%s: aproximación lejana «%s»' % (et, txt))
                else:
                    CNT['orden'] += 1; d = L.f - Rr.f; ig = L.igual(Rr)
                    if ig is True: d = 0.0
                    bien = {'\\le': d <= 1e-12, '\\ge': d >= -1e-12, '\\lt': d < -1e-12, '\\gt': d > 1e-12, '\\ne': ig is False or (ig is None and abs(d) > 1e-9)}[op]
                    ok(bien, '%s: comparación FALSA «%s» (%.8g contra %.8g)' % (et, txt, L.f, Rr.f))
    n = sum(CNT[z] for z in ('exactas', 'aprox', 'orden')) - n0
    ok(n >= minimo, '%s: se esperaban al menos %d relaciones numéricas y se hallaron %d' % (et, minimo, n))
    return n
def mates_de(h): return re.findall(r'\\\((.*?)\\\)', h, re.S) + re.findall(r'\\\[(.*?)\\\]', h, re.S)

# ───────── 1) molde de la hoja ─────────
T11, I11, C11, ESC = 'Límites de funciones trigonométricas', 'lim-trig', 'Límites por sustitución directa', ['trig-idea', 'trig-cota', 'trig-vivo']
ok(A.startswith('<!--file:H11_limites_de_funciones_trigonometricas.html-->\n<!--title:%s-->\n<!--id:%s-->\n<!--tab:H11 %s-->\n<article class="sheet" id="%s" data-hoja="L30 H11">' % (T11, I11, T11, I11)), 'H11 encabezado')
ok('<h1>%s</h1>' % T11 in A and '<li>Cursos</li>\n      <li>Cálculo diferencial 1ª parte</li>\n      <li>%s</li>\n      <li><b>%s</b></li>' % (C11, T11) in A, 'H11 título y ruta')
ok(A.rstrip().endswith('<footer>\n  <span class="status">CD-L30-H11 · v006 · Pendiente de APR</span>\n</footer>\n</article>') and A.count('class="status"') == 1 and 'APR de Óscar' not in A, 'H11 pie: código, versión y estado')
ok(re.findall(r'data-scene="([^"]+)"', A) == ESC and re.findall(r"OA\.scene\('([^']+)'", E) == ESC, 'H11 escenas')
for m in re.finditer(r'<div class="stage"', A): ok(A[:m.start()].rstrip().endswith('</ol>'), 'H11: falta «cómo leerla» justo antes de una animación')
ok(A.count('<p><b>Cómo leerla:</b></p>') == 3 and A.count('<ul class="keys">') == 3 and all(4 <= len(re.findall(r'<li>', A[m.end():A.index('</ol>', m.end())])) <= 5 for m in re.finditer(r'<p><b>Cómo leerla:</b></p>', A)), 'H11 cómo leerla (4 o 5 pasos) y claves')
ok(E.count('hold:3000') == 3 and E.count('dtQue(S,') == 0 and E.count('dtPasos(R.slice(0, k))') == 3 and E.count('oaReg(') == 0 and E.count('run:49000') == 1 and E.count('run:42000') == 1 and E.count('run:35000') == 1, 'H11 hold, lectura acumulada (fuera del lienzo), sin franja ni registro en el lienzo (v003, H17) y 7 s por paso')
ok(A.count('card k1') == 2 and A.count('card k2') == 1 and A.count('card k3') == 1 and all(A.count('prop p%d' % z) == 1 for z in range(1, 9)) and A.count('<div class="ex">') == 3 and A.count('<summary>Pista</summary>') == 3 and A.count('<summary>Solución paso a paso</summary>') == 3 and 'De la vida cotidiana' in A and '<b>Modelo:</b>' in A and A.count('class="why"') == 3 and 'Para tener en cuenta' in A and 'Aviso de rigor' in A and 'errores frecuentes' in A and A.count('<p class="lede">') == 1 and len(re.search(r'<p class="lede">(.*?)</p>', A, re.S).group(1)) < 1200, 'H11 recuadros, ejemplos, ejercicios, avisos y entradilla')
ok(re.findall(r'<span class="n">(\w)</span>', A) == ['A', 'B', 'C'], 'H11 ejercicios A, B y C')
ok(A.count('<b>Qué se demuestra.</b>') == 2 and A.count('<b>Cómo funciona el método.</b>') == 2 and A.index('<b>Qué se demuestra.</b>') < A.index('<b>Cómo funciona el método.</b>') < A.index('<b>Caso 1:'), 'H11: cada demostración dice antes qué demuestra y cómo (regla D3)')
SINTEX = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', ' ', A, flags=re.S)
ok(not re.search(r'\d\.\d', re.sub(r'<!--.*?-->', '', A)) and '\\sin' not in A and '\\sin' not in E and '\\csc' not in A and '\\tg' not in A and 'Math.sin' in E, 'H11 decimales con coma y «sen» para el seno')
ok(A.count('\\(') == A.count('\\)') and A.count('\\[') == A.count('\\]') and '\\\\(' not in A and '\\\\[' not in A, 'H11 delimitadores TeX balanceados')
for mt in mates_de(A):
    d = 0; bien = True
    for ch in mt:
        d += (ch == '{') - (ch == '}')
        if d < 0: bien = False
    ok(bien and d == 0 and mt.count('\\left') == mt.count('\\right') and mt.count('\\begin{') == mt.count('\\end{'), 'H11: llaves, \\left/\\right o entornos sin balancear en «%s»' % mt[:60])
    ok('<' not in mt and '>' not in mt, 'H11: < o > sueltos dentro de TeX (usar \\lt, \\gt): «%s»' % mt[:60])
ok(not re.search(r'\\(?:dfrac|frac|sqrt|operatorname|lim|cos|tan|pi|le|ge|approx|cdot)\b|\^\{|_\{', SINTEX), 'H11: LaTeX crudo fuera de los delimitadores: %s' % re.findall(r'.{20}(?:\\(?:dfrac|frac|sqrt|operatorname|lim|cos|tan|pi|le|ge|approx|cdot)\b|\^\{|_\{).{10}', SINTEX)[:3])
ok(not re.search(r'[=≈≤≥]|\bsen [a-zπ]\b|\bcos [a-zπ]\b', re.sub(r'<[^>]*>', ' ', SINTEX)), 'H11: una expresión escrita como texto plano en la hoja: %s' % re.findall(r'.{25}(?:[=≈≤≥]|\bsen [a-zπ]\b|\bcos [a-zπ]\b).{10}', re.sub(r'<[^>]*>', ' ', SINTEX))[:3])
ok(not re.search(r'\btramos?\b', A) and 'tramo' not in E, 'H11: se dice «trazo», no «tramo»')
ok(len(re.findall(r'se lee[n]? «', A)) >= 14 and all(z in A for z in ('se lee «pi»', 'se lee «theta»', 'se lee «seno de \\(x\\)»', 'se lee «seno al cuadrado de \\(x\\)»', 'se lee «valor absoluto de \\(u\\)»', 'se lee «menor o igual que»', 'se lee «épsilon»', 'se lee «delta»', 'se lee «aproximadamente igual a»', 'se lee «tangente de \\(x\\)»', 'se lee «distinto de»', 'se lee «límite cuando \\(x\\) tiende a \\(a\\)»', 'se lee «menor que»', 'se lee «mayor que»')), 'H11: cada símbolo con su «se lee»')
# lo usado sin demostrar, avisado en la hoja (regla B3)
for z in ('mide \\(2\\pi r\\)', 'el teorema de Pitágoras', 'suman \\(180\\) grados', 'no es más larga que el arco', 'no dependen del radio', 'es el reflejo, respecto del eje horizontal', 'reflejo respecto del eje vertical', 'las fórmulas de la suma de ángulos', '<b>desigualdad triangular</b>', 'hoja «Propiedades de límites»', 'hoja «Límites de combinaciones de funciones»', 'No se comprueba con números', 'hoja «Límites indefinidos por sustitución directa»', 'tiene su propia hoja, con el teorema del sándwich'):
    ok(z in A, 'H11 aviso de rigor: falta «%s»' % z)
ok(A.count('sin demostrar') >= 12 and '\\dfrac{\\operatorname{sen}x}{x}' in A and A.count('\\dfrac{\\operatorname{sen}x}{x}') == 1 and '\\infty' not in A, 'H11: avisos «sin demostrar»; sen x / x solo se menciona; sin límites al infinito')

# ───────── 2) todas las relaciones numéricas de la hoja, recalculadas ─────────
NH = relaciones('hoja', mates_de(A), 340)

dec = lambda q, nd=2: ('%.*f' % (nd, q)).replace('.', '{,}')
def red(x, nd): return dec(math.floor(abs(x)*10**nd + 0.5)/10**nd*(1 if x >= 0 else -1), nd)
# ───────── 2 bis) v002: cadenas alineadas, lecturas en la primera aparición y lo corregido tras el revisor ─────────
def cadenas(et, formulas, minimo=0):
    """en cada bloque alineado, una línea que empieza con el signo («&=», «&\approx») se compara con el último lado numérico de la línea anterior"""
    n0 = sum(CNT[z] for z in ('exactas', 'aprox', 'orden')); hechas = 0
    for mt in formulas:
        if '\\begin{aligned}' not in mt: continue
        cuerpo = mt.split('\\begin{aligned}', 1)[1].rsplit('\\end{aligned}', 1)[0]; ultimo = None
        for linea in re.split(r'\\\\(?:\[[^\]]*\])?', cuerpo):
            l = linea.split('&&', 1)[0].strip()
            if not l or re.match(r'^&?\s*\\q?quad\s*\\text', l): continue          # línea de comentario: no corta la cadena
            l = re.sub(r'^&\s*\\quad', '&', l)
            part = REL.split(l.replace('&', ' ')); lados, ops = part[0::2], part[1::2]
            if len(lados) < 2: ultimo = None; continue
            def num(t):
                try: valor(t); return True
                except (NoNum, ZeroDivisionError, AssertionError): return False
            if not lados[0].strip():
                if ultimo is not None and num(lados[1]) and ops[0] in ('=', '\\approx'):
                    relaciones(et + ' (cadena)', [ultimo + ops[0] + lados[1]]); hechas += 1
                if not num(lados[1]): ultimo = None
            fin = [t for t in lados if t.strip() and num(t)]
            if lados[-1].strip() and num(lados[-1]): ultimo = lados[-1]
            elif lados[0].strip() or not fin: ultimo = None
    ok(hechas >= minimo, '%s: se esperaban al menos %d continuaciones de cadena y se comprobaron %d' % (et, minimo, hechas))
    return hechas
NC = cadenas('hoja', re.findall(r'\\\[(.*?)\\\]', A, re.S), 23)
# prueba del comprobador de cadenas: una cadena buena pasa y una mala se detecta
_e = len(err); cadenas('prueba', ['\\begin{aligned}\\tan\\dfrac{\\pi}{6}&=\\dfrac{\\frac{1}{2}}{\\frac{\\sqrt{3}}{2}}&&\\text{x}\\\\ &=\\dfrac{1}{\\sqrt{3}}\\\\ &\\approx 0{,}58\\end{aligned}'], 2); ok(len(err) == _e, 'comprobador de cadenas: rechazó una cadena correcta')
cadenas('prueba', ['\\begin{aligned}\\tan\\dfrac{\\pi}{6}&=\\dfrac{\\frac{1}{2}}{\\frac{\\sqrt{3}}{2}}\\\\ &=\\dfrac{2}{\\sqrt{3}}\\end{aligned}']); _malo = len(err) > _e; del err[_e:]; ok(_malo, 'comprobador de cadenas: no detectó una cadena falsa')
# pregunta 10: cada símbolo se lee donde aparece por primera vez (la lectura está antes, o a lo más un párrafo después)
def primero(patron, lectura, margen=700):
    m = re.search(patron, A); j = A.find(lectura)
    ok(bool(m) and j >= 0 and j - m.start() <= margen, 'lectura tardía o ausente: «%s» debe ir junto a la primera aparición del símbolo (símbolo en %s, lectura en %s)' % (lectura, m.start() if m else None, j))
for patron, lectura in ((r'\\lim_', 'se lee «límite cuando \\(x\\) tiende a \\(a\\)»'), (r'\\operatorname\{sen\}', 'se lee «seno de \\(x\\)»'), (r'\\cos(?![a-z])', '«coseno de \\(x\\)»'), (r'\\\(\|', 'se lee «valor absoluto de \\(u\\)»'),
                        (r'\\le(?![a-z])', 'se lee «menor o igual que»'), (r'\\varepsilon', 'se lee «épsilon»'), (r'\\sqrt', 'se lee «raíz cuadrada de»'), (r"P'", 'se lee «P prima»'), (r'f\(x\)', 'se lee «f de \\(x\\)»'), (r'g\(x\)', 'se lee «g de \\(x\\)»'),
                        (r'\\approx', 'se lee «aproximadamente igual a»'), (r'\\pi', 'se lee «pi sextos'), (r'\\theta', 'se lee «theta»'), (r'\\delta', 'se lee «delta»'), (r'\\lt', 'se lee «menor que»'), (r'\\gt', 'se lee «mayor que»'), (r'\\ge(?![a-z])', '«mayor o igual que»'),
                        (r'\\ne(?![a-z])', 'se lee «distinto de»'), (r'\\tan', 'se lee «tangente de \\(x\\)»'), (r'\\sec', '«secante de \\(x\\)»'), (r'\\operatorname\{cosec\}', '«cosecante de \\(x\\)»'), (r'\\cot', '«cotangente de \\(x\\)»'),
                        (r'\\cdot', 'es el signo de multiplicar'), (r'\^\{2\}', 'al cuadrado'), (r'\\operatorname\{sen\}\^\{2\}', 'se lee «seno al cuadrado de \\(x\\)»')):
    primero(patron, lectura, 900 if 'distinto' in lectura else 700)
ok(A.index('<b>límite</b> de una función') < A.index('\\[\\lim_{x\\to a}') and A.index('<b>abscisa</b>') < A.index('class="stage"') and A.index('(el cuarto de arriba a la derecha)') < A.index('class="stage"') and A.index('(los <b>catetos</b>)') < A.index('<b>Caso 1:') and A.index('(la <b>hipotenusa</b>)') < A.index('<b>Caso 1:'), 'términos explicados en su primera aparición: límite, abscisa, cuadrante, catetos, hipotenusa')
# imprecisión 1: sen² + cos² = 1 también cuando P está sobre un eje (los cuatro puntos, con su cuenta)
dice2('<b>Si \\(P\\) no está en un eje,</b>', '<b>Si \\(P\\) está en un eje,</b>', 'En \\((1,\\ 0)\\): \\(1^{2}+0^{2}=1\\).', 'En \\((-1,\\ 0)\\): \\((-1)^{2}+0^{2}=1\\).', 'En \\((0,\\ 1)\\): \\(0^{2}+1^{2}=1\\).', 'En \\((0,\\ -1)\\): \\(0^{2}+(-1)^{2}=1\\).', '|\\cos x|^{2}+|\\operatorname{sen}x|^{2}&=1^{2}', 'para todo ángulo \\(x\\)')
ok([(cosK(k), senK(k)) for k in (0, 12, 6, 18)] == [(UNO, CERO), (-UNO, CERO), (CERO, UNO), (CERO, -UNO)] and all((cosK(k) == CERO or senK(k) == CERO) == (k % 6 == 0) for k in range(0, 24) if k % 2 == 0 or k % 3 == 0), 'los puntos del círculo que están sobre un eje son esos cuatro (tabla exacta)')
for i in range(0, 6284):
    x = i/1000.0
    if abs(math.cos(x)) < 5e-4 or abs(math.sin(x)) < 5e-4: ok(min(abs(x - z) for z in (0, math.pi/2, math.pi, 3*math.pi/2, 2*math.pi)) < 1e-3, 'un punto sobre un eje fuera de 0, π/2, π, 3π/2 (rejilla): x = %s' % x)
# imprecisión 2: el pie H queda en la mitad de OA por cuenta (m² = (1 − m)² da m = 1/2), no «tomado de la figura»
dice2('OH^{2}+PH^{2}&=1&&\\text{Pitágoras en }OHP\\\\ OH^{2}&=1-PH^{2}&&\\text{se resta }PH^{2}', 'HA^{2}+PH^{2}&=1&&\\text{Pitágoras en }AHP\\\\ HA^{2}&=1-PH^{2}&&\\text{se resta }PH^{2}', '\\(OH=|m|\\)', '\\(HA=|1-m|\\)', 'm^{2}&=(1-m)^{2}&&\\text{se reemplaza}\\\\ m^{2}&=1-2m+m^{2}&&\\text{se desarrolla}\\\\ 0&=1-2m&&\\text{se resta }m^{2}\\\\ 2m&=1&&\\text{se suma }2m\\\\ m&=\\dfrac{1}{2}&&\\text{se divide por }2', '&=1-m-m+m^{2}\\\\ &\\qquad\\text{menos por menos: }(-m)\\cdot(-m)=m^{2}\\\\ &=1-2m+m^{2}\\\\ &\\qquad -m-m=-2m', 'eso no se tomó de la figura: salió de la cuenta', 'El punto \\(H\\) no es \\(O\\)', 'y no es \\(A\\)')
ok('OH+HA=1' not in A and 'entonces \\(OH=HA\\), y como' not in A, 'π/3: ya no se supone que H cae entre O y A')
for q in [Fr(i, 16) for i in range(-48, 49)]:
    ok((1 - q)**2 == (1 - q)*(1 - q) == 1 - q - q + q**2 == 1 - 2*q + q**2 and ((q**2 == (1 - q)**2) == (q == Fr(1, 2))) and ((0 == 1 - 2*q) == (q == Fr(1, 2))), 'm² = (1 − m)² solo si m = 1/2 (exacto), m = %s' % q)
_P = (math.cos(math.pi/3), math.sin(math.pi/3)); _H = (_P[0], 0.0)
ok(abs(math.dist((0, 0), _H)**2 + math.dist(_P, _H)**2 - 1) < 1e-12 and abs(math.dist((1, 0), _H)**2 + math.dist(_P, _H)**2 - 1) < 1e-12 and abs(math.dist((0, 0), _H) - math.dist((1, 0), _H)) < 1e-12 and 0.4 < _H[0] < 0.6 and cosK(4) == K(Fr(1, 2)), 'π/3: los dos triángulos rectángulos OHP y AHP, y OH = HA (numérico)')
dice2('\\operatorname{sen}^{2}\\dfrac{\\pi}{3}+\\cos^{2}\\dfrac{\\pi}{3}&=1&&\\text{la relación}', '\\operatorname{sen}^{2}\\dfrac{\\pi}{3}&=1-\\dfrac{1}{4}&&\\text{se resta }\\dfrac{1}{4}', '\\operatorname{sen}\\dfrac{\\pi}{3}&=\\sqrt{\\dfrac{3}{4}}&&\\text{raíz cuadrada}', '\\(1-\\dfrac{1}{4}=\\dfrac{4}{4}-\\dfrac{1}{4}=\\dfrac{3}{4}\\)', '\\cos^{2}\\dfrac{\\pi}{6}&=1-\\dfrac{1}{4}&&\\text{se resta }\\dfrac{1}{4}', '\\cos\\dfrac{\\pi}{6}&=\\sqrt{\\dfrac{3}{4}}&&\\text{raíz cuadrada}', "1&=2\\cdot\\operatorname{sen}\\dfrac{\\pi}{6}&&\\text{porque }PP'=1\\\\ \\dfrac{1}{2}&=\\operatorname{sen}\\dfrac{\\pi}{6}&&\\text{se divide por }2", 't&=\\sqrt{\\dfrac{1}{2}}&&\\text{raíz cuadrada}')
ok(A.count('se toma el valor positivo') >= 3 and 'su seno es positivo (se toma de la figura)' in A and 'su coseno es positivo (se toma de la figura)' in A, 'el porqué del signo positivo de cada raíz')
# pregunta 4: lo tomado de la figura, en el aviso de rigor
AV = A[A.index('Aviso de rigor'):A.index('<h2>De dónde sale, con números</h2>')]
for z in ('su punto \\(P\\) está por encima del eje horizontal y \\(\\operatorname{sen}x\\) es positivo', 'a la derecha del eje vertical y su coseno es positivo', 'Cómo se leen los símbolos de este aviso', '(constante, es decir, el límite de un número fijo, que no cambia con \\(x\\), es ese número; suma, resta, múltiplo constante, producto y cociente'):
    ok(z in AV, 'aviso de rigor (v002): falta «%s»' % z)
ok(AV.index('se lee «valor absoluto de') < AV.index('|\\operatorname{sen}x|\\le |x|') and AV.index('se lee «épsilon»') < AV.index('para todo \\(\\varepsilon\\)'), 'aviso de rigor: las lecturas van antes del primer uso')
# pregunta 6: una operación o propiedad por línea, nombrada (las líneas que el revisor marcó y las demás que se separaron)
ok('triangular y producto' not in A and 'Se toma valor absoluto y se usa la desigualdad triangular' not in A and '|=|\\operatorname{sen}(-x)|\\\\' not in A, 'pregunta 6: quedan líneas con dos operaciones de las marcadas por el revisor')
dice2('<li>Se toma valor absoluto en los dos lados (dos números iguales tienen el mismo valor absoluto):', '<li>Desigualdad triangular, \\(|p+q|\\le |p|+|q|\\), con', '\\le |h|+|h|&&\\text{las dos cotas}\\\\ &=2\\cdot |h|&&\\text{se suman}\\\\ &=2\\cdot |x-a|&&\\text{porque }h=x-a',
     '&\\le |\\cos a\\cdot(\\cos h-1)|+|{-\\operatorname{sen}a\\cdot\\operatorname{sen}h}|\\\\ &\\qquad\\text{desigualdad triangular}', '&=|\\cos a|\\cdot |\\cos h-1|+|\\operatorname{sen}a|\\cdot |\\operatorname{sen}h|\\\\ &\\qquad\\text{valor absoluto del producto}', '&\\le |h|+|h|\\\\ &\\qquad\\text{las dos cotas}\\\\ &=2\\cdot |h|\\\\ &\\qquad\\text{se suman}\\\\ &=2\\cdot |x-a|\\\\ &\\qquad\\text{porque }h=x-a',
     '&=|{-\\operatorname{sen}x}|&&\\text{opuesto}\\\\ &=|\\operatorname{sen}(-x)|&&\\text{reflejo}\\\\ &\\le |{-x}|&&\\text{cota para }-x\\\\ &=|x|&&\\text{opuesto}', '&\\qquad\\text{propiedad de la suma}', '&\\qquad\\text{propiedad de la resta}', '&\\qquad\\text{múltiplo constante}', '&\\qquad\\text{límite de la constante}')
ok(A.count('<li>', A.index('<b>Primera parte, para el seno.</b>'), A.index('<b>Segunda parte, para el seno.</b>')) == 9 and 'igual que en los pasos 4 a 9 del seno' in A, 'la primera parte del seno tiene 9 pasos, y el coseno remite a los pasos 4 a 9')
for a in [i/7.0 for i in range(-30, 31)]:
    for h in (0.3, -0.7, 1.9, -2.6):
        co_ = [abs(math.cos(a + h) - math.cos(a)), abs(math.cos(a)*(math.cos(h) - 1) - math.sin(a)*math.sin(h)), abs(math.cos(a)*(math.cos(h) - 1)) + abs(-math.sin(a)*math.sin(h)), abs(math.cos(a))*abs(math.cos(h) - 1) + abs(math.sin(a))*abs(math.sin(h)), abs(math.cos(h) - 1) + abs(math.sin(h)), abs(1 - math.cos(h)) + abs(math.sin(h)), abs(h) + abs(h), 2*abs(h)]
        ok(abs(co_[0] - co_[1]) < 1e-12 and co_[1] <= co_[2] + 1e-12 and abs(co_[2] - co_[3]) < 1e-12 and co_[3] <= co_[4] + 1e-12 and abs(co_[4] - co_[5]) < 1e-12 and co_[5] <= co_[6] + 1e-12 and co_[6] == co_[7], 'cadena del coseno, línea por línea, en a = %s, h = %s' % (a, h))
# preguntas 7 y 8: el modelo del ejercicio C, despejado, y el origen de la inclinación
dice2('\\operatorname{sen}x&=\\dfrac{v}{r}&&\\text{definición}\\\\ r\\cdot\\operatorname{sen}x&=v&&\\text{se multiplica por }r\\\\ v&=10\\operatorname{sen}x&&\\text{se reemplaza }r=10', '\\cos x&=\\dfrac{w}{r}&&\\text{definición}\\\\ r\\cdot\\cos x&=w&&\\text{se multiplica por }r\\\\ w&=10\\cos x&&\\text{se reemplaza }r=10',
     '\\(g(x)=12+v=12+10\\operatorname{sen}x\\)', 'p(x)&=\\dfrac{10\\operatorname{sen}x}{10\\cos x}&&\\text{sube / avanza}\\\\ &=\\dfrac{\\operatorname{sen}x}{\\cos x}&&\\text{se simplifica el }10\\\\ &=\\tan x&&\\text{definición de tangente}', 'Condición: \\(\\cos x\\ne 0\\).', 'lo que sube dividido por lo que avanza')
for i in range(-300, 301):
    x = i/37.0
    if abs(math.cos(x)) > 1e-6: ok(abs((10*math.sin(x))/(10*math.cos(x)) - math.tan(x)) < 1e-9*max(1, abs(math.tan(x))), 'inclinación del brazo: 10 sen x / (10 cos x) = tan x en x = %s' % x)
# nota de redondeo: los valores «con más decimales»
ok(red(math.cos(3.1)/math.sin(3.1), 2) == '-24{,}03' and red(math.cos(3.2)/math.sin(3.2), 2) == '17{,}10' and red(2*math.sin(1.56) + 3*math.cos(1.56), 4) == '2{,}0323' and red(math.sin(1.04)*math.cos(1.04), 4) == '0{,}4366' and red(1/math.sin(0.1), 2) == '10{,}02', 'nota de redondeo: cot 3,1 ≈ −24,03; cot 3,2 ≈ 17,10; 2,0323; 0,4366; cosec 0,1 ≈ 10,02')
dice2('\\(\\cot 3{,}1\\approx -24{,}03\\)', '\\(\\cot 3{,}2\\approx 17{,}10\\)', 'las cuentas con datos redondeados', '\\(\\dfrac{-1{,}00}{0{,}04}=-25\\)', '\\(\\operatorname{cosec}0{,}1\\approx 10{,}02\\)')

# ───────── 2 ter) v002, segundo revisor independiente: imprecisiones 1 a 5 y preguntas 4, 5, 6, 9 y 10 ─────────
# imprecisión 1: «en un eje» para pertenecer al eje; «por encima del eje horizontal» / «a la derecha del eje vertical» para la posición
for z in ('sobre el eje', 'sobre un eje', 'sobre ese eje', 'sobre los ejes', 'Sobre los ejes', 'sobre la punta del eje'):
    ok(z not in A and z not in E, '«%s»: debe decir «en el eje» (pertenecer) o «por encima del eje» (posición)' % z)
dice('<li><b>En los ejes.</b>', '<li>Valor en los ejes:', 'porque \\(P\\) no está en el eje vertical', 'así que \\(P\\) está por encima del eje horizontal y su seno es positivo (se toma de la figura)', '\\(P\\) está por encima del eje horizontal (se toma de la figura), y \\(\\operatorname{sen}x\\) es positivo', 'así que \\(P\\) está a la derecha del eje vertical y su coseno es positivo', 'el asiento pasa justo por encima del eje de la rueda')
ok(A.count('por encima del eje horizontal') >= 6 and 'en el eje' in E and 'por encima de la punta del eje' in E, 'imprecisión 1: la posición se dice «por encima del eje horizontal»')
# imprecisión 2: antes de la resta de π/6 se dice que P es el punto de arriba (sen π/6 > 0, tomado de la figura y avisado)
_i2 = 'El ángulo \\(\\dfrac{\\pi}{6}\\) está entre \\(0\\) y \\(\\pi\\), así que \\(P\\) está por encima del eje horizontal y \\(\\operatorname{sen}\\dfrac{\\pi}{6}\\) es positivo (se toma de la figura; está avisado en el aviso de rigor). Entonces \\(P\\) es el punto de arriba y \\(P\'\\), el de abajo'
dice(_i2); ok(_i2 in A and A.index(_i2) < A.index('\\text{arriba menos abajo}') and 0 < math.pi/6 < math.pi and senK(2) == K(Fr(1, 2)) and float(senK(2)) > 0 and senK(-2) == -senK(2), 'imprecisión 2: sen π/6 > 0 dicho antes de «arriba menos abajo»')
# imprecisión 3: el 0 en el denominador impide el límite cuando el numerador tiene límite distinto de 0; sen x / x sí tiene límite
dice('sino que esté en el denominador con numerador de límite distinto de \\(0\\)', 'Si el numerador y el denominador tienen los dos límite \\(0\\), nada de esto decide: es el caso del error frecuente 5.', 'Eso no quiere decir que no haya límite: ese límite sí existe.', 'con el teorema del sándwich (un teorema que encierra la función entre otras dos que tienen el mismo límite), y ahí se estudia')
for h in (0.1, 0.01, 0.001, -0.1, -0.01, -0.001): ok(abs(math.sin(h)/h - 1) < abs(h), 'sen x / x cerca de 0 se acerca a un número (solo numérico: la hoja no lo desarrolla), x = %s' % h)
# imprecisión 4: seno = ordenada / r y coseno = abscisa / r; x e y son distancias (regla J2); los cuatro puntos en un eje
dice('\\[\\operatorname{sen}\\theta=\\dfrac{\\text{ordenada de }P}{r}\\]', '\\[\\cos\\theta=\\dfrac{\\text{abscisa de }P}{r}\\]', '\\(d_{1}\\) (se lee «d uno») es la distancia de \\(P\\) al eje vertical (se mide en horizontal) y \\(d_{2}\\) («d dos») es la distancia de \\(P\\) al eje horizontal (se mide en vertical)',
     'La abscisa de \\(P\\) es \\(d_{1}\\) a la derecha del eje vertical (I y IV cuadrante) y \\(-d_{1}\\) a su izquierda (II y III cuadrante); la ordenada de \\(P\\) es \\(d_{2}\\) por encima del eje horizontal (I y II cuadrante) y \\(-d_{2}\\) por debajo (III y IV cuadrante).', '<b>Cuando \\(P\\) está en un eje,</b>', 'sus distancias a los ejes son \\(d_{1}=3\\) y \\(d_{2}=4\\), su abscisa es \\(-d_{1}=-3\\) y su ordenada es \\(d_{2}=4\\)')
ok('Sean \\(x\\) e \\(y\\) las distancias' not in A and 'es la \\(y\\) u ordenada de \\(P\\) dividida' not in A and '\\dfrac{y}{r}&&' not in A and A.count('\\dfrac{d_{2}}{r}') == 2 and A.count('\\dfrac{-d_{2}}{r}') == 2 and '\\dfrac{y}{r}' not in A and '\\dfrac{x}{r}' not in A, 'v004: las distancias del recuadro del radián se llaman d1 y d2 (x es siempre el ángulo); el ejercicio C usa v y w')
EJE = re.findall(r'<li>Ángulo \\\((.*?)\\\), punto \\\(P=\((-?[0r]),\\ (-?[0r])\)\\\): \\\(\\operatorname\{sen\}(.*?)=\\dfrac\{(-?[0r])\}\{r\}=(-?\d)\\\) y \\\(\\cos ?(.*?)=\\dfrac\{(-?[0r])\}\{r\}=(-?\d)\\\)\.</li>', A)
ok(len(EJE) == 4 and all(z[0] == z[3] == z[6] for z in EJE), 'imprecisión 4: lista de los cuatro puntos en un eje (4 líneas, con el mismo ángulo en el seno y en el coseno)')
EJE = [(z[0], z[1], z[2], z[4], z[5], z[7], z[8]) for z in EJE]
for (an, px, py, ns, vs, nc, vc), k in zip(EJE, (0, 6, 12, 18)):
    co = {'r': 1, '-r': -1, '0': 0}
    ok((valor(an).pim or Fr(0)) == Fr(k, 12) and K(co[px]) == cosK(k) and K(co[py]) == senK(k) and ns == py and nc == px and K(int(vs)) == senK(k) and K(int(vc)) == cosK(k), 'imprecisión 4: punto en un eje, ángulo %s: %s' % (an, (px, py, vs, vc)))
    for rr in (Fr(1), Fr(5), Fr(7, 3)): ok(Fr(co[py])*rr/rr == int(vs) and Fr(co[px])*rr/rr == int(vc) and (co[px]*rr)**2 + (co[py]*rr)**2 == rr**2, 'imprecisión 4: los cocientes con radio %s' % rr)
# imprecisión 5 (escena trig-cota): la figura muestra un caso; la hoja demuestra las cotas para todo x
dice('La figura muestra un caso, el de \\(0\\lt x\\lt 2\\) (con \\(x=0{,}9\\)); la demostración vale para todos: la hoja demuestra las dos cotas, con valor absoluto, para todo \\(x\\) (casos 1 a 4).')
ok(0 < 0.9 < 2 and "['N1', '\\\\text{figura: caso }0\\\\lt x\\\\lt 2'" in E and "['N2', '\\\\text{hoja: para todo }x'" in E and "T.L('N1'" in E and "T.L('N2'" in E and '(un caso; vale si' not in E, 'imprecisión 5: las dos notas del lienzo de trig-cota, como rótulos TeX')
# pregunta 4: la proporcionalidad de la recta por O, avisada donde se usa y en el aviso de rigor
dice('lo que sube es <b>proporcional</b> a lo que avanza: si lo que avanza se divide por un número, lo que sube se divide por ese mismo número. Esto se usa sin demostrar (sale de la semejanza de triángulos; está en el aviso de rigor).')
ok('en una recta que pasa por el centro \\(O\\) lo que sube es <b>proporcional</b> a lo que avanza' in AV and '<b>se usa sin demostrar,</b>' in AV, 'pregunta 4: la proporcionalidad está en el aviso de rigor')
for i in range(-60, 61):
    a_ = i/19.0
    if abs(math.cos(a_)) > 1e-3: ok(abs((math.cos(a_)/math.cos(a_)) - 1) < 1e-12 and abs(math.sin(a_)/math.cos(a_) - math.tan(a_)) < 1e-9*max(1, abs(math.tan(a_))), 'T = (1, tan a): al dividir avance y subida por cos a, a = %s' % a_)
# pregunta 5: cada decimal con su cuenta
P4 = Fr('3.1416'); ok(red(math.pi, 4) == '3{,}1416' and red(math.sqrt(2), 4) == '1{,}4142' and red(math.sqrt(3), 4) == '1{,}7321' and red(math.sqrt(3), 2) == '1{,}73' and red(math.sqrt(2), 2) == '1{,}41', 'pregunta 5: π ≈ 3,1416; √2 ≈ 1,4142; √3 ≈ 1,7321')
for d, ex, ap in ((2, '1{,}5708', '1{,}57'), (3, '1{,}0472', '1{,}05'), (4, '0{,}7854', '0{,}79'), (6, '0{,}5236', '0{,}52')):
    ok(P4/d == Fr(ex.replace('{,}', '.')) and red(float(P4/d), 2) == ap == red(math.pi/d, 2), 'pregunta 5: 3,1416/%d' % d); dice('\\(\\dfrac{3{,}1416}{%d}=%s\\approx %s\\)' % (d, ex, ap))
ok(2 - Fr('1.73') == Fr('0.27') and red(2 - math.sqrt(3), 2) == '0{,}27' and Fr('0.5') + Fr('0.87') == Fr('1.37') and red(0.5 + math.sqrt(3)/2, 2) == '1{,}37' and Fr('1.73')/4 == Fr('0.4325') and red(math.sqrt(3)/4, 2) == '0{,}43' == red(0.4325, 2)
   and Fr('1.4142')/2 == Fr('0.7071') and red(math.sqrt(2)/2, 2) == '0{,}71' and red(1.7321/2, 2) == '0{,}87' == red(math.sqrt(3)/2, 2) and red(1.7321/3, 2) == '0{,}58' == red(math.sqrt(3)/3, 2), 'pregunta 5: las cuentas de los decimales (con datos redondeados y con el valor verdadero dan el mismo redondeo)')
dice('Resta: \\(2-\\sqrt{3}\\approx 0{,}27\\), porque \\(\\sqrt{3}\\approx 1{,}73\\) y \\(2-1{,}73=0{,}27\\) (con datos redondeados).', '\\(\\dfrac{1}{2}+\\dfrac{\\sqrt{3}}{2}\\approx 1{,}37\\), porque \\(\\dfrac{1}{2}=0{,}5\\), \\(\\dfrac{\\sqrt{3}}{2}\\approx 0{,}87\\) y \\(0{,}5+0{,}87=1{,}37\\) (con datos redondeados).',
     '\\(\\sqrt{2}\\approx 1{,}4142\\) (de calculadora) y \\(\\dfrac{1{,}4142}{2}=0{,}7071\\approx 0{,}71\\)', '\\(\\dfrac{1{,}7321}{2}\\approx 0{,}87\\)', '\\(\\dfrac{1{,}7321}{3}\\approx 0{,}58\\)', '\\(\\dfrac{1{,}73}{4}=0{,}4325\\approx 0{,}43\\) (con datos redondeados)', '(con más decimales, \\(\\pi\\approx 3{,}1416\\))', '(la cuenta: \\(\\dfrac{3{,}1416}{4}=0{,}7854\\))', 'Los decimales de los ángulos')
# pregunta 6: la cosecante y la cotangente, escritas con sus cuatro pasos
dice2('&\\lim_{x\\to a}\\operatorname{cosec}x\\\\ &=\\lim_{x\\to a}\\dfrac{1}{\\operatorname{sen}x}\\\\ &\\qquad\\text{definición de cosecante}\\\\ &=\\dfrac{\\lim_{x\\to a}1}{\\lim_{x\\to a}\\operatorname{sen}x}\\\\ &\\qquad\\text{propiedad del cociente}\\\\ &=\\dfrac{1}{\\lim_{x\\to a}\\operatorname{sen}x}\\\\ &\\qquad\\text{límite de la constante}\\\\ &=\\dfrac{1}{\\operatorname{sen}a}\\\\ &\\qquad\\text{límite del seno}',
      '&\\lim_{x\\to a}\\cot x\\\\ &=\\lim_{x\\to a}\\dfrac{\\cos x}{\\operatorname{sen}x}\\\\ &\\qquad\\text{definición de cotangente}\\\\ &=\\dfrac{\\lim_{x\\to a}\\cos x}{\\lim_{x\\to a}\\operatorname{sen}x}\\\\ &\\qquad\\text{propiedad del cociente}\\\\ &=\\dfrac{\\cos a}{\\operatorname{sen}a}\\\\ &\\qquad\\text{límites del coseno y del seno}\\\\ &=\\cot a\\\\ &\\qquad\\text{definición; vale si }\\operatorname{sen}a\\ne 0',
      'La cosecante sigue el patrón de la secante', 'La cotangente sigue el patrón de la tangente')
for i in range(-60, 61):
    a_ = i/17.0
    if abs(math.sin(a_)) > 1e-3:
        for h in (1e-5, -1e-5): ok(abs(1/math.sin(a_ + h) - 1/math.sin(a_)) < 1e-2*max(1, 1/math.sin(a_)**2) and abs(math.cos(a_ + h)/math.sin(a_ + h) - math.cos(a_)/math.sin(a_)) < 1e-2*max(1, 1/math.sin(a_)**2), 'cosec y cot: llegada numérica al valor en a = %s' % a_)
# pregunta 9: antes de cada deducción, «Qué se va a obtener» y «Cómo»
QO = [m.start() for m in re.finditer(r'<b>Qué se va a obtener:</b>', A)]
ok(len(QO) == 9 and all(0 < A.find('<b>Cómo:</b>', q) - q < 420 for q in QO) and A.count('<b>Cómo:</b>') == 9, 'pregunta 9: nueve deducciones con «Qué se va a obtener» y «Cómo» (hay %d)' % len(QO))
for tit in ('<b>La vuelta completa.</b>', '<b>La relación entre seno y coseno.</b>', '<b>El ángulo \\(\\dfrac{\\pi}{4}\\).</b>', '<b>El ángulo \\(\\dfrac{\\pi}{3}\\).</b>', '<b>El ángulo \\(\\dfrac{\\pi}{6}\\).</b>', '<b>El límite donde están definidas.</b>', '<b>La tangente, en el círculo.</b>', '<b>De dónde sale el modelo.</b>'):
    ok(A[A.index(tit) + len(tit):].lstrip().startswith('<b>Qué se va a obtener:</b>'), 'pregunta 9: falta «Qué se va a obtener» justo después de %s' % tit)
ok(0 < A.index('<b>Qué se va a obtener:</b>', A.index('<b>Tres tangentes notables,</b>')) - A.index('<b>Tres tangentes notables,</b>') < 120, 'pregunta 9: tangentes notables')
# pregunta 10: términos explicados en su primera aparición
def antes(expl, *usos):
    j = A.find(expl); ok(j >= 0, 'pregunta 10: falta la explicación «%s»' % expl)
    for u in usos:
        m = re.search(u, A); ok(bool(m) and j >= 0 and j <= m.start() + 400, 'pregunta 10: «%s» se usa antes de explicarse (uso en %s, explicación en %s)' % (u, m.start() if m else None, j))
antes('un <b>ángulo recto</b>, que es el ángulo de un cuarto de vuelta: \\(90\\) grados', r'ángulo recto')
antes('un <b>grado</b> es una de las \\(360\\) partes iguales en que se divide la vuelta completa', r'grados?\b')
antes('Dos rectas son <b>perpendiculares</b> cuando se cortan formando un ángulo recto (un cuarto de vuelta: \\(\\dfrac{\\pi}{2}\\) radianes, que son \\(90\\) grados)', r'perpendicular')
antes('el punto del eje donde llega se llama <b>pie de la perpendicular</b>', r'pie de la perpendicular', r'\bel pie\b')
antes('(el <b>radio</b> es la distancia del centro al borde)', r'\bradio\b')
antes('su <b>arco</b>, el pedazo de borde que abarca', r'\barco\b')
antes('(divisiones; el denominador es el número que divide)', r'denominador', r'cocientes?\b')
antes('el <b>numerador</b> es el número de arriba y el <b>denominador</b>, el de abajo', r'numerador'); dice('si el numerador (lo que se divide; va arriba)')
antes('Los dos <b>ejes</b> son las dos rectas, una horizontal y otra vertical, que se cruzan en \\(O\\)', r'eje vertical')
antes('(su imagen de espejo: está a la misma distancia del eje, al otro lado)', r'reflejo')
antes('lo que sube es <b>proporcional</b> a lo que avanza: si lo que avanza se divide por un número', r'proporcional')
antes('de un triángulo rectángulo (el que tiene un ángulo recto)', r'triángulo rectángulo')
antes('(<b>despejar</b> una letra es dejarla sola a un lado de la igualdad)', r'\bdespej')
antes('(el opuesto de \\(u\\) es \\(-u\\))', r'su opuesto')
antes('(un polinomio es una suma de potencias de \\(x\\) multiplicadas por números', r'polinomio')
antes('(una constante es un número fijo, que no cambia con \\(x\\)', r'la constante')
antes('Dos factores escritos juntos, como \\(2\\pi r\\), se multiplican', r'2\\pi r')
antes('(el punto donde se cruzan los dos ejes)', r'el origen')
ok(math.isclose(math.pi/2, 2*math.pi/4) and Fr(360, 4) == 90, 'el ángulo recto: un cuarto de vuelta, π/2 radianes, 90 grados')

# ───────── 3) cuentas señaladas, una por una (segundo camino: con la tabla exacta y con math) ─────────
# radianes
ok(Fr(180, 2) == 90 and Fr(180, 3) == 60 and Fr(180, 4) == 45 and Fr(180, 6) == 30 and Fr(3, 2) == Fr('1.5'), 'radián: divisiones de 180 y el ejemplo 3/2')
for d, g, ap in ((2, 90, '1{,}57'), (3, 60, '1{,}05'), (4, 45, '0{,}79'), (6, 30, '0{,}52')):
    ok(red(math.pi/d, 2) == ap and Fr(180, d) == g, 'radián: π/%d' % d); dice('\\dfrac{180}{%d}&=%d\\text{ grados}&&\\text{son }\\dfrac{\\pi}{%d}\\approx %s' % (d, g, d, ap))
ok(red(math.pi, 2) == '3{,}14' and red(3.14/6, 2) == '0{,}52' and red(math.pi/4, 4) == '0{,}7854'.replace('0{,}', '0{,}'), 'π ≈ 3,14; 3,14/6 ≈ 0,52; π/4 ≈ 0,7854')
dice('\\(\\pi\\approx 3{,}14\\)', '\\(\\dfrac{\\pi}{6}\\approx\\dfrac{3{,}14}{6}\\approx 0{,}52\\)', '\\[\\theta=\\dfrac{s}{r}\\]', '\\[\\theta=\\dfrac{2\\pi r}{r}=2\\pi\\]', '\\(\\dfrac{2\\pi}{2}=\\pi\\)', '\\(\\theta=\\dfrac{3}{2}=1{,}5\\)')
ok((-3)**2 + 4**2 == 5**2 and Fr(4, 5) == Fr('0.8') and Fr(-3, 5) == Fr('-0.6'), 'radio 5: el punto (−3, 4) está en el círculo; seno 0,8 y coseno −0,6'); dice('\\(P=(-3,\\ 4)\\)', '\\(\\dfrac{4}{5}=0{,}8\\)', '\\(\\dfrac{-3}{5}=-0{,}6\\)')
# tabla de signos por cuadrante (regla J2): un ángulo de cada cuadrante
for cuad, t, sx, sy in (('I', 1.0, 1, 1), ('II', 2.0, -1, 1), ('III', 4.0, -1, -1), ('IV', 5.5, 1, -1)):
    ok((math.cos(t) > 0) == (sx > 0) and (math.sin(t) > 0) == (sy > 0), 'signos en el %s cuadrante' % cuad)
    dice('<tr><td>%s</td><td>\\((%sd_{1},\\ %sd_{2})\\)</td><td>\\(\\dfrac{%sd_{2}}{r}\\)</td><td>\\(\\dfrac{%sd_{1}}{r}\\)</td></tr>' % (cuad, '-' if sx < 0 else '', '-' if sy < 0 else '', '-' if sy < 0 else '', '-' if sx < 0 else ''))
# valores notables: su origen
t4 = raizK(K(Fr(1, 2)))
ok(t4 == UNO/R2 == K(0, Fr(1, 2)) and t4*t4 + t4*t4 == UNO and K(2)*t4*t4 == UNO and senK(3) == cosK(3) == t4, 'π/4: t² + t² = 1 da t = 1/√2 = √2/2')
ok(cosK(4) == K(Fr(1, 2)) and UNO - K(Fr(1, 2))*K(Fr(1, 2)) == K(Fr(3, 4)) and raizK(K(Fr(3, 4))) == senK(4) == K(0, 0, Fr(1, 2)) and 180 - 60 == 120 and Fr(120, 2) == 60, 'π/3: coseno 1/2, seno² = 3/4, seno √3/2; ángulos del triángulo')
ok(senK(2) == K(Fr(1, 2)) and raizK(UNO - senK(2)*senK(2)) == cosK(2) == K(0, 0, Fr(1, 2)) and Fr(1, 6) + Fr(1, 6) == Fr(2, 6) == Fr(1, 3), 'π/6: seno 1/2, coseno √3/2; π/6 + π/6 = π/3')
ok(abs(math.dist((math.cos(math.pi/6), math.sin(math.pi/6)), (math.cos(math.pi/6), -math.sin(math.pi/6))) - 1) < 1e-12 and abs(math.dist((1, 0), (math.cos(math.pi/3), math.sin(math.pi/3))) - 1) < 1e-12, 'los dos triángulos equiláteros: PP′ = 1 y AP = 1 (numérico)')
TABLA = [('0', '0', 0), ('\\dfrac{\\pi}{6}', '30', 2), ('\\dfrac{\\pi}{4}', '45', 3), ('\\dfrac{\\pi}{3}', '60', 4), ('\\dfrac{\\pi}{2}', '90', 6), ('\\pi', '180', 12)]
FILAS = re.findall(r'<tr><td>\\\((.*?)\\\)</td><td>\\\((\d+)\\\)</td><td>\\\((.*?)\\\)</td><td>\\\((.*?)\\\)</td></tr>', A)
ok(len(FILAS) == 6, 'tabla de valores notables: 6 filas')
for (an, gr, k), fila in zip(TABLA, FILAS):
    ok(fila[0] == an and fila[1] == gr and valor(an).f == (V(pim=Fr(k, 12)).f) and Fr(k, 12)*180 == int(gr) and K_de(fila[2]) == senK(k) and K_de(fila[3]) == cosK(k), 'tabla de valores notables, fila %s: %s' % (an, fila))
dice('\\(\\operatorname{sen}\\dfrac{\\pi}{4}=\\cos\\dfrac{\\pi}{4}=\\dfrac{\\sqrt{2}}{2}\\approx 0{,}71\\)', '\\(\\cos\\dfrac{\\pi}{3}=\\dfrac{1}{2}\\)', '\\(\\operatorname{sen}\\dfrac{\\pi}{3}=\\sqrt{\\dfrac{3}{4}}=\\dfrac{\\sqrt{3}}{2}\\approx 0{,}87\\)', '\\(\\operatorname{sen}\\dfrac{\\pi}{6}=\\dfrac{1}{2}\\)', '\\(\\cos\\dfrac{\\pi}{6}=\\dfrac{\\sqrt{3}}{2}\\approx 0{,}87\\)', '\\[\\operatorname{sen}^{2}x+\\cos^{2}x=1\\]')
# tabla de la entradilla numérica: sen x cerca de π/6
T1 = re.findall(r'<tr><td>\\\((0\{,\}\d+)\\\)</td><td>\\\(\\approx (0\{,\}\d+)\\\)</td><td>\\\((.*?)=(0\{,\}\d+)\\\)</td></tr>', A)
ok(len(T1) == 4 and [z[0] for z in T1] == ['0{,}42', '0{,}51', '0{,}53', '0{,}62'], 'tabla cerca de π/6: cuatro filas')
for x, v, cuenta, d in T1:
    xf, vf = Fr(x.replace('{,}', '.')), Fr(v.replace('{,}', '.'))
    ok(red(math.sin(float(xf)), 2) == v and abs(vf - Fr(1, 2)) == Fr(d.replace('{,}', '.')) and cuenta == (('0{,}5-' + v) if vf < Fr(1, 2) else (v + '-0{,}5')) and (xf < Fr('0.52')) == (vf < Fr(1, 2)), 'tabla cerca de π/6, fila x = %s' % x)
# la tangente cerca de π/2 y la cosecante cerca de 0
for x, v in (('1{,}5', '14{,}10'), ('1{,}56', '92{,}62'), ('1{,}58', '-108{,}65'), ('1{,}6', '-34{,}23')):
    xf = float(x.replace('{,}', '.')); ok(red(math.tan(xf), 2) == v and (xf < math.pi/2) == (math.tan(xf) > 0), 'tan %s ≈ %s' % (x, v)); dice('\\tan %s&\\approx %s&&\\text{%s}' % (x, v, 'izquierda' if xf < math.pi/2 else 'derecha'))
ok(red(math.sin(0.1), 2) == '0{,}10' and red(math.sin(0.01), 2) == '0{,}01' and red(math.sin(-0.1), 2) == '-0{,}10' and 1/Fr('0.10') == 10 and 1/Fr('0.01') == 100 and 1/Fr('-0.10') == -10, 'ejemplo 4: cosecante cerca de 0')
# dominios: ceros del coseno (π/2 + kπ) y del seno (kπ), y solo esos
for k in range(-6, 7):
    ok(cosK(6 + 12*k) == CERO and senK(12*k) == CERO and senK(6 + 12*k) in (UNO, -UNO) and cosK(12*k) in (UNO, -UNO), 'dominios: cos(π/2 + %dπ) = 0 y sen(%dπ) = 0, con el otro igual a ±1' % (k, k))
for i in range(-4000, 4001):
    x = i/200.0
    if abs(math.cos(x)) < 1e-3: ok(abs((x - math.pi/2)/math.pi - round((x - math.pi/2)/math.pi)) < 1e-3, 'dominios: el coseno solo se anula en π/2 + kπ (rejilla)')
    if abs(math.sin(x)) < 1e-3: ok(abs(x/math.pi - round(x/math.pi)) < 1e-3, 'dominios: el seno solo se anula en kπ (rejilla)')
dice('\\(x=\\dfrac{\\pi}{2}+k\\pi\\)', '\\(x=k\\pi\\)', '<td>\\(\\cos x\\ne 0\\)</td>', '<td>\\(\\operatorname{sen}x\\ne 0\\)</td>', '\\(\\ldots,-\\dfrac{\\pi}{2},\\ \\dfrac{\\pi}{2},\\ \\dfrac{3\\pi}{2},\\ldots\\)', '\\(\\ldots,-\\pi,\\ 0,\\ \\pi,\\ 2\\pi,\\ldots\\)')
ok(A.count('<td>\\(\\cos x\\ne 0\\)</td>') == 2 and A.count('<td>\\(\\operatorname{sen}x\\ne 0\\)</td>') == 2 and '<tr><td>\\(\\tan x\\)<br>tangente</td><td>\\(\\dfrac{\\operatorname{sen}x}{\\cos x}\\)</td><td>\\(\\cos x\\ne 0\\)</td></tr>' in A and '<tr><td>\\(\\sec x\\)<br>secante</td><td>\\(\\dfrac{1}{\\cos x}\\)</td><td>\\(\\cos x\\ne 0\\)</td></tr>' in A and '<tr><td>\\(\\operatorname{cosec}x\\)<br>cosecante</td><td>\\(\\dfrac{1}{\\operatorname{sen}x}\\)</td><td>\\(\\operatorname{sen}x\\ne 0\\)</td></tr>' in A and '<tr><td>\\(\\cot x\\)<br>cotangente</td><td>\\(\\dfrac{\\cos x}{\\operatorname{sen}x}\\)</td><td>\\(\\operatorname{sen}x\\ne 0\\)</td></tr>' in A, 'tabla de las cuatro funciones: definición y restricción de cada una')
# tangentes notables y los límites de los ejemplos y ejercicios, con la tabla exacta
tanK = lambda k: senK(k)/cosK(k)
ok(tanK(2) == UNO/R3 == K(0, 0, Fr(1, 3)) and tanK(3) == UNO and tanK(4) == R3 and tanK(0) == CERO and red(float(tanK(2)), 2) == '0{,}58' and red(float(R3), 2) == '1{,}73', 'tangentes notables')
# ───────── 2 quáter) v002: correcciones tras el tercer revisor independiente ─────────
SENX4 = '\\operatorname{sen}'; AVISO = A[A.index('<b>Aviso de rigor'):A.index('<h2>De dónde sale, con números</h2>')]
# imprecisión 1: el pie H tampoco es P (P no está en el eje horizontal), dicho antes de «Así hay dos triángulos»
dice('Tampoco es \\(P\\): el ángulo \\(\\dfrac{\\pi}{3}\\) está entre \\(0\\) y \\(\\pi\\), así que \\(P\\) está por encima del eje horizontal (se toma de la figura; está en el aviso de rigor), y \\(H\\) está en ese eje. <br><b>3) Pitágoras dos veces.</b> Así hay dos triángulos')
ok(A.index('El punto \\(H\\) no es \\(O\\)') < A.index('y no es \\(A\\)') < A.index('Tampoco es \\(P\\)') < A.index('Así hay dos triángulos con ángulo recto en \\(H\\)') and 'su punto \\(P\\) está por encima del eje horizontal' in AVISO, 'π/3: H ≠ O, H ≠ A y H ≠ P se descartan, en ese orden, antes de los dos triángulos; lo tomado de la figura está en el aviso')
ok(senK(4) != CERO and float(senK(4)) > 0 and cosK(4) != CERO and cosK(4) != UNO and 0 < Fr(1, 3) < 1, 'π/3: P no está en el eje horizontal (ordenada positiva, exacta), ni H en O ni en A')
# imprecisión 2: la tangente es la ordenada de T (altura con signo); en el II cuadrante T queda bajo el eje
dice('El trazo burdeo va del eje horizontal a \\(T\\), y \\(\\tan a\\) es la altura de \\(T\\) con su signo (su ordenada). En el II cuadrante (en \\(\\dfrac{2\\pi}{3}\\), \\(\\dfrac{3\\pi}{4}\\) y \\(\\dfrac{5\\pi}{6}\\)) \\(T\\) queda por debajo del eje horizontal: su ordenada es negativa, la tangente es negativa, y el largo del trazo burdeo es \\(|\\tan a|\\).',
     '<li><b>Burdeo:</b> \\(\\tan a\\), la ordenada del punto \\(T\\) (su altura con signo), que está en la recta vertical de abscisa \\(1\\). En el II cuadrante \\(T\\) queda por debajo del eje horizontal y \\(\\tan a\\) es negativa.</li>',
     'Aquí «altura» es la ordenada de \\(T\\), con su signo: cuando \\(\\tan a\\) es negativa, \\(T\\) queda por debajo del eje horizontal.')
ok('El trazo burdeo, del eje a \\(T\\), es \\(\\tan a\\)' not in A and 'la altura del punto \\(T\\), que está' not in A and 'esa altura es la tangente' not in E and 'la altura de }T' not in E and 'el trazo burdeo del eje a T es tangente de a' not in E, 'tangente: no queda ninguna frase que la llame «altura» sin signo')
for k in (8, 9, 10): ok(float(tanK(k)) < 0 and float(senK(k)) > 0 and float(cosK(k)) < 0 and tanK(k) == -tanK(12 - k), 'II cuadrante: tangente negativa (exacta) en %dπ/12, opuesta a la de su reflejo' % k)
for k in (0, 2, 3, 4, 12): ok(float(tanK(k)) >= 0, 'fuera del II cuadrante la tangente de los ángulos de la escena no es negativa: %dπ/12' % k)
ok(all(z in E for z in ("['La recta por O y el punto corta a la vertical de', 'la derecha en T. La tangente es la ordenada de T.']", 'tangente de a es la ordenada de T, es decir, su altura con signo. En el segundo cuadrante, en dos pi tercios, tres pi cuartos y cinco pi sextos, el punto T queda por debajo del eje horizontal, su ordenada es negativa y la tangente es negativa.', "\\\\(\\\\tan a\\\\): la ordenada de \\\\(T\\\\)</span>")), 'trig-vivo: pie del paso 4, descripción y leyenda dicen «ordenada» y avisan el signo')
# P10 a) la barra «/» como raya de fracción: leída en su primera aparición, antes de la primera animación
_b = A.index('\\(\\pi/6\\) es la misma fracción \\(\\dfrac{\\pi}{6}\\), con barra en vez de raya horizontal, y se lee igual, «pi sextos» o «pi partido por \\(6\\)»')
ok(re.search(r'\\pi\s*/', A).start() == _b + 2 and _b < A.index('class="stage"') and '/' not in re.sub(r'<[^>]*>', '', re.search(r'<p class="lede">(.*?)</p>', A, re.S).group(1)) and not re.search(r'/', ''.join(mates_de(A[:_b]))), 'barra de fracción: la primera «π/6» de la hoja es la de su lectura, antes de la primera animación')
ok('π/6' in E and E.index("OA.scene('trig-idea'") > 0 and 'se lee «límite cuando \\(x\\) tiende a pi sextos»' in A and '(bajo \\(\\lim\\), \\(\\pi/6\\) es la fracción \\(\\dfrac{\\pi}{6}\\) escrita con barra: se lee «pi sextos»)' in A, 'barra de fracción: lectura bajo lim y recordatorio en «La regularidad»')
ok(A.index('va escrito «sube / avanza»: ahí la barra «/» también es una raya de fracción y se lee «sube partido por avanza»') < A.index('\\text{sube / avanza}'), 'barra de fracción: «sube / avanza» se lee antes de usarse')
ok(all(re.fullmatch(r'\\pi/[2346]', z) for z in re.findall(r'\\pi\s*/\s*\S', A)) and set(re.findall(r'[^<\s]\s*/\s*[^>\s]', re.sub(r'</[a-z0-9]+>', '', SINTEX))) <= {'e / a', '«/»'}, 'barra de fracción: las únicas barras de la hoja son π/2, π/3, π/4, π/6 y «sube / avanza»: %s' % set(re.findall(r'[^<\s]\s*/\s*[^>\s]', re.sub(r'</[a-z0-9]+>', '', SINTEX))))
# P10 b) factor común: explicado en el aviso (antes de usarse) y en su primer uso; la distributiva, avisada y comprobada exacta
dice('Sacar <b>factor común</b> es escribir \\(p\\cdot q+p\\cdot u\\) como \\(p\\cdot(q+u)\\)', 'Es la propiedad distributiva, \\(p\\cdot(q+u)=p\\cdot q+p\\cdot u\\), leída al revés (de derecha a izquierda)',
     'la propiedad distributiva, \\(p\\cdot(q+u)=p\\cdot q+p\\cdot u\\) (con ella se multiplican paréntesis y se saca factor común)',
     '«Factor común \\(' + SENX4 + 'a\\)»: los dos primeros términos tienen el factor \\(' + SENX4 + 'a\\), y se escribe una sola vez, fuera de un paréntesis.', 'con \\(p=' + SENX4 + 'a\\), \\(q=\\cos h\\) y \\(u=-1\\)', '\\(3\\cdot 5-3=15-3=12\\) y \\(3\\cdot(5-1)=3\\cdot 4=12\\)',
     '«Factor común \\(\\cos a\\)» es la misma operación del paso 3 del seno, ahora con \\(p=\\cos a\\)', '(un <b>factor</b> es cada uno de los números que se multiplican)')
ok(A.index('Sacar <b>factor común</b>') < re.search(r'\\text\{factor común', A).start() and A.count('\\text{factor común') == 2 and 'Sacar <b>factor común</b>' in AVISO and 'la propiedad distributiva, \\(p\\cdot(q+u)' in AVISO and A.index('(un <b>factor</b> es') < A.index('Sacar <b>factor común</b>'), 'factor común: se explica antes de su primer uso y la distributiva está en el aviso de rigor')
_G = [Fr(i, 4) for i in range(-9, 10)]
for p in _G:
    for q in _G:
        ok(all(p*q + p*u == p*(q + u) for u in _G) and p*q - p == p*q + p*(-1) == p*(q - 1), 'distributiva y factor común (exacto) en p = %s, q = %s' % (p, q))
for i in range(-40, 41):
    a_, h_ = i/7.0, i/11.0 + 0.3
    ok(abs((math.sin(a_)*math.cos(h_) - math.sin(a_)) - math.sin(a_)*(math.cos(h_) - 1)) < 1e-12 and abs((math.cos(a_)*math.cos(h_) - math.cos(a_)) - math.cos(a_)*(math.cos(h_) - 1)) < 1e-12, 'factor común sen a y cos a (rejilla)')
# P10 c) simplificar: explicado antes de la primera vez que se usa; avisado; cada «se simplifica» de la hoja, recalculado exacto
dice('<b>Simplificar</b> una fracción es dividir su numerador y su denominador por un mismo número distinto de \\(0\\); eso no cambia el valor de la fracción.', '«Se simplifica el \\(2\\)» quiere decir que arriba y abajo se dividió por \\(2\\).',
     'que una fracción no cambia de valor al simplificarla (al dividir su numerador y su denominador por un mismo número distinto de \\(0\\))', 'Ahí se simplificó la \\(r\\): arriba y abajo se dividió por \\(r\\), que no es \\(0\\).',
     '«Se simplifica el \\(2\\)»: \\(2\\cdot\\dfrac{\\varepsilon}{2}\\) es \\(\\dfrac{2\\cdot\\varepsilon}{2}\\), y al dividir el numerador y el denominador por \\(2\\) queda \\(\\varepsilon\\).', '\\(2\\cdot\\dfrac{0{,}1}{2}=\\dfrac{0{,}2}{2}=0{,}1\\)')
ok(re.search(r'[Ss]implific', A).start() == A.index('<b>Simplificar</b> una fracción') + 3 and '<b>Simplificar</b>' in AVISO and 'al simplificarla' in AVISO and len(re.findall(r'[Ss]e simplifica el', A)) == 14, 'simplificar: la primera vez que aparece la palabra es su explicación, y está en el aviso de rigor (usos: %d)' % len(re.findall(r'[Ss]e simplifica el', A)))
ok(K_de('\\dfrac{6}{4}') == K_de('\\dfrac{3}{2}') == K(Fr(6, 2))/K(Fr(4, 2)) == K(Fr(3, 2)) and K_de('\\dfrac{2\\cdot\\sqrt{3}}{4}') == K_de('\\dfrac{\\sqrt{3}}{2}') and K_de('\\dfrac{2}{4}') == K(Fr(1, 2)) and valor('\\dfrac{2\\pi}{6}').pim == Fr(1, 3) == valor('\\dfrac{\\pi}{3}').pim and K_de('\\dfrac{1\\cdot 2}{2\\cdot\\sqrt{3}}') == K_de('\\dfrac{1}{\\sqrt{3}}') and K_de('\\dfrac{\\sqrt{3}\\cdot 2}{2\\cdot 1}') == R3 and K_de('\\dfrac{2\\cdot\\sqrt{2}}{2}') == R2, 'cada simplificación de la hoja, exacta')
for q in _G:
    for d in _G:
        if d != 0: ok(all((q*c)/(d*c) == q/d for c in _G if c != 0) and 2*(q/2) == (2*q)/2 == q, 'simplificar no cambia el valor (exacto): %s / %s' % (q, d))
for i in range(-30, 31):
    x_ = i/9.0 + 0.05
    if abs(math.cos(x_)) > 1e-6: ok(abs(10*math.sin(x_)/(10*math.cos(x_)) - math.tan(x_)) < 1e-9, 'ejercicio C: se simplifica el 10 (rejilla)')
# fracción invertida: explicada y avisada
dice('que es la que tiene el numerador y el denominador cambiados de lugar (la invertida de \\(\\dfrac{\\sqrt{3}}{2}\\) es \\(\\dfrac{2}{\\sqrt{3}}\\); se usa sin demostrar)', 'que dividir por una fracción distinta de \\(0\\) es multiplicar por la fracción invertida (la que tiene el numerador y el denominador cambiados de lugar)')
ok((K(Fr(1, 2))/(R3/K(2))) == K(Fr(1, 2))*(K(2)/R3) and (R3/K(2))*(K(2)/R3) == UNO and 'fracción invertida (la que' in AVISO, 'dividir por una fracción = multiplicar por la invertida (exacto), y está en el aviso')
# P4: |u|² = u², avisado
dice('y que el cuadrado de un valor absoluto es el cuadrado del número, \\(|u|^{2}=u^{2}\\) (con números: \\(|{-3}|^{2}=3^{2}=9\\) y \\((-3)^{2}=9\\))', 'Que \\(|u|^{2}=u^{2}\\) (el cuadrado de un valor absoluto es el cuadrado del número) se usa sin demostrar: está en el aviso de rigor.', 'El cuadrado de un valor absoluto es el cuadrado del número, \\(|u|^{2}=u^{2}\\) (se usa sin demostrar; está en el aviso de rigor)')
ok('\\(|u|^{2}=u^{2}\\)' in AVISO and all(abs(q)**2 == q**2 for q in _G) and '\\(p\\), \\(q\\), \\(u\\), \\(w\\) y \\(h\\) son números cualesquiera' in AVISO, '|u|² = u²: en el aviso de rigor y exacto en la rejilla')
# P6: solución A c), el producto y la simplificación por separado
dice('Primer producto: \\(4\\cdot\\dfrac{1}{2}=\\dfrac{4\\cdot 1}{2}=\\dfrac{4}{2}\\); se divide: \\(\\dfrac{4}{2}=2\\). Segundo producto: \\(2\\cdot\\dfrac{\\sqrt{3}}{2}=\\dfrac{2\\cdot\\sqrt{3}}{2}\\); se simplifica el \\(2\\) (arriba y abajo se divide por \\(2\\)): \\(\\dfrac{2\\cdot\\sqrt{3}}{2}=\\sqrt{3}\\).')
ok('\\(2\\cdot\\dfrac{\\sqrt{3}}{2}=\\sqrt{3}\\)' not in A and K(4)*K(Fr(1, 2)) == K(Fr(4*1, 2)) == K(2) and K(2)*(R3/K(2)) == (K(2)*R3)/K(2) == R3 and K(2) - R3 == K(2, 0, -1) and red(2 - math.sqrt(3), 2) == '0{,}27', 'ejercicio A c): 2·(√3/2) ya no va en un solo paso; producto y simplificación exactos')
# P8: comprobación numérica de las fórmulas de la suma, con valores notables exactos (a = h = π/6), una operación por línea
_s6, _c6 = SENX4 + '\\dfrac{\\pi}{6}', '\\cos\\dfrac{\\pi}{6}'
dice2('<b>Comprobación con números</b> (es un solo caso: acompaña, no demuestra), con \\(a=\\dfrac{\\pi}{6}\\) y \\(h=\\dfrac{\\pi}{6}\\).',
      '&\\dfrac{\\pi}{6}+\\dfrac{\\pi}{6}=\\dfrac{2\\pi}{6}\\\\ &\\qquad\\text{se suman}\\\\ &=\\dfrac{\\pi}{3}\\\\ &\\qquad\\text{se simplifica el }2',
      '&' + _s6 + '\\cdot' + _c6 + '\\\\ &\\quad +' + _c6 + '\\cdot' + _s6 + '\\\\ &=\\dfrac{1}{2}\\cdot\\dfrac{\\sqrt{3}}{2}+\\dfrac{\\sqrt{3}}{2}\\cdot\\dfrac{1}{2}\\\\ &\\qquad\\text{valores notables}\\\\ &=\\dfrac{\\sqrt{3}}{4}+\\dfrac{\\sqrt{3}}{2}\\cdot\\dfrac{1}{2}\\\\ &\\qquad\\text{primer producto}\\\\ &=\\dfrac{\\sqrt{3}}{4}+\\dfrac{\\sqrt{3}}{4}\\\\ &\\qquad\\text{segundo producto}\\\\ &=\\dfrac{2\\cdot\\sqrt{3}}{4}\\\\ &\\qquad\\text{se suman}\\\\ &=\\dfrac{\\sqrt{3}}{2}\\\\ &\\qquad\\text{se simplifica el }2',
      '&' + _c6 + '\\cdot' + _c6 + '\\\\ &\\quad -' + _s6 + '\\cdot' + _s6 + '\\\\ &=\\dfrac{\\sqrt{3}}{2}\\cdot\\dfrac{\\sqrt{3}}{2}-\\dfrac{1}{2}\\cdot\\dfrac{1}{2}\\\\ &\\qquad\\text{valores notables}\\\\ &=\\dfrac{3}{4}-\\dfrac{1}{2}\\cdot\\dfrac{1}{2}\\\\ &\\qquad\\text{primer producto}\\\\ &=\\dfrac{3}{4}-\\dfrac{1}{4}\\\\ &\\qquad\\text{segundo producto}\\\\ &=\\dfrac{2}{4}\\\\ &\\qquad\\text{resta}\\\\ &=\\dfrac{1}{2}\\\\ &\\qquad\\text{se simplifica el }2',
      'Los dos lados dan \\(\\dfrac{\\sqrt{3}}{2}\\).', 'Los dos lados dan \\(\\dfrac{1}{2}\\).', '\\(\\dfrac{\\sqrt{3}}{2}\\cdot\\dfrac{\\sqrt{3}}{2}=\\dfrac{\\sqrt{3}\\cdot\\sqrt{3}}{2\\cdot 2}=\\dfrac{3}{4}\\)')
ok('<b>Comprobación con números</b> (es un solo caso' in AVISO and AVISO.index('las fórmulas de la suma de ángulos') < AVISO.index('<b>Comprobación con números</b> (es un solo caso') < AVISO.index('desigualdad triangular</b>'), 'fórmulas de la suma: la comprobación numérica va en el aviso, junto a las fórmulas')
_h = K(Fr(1, 2)); _r = R3/K(2); _c4 = R3/K(4)
ok(Fr(1, 6) + Fr(1, 6) == Fr(2, 6) == Fr(1, 3) and senK(2) == _h and cosK(2) == _r and senK(4) == _r and cosK(4) == _h, 'suma de ángulos: π/6 + π/6 = 2π/6 = π/3 y los cuatro valores notables usados')
ok(_h*_r == _c4 and _r*_h == _c4 and _c4 + _c4 == (K(2)*R3)/K(4) == _r == senK(4) and senK(2)*cosK(2) + cosK(2)*senK(2) == senK(2 + 2), 'fórmula del seno en a = h = π/6, línea por línea: √3/4 + √3/4 = 2√3/4 = √3/2 = sen(π/3) (exacto)')
ok(_r*_r == K(Fr(3, 4)) and _h*_h == K(Fr(1, 4)) and K(Fr(3, 4)) - K(Fr(1, 4)) == K(Fr(2, 4)) == _h == cosK(4) and cosK(2)*cosK(2) - senK(2)*senK(2) == cosK(2 + 2), 'fórmula del coseno en a = h = π/6, línea por línea: 3/4 − 1/4 = 2/4 = 1/2 = cos(π/3) (exacto)')
_n4 = 0
for k1 in range(-24, 25):
    for k2 in range(-24, 25):
        if all(z % 2 == 0 or z % 3 == 0 for z in (k1, k2, k1 + k2)):
            _n4 += 1; ok(senK(k1 + k2) == senK(k1)*cosK(k2) + cosK(k1)*senK(k2) and cosK(k1 + k2) == cosK(k1)*cosK(k2) - senK(k1)*senK(k2), 'fórmulas de la suma, exactas en Q(√2, √3), en %dπ/12 y %dπ/12' % (k1, k2))
ok(_n4 > 800, 'fórmulas de la suma: pares de ángulos notables comprobados: %d' % _n4)
ok(senK(4) == K(0, 0, Fr(1, 2)) and cosK(12) == -UNO and red(math.sin(1.04), 2) == '0{,}86' and red(math.sin(1.06), 2) == '0{,}87' and red(math.cos(3.1), 3) == '-0{,}999' and red(math.cos(3.2), 3) == '-0{,}998', 'ejemplo 1')
ok(K(2)*senK(6) + K(3)*cosK(6) == K(2) and senK(4)*cosK(4) == K(0, 0, Fr(1, 4)) and red(float(K(0, 0, Fr(1, 4))), 2) == '0{,}43' and red(math.sin(1.56), 2) == '1{,}00' and red(math.cos(1.56), 2) == '0{,}01' and 2*Fr('1.00') + 3*Fr('0.01') == Fr('2.03') and red(math.cos(1.04), 2) == '0{,}51' and Fr('0.86')*Fr('0.51') == Fr('0.4386'), 'ejemplo 2')
dice('\\(\\lim_{x\\to \\pi/2}(2\\operatorname{sen}x+3\\cos x)=2\\)', '\\(\\dfrac{\\sqrt{3}\\cdot 1}{2\\cdot 2}=\\dfrac{\\sqrt{3}}{4}\\approx 0{,}43\\)')
ok(tanK(3) == UNO and UNO/cosK(4) == K(2) and UNO/senK(2) == K(2) and cosK(4)/senK(4) == K(0, 0, Fr(1, 3)) and red(math.tan(0.8), 2) == '1{,}03' and cosK(3) != CERO and cosK(4) != CERO and senK(2) != CERO and senK(4) != CERO, 'ejemplo 3: tangente, secante, cosecante y cotangente')
ok(cosK(6) == CERO and senK(6) == UNO and senK(0) == CERO and cosK(0) == UNO and tanK(0) == CERO, 'ejemplo 4: denominadores y tan 0 = 0')
ok(red(math.sin(30), 2) == '-0{,}99' and senK(2 + 4) == UNO and red(float(senK(2) + senK(4)), 2) == '1{,}37' and senK(2)*senK(2) == K(Fr(1, 4)), 'errores frecuentes')
ok(senK(3) == K(0, Fr(1, 2)) and red(float(senK(3)), 2) == '0{,}71' and cosK(6) == CERO and K(4)*senK(2) - K(2)*cosK(2) == K(2) - R3 and red(2 - math.sqrt(3), 2) == '0{,}27' and red(math.sin(0.78), 2) == '0{,}70' and red(math.sin(0.79), 2) == '0{,}71' and 0.78 < math.pi/4 < 0.79, 'ejercicio A')
ok(tanK(2) == K(0, 0, Fr(1, 3)) and UNO/cosK(3) == R2 and red(math.sqrt(2), 2) == '1{,}41' and senK(12) == CERO and cosK(12) == -UNO and red(math.cos(3.1), 2) == '-1{,}00' and red(math.sin(3.1), 2) == '0{,}04' and Fr('-1.00')/Fr('0.04') == -25 and red(math.cos(3.2), 2) == '-1{,}00' and red(math.sin(3.2), 2) == '-0{,}06' and red(float(Fr('-1.00')/Fr('-0.06')), 2) == '16{,}67', 'ejercicio B: a), b) y c)')
ok([cosK(k) != CERO for k in (2, 6, 12, 18)] == [True, False, True, False] and [senK(k) != CERO for k in (2, 6, 12, 18)] == [True, True, False, True] and cosK(18) == CERO and senK(18) == -UNO, 'ejercicio B d): dónde están definidas la tangente y la cosecante')
dice('(sí), \\(\\cos\\dfrac{\\pi}{2}=0\\) (no), \\(\\cos\\pi=-1\\) (sí) y \\(\\cos\\dfrac{3\\pi}{2}=0\\) (no)', '(sí), \\(\\operatorname{sen}\\dfrac{\\pi}{2}=1\\) (sí), \\(\\operatorname{sen}\\pi=0\\) (no) y \\(\\operatorname{sen}\\dfrac{3\\pi}{2}=-1\\) (sí)', 'en \\(\\dfrac{\\pi}{2}\\) y en \\(\\dfrac{3\\pi}{2}\\), solo la cosecante; en \\(\\pi\\), solo la tangente')
hK = lambda k: K(12) + K(10)*senK(k); dK = lambda k: K(10)*cosK(k)
ok(hK(0) == K(12) and hK(2) == K(17) and hK(6) == K(22) and dK(6) == CERO and tanK(3) == UNO and red(math.sin(0.5), 2) == '0{,}48' and 12 + 10*Fr('0.48') == Fr('16.8') and red(math.sin(0.55), 2) == '0{,}52' and 12 + 10*Fr('0.52') == Fr('17.2') and 0.5 < math.pi/6 < 0.55, 'ejercicio C: la rueda de la fortuna')
dice('\\(g(x)=12+10\\operatorname{sen}x\\)', '\\(d(x)=10\\cos x\\)', '\\(g(0)=12\\)', '\\(g\\!\\left(\\dfrac{\\pi}{6}\\right)=17\\)', '\\(g\\!\\left(\\dfrac{\\pi}{2}\\right)=22\\)', '\\(g(0)=12\\)'); dice2('&=12+10\\cdot\\dfrac{1}{2}\\\\ &\\qquad\\text{límite del seno}\\\\ &=12+5\\\\ &\\qquad\\text{producto}\\\\ &=17\\\\ &\\qquad\\text{suma}', '&=10\\cdot 0&&\\text{límite del coseno}\\\\ &=0&&\\text{producto}'); dice( '\\(\\lim_{x\\to \\pi/4}p(x)=\\tan\\dfrac{\\pi}{4}\\)', '\\(\\lim_{x\\to \\pi/4}p(x)=1\\)')
for i in range(0, 629):   # modelo de la rueda: el asiento está siempre a 10 metros del eje, entre 2 y 22 metros del suelo
    x = i/100.0; ok(abs(math.hypot(10*math.cos(x), 12 + 10*math.sin(x) - 12) - 10) < 1e-9 and 2 - 1e-9 <= 12 + 10*math.sin(x) <= 22 + 1e-9, 'modelo de la rueda en x = %s' % x)

# ───────── 4) las demostraciones, en rejilla (numérico) ─────────
G = [i/50.0 for i in range(-700, 701)]
for x in G:
    ok(abs(math.sin(x)) <= abs(x) + 1e-15 and abs(1 - math.cos(x)) <= abs(x) + 1e-15 and 1 - math.cos(x) >= 0 and abs(math.sin(x)) <= 1 and abs(math.cos(x)) <= 1, 'cotas |sen x| ≤ |x| y |1 − cos x| ≤ |x| en x = %s' % x)
    ok(abs(math.sin(-x) + math.sin(x)) < 1e-15 and abs(math.cos(-x) - math.cos(x)) < 1e-15 and abs(math.sin(math.pi - x) - math.sin(x)) < 1e-12 and abs(math.cos(math.pi - x) + math.cos(x)) < 1e-12 and abs(math.sin(x)**2 + math.cos(x)**2 - 1) < 1e-12, 'reflejos y sen² + cos² = 1 en x = %s' % x)
    if 0 < x < 2:    # caso 1: el triángulo PHA
        PH, HA = math.sin(x), 1 - math.cos(x); c = math.hypot(PH, HA)
        ok(PH > 0 and HA > 0 and abs(c - 2*math.sin(x/2)) < 1e-12 and PH <= c + 1e-15 and HA <= c + 1e-15 and c <= x + 1e-15 and abs(c - math.dist((1, 0), (math.cos(x), math.sin(x)))) < 1e-12, 'caso 1: catetos ≤ cuerda ≤ arco en x = %s' % x)
    if x >= 2: ok(abs(math.sin(x)) <= 1 < 2 <= x and 1 - math.cos(x) <= 2 <= x, 'caso 2 en x = %s' % x)
ok(2 < math.pi and math.sin(0) == 0 and 1 - math.cos(0) == 0, 'casos: 2 < π y x = 0')
GA = [i/7.0 for i in range(-30, 31)]; GH = [j/40.0 for j in range(-200, 201)]
for a in GA:
    for h in GH:
        x = a + h
        ok(abs(math.sin(a + h) - (math.sin(a)*math.cos(h) + math.cos(a)*math.sin(h))) < 1e-12 and abs(math.cos(a + h) - (math.cos(a)*math.cos(h) - math.sin(a)*math.sin(h))) < 1e-12, 'fórmulas de la suma en a = %s, h = %s' % (a, h))
        ok(abs((math.sin(x) - math.sin(a)) - (math.sin(a)*(math.cos(h) - 1) + math.cos(a)*math.sin(h))) < 1e-12 and abs((math.cos(x) - math.cos(a)) - (math.cos(a)*(math.cos(h) - 1) - math.sin(a)*math.sin(h))) < 1e-12, 'paso 3: reordenamiento en a = %s, h = %s' % (a, h))
        ok(abs(math.sin(x) - math.sin(a)) <= abs(math.cos(h) - 1) + abs(math.sin(h)) + 1e-12 <= 2*abs(h) + 2e-12 and abs(math.cos(x) - math.cos(a)) <= 2*abs(h) + 1e-12, '|sen x − sen a| ≤ 2|x − a| y lo mismo con el coseno, en a = %s, h = %s' % (a, h))
    for eps in (1.0, 0.5, 0.1, 0.01, 0.001):
        d = eps/2
        for j in range(-99, 100):
            if j: x = a + d*j/100.0; ok(abs(math.sin(x) - math.sin(a)) < eps and abs(math.cos(x) - math.cos(a)) < eps, 'δ = ε/2 sirve: a = %s, ε = %s' % (a, eps))
    for kk in range(1, 9):   # llegada numérica (no es una demostración)
        h = 10.0**-kk; ok(abs(math.sin(a + h) - math.sin(a)) <= 2*h and abs(math.sin(a - h) - math.sin(a)) <= 2*h and abs(math.cos(a + h) - math.cos(a)) <= 2*h, 'llegada numérica en a = %s' % a)
    if abs(math.cos(a)) > 1e-6:
        for kk in range(3, 9): h = 10.0**-kk; ok(abs(math.tan(a + h) - math.tan(a)) < 10*h/math.cos(a)**2 + 1e-9, 'llegada numérica de la tangente en a = %s' % a)
# la tangente como altura de T: la recta por O y A = (cos a, sen a) pasa por (1, tan a)
for a in GA:
    if abs(math.cos(a)) > 1e-6: ok(abs(math.cos(a)*math.tan(a) - math.sin(a)*1) < 1e-9, 'T = (1, tan a) está en la recta por O y A, a = %s' % a)
# con números (demostraciones): x = 0,9; a = 1 y x = 1,1; ε = 0,1
ok(red(math.sin(0.9), 2) == '0{,}78' and red(math.cos(0.9), 2) == '0{,}62' and 1 - Fr('0.62') == Fr('0.38') and Fr('0.78')**2 == Fr('0.6084') and Fr('0.38')**2 == Fr('0.1444') and Fr('0.6084') + Fr('0.1444') == Fr('0.7528') and red(math.sqrt(0.7528), 2) == '0{,}87' and red(2*math.sin(0.45), 2) == '0{,}87' and Fr('0.78') <= Fr('0.87') <= Fr('0.9') and Fr('0.38') <= Fr('0.87'), 'caso 1 con números (x = 0,9); la cuerda por dos caminos')
ok(red(math.sin(3), 2) == '0{,}14' and red(math.cos(3), 2) == '-0{,}99' and 1 - Fr('-0.99') == Fr('1.99') and red(math.sin(-0.9), 2) == '-0{,}78', 'casos 2 y 4 con números')
ok(Fr('1.1') - 1 == Fr('0.1') and red(math.sin(1), 2) == '0{,}84' and red(math.sin(1.1), 2) == '0{,}89' and Fr('0.89') - Fr('0.84') == Fr('0.05') <= 2*Fr('0.1') == Fr('0.2') and Fr('0.1')/2 == Fr('0.05') and abs(Fr('1.04') - 1) == Fr('0.04') < Fr('0.05') and red(math.sin(1.04), 2) == '0{,}86' and Fr('0.86') - Fr('0.84') == Fr('0.02') < Fr('0.1') and red(math.cos(1), 2) == '0{,}54' and red(math.cos(1.1), 2) == '0{,}45' and Fr('0.54') - Fr('0.45') == Fr('0.09') <= Fr('0.2'), 'demostración del límite, con números')
dice('\\(|\\operatorname{sen}x|\\le |x|\\) y \\(|1-\\cos x|\\le |x|\\)', '\\(PH=\\operatorname{sen}x\\)', '\\(HA=1-\\cos x\\)', '\\(c^{2}=PH^{2}+HA^{2}\\)', '\\(c\\le x\\)', '\\(\\cos(-x)=\\cos x\\)', '\\(\\operatorname{sen}(-x)=-\\operatorname{sen}x\\)', '\\(\\delta=\\dfrac{\\varepsilon}{2}\\)'); dice2('&=2\\cdot \\dfrac{\\varepsilon}{2}&&\\text{porque }\\delta=\\dfrac{\\varepsilon}{2}\\\\ &=\\varepsilon&&\\text{se simplifica el }2'); dice( '&=\\operatorname{sen}a\\cdot(\\cos h-1)+\\cos a\\cdot\\operatorname{sen}h\\\\', '&=\\cos a\\cdot(\\cos h-1)-\\operatorname{sen}a\\cdot\\operatorname{sen}h\\\\', '\\operatorname{sen}(a+h)&=\\operatorname{sen}a\\cdot\\cos h\\\\ &\\quad +\\cos a\\cdot\\operatorname{sen}h', '\\cos(a+h)&=\\cos a\\cdot\\cos h\\\\ &\\quad -\\operatorname{sen}a\\cdot\\operatorname{sen}h', '\\(|\\operatorname{sen}x-\\operatorname{sen}a|\\le 2\\cdot |x-a|\\)', '\\(\\lim_{x\\to 0}\\operatorname{sen}x=\\operatorname{sen}0=0\\)', '\\(\\lim_{x\\to 0}\\cos x=\\cos 0=1\\)', '\\(\\operatorname{sen}(\\pi-t)=\\operatorname{sen}t\\)', '\\(\\cos(\\pi-t)=-\\cos t\\)')
ok(A.count('\\[\\lim_{x\\to a}\\operatorname{sen}x=\\operatorname{sen}a\\qquad \\lim_{x\\to a}\\cos x=\\cos a\\]') == 2 and '&=\\dfrac{\\operatorname{sen}a}{\\cos a}\\\\ &\\qquad\\text{límites del seno y del coseno}\\\\ &=\\tan a\\\\ &\\qquad\\text{definición; vale si }\\cos a\\ne 0' in A and '&=\\dfrac{\\lim_{x\\to a}\\operatorname{sen}x}{\\lim_{x\\to a}\\cos x}\\\\ &\\qquad\\text{propiedad del cociente}' in A and '\\lim_{x\\to a}\\sec x&=\\dfrac{1}{\\cos a}&&\\text{si }\\cos a\\ne 0' in A and '\\lim_{x\\to a}\\operatorname{cosec}x&=\\dfrac{1}{\\operatorname{sen}a}&&\\text{si }\\operatorname{sen}a\\ne 0' in A and '\\lim_{x\\to a}\\cot x&=\\dfrac{\\cos a}{\\operatorname{sen}a}&&\\text{si }\\operatorname{sen}a\\ne 0' in A, 'las reglas, con su condición exacta')

# ───────── 5) las tres escenas, con su código real ─────────
NODO = r"""
const fs = require('fs'), p = process.argv[process.argv.length - 1];
global.OA = { scenes:{}, scene:function(n, d){ OA.scenes[n] = d; } };
(0, eval)(['_txt.js', '_det.js', '_lim.js', '_prop.js', '11.scene.js'].map(function(a){ return fs.readFileSync(p + '/' + a, 'utf8'); }).join('\n'));
var out = {};
Object.keys(OA.scenes).forEach(function(n){ var S = OA.scenes[n], N = S.sliders[0].max, k, L = {}, C = {}, v, pos = [null], s2 = S.sliders[1], a;
  if (s2){ pos = []; for (a = s2.min; a <= s2.max + 1e-9; a += s2.step) pos.push(a); }
  pos.forEach(function(a){ var l = [], c = []; for (k = 1; k <= N; k++){ v = {paso: k}; if (a !== null) v[s2.id] = a; l.push(S.readout(v)[0][1]); c.push(S.caption(v)); } L[a === null ? 'x' : String(a)] = l; C[a === null ? 'x' : String(a)] = c; });
  var sindato = []; for (k = 1; k <= N; k++) sindato.push(S.readout({paso: k})[0][1]);
  v = {}; S.anim.apply(0.999, v); var v0 = {}; S.anim.apply(0, v0);
  out[n] = {n: N, sl: S.sliders, hold: S.anim.hold, run: S.anim.run, still: S.anim.still, lect: L, sindato: sindato, cap: C, fin: v.paso, ini: v0.paso, lab: S.labels, asp: S.aspect, w: S.world, leg: S.legend, aria: S.aria}; });
console.log(JSON.stringify(out));
"""
SIN_NODO = shutil.which('node') is None; NL = 0; NE = 0
FRASES = [x for parx in re.findall(r"\['([^'\\]*)', '([^'\\]*)'\](?=[,\]])", ''.join(E[m.start():E.index('return {', m.start())] for m in re.finditer(r'var TXT', E))) for x in parx] + list(re.search(r"var TXN = \['([^']*)', '([^']*)'\]", E).groups()) + re.findall(r"tgTx\(S, '([^']{3,})'", E)
ok(len(FRASES) == 38 and all(len(x) <= 50 for x in FRASES), 'frases del lienzo de 50 caracteres o menos: ' + ', '.join(x for x in FRASES if len(x) > 50))
ok(not any(re.search(r'[=|<>≤≥≈]|\b[xh]\b|\bsen\b|\bcos\b|\btan\b', x) for x in FRASES), 'una frase del lienzo trae una expresión como texto plano: ' + ', '.join(x for x in FRASES if re.search(r'[=|<>≤≥≈]|\b[xh]\b|\bsen\b|\bcos\b|\btan\b', x)))
QUE = re.findall(r'<p><b>Qué muestra la animación:</b> (.*?)</p>', A)
ok(len(QUE) == 3 and 'dtQue(' not in E and 'oaReg(' not in E and 'prPie(' not in E and 'lmTxt(' not in E and 'prFr(' not in E, 'v003 (H17): «Qué muestra» va en la hoja, antes de cada animación (3), y el lienzo no lleva franja, registro, pie ni frases')
ok(not re.search(r"fillText\('[^']*[=<>≤]", E) and not re.search(r"tgTx\(S, '[^']*[=<>≤]", E), 'el lienzo no escribe expresiones como texto plano')
# el dibujo usa los mismos números que el texto
ok('AA = Math.PI/6' in E and 'XD = 0.72, XD0 = 1.25, XI = 0.22, XI0 = 0.03' in E and 'lmMarco(OX, 1.45, 4.8, 1.05*R, 0, 1.7, 0, 1.05)' in E and 'XX = 0.9' in E and 'var Px = OX + R*Math.cos(XX), Py = OY + R*Math.sin(XX), Ax = OX + R;' in E and 'lmCurva(S, M, Math.sin, 0,' in E, 'constantes de las escenas: a = π/6, x = 0,72 y 0,22, misma escala vertical, x = 0,9')
ok(0.22 < math.pi/6 < 0.72 < 1.25 < math.pi/2 and 0 < 0.03 < 0.22 and 0 < 0.9 < 2, 'los ángulos de las escenas están donde dice el texto (menor y mayor que π/6; dentro del I cuadrante)')
AST = re.findall(r"\{t:([^,]+), a:(.*?), ad:", E); TPIM = {'0': 0, 'PI/6': 2, 'PI/4': 3, 'PI/3': 4, 'PI/2': 6, '2*PI/3': 8, '3*PI/4': 9, '5*PI/6': 10, 'PI': 12}
ok([z[0] for z in AST] == list(TPIM), 'trig-vivo: los nueve ángulos, en orden')
if not SIN_NODO:
    R = json.loads(subprocess.run(['node', '-e', NODO, str(PARTES)], capture_output=True, text=True, check=True).stdout)
    ok(sorted(R) == sorted(ESC), 'escenas definidas: %s' % sorted(R))
    POSV = [str(i) for i in range(9)]; KS = [0, 2, 3, 4, 6, 8, 9, 10, 12]
    SEPL = '\\\\&\\qquad '
    for esc, n in (('trig-idea', 7), ('trig-cota', 6), ('trig-vivo', 5)):
        S = R[esc]; et = 'escena ' + esc
        ok((S['n'], S['sl'][0]['id'], S['sl'][0]['min'], S['sl'][0]['step'], S['sl'][0]['value'], S['hold'], S['run'], S['fin'], S['ini'], S['still']) == (n, 'paso', 1, 1, 1, 3000, 7000*n, n, 1, 1), et + ': deslizador «paso», 7 s por paso, hold 3000, parte en el paso 1 y termina en el último')
        ok(abs(S['asp'] - (S['w']['y1'] - S['w']['y0'])/(S['w']['x1'] - S['w']['x0'])) < 1e-9 and S['asp'] < 2.4, et + ': aspect = alto/ancho del mundo')
        ids = [l[0] for l in S['lab']]; ok(not any(re.match(r'R\d$', z) for z in ids) and 'F' not in ids and 'FN' not in ids and 'Q' not in ids and len(ids) == len(set(ids)), et + ': v003 (H17): sin registro, pregunta ni respuesta en el lienzo (van fuera, en la lectura y en «Qué muestra»)')
        ok(all(len(l) == 4 and l[1] and l[2] for l in S['lab']) and not any(re.search(r'\d\.\d', l[1]) or re.search(r'\d\.\d', l[2]) or '\\sin' in l[1] or 'undefined' in l[1] + l[2] or 'NaN' in l[1] + l[2] for l in S['lab']), et + ': etiquetas con TeX y respaldo, decimales con coma')
        for l in S['lab']: ok(l[1].count('{') == l[1].count('}') and l[1].count('\\left') == l[1].count('\\right'), et + ': llaves sin balancear en el rótulo ' + l[0])
        ok(len(S['aria']) > 400 and 'franja' not in S['aria'] and 'fuera del dibujo' in S['aria'] and S['leg'].count('<span>') == (3 if esc == 'trig-vivo' else 4), et + ': descripción y leyenda')
        ok(sorted(S['lect']) == (sorted(POSV) if esc == 'trig-vivo' else ['x']), et + ': posiciones del deslizador evaluadas: %s' % sorted(S['lect']))
        NE += relaciones(et + ', rótulos', [l[1] for l in S['lab']], 0)
        for pos, lect in S['lect'].items():
            todas = []
            for k in range(n):
                t = lect[k]; ok(t.startswith('\\begin{aligned}') and t.endswith('\\end{aligned}') and 'undefined' not in t and 'NaN' not in t and 'null' not in t and not re.search(r'\d\.\d', t), et + ' lectura: bloque aligned, sin huecos')
                L = t[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]'); ok(len(L) == k + 1, et + ': la lectura del paso %d no es acumulada (posición %s)' % (k + 1, pos))
                if k: ok(t[:-len('\\end{aligned}')].startswith(lect[k - 1][:-len('\\end{aligned}')]), et + ': el paso %d borra algo del anterior' % (k + 1))
                ok(L[-1].startswith('&\\textbf{%d.}\\ \\ ' % (k + 1)) and len(L[-1].split(SEPL)) >= 2, et + ': el paso %d no trae su desarrollo (posición %s)' % (k + 1, pos))
                if k == n - 1: todas = [re.sub(r'^&\\textbf\{\d+\.\}\\ \\ ', '', z) for l in L for z in l.split(SEPL)]
            NL += len(todas)
            largo = lambda z: len(re.sub(r'\\operatorname\{([a-z]+)\}', r'\1', re.sub(r'\\[dt]?frac', '', re.sub(r'\\text', '', z))).replace('\\', '').replace('{', '').replace('}', '').replace(' ', ''))
            ok(all(largo(z) <= 40 for z in todas), et + ' línea larga para el teléfono: ' + ' | '.join(z for z in todas if largo(z) > 40))
            for z in todas: ok(z.count('{') == z.count('}') and z.count('\\left') == z.count('\\right'), et + ': llaves sin balancear en la línea «%s»' % z[:50])
            NE += relaciones('%s, lectura en la posición %s' % (et, pos), todas, 3)
            ok(all(S['cap'][pos][k].startswith('Paso %d. ' % (k + 1)) and not re.search(r'[=<>≤]', S['cap'][pos][k]) for k in range(n)), et + ': pie de cada paso')
    LB = {esc: {l[0]: l[1] for l in R[esc]['lab']} for esc in ESC}; I, Cc, Vv = LB['trig-idea'], LB['trig-cota'], LB['trig-vivo']
    SENX = '\\operatorname{sen}'
    # trig-idea: rótulos y lectura con los números del dibujo
    ok(I['SA'] == SENX + 'a=\\tfrac{1}{2}' and I['CA'] == '\\cos a=\\tfrac{\\sqrt{3}}{2}' and I['PA'] == 'A\\left(\\tfrac{\\sqrt{3}}{2},\\ \\tfrac{1}{2}\\right)' and I['GA'] == '\\left(\\tfrac{\\pi}{6},\\ \\tfrac{1}{2}\\right)' and I['RR'] == 'r=1' and I['TA'] == '\\tfrac{\\pi}{6}' and I['G12'] == '\\tfrac{1}{2}' and K_de('\\tfrac{\\sqrt{3}}{2}') == cosK(2) and K_de('\\tfrac{1}{2}') == senK(2) and valor('\\tfrac{\\pi}{6}').pim == Fr(1, 6), 'trig-idea: coordenadas de A, altura, abscisa y respuesta')
    ok(I['LM'] == '\\lim_{x\\to \\pi/6}' + SENX + 'x=\\tfrac{1}{2}' and I['LS'] == '\\lim_{x\\to a}' + SENX + 'x=' + SENX + 'a' and I['LC'] == '\\lim_{x\\to a}\\cos x=\\cos a' and I['PD'] == I['PI'] == '(\\cos x,\\ ' + SENX + 'x)' and I['GPD'] == I['GPI'] == '(x,\\ ' + SENX + 'x)', 'trig-idea: límites y puntos que se mueven')
    li = ' '.join(R['trig-idea']['lect']['x'])
    for x, lado in (('1{,}25', 1), ('0{,}9', 1), ('0{,}72', 1), ('0{,}03', -1), ('0{,}12', -1), ('0{,}22', -1)):   # v004: los valores del dibujo (marcas en el círculo y en la gráfica)
        xf = float(x.replace('{,}', '.')); v = red(math.sin(xf), 2); d = abs(Fr(v.replace('{,}', '.')) - Fr(1, 2))
        ok(('\\text{calculadora: }' + SENX + x + '\\approx ' + v) in li and ('\\text{distancia a }0{,}5:\\ ' + ((v + '-0{,}5') if lado == 1 else ('0{,}5-' + v)) + '=' + dec(float(d))) in li and (xf > math.pi/6) == (lado == 1) == (math.sin(xf) > 0.5), 'trig-idea, lectura: x = %s' % x)
    ok('\\text{por la derecha: }0{,}95;\\ 0{,}78;\\ 0{,}66' in li and '\\text{por la izquierda: }0{,}03;\\ 0{,}12;\\ 0{,}22' in li and 'var PD = [1.25, 0.9, 0.72], PI_ = [0.03, 0.12, 0.22];' in E and 'var XD = 0.72, XD0 = 1.25, XI = 0.22, XI0 = 0.03;' in E, 'v004 (R1-5): la lectura de trig-idea usa los mismos valores que el dibujo (1,25; 0,9; 0,72 y 0,03; 0,12; 0,22)')
    # trig-cota
    ok(Cc['D1'] == SENX + 'x\\le c\\le x' and Cc['D2'] == '1-\\cos x\\le c\\le x' and Cc['SX'] == SENX + 'x' and Cc['CX'] == '1-\\cos x' and Cc['CC'] == 'c' and Cc['AR'] == '\\text{arco: }x' and Cc['PA'] == 'A(1,\\ 0)' and Cc['PP'] == 'P(\\cos x,\\ ' + SENX + 'x)' and Cc['RR'] == 'r=1', 'trig-cota: rótulos')
    lc = ' '.join(R['trig-cota']['lect']['x'])
    ok(all(z in lc for z in ('x=0{,}9', '0{,}9\\cdot 1=0{,}9', SENX + '0{,}9\\approx 0{,}78', '\\cos 0{,}9\\approx 0{,}62', '1-0{,}62=0{,}38', '0{,}78^{2}=0{,}6084', '0{,}38^{2}=0{,}1444', '0{,}6084+0{,}1444=0{,}7528', 'c=\\sqrt{0{,}7528}\\approx 0{,}87', '0{,}78\\le 0{,}87\\le 0{,}9', '0{,}38\\le 0{,}87\\le 0{,}9')), 'trig-cota, lectura: la cadena completa con x = 0,9')
    ok(Cc.get('N1') == '\\text{figura: caso }0\\lt x\\lt 2' and Cc.get('N2') == '\\text{hoja: para todo }x' and all(z in lc for z in ('\\text{figura: el caso }0\\lt x\\lt 2', '\\text{la hoja demuestra, para todo }x:', '|' + SENX + 'x|\\le |x|', '|1-\\cos x|\\le |x|', '\\text{(casos 1 a 4 de la hoja)}')) and 'entre 0 y 2' in R['trig-cota']['aria'] and 'para todo x' in R['trig-cota']['aria'], 'trig-cota (imprecisión 5): la figura es un caso y la hoja demuestra para todo x, en rótulos, lectura y descripción')
    # trig-vivo (pregunta 5): el decimal de cada ángulo, con su cuenta hecha con π ≈ 3,1416 (cada operación exacta y el redondeo correcto)
    for i, k in enumerate(KS):
        l1 = R['trig-vivo']['lect'][str(i)][0]; p12 = Fr(k, 12); et = 'trig-vivo, posición %d: cuenta del decimal del ángulo' % i
        if k == 0: ok('3{,}1416' not in l1, et); continue
        prod = P4*p12.numerator; coc = prod/p12.denominator; f = lambda q: str(float(q)).replace('.', '{,}') if q != int(q) else str(int(q)); esp = []
        if p12.numerator != 1: esp.append('%d\\cdot 3{,}1416=%s' % (p12.numerator, f(prod)))
        if p12.denominator != 1: esp.append('\\dfrac{%s}{%d}=%s' % (f(prod), p12.denominator, f(coc)))
        ap_ = red(float(coc), 2); esp.append('%s\\approx %s' % (f(coc), ap_))
        ok(ap_ == red(math.pi*float(p12), 2) and '\\text{la cuenta, con }\\pi\\approx 3{,}1416:' in l1 and all(z in l1 for z in esp) and ('\\approx ' + ap_) in l1, et + ': se esperaba %s en «%s»' % (esp, l1[:160]))
    # trig-vivo: en cada posición, ángulo, seno, coseno y tangente contra la tabla exacta
    ok(R['trig-vivo']['sl'][1] == {'id': 'pos', 'tex': 'a', 'min': 0, 'max': 8, 'step': 1, 'value': 3} and R['trig-vivo']['sindato'] == R['trig-vivo']['lect']['3'], 'trig-vivo: deslizador a con nueve posiciones; parte en π/3')
    for i, k in enumerate(KS):
        et = 'trig-vivo, posición %d (%dπ/12)' % (i, k); q = Vv['Q%d' % i]; m = re.match(r'\\text\{ángulo elegido: \}a=(.*)$', q); lv = R['trig-vivo']['lect'][str(i)][-1]
        ok(bool(m) and (valor(m.group(1)).pim or Fr(0)) == Fr(k, 12) and TPIM[AST[i][0]] == k, et + ': el ángulo del rótulo es el del dibujo')
        ok(K_de(Vv['SA%d' % i].split('a=', 1)[1]) == senK(k) and K_de(Vv['CA%d' % i].replace('{=}', '=').replace('{-}', '-').split('a=', 1)[1]) == cosK(k), et + ': rótulos de seno y coseno')
        ma = re.search(r'A=\\left\((.*?),\\ (.*?)\\right\)', lv)
        ok(bool(ma) and K_de(ma.group(1)) == cosK(k) and K_de(ma.group(2)) == senK(k), et + ': coordenadas de A en la lectura')
        ms = re.search(r'\\lim_\{x\\to a\}\\operatorname\{sen\}x=\\operatorname\{sen\}a\\\\&\\qquad \\text\{se reemplaza el valor:\}\\\\&\\qquad \\operatorname\{sen\}a=(.*?)(?:\\\\|$)', lv); mc = re.search(r'\\lim_\{x\\to a\}\\cos x=\\cos a\\\\&\\qquad \\text\{se reemplaza el valor:\}\\\\&\\qquad \\cos a=(.*?)(?:\\\\|$)', lv)
        ok(bool(ms) and bool(mc) and K_de(ms.group(1)) == senK(k) and K_de(mc.group(1)) == cosK(k), et + ': límites del seno y del coseno en la lectura')
        if k: ok(('\\text{en decimal:}\\ ' + m.group(1).replace('\\tfrac', '\\dfrac') + '\\approx ' + red(k*math.pi/12, 2)) in lv, et + ': decimal del ángulo')
        if cosK(k) == CERO:
            ok(k == 6 and ('TA%d' % i) not in Vv and 'TN' in Vv and '\\lim_{x\\to \\pi/2}\\tan x\\text{ no existe}' in lv and '\\cos\\dfrac{\\pi}{2}=0' in lv and '\\tan 1{,}56\\approx 92{,}62' in lv and '\\tan 1{,}58\\approx -108{,}65' in lv and R['trig-vivo']['cap'][str(i)][3].startswith('Paso 4. La recta por el centro y el punto es vertical'), et + ': caso límite, sin tangente y sin límite')
        else:
            mt = re.search(r'\\lim_\{x\\to a\}\\tan x=\\tan a\\\\&\\qquad \\text\{se reemplaza el valor \(paso 4\):\}\\\\&\\qquad \\tan a=(.*?)(?:\\\\|$)', lv)
            ok(K_de(Vv['TA%d' % i].split('a=', 1)[1]) == tanK(k) and bool(mt) and K_de(mt.group(1)) == tanK(k) and ('\\text{denominador: }\\cos a=' in lv), et + ': tangente en el rótulo y en la lectura')
        if 6 < k < 12: ok(('\\text{II cuadrante: }a=\\pi-') in lv and senK(12 - k) == senK(k) and cosK(12 - k) == -cosK(k) and cosK(k).c != cosK(12 - k).c, et + ': reflejo del I cuadrante')
        else: ok('II cuadrante' not in lv, et + ': no es del II cuadrante')
        if cosK(k) != CERO: ok('\\text{es la ordenada de }T=(1,\\ \\tan a)' in lv and (('\\text{II cuadrante: }\\tan a\\text{ es negativa;}\\\\&\\qquad T\\text{ queda bajo el eje horizontal}' in lv) == (float(tanK(k)) < 0) == (6 < k < 12)), et + ': la lectura avisa que T queda bajo el eje justo cuando la tangente es negativa')
    ok(all('\\text{no es }0\\text{: se puede dividir}' in R['trig-vivo']['lect'][str(i)][-1] for i in range(9) if i != 4), 'trig-vivo: la tangente se calcula solo después de comprobar que el denominador cos a no es 0')
    ok('tn === null' in E and "var co = Math.abs(Math.cos(z)) < 1e-9 ? 0 : Math.cos(z), si = Math.abs(Math.sin(z)) < 1e-9 ? 0 : Math.sin(z), Ax = CX + R*co, Ay = CY + R*si, tn = co === 0 ? null : si/co" in E and 'tgSeg(S, CX + R, CY, CX + R, CY + R*tn*a, C.tan, 3, 0)' in E and 'tgSeg(S, CX, CY, CX, CY + R*si*a, C.sec, 3, 0)' in E and 'tgSeg(S, CX, CY, CX + R*co*a, CY, C.alt, 3, 0)' in E, 'trig-vivo: el dibujo usa cos a, sen a y sen a / cos a del mismo ángulo')

# v002, escenas: ningún fondo pintado bajo un rótulo, líneas guía, marcas de trazo nulo y tabla de posiciones de la escena 3
E1 = E[E.index("OA.scene('trig-idea'"):E.index("OA.scene('trig-cota'")]; E3 = E[E.index("OA.scene('trig-vivo'"):]
ok('lmFondo(' not in E1 and 'lmFondo(' not in E3 and 'tgEtq(S, T,' not in E[E.index("OA.scene('trig-idea'"):] and 'function tgGuia(S, x, y, ax, ay, bx, by, col)' in E and E1.count('tgGuia(') == 0 and E3.count('tgGuia(') == 0 and 'function tgDibuja(' in E and E.count('tgDibuja(S, v, {') == 3 and "tgArco(S, OX, OY, 0.8, 0, AA*t, C.rise, 1.6, true)" in E1 and "angulo(xd, C.alt, 0.9," in E1 and "angulo(xi, C.sec, 2.2," in E1, 'escenas: sin fondos pintados; v004: rótulos ubicados por medición (tgDibuja), sin líneas guía; un arco por ángulo, cada uno a su radio (0,8; 0,9; 2,2)')
ok("if (si === 0) prAnillo(S, TG0, CX, CY, C.sec, 6)" in E3 and "if (co === 0) prAnillo(S, TG0, CX, CY, C.alt, 6)" in E3, 'trig-vivo: marca (anillo) cuando el trazo del seno o del coseno se reduce a un punto (pregunta 12)')
mp = re.search(r'var POS = \[(.*?)\];', E3, re.S); FILASP = re.findall(r'\{([^{}]*)\}', mp.group(1)) if mp else []
ok(len(FILASP) == 9, 'trig-vivo: la tabla de posiciones de rótulos tiene 9 filas')
for i, fila in enumerate(FILASP):
    d = {k: [float(z) for z in v.split(',')] for k, v in re.findall(r'(\w+):\[([^\]]*)\]', fila)}
    ok(set(d) == ({'SA', 'CA', 'PA', 'AL', 'RU', 'OO'} | ({'TN'} if i == 4 else {'TA', 'PT'})) and all(len(v) in (2, 6) and all(abs(z) <= 90 for z in v) for v in d.values()), 'trig-vivo: fila %d de la tabla de posiciones: %s' % (i, sorted(d)))
if not SIN_NODO:
    for i in range(9): ok(('{=}' in Vv['CA%d' % i]) and Vv['CA%d' % i].count('=') == 1 and Vv['SA%d' % i].count('=') == 1, 'trig-vivo: forma de los rótulos de seno y coseno en la posición %d' % i)
    for i in (1, 3, 5, 7):
        lv = R['trig-vivo']['lect'][str(i)][-1]; ok(('\\dfrac{1\\cdot 2}{2\\cdot' in lv or '\\cdot 2}{2\\cdot' in lv), 'trig-vivo, posición %d: la división de la tangente trae el producto de fracciones antes de simplificar' % i)

# ───────── 6) correcciones del cuarto revisor (1-dic): dos imprecisiones, lecturas del II cuadrante con una regla por línea, reglas de las cuentas en el aviso y tres observaciones ─────────
# 1) π/3: el coseno vale 0 solo en π/2 + kπ (k entero), y π/3 no es uno de esos ángulos
dice('(eso pasa solo en \\(\\dfrac{\\pi}{2}\\) y en los ángulos que se obtienen sumándole o restándole medias vueltas, \\(\\dfrac{\\pi}{2}+k\\pi\\) con \\(k\\) entero, es decir, con \\(k\\) un número sin decimales, \\(\\ldots,-2,-1,0,1,2,\\ldots\\); \\(\\dfrac{\\pi}{3}\\) no es ninguno de ellos)')
ok('eso pasa solo en los ángulos' not in A and A.index('con \\(k\\) entero, es decir, con \\(k\\) un número sin decimales') == A.index('\\(k\\) entero') - len('con '), 'imprecisión (π/3): «k entero» se explica en su primera aparición y ya no se dice «solo en π/2 y 3π/2»')
ok(all((cosK(k) == CERO) == (k % 12 == 6) for k in range(-48, 49) if k % 2 == 0 or k % 3 == 0) and all((Fr(k, 12) - Fr(1, 2)).denominator == 1 for k in range(-48, 49) if k % 12 == 6) and (Fr(1, 3) - Fr(1, 2)).denominator != 1 and cosK(4) != CERO, 'imprecisión (π/3): el coseno vale 0 justo en π/2 + kπ (tabla exacta, cuatro vueltas) y π/3 no es de esos')
# 2) las cotas, en palabras: en valor absoluto (hoja); para un ángulo positivo (franja y descripción de la figura)
dice('aquí, en valor absoluto (en tamaño, sin contar el signo), ni el seno de un ángulo ni lo que le falta a su coseno para llegar a \\(1\\) superan al ángulo.')
ok('aquí, ni el seno de un ángulo' not in A and any(q.startswith('en un ángulo positivo, ni el seno ni lo que le falta al coseno para llegar a \\(1\\) superan al ángulo.') for q in QUE) and 'Muestra que, en un ángulo positivo, ni el seno ni lo que le falta al coseno para llegar a 1 superan al ángulo.' in E and 'no superan al ángulo.' not in E, 'imprecisión (cotas): la hoja dice «en valor absoluto»; «Qué muestra» y la descripción de trig-cota dicen «ángulo positivo»')
for z in [i/8 for i in range(1, 400)]:
    ok(math.sin(z) <= z and 1 - math.cos(z) <= z and abs(math.sin(-z)) <= z and abs(1 - math.cos(-z)) <= z and math.sin(-z) > -z and 1 - math.cos(-z) > -z, 'cotas en palabras, x = %s: valen sin valor absoluto si x es positivo; con x negativo solo valen en valor absoluto' % z)
# 3) reglas de las cuentas del aviso: once, todas «sin demostrar», y exactas en rejilla
mr = re.search(r'trece reglas de las cuentas:\s*<details><summary>[^<]*</summary>\s*<ol class="reglas">(.*?)</ol></details>', AVISO, re.S); REGLAS = re.findall(r'<li>(.*?)</li>', mr.group(1), re.S) if mr else []
ok(len(REGLAS) == 13 and 'once reglas de las cuentas' not in A, 'aviso de rigor (v004): «trece reglas de las cuentas», en lista numerada plegable de trece (lista %d)' % len(REGLAS))
for z in ('que dos fracciones se multiplican numerador por numerador y denominador por denominador: si \\(q\\) y \\(w\\) son distintos de \\(0\\), \\(\\dfrac{p}{q}\\cdot\\dfrac{u}{w}=\\dfrac{p\\cdot u}{q\\cdot w}\\)', 'que \\(0\\) dividido por un número distinto de \\(0\\) da \\(0\\): si \\(q\\) es distinto de \\(0\\), \\(\\dfrac{0}{q}=0\\)', 'que dos fracciones con el mismo denominador, distinto de \\(0\\), se restan restando los numeradores: si \\(q\\) es distinto de \\(0\\), \\(\\dfrac{p}{q}-\\dfrac{u}{q}=\\dfrac{p-u}{q}\\)', 'ni al <b>amplificarla</b> (al multiplicar su numerador y su denominador por un mismo número distinto de \\(0\\)', 'que dividir por una fracción distinta de \\(0\\) es multiplicar por la fracción invertida', 'que positivo dividido por negativo da negativo: si \\(p\\) y \\(q\\) son positivos, \\(\\dfrac{p}{-q}=-\\dfrac{p}{q}\\)', 'un número distinto de \\(0\\) dividido por su opuesto da \\(-1\\)', 'que menos por menos da más, \\((-p)\\cdot(-q)=p\\cdot q\\) y \\(-(-p)=p\\)', 'que un número distinto de \\(0\\) dividido por sí mismo da \\(1\\)', 'que multiplicar por \\(1\\) o dividir por \\(1\\) no cambia el número, \\(1\\cdot p=p\\) y \\(\\dfrac{p}{1}=p\\)', 'que restar es sumar el opuesto, \\(p-q=p+(-q)\\)'):
    ok(_nr(z) in AVISO.lower() and any(_nr(z) in r_.lower() for r_ in REGLAS), 'aviso de rigor: falta la regla de las cuentas «%s»' % z[:60])
ok('\\(p\\), \\(q\\), \\(u\\), \\(w\\) y \\(h\\) son números cualesquiera.' in AVISO and AVISO.index('\\(w\\) y \\(h\\) son números cualesquiera') < AVISO.index('\\dfrac{u}{w}'), 'v003: la letra w está declarada antes de la regla del producto de fracciones')
_GR = [Fr(a, b) for a in range(-6, 7) for b in (1, 2, 3)]
for p_ in _GR:
    for q_ in _GR:
        ok(p_ - q_ == p_ + (-q_) and (-p_)*(-q_) == p_*q_ and -(-p_) == p_ and p_/1 == p_, 'reglas de las cuentas (exacto): restar, menos por menos y dividir por 1, p = %s, q = %s' % (p_, q_))
        if p_ > 0 and q_ > 0: ok(p_/(-q_) == -(p_/q_) < 0 and p_/(-p_) == -1 == (-p_)/p_ and p_/p_ == 1 == (-p_)/(-p_) and all((p_/q_)*(u_/w_) == (p_*u_)/(q_*w_) for u_ in (Fr(-5, 2), Fr(1), Fr(3, 7)) for w_ in (Fr(-2), Fr(1, 3), Fr(4))), 'reglas de las cuentas (exacto): signo del cociente, opuesto, sí mismo y producto de fracciones, p = %s, q = %s' % (p_, q_))
for z_ in (R2, R3, UNO/R3, R2/K(2), R3/K(2)):
    ok(z_/(-z_) == -UNO and z_/z_ == UNO and z_/(-UNO) == -(z_/UNO) and z_/UNO == z_, 'reglas de las cuentas (exacto, con radicales)')
# 4) observaciones: segunda parte del coseno con sus líneas, HA ≤ c con su porqué, y el producto del ejercicio C en dos pasos
dice2('&|\\cos x-\\cos a|\\le 2\\cdot |x-a|\\\\ &\\qquad\\text{primera parte}\\\\ &\\lt 2\\cdot \\delta\\\\ &\\qquad\\text{porque }|x-a|\\lt \\delta\\\\ &=2\\cdot \\dfrac{\\varepsilon}{2}\\\\ &\\qquad\\text{porque }\\delta=\\dfrac{\\varepsilon}{2}\\\\ &=\\varepsilon\\\\ &\\qquad\\text{se simplifica el }2')
dice('La segunda parte es la misma, con \\(\\delta=\\dfrac{\\varepsilon}{2}\\). Sus líneas: se fija una tolerancia cualquiera \\(\\varepsilon\\gt 0\\); se elige \\(\\delta=\\dfrac{\\varepsilon}{2}\\), que es positivo; y se toma un \\(x\\) cualquiera con \\(0\\lt |x-a|\\lt \\delta\\). Entonces:', 'Como \\(\\varepsilon\\) era cualquiera y el \\(x\\) también, se cumple la definición: \\(\\lim_{x\\to a}\\cos x=\\cos a\\).', '\\(a=1\\), \\(\\varepsilon=0{,}1\\), \\(\\delta=0{,}05\\) y \\(x=1{,}04\\): \\(\\cos 1{,}04\\approx 0{,}51\\); \\(0{,}54-0{,}51=0{,}03\\); y \\(0{,}03\\lt 0{,}1\\).',
     'Del mismo modo, como \\(PH^{2}\\) no es negativo, \\(HA^{2}\\le c^{2}\\); y como \\(HA\\) y \\(c\\) no son negativos, \\(HA\\le c\\).',
     'producto \\(10\\cdot\\dfrac{1}{2}=\\dfrac{10\\cdot 1}{2}=\\dfrac{10}{2}\\); se divide: \\(\\dfrac{10}{2}=5\\); suma \\(12+5=17\\)')
ok(red(math.cos(1.04), 2) == '0{,}51' and Fr('0.54') - Fr('0.51') == Fr('0.03') < Fr('0.1') and Fr('0.1')/2 == Fr('0.05') and abs(Fr('1.04') - 1) < Fr('0.05') and 10*Fr(1, 2) == Fr(10*1, 2) == Fr(10, 2) == 5 and 12 + 5 == 17, 'observaciones: segunda parte del coseno con números (ε = 0,1; δ = 0,05; x = 1,04) y producto del ejercicio C')
for e_ in (Fr(1, 100), Fr(1, 10), Fr(1, 2), Fr(3)):
    for a_ in (-2.0, 0.0, 1.0, 2.5):
        for t_ in (-0.99, -0.5, 0.01, 0.5, 0.99):
            x_ = a_ + t_*float(e_/2); ok(2*(e_/2) == e_ and abs(math.cos(x_) - math.cos(a_)) <= 2*abs(x_ - a_) + 1e-12 and 2*abs(x_ - a_) < float(e_), 'segunda parte del coseno, en rejilla: ε = %s, a = %s, x = %s' % (e_, a_, x_))
for z in [i/50 for i in range(1, 100)]:
    ph, ha = math.sin(z), 1 - math.cos(z); c_ = math.hypot(ph, ha); ok(ph*ph >= 0 and ha*ha <= c_*c_ + 1e-12 and ha <= c_ + 1e-12 and ph <= c_ + 1e-12, 'HA ≤ c y PH ≤ c en rejilla, x = %s' % z)
# ───────── 7) v003 (pregunta 6): en trig-vivo, cada línea de la lectura es UNA operación y lleva su nombre en la línea de arriba; cada igualdad, recalculada exacta ─────────
if not SIN_NODO:
    def es_nombre(z): return '\\text' in z and (z.rstrip().endswith(':') or z.rstrip().endswith(':}'))
    def es_expr(z): return '\\text' not in z and ('=' in z or '\\approx' in z)
    NLIN = 0
    for pos in POSV:
        k = KS[int(pos)]
        for paso, t in enumerate(R['trig-vivo']['lect'][pos]):
            if paso != 4: continue
            for st, bl in enumerate(t[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]')):
                L = [re.sub(r'^&\\textbf\{\d+\.\}\\ \\ ', '', z) for z in bl.split(SEPL)]
                lista = False
                for j, z in enumerate(L):
                    if z.startswith('\\text{los tres límites en }'): lista = True; continue
                    if not es_expr(z) or lista: continue
                    NLIN += 1
                    ok(j > 0 and es_nombre(L[j - 1]), 'trig-vivo, posición %s, paso %d: la línea «%s» no lleva su nombre en la línea de arriba (arriba: «%s»)' % (pos, st + 1, z[:60], L[j - 1][:60] if j else ''))
                    ok(z.count('=') + z.count('\\approx') == 1 and not re.search(r'\\le(?![a-z])', z), 'trig-vivo, posición %s, paso %d: la línea «%s» trae más de una operación' % (pos, st + 1, z[:60]))
                # las igualdades de la división de la tangente, exactas, y cada una parte de donde terminó la anterior
                if st == 3 and cosK(k) != CERO:
                    ig = [z for z in L if es_expr(z) and '=' in z and '\\approx' not in z and not z.startswith('\\tan a=') and ('frac' in z or z.startswith('\\tan') or z.startswith('-'))]
                    lados = [l for z in ig for l in z.split('=')[1:]]
                    ok(len(ig) >= 2 and all(K_de(l) == tanK(k) for l in lados), 'trig-vivo, posición %s: cada lado de cada igualdad de la división vale tan a (exacto): %s' % (pos, ig))
                    ok(all(ig[q].split('=')[1] == ig[q + 1].split('=')[0] for q in range(1, len(ig) - 1)) and ig[0].split('=')[1] == ig[1].split('=')[0], 'trig-vivo, posición %s: cada línea de la división parte de donde terminó la anterior' % pos)
                    ok(ig[0].startswith('\\tan') and K_de(ig[0].split('=')[1]) == senK(k)/cosK(k), 'trig-vivo, posición %s: primera línea, se reemplazan seno y coseno' % pos)
    ok(NLIN > 150, 'trig-vivo: líneas de operación revisadas: %d' % NLIN)
    # reglas nombradas en las lecturas: cada una está en el aviso
    lvt = ' '.join(' '.join(v) for v in R['trig-vivo']['lect'].values())
    for nom, regla in (('\\text{positivo dividido por}', 'que positivo dividido por negativo da negativo'), ('\\text{su opuesto da }-1:', 'dividido por su opuesto da \\(-1\\)'), ('\\text{dividir por }1\\text{ no lo cambia:}', 'dividir por \\(1\\) no cambia el número'),
                       ('0\\text{ dividido por un número}', 'que \\(0\\) dividido por un número distinto de \\(0\\) da \\(0\\)'), ('\\text{se multiplica por la invertida:}', 'multiplicar por la fracción invertida'), ('\\text{producto de fracciones:}', 'dos fracciones se multiplican numerador por numerador'),
                       ('\\text{se simplifica el }2:', 'no cambia de valor al simplificarla'), ('\\text{se amplifica por }\\sqrt{3}:', '<b>amplificarla</b>'), ('\\text{arriba, multiplicar por }1\\text{ no lo cambia:}', 'que multiplicar por \\(1\\)'), ('\\text{se restan los numeradores:}', 'se restan restando los numeradores'),
                       ('\\text{un número dividido por sí mismo da }1:', 'dividido por sí mismo da \\(1\\)')):
        ok(nom in lvt and _nr(regla) in AVISO.lower(), 'v003: la regla «%s» se nombra en la lectura y está en el aviso' % regla)
    ok('número positivo que, multiplicado por sí mismo, da \\(3\\)' in A, 'v003: «abajo, definición de √3»: la definición está en la hoja')
    # II cuadrante: la resta con denominador común, en dos líneas
    for pos, den in (('5', 3), ('6', 4), ('7', 6)):
        l1 = R['trig-vivo']['lect'][pos][0]
        ok(('\\pi-\\dfrac{\\pi}{%d}=\\dfrac{%d\\pi}{%d}-\\dfrac{\\pi}{%d}' % (den, den, den, den)) in l1 and ('\\dfrac{%d\\pi}{%d}-\\dfrac{\\pi}{%d}=\\dfrac{%d\\pi}{%d}' % (den, den, den, den - 1, den)) in l1 and Fr(den, den) - Fr(1, den) == Fr(den - 1, den), 'v003: π − π/%d con denominador común, en la posición %s' % (den, pos))
    for i in (0, 1, 2, 3, 4, 8): ok('\\text{positivo dividido por}' not in ' '.join(R['trig-vivo']['lect'][str(i)]), 'trig-vivo, posición %d: no es del II cuadrante y no trae la línea del signo' % i)
    ok(all('\\dfrac{0}{%s}=0' % d in ' '.join(R['trig-vivo']['lect'][p_]) for p_, d in (('0', '1'), ('8', '-1'))), 'v003: tan 0 y tan π, con la regla «0 dividido por un número distinto de 0 da 0»')

# ───────── 8) v004: las observaciones de R1, R2 y R3 sobre la v003 ─────────
dice('Sea \\(f\\) una función definida en todos los \\(x\\) cercanos a \\(a\\) (en un <b>intervalo abierto</b> que contiene a \\(a\\): todos los números entre dos números dados, sin esos dos), salvo quizá en \\(a\\).')   # R1-1
ok(A.index('Sea \\(f\\) una función definida en todos los') < A.index('significa, por definición: para todo \\(\\varepsilon\\gt 0\\)'), 'R1-1: la condición sobre el dominio va antes de la definición')
dice('Si el numerador tiene límite \\(0\\) y el denominador tiene límite distinto de \\(0\\), el límite es \\(0\\).')   # R1-3
ok('Un \\(0\\) en el numerador, con denominador distinto de \\(0\\)' not in A, 'R1-3: ya no dice «un 0 en el numerador»')
dice('y, como los ceros del denominador están separados por media vuelta, cerca del lugar el denominador no vale \\(0\\).')   # R1-4
if not SIN_NODO:
    lv4 = R['trig-vivo']['lect']['4'][-1]
    ok('\\text{cerca de }\\tfrac{\\pi}{2}\\text{ el coseno no vale }0' in lv4 and lv4.index('el coseno no vale }0') < lv4.index('\\tan x\\text{ no existe}'), 'R1-2: en π/2 la lectura dice que el coseno no vale 0 cerca, antes de concluir «no existe»')
    li4 = ' '.join(R['trig-idea']['lect']['x'])
    ok('0{,}62' not in li4 and '0{,}53' not in li4 and '0{,}42' not in li4, 'R1-5: la lectura de trig-idea no trae valores que el dibujo no muestra')
# R2-6: una operación por línea, nombrada
for f_, l_ in (('\\sec x', '\\pi/3'), ('\\operatorname{cosec}x', '\\pi/6')):
    dice('Sustitución directa: \\(\\lim_{x\\to %s}%s=\\dfrac{1}{\\frac{1}{2}}\\). Se multiplica por la invertida: \\(\\dfrac{1}{\\frac{1}{2}}=1\\cdot\\dfrac{2}{1}\\). Multiplicar por \\(1\\) no lo cambia: \\(1\\cdot\\dfrac{2}{1}=\\dfrac{2}{1}\\). Dividir por \\(1\\) no lo cambia: \\(\\dfrac{2}{1}=2\\).' % (l_, f_))
ok('=1\\cdot\\dfrac{2}{1}=2\\)' not in A and Fr(1)/Fr(1, 2) == 1*Fr(2, 1) == 2, 'R2-6: secante y cosecante, una operación por línea (y exacto)')
dice('Un número distinto de \\(0\\) dividido por sí mismo da \\(1\\): \\(\\dfrac{\\frac{\\sqrt{2}}{2}}{\\frac{\\sqrt{2}}{2}}=1\\).', '\\(0\\) dividido por un número distinto de \\(0\\) da \\(0\\): \\(\\dfrac{0}{1}=0\\).')
dice('&1-\\cos x\\le 1-(-1)\\\\ &\\qquad\\text{se resta un número mayor o igual que }-1\\\\ &1-(-1)=1+1\\\\ &\\qquad\\text{menos por menos}\\\\ &1+1=2\\\\ &\\qquad\\text{suma}')
ok('1-(-1)=1+1=2' not in A, 'R2-6: caso 2 ya no encadena dos operaciones')
dice('&=1\\cdot 1+1\\cdot(-m)+(-m)\\cdot 1+(-m)\\cdot(-m)\\\\ &\\qquad\\text{distributiva: cada término por cada término}', '&\\qquad 1\\cdot 1=1', '&\\qquad (-m)\\cdot 1=-m', '&\\qquad\\text{menos por menos: }(-m)\\cdot(-m)=m^{2}')
for m_ in (Fr(-3), Fr(0), Fr(1, 2), Fr(7, 3)):
    ok((1 - m_)*(1 - m_) == 1*1 + 1*(-m_) + (-m_)*1 + (-m_)*(-m_) == 1 - m_ - m_ + m_*m_ == 1 - 2*m_ + m_**2, 'R2-6: (1 − m)² término a término, exacto, m = %s' % m_)
# R2-7
dice('&\\text{avanza }\\dfrac{\\cos a}{\\cos a}\\text{, sube }\\dfrac{\\operatorname{sen}a}{\\cos a}\\\\ &\\qquad\\text{las dos se dividen por }\\cos a', 'la regla «si \\(p\\) y \\(q\\) no son negativos y \\(p^{2}\\le q^{2}\\), entonces \\(p\\le q\\)» (aviso de rigor), con \\(p=|\\operatorname{sen}x|\\) y \\(q=1\\), da \\(|\\operatorname{sen}x|\\le 1\\)')
ok('Al dividir las dos cantidades por' not in A, 'R2-7: la división por cos a va en líneas de cuenta')
# R2-10: términos explicados en su primer uso; letras con un solo significado
for t_, expl in (('desigualdad triangular', '(la distancia de \\(p+q\\) al \\(0\\) no pasa'), ('valores notables', '(los valores exactos del seno y del coseno'), ('teorema del sándwich', '(un teorema que encierra la función'), ('sumandos', '(los sumandos son los números que se suman)')):
    i_ = A.find(t_); ok(i_ >= 0 and 0 <= A.find(expl, i_) - i_ < 120, 'R2-10: «%s» se explica en su primer uso' % t_)
i_ = A.find('constante'); ok(0 <= A.find('el límite de un número fijo, que no cambia con', i_) - i_ < 80, 'R2-10: «constante» se explica en su primer uso')
ok(not re.search(r'(?<![a-z\\])h\(', A[A.index('De la vida cotidiana'):]) and A.count('g(x)') >= 4 and 'posición horizontal' in A and 'distancia horizontal' not in A, 'R2-10: la altura de la rueda es g(x) (h queda para el pedazo de ángulo) y d(x) es la posición horizontal, con signo')
i_ = A.find('g(x)'); ok(0 <= A.find('se lee «g de \\(x\\)»', i_) - i_ < 120, 'R2-26: g(x) se lee en su primer uso')
# R2-20: bloques largos partidos
ok('<details><summary>Ver las trece reglas, una por una, con ejemplos</summary>' in AVISO and '<details><summary>Comprobación con números (un solo caso)</summary>' in AVISO, 'R2-20: las trece reglas, en lista numerada plegable; la comprobación de las fórmulas, plegable')
for z in ('<b>1) Tres lados iguales.</b>', '<b>2) El pie \\(H\\).</b>', '<b>3) Pitágoras dos veces.</b>', '<b>4) La abscisa \\(m\\).</b>', '<b>5) La ordenada.</b>', '<b>1) El reflejo.</b>', '<b>2) El trazo vertical.</b>', '<b>3) La abscisa.</b>', '<b>1) La tangente.</b>', '<b>2) La secante.</b>', '<b>3) La cosecante y la cotangente.</b>', '<b>4) Resumen.</b>'):
    ok(z in A, 'R2-20: falta el paso corto «%s»' % z)
bl_ = [len(re.sub(r'\\\[.*?\\\]', '', x, flags=re.S)) for x in re.split(r'<br>|</?p>|</?li>|<ol|</ol>', A)]
ok(max(bl_) < 1500, 'R2-20: ningún bloque de texto corrido pasa de 1500 caracteres (máximo %d)' % max(bl_))
# R2-26: lectura del símbolo en su primer uso
for pat_, lec_, mg_ in ((r'\\lt', '(\\(\\lt\\) se lee «menor que»', 40), (r'\\gt', '(\\(\\gt\\) se lee «mayor que»)', 40), (r'\\ne(?![a-z])', '\\(\\ne\\) se lee «distinto de»', 0), (r'\\\(-x\\\)', '(se lee «menos \\(x\\)»', 20)):
    m_ = re.search(pat_, A); j_ = A.find(lec_); ok(bool(m_) and j_ >= 0 and (j_ - m_.start() <= mg_ if mg_ else j_ <= m_.start() + 10), 'R2-26: «%s» en su primer uso (símbolo en %s, lectura en %s)' % (lec_, m_.start() if m_ else None, j_))
# R3: dibujo
ok("['RU', 'r=1', 'r = 1', '']" in E and "['RV', '\\\\text{recta vertical de abscisa }1'" in E and "['U1', '1', '1', '']" in E and "['U15', '1{,}5', '1,5', '']" in E and "['UY', '1', '1', '']" in E, 'R3-12 y R3-19: «r = 1» en trig-vivo; números de los ejes y «recta vertical de abscisa 1» como fórmulas dibujadas')
ok(not re.search(r"tgTx\(S, '", E) and 'lmNum(' not in E[E.index("OA.scene('trig-idea'"):] and 'prFr(' not in E, 'R3-19: el lienzo no escribe texto plano (ni números de ejes ni frases)')
ok("if (cl === 'TA' || cl === 'TN') T.L(id, x, y, 0, 9, p[1], ob);" in E and "if (i) pon('AL', 'AL'," in E, 'R3-18d/e y «a = 0»: la tangente y «no hay punto T» a 9 px de la vertical; sin letra a cuando a = 0')
ok('#lim-trig .card:has(> .stage[data-scene^="trig-"]){overflow-x:visible}' in open(PARTES/'11.art.html', encoding='utf-8').read(), 'R3-28: en teléfono los lienzos dentro de tarjeta llegan a todo el ancho')
ok(all(z in E for z in ("['K3', 'PH=' + SEN + 'x'", "['K4', 'HA=1-\\\\cos x'", "['K5', 'PH\\\\le c\\\\text{ y }HA\\\\le c'", "['K6', 'c\\\\le x'")), 'R3 (otros): trig-cota usa el ancho desde el paso 3 (una fila por paso a la derecha)')
ok('var TGC = {}, TGREC = null, TGFIJO = false, TGGAP = 6, TGCERCA = 12;' in E and 'function guia(b, x0, y0)' in E and 'if (INK[py*W + px]) return null;' in E, 'R3-18 (v005): cada rótulo a 6 px o más de todo trazo y rótulo, a 12 px o menos de lo que nombra o con una guía que no cruza nada (medido en el navegador por qa/rigor/medir_rotulos_l30_h11.py)')

# ───────── 9) v005: segunda vuelta de R1, R2 y R3 ─────────
ok('\\text{fórmula de }g' in A and '\\text{fórmula de }h' not in A, 'v005-1: ejercicio C b) dice «fórmula de g»')
dice('Valores de la tabla: \\(\\tan\\dfrac{\\pi}{4}=\\dfrac{\\frac{\\sqrt{2}}{2}}{\\frac{\\sqrt{2}}{2}}\\). Un número distinto de \\(0\\) dividido por sí mismo da \\(1\\): \\(\\dfrac{\\frac{\\sqrt{2}}{2}}{\\frac{\\sqrt{2}}{2}}=1\\).')   # v005-2
ok('=\\dfrac{\\frac{\\sqrt{2}}{2}}{\\frac{\\sqrt{2}}{2}}=1\\)' not in A.replace('Un número distinto de \\(0\\) dividido por sí mismo da \\(1\\): \\(\\dfrac{\\frac{\\sqrt{2}}{2}}{\\frac{\\sqrt{2}}{2}}=1\\)', ''), 'v005-2: ya no hay tan π/4 con dos operaciones en una línea')
ok("pon('RU', 'RU', CX + 0.5*R*co, CY + 0.5*R*si, null, {seg:[CX, CY, Ax, Ay]});" in E and "pon('OO', 'OO', CX, CY, null, {r:(si === 0 || co === 0) ? 7 : 3});" in E and "{seg:[CX, CY, CX + R*co, CY], r:co === 0 ? 7 : 0}" in E, 'v005-3, 4 y 8: r = 1 nombra el radio OA, O nombra el centro, cos a nombra su trazo (distancia medida a lo que nombran)')
ok('var TGC = {}, TGREC = null, TGFIJO = false, TGGAP = 6, TGCERCA = 12;' in E and 'dobj(b, q) <= TGCERCA - 1' in E and 'if (INK[py*W + px]) return null;' in E and 'function tgGuiaS(S, g)' in E, 'v005 (regla general): cada rótulo a 6 px o más de todo trazo y rótulo, a 12 px o menos de lo que nombra o con guía que no cruza trazos ni rótulos')
ok("lmEtq(T, M, 'LM', 1.76, 0.6, -100); if (ap(7) > 0.4) lmEtq(T, M, 'LS', 1.76, 0.42, -100); if (ap(7) > 0.7) lmEtq(T, M, 'LC', 1.76, 0.24, -100);" in E and 'sin punto' not in E and 'sin punto' not in A and 'lmMarco(5.2, OY, 5.2, 1.05*R, 0, 1.7, 0, 1.05)' in E, 'v005-7: en pantalla ancha los tres límites van juntos, sobre el eje (gráfica más ancha)')
ok("'GPD'" in E and 'T.L(ids[5]' not in E and 'lmEtq(T, M, ids[4]' not in E, 'v005-5 y 10: la gráfica de trig-idea ya no lleva rótulos (x, sen x) lejos de su punto: cada punto se lee por su x y su trazo vertical')
ok("['TN', TGANCHO ? '\\\\text{no hay punto }T'" in E and 'R = TGANCHO ? 2.2 : 2.0, LV = 1.81*R;' in E, 'v005: círculo de trig-vivo más grande (radio 2,2 y 2) y «sin punto T» más corto, para que todo quepa junto a lo que nombra')
dice('En pantalla ancha, a la derecha del dibujo se va escribiendo, una fila por paso, lo obtenido: \\(PH=\\operatorname{sen}x\\) (paso 3), \\(HA=1-\\cos x\\) (paso 4), \\(PH\\le c\\) y \\(HA\\le c\\) (paso 5), \\(c\\le x\\) y las dos cadenas de la respuesta (paso 6). En el teléfono no hay lugar: en el dibujo, arriba, van solo las dos cadenas, y lo de cada paso está en la cuenta numerada, que va debajo, fuera del dibujo, junto con la frase de cada paso.')   # v005-11
if not SIN_NODO:
    lc_ = ' '.join(R['trig-cota']['lect']['x']); ok('PH=' + SENX + 'x' in lc_ and 'HA=1-\\cos x' in lc_ and '\\le' in lc_, 'v005-11: lo de las filas de la derecha está en la cuenta numerada (teléfono)')
M_ = open(RAIZ/'qa'/'rigor'/'medir_rotulos_l30_h11.py', encoding='utf-8').read()
ok('GAP = 6; CERCA = 12' in M_ and 'lejos de lo que nombra' in M_ and 'guía que cruza un trazo' in M_ and 'guía que cruza un rótulo' in M_, 'v005: la medición en el navegador revisa 6 px a trazos y rótulos, 12 px a lo que nombra (o guía) y guías que no cruzan nada')

print('%d comprobaciones. Relaciones numéricas recalculadas en la hoja: %d (más %d continuaciones de cadena «&=»); en rótulos y lecturas de las escenas: %d (%d líneas de lectura). En total, %d igualdades «=» exactas, %d aproximaciones «≈» (numéricas) y %d comparaciones de orden.%s' % (N[0], NH, NC, NE, NL, CNT['exactas'], CNT['aprox'], CNT['orden'], ' SIN node: las escenas no se evaluaron con su código.' if SIN_NODO else ' Escenas evaluadas con su código real, en todos los pasos y en las nueve posiciones del deslizador.'))
print('Exacto: racionales (Fraction), radicales en Q(√2, √3), múltiplos de π y valores notables. Numérico (math, con tolerancia): cada «≈», senos y cosenos de ángulos decimales y las desigualdades de las demostraciones en rejilla.')
print('No comprobado por código: que cada límite valga «para todo épsilon» (solo rejilla y llegadas numéricas), los hechos de geometría usados sin demostrar, los argumentos con letras de las demostraciones, la posición de los rótulos en el lienzo (se midió aparte en el navegador, a 390 y 820 píxeles: ningún rótulo sobre un trazo ni sobre otro rótulo; aquí solo se comprueba la tabla) y la redacción.')
print('Lote 30 H11: sin errores' if not err else 'ERRORES (%d):\n- ' % len(set(err)) + '\n- '.join(sorted(set(err)))); sys.exit(1 if err else 0)
