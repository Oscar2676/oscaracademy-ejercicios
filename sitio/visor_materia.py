"""Arma el visor por clases de una presentación de materia (láminas como imagen).
Uso: ver las llamadas al final de taller/pedidos (prueba opción A/B/C, 30-nov-2026).
Después de armar, correr sitio/herramientas/enlaces_pptx.py ARCHIVO.pptx CARPETA para activar los enlaces internos del PowerPoint."""
import json, os, re, subprocess, sys
PL = open(os.path.join(os.path.dirname(__file__), '..', 'materia/calculo-integral/integral-de-riemann/clase-1.html'), encoding='utf-8').read()
def armar(pdf, md, carpeta, curso, nombre, pdfname, pie, clases, res=100):
    D = os.path.join(os.path.dirname(__file__), '..', carpeta); os.makedirs(D + '/img', exist_ok=True)
    subprocess.run(['pdftoppm', '-jpeg', '-jpegopt', 'quality=80', '-r', str(res), pdf, D + '/img/l'], check=True)
    fs = sorted(os.listdir(D + '/img')); n = len(fs)
    import collections
    t = open(md, encoding='utf-8').read().split('<!-- Slide number: ')[1:]
    S = [[l.strip() for l in b.split(' -->', 1)[1].split('### Notes')[0].split('\n') if l.strip() and not l.startswith('![')] for b in t]
    cnt = collections.Counter(l for s in S for l in set(s)); com = {l for l, c in cnt.items() if c > len(S) * 0.3}
    tit = [([l for l in s if l not in com and len(l) > 3] or [nombre])[0][:90] for s in S]
    def nav(act):
        o = ['<a class="btn%s" href="clase-%d.html"%s>Clase %d</a>' % ('' if k == act else ' sec', k, ' aria-current="page"' if k == act else '', k) for k in range(1, len(clases) + 1)]
        o.append('<a class="btn%s" href="completa.html">Completa</a>' % ('' if act == 0 else ' sec')); return ''.join(o)
    def pag(fn, titulo, sub, act, a, b):
        h = PL
        h = re.sub(r'<title>.*?</title>', '<title>%s · %s · Oscar Academy</title>' % (titulo, nombre), h)
        h = h.replace('› Cálculo integral › La integral de Riemann', '› %s › %s' % (curso, nombre))
        h = re.sub(r'<h1>.*?</h1><p class="sub">.*?</p>', '<h1>%s</h1><p class="sub">%s</p>' % (titulo, sub), h)
        h = h.replace('Integral_de_Riemann_v6.pdf', pdfname)
        h = re.sub(r'<nav class="clases" aria-label="Clases">.*?</nav>', '<nav class="clases" aria-label="Clases">%s</nav>' % nav(act), h)
        h = re.sub(r'<footer>.*?</footer>', '<footer>Creado por Óscar Morales León asistido por IA. · %s</footer>' % pie, h)
        L = [{"f": fs[k - 1], "t": tit[k - 1]} for k in range(a, b + 1)]
        h = re.sub(r'var L=\[.*?\],i=0', lambda m: 'var L=' + json.dumps(L, ensure_ascii=False) + ',i=0', h, flags=re.S)
        open(os.path.join(D, fn), 'w', encoding='utf-8').write(h)
    for k, (t_, s_, a, b) in enumerate(clases, 1):
        pag('clase-%d.html' % k, 'Clase %d · %s' % (k, t_), '%s · láminas %d a %d' % (s_, a, b), k, a, b)
    pag('completa.html', 'Presentación completa', '%d láminas' % n, 0, 1, n)
    subprocess.run(['cp', pdf, os.path.join(D, pdfname)], check=True)
    return n
if __name__ == '__main__':
    M = '/home/claude/mat/'
    print(armar(M + 'comb.pdf', M + 'comb.md', 'materia/numeros-combinatorios/numeros-combinatorios', 'Números combinatorios', 'Números combinatorios', 'OA_Numeros_combinatorios_REV02.pdf', 'Números combinatorios REV02',
        [('Principios de conteo', 'Regla del producto, regla de la suma y árbol de resultados', 1, 8), ('Variaciones y permutaciones', 'Con y sin repetición, objetos iguales y ordenamientos en círculo', 9, 17), ('El número combinatorio', 'Cuándo no importa el orden, cómo se calcula y sus casos', 18, 25), ('Stifel, Pascal y aplicaciones', 'La fórmula de Stifel, el triángulo de Pascal y problemas', 26, 37)]))
    print(armar(M + 'cuad.pdf', M + 'cuad.md', 'materia/algebra/ecuaciones-cuadraticas', 'Álgebra', 'Ecuaciones cuadráticas', 'OA_Ecuaciones_Cuadraticas_REV02.pdf', 'Ecuaciones cuadráticas REV02',
        [('Reconocer y resolver por métodos directos', 'Forma de la ecuación, producto nulo, cuadrado aislado e incompletas', 1, 31), ('Ejercicios de métodos directos', 'Ejercicios A, B y C resueltos paso a paso', 32, 52), ('Completar el cuadrado y la fórmula', 'De dónde sale la fórmula y sus tres casos', 53, 89), ('Ejercicios con la fórmula', 'Ejercicios A, B y C resueltos paso a paso', 90, 117), ('Raíces, vértice y gráfica', 'Vértice, eje de simetría y ejercicios', 118, 162)], res=90))
