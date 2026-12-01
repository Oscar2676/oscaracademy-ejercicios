/* L30 H08 · límite de las funciones por trozos, por sustitución directa: f(x) = x² si x < 2 y f(x) = x − 1 si x ≥ 2. En el 1 (dentro del trozo izquierdo) basta reemplazar: 1² = 1. En el 2 (punto de unión) se calcula un lateral con cada trozo, 2² = 4 y 2 − 1 = 1; son distintos y no hay límite, aunque f(2) = 1 (por pasos); y el lugar a que se mueve (número ↔ figura) */
function trF(x){ return x < 2 ? x*x : x - 1; }   /* f(2) = 1 */
/* banda sobre el eje x (un intervalo), con extremos abiertos opcionales */
function trBanda(S, M, xa, xb, col, ea, eb){ var c = S.ctx, y = S.Y(M.gy(0)); if (xb - xa < 1e-6) return; c.setLineDash([]); c.globalAlpha = 0.38; c.strokeStyle = col; c.lineWidth = 6; c.beginPath(); c.moveTo(S.X(M.gx(xa)), y); c.lineTo(S.X(M.gx(xb)), y); c.stroke(); c.globalAlpha = 1; if (ea) lmPunto(S, M, xa, 0, col, true, 2.6); if (eb) lmPunto(S, M, xb, 0, col, true, 2.6); }
/* cota del salto: flecha doble vertical, corrida dx píxeles a la derecha de x */
function trSalto(S, M, x, ya, yb, col, dx){ var ym = (ya + yb)/2; lmFlecha(S, M, x, ym, x, yb, col, 1.3, dx, 0); lmFlecha(S, M, x, ym, x, ya, col, 1.3, dx, 0); }
OA.scene('tr-idea', (function(){
  var N = 7, Q = '\\\\&\\qquad ', f = trF;
  /* punto de unión, límite por la izquierda, límite por la derecha y valor en el punto de unión; lugar interior y su límite */
  var A = 2, LI = 4, LD = 1, VA = 1, A1 = 1, V1 = 1;
  /* un solo marco: ventana −1 ≤ x ≤ 5 y 0 ≤ y ≤ 5; la curva y = x² nace en el borde izquierdo (II cuadrante), porque el trozo vale para todo x < 2 */
  var M = lmMarco(-0.6, 2.3, 5.2, 3.9, -1, 5, 0, 5);
  var PZ = [['Q', '\\text{¿basta reemplazar?}', '¿basta reemplazar?', 'pt'], ['F', '\\Longrightarrow\\ \\text{en }1\\text{, sí; en }2\\text{, no}', '⟹ en 1, sí; en 2, no', 'diff'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''],
    ['CI', 'y=x^{2}', 'y = x²', ''], ['CD', 'y=x-1', 'y = x − 1', ''], ['PA', '(2,\\ 4)', '(2, 4)', ''], ['PC', '(2,\\ 1)', '(2, 1)', ''],
    ['IN', '0\\lt x\\lt 2', '0 < x < 2', 'diff'], ['PI', '(1,\\ 1)', '(1, 1)', 'diff'],
    ['SI', '\\lim_{x\\to 1}f(x)=1^{2}=1', 'lím x→1 f(x) = 1² = 1', 'diff'],
    ['SL', '2^{2}=4', '2² = 4', 'c-sec'], ['SD', '2-1=1', '2 − 1 = 1', 'c-alt'],
    ['SA', '4-1=3', '4 − 1 = 3', 'c-tan'],
    ['NL', '4\\ne 1\\text{: no hay límite en }2', '4 ≠ 1: no hay límite en 2', 'c-tan'],
    ['NP', 'f(2)=2-1=1\\text{: no decide}', 'f(2) = 2 − 1 = 1: no decide', 'c-tan'],
    ['R1', 'x\\lt 2:\\ x^{2};\\ \\ x\\ge 2:\\ x-1;\\ \\ \\text{unión: }2', 'x < 2: x²; x ≥ 2: x − 1; unión: 2', ''],
    ['R2', '0\\lt x\\lt 2:\\ \\text{solo vale }x^{2}\\text{; ahí está el }1', '0 < x < 2: solo vale x²; ahí está el 1', 'diff'],
    ['R3', '\\lim_{x\\to 1}f(x)=1^{2}=1', 'lím x→1 f(x) = 1² = 1', 'diff'],
    ['R4', '\\lim_{x\\to 2^{-}}f(x)=2^{2}=4', 'lím x→2⁻ f(x) = 2² = 4', 'c-sec'],
    ['R5', '\\lim_{x\\to 2^{+}}f(x)=2-1=1', 'lím x→2⁺ f(x) = 2 − 1 = 1', 'c-alt'],
    ['R6', '4\\ne 1\\text{: no hay límite en }2', '4 ≠ 1: no hay límite en 2', 'c-tan'],
    ['R7', 'f(2)=2-1=1\\text{: el valor no decide}', 'f(2) = 2 − 1 = 1: el valor no decide', 'c-tan']];
  var TXT = [['Dos trozos: una curva y una recta. En el 2,', 'el punto de unión, cambia la fórmula.'],
    ['El 1 está dentro del trozo izquierdo: en todo', 'un intervalo abierto a su alrededor vale la curva.'],
    ['Ahí basta la sustitución directa: se reemplaza', 'la letra por 1 en la fórmula de ese trozo.'],
    ['En el 2 no hay una sola fórmula. Por la izquierda', 'vale la curva: se reemplaza por 2 en ella.'],
    ['Por la derecha vale la recta: se reemplaza', 'por 2 en ella. Cada lateral, con su trozo.'],
    ['Los laterales son distintos, 4 y 1: hay un salto', 'y la función no tiene límite en el 2.'],
    ['El valor en 2 es 1 (círculo cerrado). Reemplazar', 'en 2 da ese valor, pero no decide el límite.']];
  return {
    world:{x0:-1.3, x1:5.3, y0:-6.9, y1:8.0}, aspect:14.9/6.6,
    aria:'Arriba, una franja dice qué muestra: dentro de un trozo basta reemplazar; en el punto de unión se miran los dos lados. Animación en siete pasos con una gráfica. Uno: la gráfica de f tiene dos trozos: a la izquierda de x igual a 2, la curva y igual a x al cuadrado, rotulada trozo izquierdo, que viene desde el borde izquierdo del dibujo; desde x igual a 2 hacia la derecha, la recta y igual a x menos 1, rotulada trozo derecho. Una vertical punteada, rotulada punto de unión, pasa por x igual a 2. La curva llega a un círculo abierto en el punto (2, 4) y la recta parte de un círculo cerrado en el punto (2, 1). Dos: sobre el eje x, una banda naranja marca el intervalo abierto de 0 a 2, alrededor del 1, y dos flechas se acercan al 1 por los dos lados. Tres: un punto naranja en (1, 1), con punteadas hasta los dos ejes, y bajo la gráfica la sustitución directa: el límite de f en 1 es 1 al cuadrado, igual a 1. Cuatro: una flecha azul recorre la curva hacia el punto de unión; una punteada azul marca la altura 4 y queda escrito el lateral izquierdo, 2 al cuadrado igual a 4. Cinco: una flecha verde recorre la recta hacia el punto de unión; una punteada verde marca la altura 1 y queda escrito el lateral derecho, 2 menos 1 igual a 1. Seis: una flecha doble burdeo mide el salto, 4 menos 1 igual a 3; como 4 es distinto de 1, no hay límite en 2. Siete: un anillo burdeo rodea el círculo cerrado: f de 2 es 2 menos 1, igual a 1, y ese valor no decide el límite. Bajo la figura, un registro numerado guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw rise"></i> dentro de un trozo: sustitución directa</span><span><i class="sw sec"></i> por la izquierda de \\(2\\)</span><span><i class="sw alt"></i> por la derecha de \\(2\\)</span><span><i class="sw tan"></i> el salto y el valor en \\(2\\)</span>',
    anim:{run:49000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = dtEtq(S, PZ), a, w, mu = C.muted || '#6b6b6b';
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function frase(t, x, y, dx, dy, col, al){ prFr(S, M, t, x, y, dx, dy, col, al); }
      dtQue(S, 'dentro de un trozo basta reemplazar;', 'en el punto de unión se miran los dos lados.');
      /* marco: ejes con marcas y números, y la vertical punteada del punto de unión a = 2, con su rótulo */
      lmEjes(S, M); lmSeg(S, M, A, 0, A, 5, mu, 1, [2, 4]);
      lmEtq(T, M, 'EX', 5, 0, 0, 8, 0); lmEtq(T, M, 'EY', 0, 5, -50, 0, -13);
      frase('punto de unión', A, 5, 0, -9, mu, 'center');
      /* paso 2: el intervalo abierto alrededor del 1 en el que vale una sola fórmula (banda sobre el eje x) y las dos flechas que se acercan al 1 */
      a = ap(2);
      if (a > 0){ trBanda(S, M, A1 - a, A1 + a, C.rise, a > 0.95, a > 0.95);
        lmFlecha(S, M, 0.25, 0, 0.25 + 0.6*a, 0, C.rise, 1.5, 0, -7); lmFlecha(S, M, 1.75, 0, 1.75 - 0.6*a, 0, C.rise, 1.5, 0, -7); }
      if (a > 0.5){ w = prNota(S, 'intervalo abierto alrededor de 1:', -1.2, 1.75, C.rise); T.L('IN', -1.2, 1.75, 0, w + 6, 0); }
      /* paso 1: los dos trozos, cada uno con su nombre y su fórmula */
      a = Math.min(1, ap(1)*2);
      lmCurva(S, M, f, -1, -1 + 3*a - 1e-6, C.ink, 2); lmCurva(S, M, f, A, A + 3*a, C.ink, 2);
      if (ap(1) > 0.9){ frase('trozo izquierdo', 0.12, 4.8, 0, 0, C.ink); lmEtq(T, M, 'CI', 0.12, 4.43, 0); frase('trozo derecho', 3.4, 2.1, 0, 0, C.ink); lmEtq(T, M, 'CD', 3.4, 1.68, 0);
        frase('círculo abierto', A, LI, 10, -25, C.ink); lmEtq(T, M, 'PA', A, LI, 0, 10, -10); lmEtq(T, M, 'PC', A, VA, 0, 12, 11); frase('círculo cerrado', A, VA, 58, 11, C.ink); }
      /* paso 3: sustitución directa en el 1: el punto (1, 1) con sus guías a los ejes */
      a = ap(3);
      if (a > 0){ lmGuia(S, M, A1, V1, C.rise, Math.min(1, a*1.5)); }
      if (a > 0.6){ lmPunto(S, M, A1, V1, C.rise, false, 3.2); lmEtq(T, M, 'PI', A1, V1, 0, 8, 11); w = prNota(S, 'sustitución directa en 1:', -1.2, 1.2, C.rise); T.L('SI', -1.2, 1.2, 0, w + 6, 0); }
      /* paso 4: por la izquierda del punto de unión vale el trozo izquierdo (flecha azul) y su altura va hacia 4 */
      a = ap(4);
      if (a > 0) lmFlecha(S, M, 1.25, 1.5625, 1.25 + 0.45*a, (1.25 + 0.45*a)*(1.25 + 0.45*a), C.sec, 1.6, 6, 4);
      if (a > 0.4){ lmSeg(S, M, A, LI, 0, LI, C.sec, 1); frase('hacia 4', 0, LI, 5, 10, C.sec); }
      if (a > 0.6){ w = prNota(S, 'lateral izquierdo:', -1.2, 0.7, C.sec); T.L('SL', -1.2, 0.7, 0, w + 6, 0); }
      /* paso 5: por la derecha vale el trozo derecho (flecha verde) y su altura va hacia 1 */
      a = ap(5);
      if (a > 0) lmFlecha(S, M, 3.3, 2.3, 3.3 - 0.85*a, 2.3 - 0.85*a, C.alt, 1.6, -4, -7);
      if (a > 0.4){ lmSeg(S, M, A, LD, 5, LD, C.alt, 1); frase('hacia 1', 5, LD, -3, -9, C.alt, 'right'); }
      if (a > 0.6){ w = prNota(S, 'lateral derecho:', 2.1, 0.7, C.alt); T.L('SD', 2.1, 0.7, 0, w + 6, 0); }
      /* paso 6: los laterales son distintos: el salto, medido con una flecha doble, y la conclusión */
      a = ap(6);
      if (a > 0) trSalto(S, M, A, 2.5 - 1.5*a, 2.5 + 1.5*a, C.tan, 12);   /* al terminar va exactamente de la altura 1 a la altura 4 */
      if (a > 0.5){ frase('salto:', A, 3.8, 20, 0, C.tan); lmEtq(T, M, 'SA', A, 3.4, 0, 20, 0); w = prNota(S, 'laterales distintos:', -1.2, 0.2, C.tan); T.L('NL', -1.2, 0.2, 0, w + 6, 0); }
      /* círculo abierto donde termina el trozo izquierdo y círculo cerrado donde parte el derecho (encima de las guías) */
      if (ap(1) > 0.5){ lmPunto(S, M, A, LI, C.ink, true, 3.4); lmPunto(S, M, A, VA, C.ink, false, 3.2); }
      /* paso 7: el valor en el punto de unión no decide el límite */
      a = ap(7);
      if (a > 0.2) prAnillo(S, M, A, VA, C.tan, 7);
      if (a > 0.4){ w = prNota(S, 'valor en el lugar 2:', -1.2, -0.3, C.tan); T.L('NP', -1.2, -0.3, 0, w + 6, 0); }
      /* pregunta arriba; al final, a su lado, la respuesta */
      T.L('Q', -1.2, 6.72, 0); if (k >= 7 && ap(7) > 0.5) T.L('F', 5.2, 6.72, -100);
      prPie(S, k, N, TXT, -0.95, -2.5);
      T.fin();
      oaReg(S, k, N, -1.2, -2.5, [0, 34, 68, 102, 136, 170, 204]);
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      'f(x)=x^{2}\\text{ si }x\\lt 2' + Q + 'f(x)=x-1\\text{ si }x\\ge 2' + Q + '\\text{punto de unión: }2' + Q + '\\text{pregunta: ¿basta reemplazar }x\\text{ por el lugar?}',
      '\\text{lugar: }a=1' + Q + '\\text{distancia al punto de unión: }2-1=1' + Q + '\\text{intervalo abierto: }1-1\\lt x\\lt 1+1' + Q + '\\text{las cuentas: }1-1=0\\text{ y }1+1=2' + Q + '\\text{queda }0\\lt x\\lt 2\\text{: ahí solo vale }x^{2}' + Q + '\\text{el }1\\text{ está dentro del trozo izquierdo}',
      '\\text{sustitución directa, con }x^{2}:' + Q + '\\lim_{x\\to 1}f(x)=\\lim_{x\\to 1}x^{2}' + Q + '\\text{se reemplaza }x\\text{ por }1\\text{ (polinomio): }1^{2}' + Q + '\\text{potencia: }1^{2}=1\\cdot 1=1' + Q + '\\lim_{x\\to 1}f(x)=1' + Q + '\\text{comprobación: }f(0{,}9)=0{,}9\\cdot 0{,}9=0{,}81' + Q + 'f(1{,}1)=1{,}1\\cdot 1{,}1=1{,}21\\text{; los dos, cerca de }1',
      '\\text{lugar: }a=2\\text{, el punto de unión}' + Q + '\\text{trozo izquierdo (}x\\lt 2\\text{): vale }x^{2}' + Q + '\\lim_{x\\to 2^{-}}f(x)=\\lim_{x\\to 2^{-}}x^{2}' + Q + '\\text{se reemplaza }x\\text{ por }2\\text{ (polinomio): }2^{2}' + Q + '\\text{potencia: }2^{2}=2\\cdot 2=4' + Q + '\\lim_{x\\to 2^{-}}f(x)=4' + Q + '\\text{comprobación: }f(1{,}9)=1{,}9\\cdot 1{,}9=3{,}61',
      '\\text{trozo derecho (}x\\gt 2\\text{): vale }x-1' + Q + '\\lim_{x\\to 2^{+}}f(x)=\\lim_{x\\to 2^{+}}(x-1)' + Q + '\\text{se reemplaza }x\\text{ por }2\\text{ (polinomio): }2-1' + Q + '\\text{resta: }2-1=1' + Q + '\\lim_{x\\to 2^{+}}f(x)=1' + Q + '\\text{comprobación: }f(2{,}1)=2{,}1-1=1{,}1',
      '\\text{lateral izquierdo: }4\\text{; lateral derecho: }1' + Q + '4\\ne 1\\text{: los laterales son distintos}' + Q + '\\text{tamaño del salto: }4-1=3' + Q + '\\text{criterio de los laterales:}' + Q + 'f\\text{ no tiene límite en }2',
      '\\text{valor en }2\\text{: como }2\\ge 2\\text{, vale }x-1' + Q + 'f(2)=2-1=1\\text{ (círculo cerrado)}' + Q + '\\text{reemplazar en }2\\text{ da }1\\text{, pero por la}' + Q + '\\text{izquierda los valores van hacia }4' + Q + '\\text{el valor }f(2)\\text{ no decide el límite}' + Q + '\\text{respuesta: en }1\\text{ basta reemplazar; en }2\\text{, no}']; return dtPasos(R.slice(0, k)); }
  };
})());
/* número ↔ figura: el lugar a se mueve; dentro de un trozo el límite sale reemplazando; en el punto de unión (a = 2) hay que mirar los dos lados */
OA.scene('tr-vivo', (function(){
  var Q = '\\\\&\\qquad ', f = trF, A = 2, LI = 4, LD = 1, i, za, zf;
  /* ventana −1 ≤ x ≤ 5 y 0 ≤ y ≤ 5: la curva nace en el borde izquierdo; el deslizador llega a 3,5 para que el intervalo abierto (hasta 5) quepa entero */
  var M = lmMarco(-0.6, 1.25, 5.2, 3.9, -1, 5, 0, 5);
  var PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['VI', 'y=x^{2}', 'y = x²', ''], ['VD', 'y=x-1', 'y = x − 1', ''], ['VA', '(2,\\ 4)', '(2, 4)', ''], ['VC', '(2,\\ 1)', '(2, 1)', ''],
    ['VS', '4-1=3', '4 − 1 = 3', 'c-tan']];
  /* una etiqueta por posición del deslizador: el lugar bajo el eje x (XA), la altura junto al eje y (YA) y las coordenadas del punto (PP), con el mismo formato que las demás coordenadas */
  for (i = 10; i <= 35; i++){ za = i/10; zf = i < 20 ? i*i/100 : (i - 10)/10;
    PZ.push(['XA' + i, 'a=' + lmN(za, 1), 'a = ' + lmT(za, 1), i === 20 ? 'c-tan' : 'diff']);
    if (i !== 20){ PZ.push(['YA' + i, lmN(zf, 2), lmT(zf, 2), 'diff']); PZ.push(['PP' + i, '(' + lmN(za, 1) + ',\\ ' + lmN(zf, 2) + ')', '(' + lmT(za, 1) + ', ' + lmT(zf, 2) + ')', 'diff']); } }
  function lugar(v){ return Math.max(1, Math.min(3.5, Math.round((v.a == null ? 1.5 : +v.a)*10)/10)); }   /* el lugar, con un decimal */
  return {
    world:{x0:-1.3, x1:5.3, y0:-0.95, y1:6.6}, aspect:7.55/6.6,
    aria:'Arriba, una franja dice qué muestra: dentro de un trozo basta reemplazar; en el punto de unión hay que mirar los dos lados. Gráfica de f: la curva y igual a x al cuadrado, que viene desde el borde izquierdo del dibujo y llega a un círculo abierto en (2, 4), y la recta y igual a x menos 1 desde x igual a 2, que parte de un círculo cerrado en (2, 1). Una vertical punteada marca el punto de unión. Un deslizador mueve el lugar a entre 1 y 3,5; su valor queda escrito bajo el eje x. Si a no es 2, una banda naranja sobre el eje x marca el intervalo abierto alrededor de a que llega hasta el punto de unión sin incluirlo, y un punto naranja sobre la gráfica, con sus punteadas a los ejes, marca el límite: su altura queda escrita junto al eje y, y sus coordenadas, bajo el dibujo. Si a es 2, la banda se parte en una mitad azul y otra verde, una flecha azul va por la curva hacia la altura 4 y una verde por la recta hacia la altura 1, y una flecha doble burdeo mide el salto, 4 menos 1 igual a 3: no hay límite. Bajo el dibujo se desarrolla la cuenta, paso a paso.',
    labels:PZ,
    sliders:[{id:'a', tex:'a', min:1, max:3.5, step:0.1, value:1.5}],
    legend:'<span><i class="sw rise"></i> el lugar \\(a\\), su intervalo abierto y el límite por sustitución directa</span><span><i class="sw sec"></i> por la izquierda de \\(2\\)</span><span><i class="sw alt"></i> por la derecha de \\(2\\)</span><span><i class="sw tan"></i> el salto</span>',
    anim:{run:30000, hold:3000, still:1, apply:function(p, v){ v.q = p;
      v.a = p < 0.22 ? 1 + 0.5*dtSuave(p/0.22) : (p < 0.38 ? 1.5 : (p < 0.58 ? 1.5 + 2*dtSuave((p - 0.38)/0.2) : (p < 0.74 ? 3.5 : (p < 0.9 ? 3.5 - 1.5*dtSuave((p - 0.74)/0.16) : 2)))); }},
    onInput:function(v){ v.q = null; },
    draw:function(S, v){
      var C = S.C, T = dtEtq(S, PZ), a = lugar(v), ia = Math.round(a*10), xa = a === A ? A : Math.max(1, Math.min(3.5, v.a == null ? 1.5 : +v.a)), mu = C.muted || '#6b6b6b', d, fa, w, dy = 21/(S.X(1) - S.X(0));
      function frase(t, x, y, dx, dy2, col, al){ prFr(S, M, t, x, y, dx, dy2, col, al); }
      dtQue(S, 'dentro de un trozo basta reemplazar;', 'en el punto de unión hay que mirar los dos lados.');
      lmEjes(S, M); lmSeg(S, M, A, 0, A, 5, mu, 1, [2, 4]);
      lmEtq(T, M, 'EX', 5, 0, 0, 8, 0); lmEtq(T, M, 'EY', 0, 5, -50, 0, -13);
      frase('punto de unión', A, 5, 0, -9, mu, 'center');
      if (a !== A){ /* lugar dentro de un trozo: el intervalo abierto llega hasta el punto de unión, sin incluirlo */
        d = Math.abs(A - xa); fa = f(xa);
        trBanda(S, M, xa - d, xa + d, C.rise, true, true);
        if (d > 0.25){ lmFlecha(S, M, xa - Math.min(d, 0.6) + 0.04, 0, xa - 0.07, 0, C.rise, 1.4, 0, -7); lmFlecha(S, M, xa + Math.min(d, 0.6) - 0.04, 0, xa + 0.07, 0, C.rise, 1.4, 0, -7); }
        lmSeg(S, M, xa, 0, xa, fa, C.rise, 1); lmSeg(S, M, xa, fa, 0, fa, C.rise, 1); }
      else { /* punto de unión: una mitad de la banda para cada lado, y las alturas a las que va cada trozo */
        trBanda(S, M, 1.4, A, C.sec, false, true); trBanda(S, M, A, 2.6, C.alt, true, false);
        lmSeg(S, M, A, LI, 0, LI, C.sec, 1); lmSeg(S, M, A, LD, 5, LD, C.alt, 1); }
      lmCurva(S, M, f, -1, A - 1e-6, C.ink, 2); lmCurva(S, M, f, A, 5, C.ink, 2);
      frase('trozo izquierdo', 0.12, 4.8, 0, 0, C.ink); lmEtq(T, M, 'VI', 0.12, 4.43, 0); frase('trozo derecho', 4.1, 4.78, 0, 0, C.ink); lmEtq(T, M, 'VD', 4.1, 4.4, 0);
      if (a === A){
        lmFlecha(S, M, 1.25, 1.5625, 1.7, 2.89, C.sec, 1.6, 6, 4); lmFlecha(S, M, 3.3, 2.3, 2.45, 1.45, C.alt, 1.6, -4, -7);
        frase('hacia 4', 0, LI, 5, 10, C.sec); frase('hacia 1', 5, LD, -3, -9, C.alt, 'right');
        trSalto(S, M, A, LD, LI, C.tan, 12); frase('salto:', A, 3.8, 20, 0, C.tan); lmEtq(T, M, 'VS', A, 3.4, 0, 20, 0); }
      lmPunto(S, M, A, LI, C.ink, true, 3.4); lmPunto(S, M, A, LD, C.ink, false, 3.2);
      frase('círculo abierto', A, LI, 10, -25, C.ink); lmEtq(T, M, 'VA', A, LI, 0, 10, -10);
      lmFondo(S, M, 'VC', A, LD, 0, 12, 11); lmEtq(T, M, 'VC', A, LD, 0, 12, 11); frase('círculo cerrado', A, LD, 58, 11, C.ink);
      if (a !== A){ lmPunto(S, M, xa, fa, C.rise, false, 3.4); lmEtq(T, M, 'YA' + ia, 0, fa, -100, -18, 0); }
      else prAnillo(S, M, A, LD, C.tan, 7);
      lmEtq(T, M, 'XA' + ia, xa, 0, -50, 0, 25);
      if (a < A){ lmTxt(S, 'Lugar ' + lmT(a, 2) + ': dentro del trozo izquierdo.', -1.2, 0.3); lmTxt(S, 'Basta reemplazar: el límite es ' + lmT(f(a), 4) + '.', -1.2, 0.3 - dy); }
      else if (a > A){ lmTxt(S, 'Lugar ' + lmT(a, 2) + ': dentro del trozo derecho.', -1.2, 0.3); lmTxt(S, 'Basta reemplazar: el límite es ' + lmT(f(a), 4) + '.', -1.2, 0.3 - dy); }
      else { lmTxt(S, 'Lugar 2: punto de unión. Laterales 4 y 1,', -1.2, 0.3, C.tan); lmTxt(S, 'distintos: no hay límite, aunque el valor es 1.', -1.2, 0.3 - dy, C.tan); }
      if (a !== A){ w = prNota(S, 'punto naranja de la gráfica:', -1.2, 0.3 - 2*dy, C.rise); T.L('PP' + ia, -1.2, 0.3 - 2*dy, 0, w + 6, 0); }
      T.fin();
    },
    caption:function(v){ var a = lugar(v); return a < 2 ? 'El lugar ' + lmT(a, 2) + ' está dentro del trozo izquierdo: basta reemplazar en la fórmula de ese trozo, y el límite es ' + lmT(trF(a), 4) + '.' : (a > 2 ? 'El lugar ' + lmT(a, 2) + ' está dentro del trozo derecho: basta reemplazar en la fórmula de ese trozo, y el límite es ' + lmT(trF(a), 4) + '.' : 'El lugar 2 es el punto de unión: por la izquierda la altura va hacia 4 y por la derecha hacia 1; como son distintos, no hay límite, aunque el valor en 2 es 1.'); },
    readout:function(v){ var a = lugar(v), n = lmN, A100 = Math.round(a*100), d, lo, hi, q, DAT = 'f(x)=x^{2}\\text{ si }x\\lt 2' + Q + 'f(x)=x-1\\text{ si }x\\ge 2' + Q + '\\text{punto de unión: }2' + Q + '\\text{lugar: }a=' + n(a, 2);
      if (A100 === 200) return dtPasos([DAT,
        '\\text{el lugar es el punto de unión}' + Q + '\\text{distancia al punto de unión: }2-2=0' + Q + '\\text{a la izquierda de }2\\text{ vale }x^{2}' + Q + '\\text{a la derecha de }2\\text{ vale }x-1' + Q + '\\text{no hay una sola fórmula alrededor de }2',
        '\\text{lateral izquierdo, con }x^{2}:' + Q + '\\lim_{x\\to 2^{-}}f(x)=\\lim_{x\\to 2^{-}}x^{2}' + Q + '\\text{se reemplaza }x\\text{ por }2:\\ 2^{2}' + Q + '\\text{potencia: }2^{2}=2\\cdot 2=4',
        '\\text{lateral derecho, con }x-1:' + Q + '\\lim_{x\\to 2^{+}}f(x)=\\lim_{x\\to 2^{+}}(x-1)' + Q + '\\text{se reemplaza }x\\text{ por }2:\\ 2-1' + Q + '\\text{resta: }2-1=1',
        '\\text{comparación: }4\\ne 1' + Q + '\\text{tamaño del salto: }4-1=3' + Q + 'f\\text{ no tiene límite en }2',
        '\\text{valor en }2\\text{: como }2\\ge 2\\text{, vale }x-1' + Q + 'f(2)=2-1=1' + Q + '\\text{ese valor no decide el límite}']);
      if (A100 < 200){ d = (200 - A100)/100; lo = (A100 - (200 - A100))/100; hi = (A100 + (200 - A100))/100; q = A100*A100/10000;
        return dtPasos([DAT,
          n(a, 2) + '\\lt 2\\text{: el lugar está a la izquierda de }2' + Q + '\\text{distancia al punto de unión: }2-' + n(a, 2) + '=' + n(d, 2) + Q + '\\text{intervalo abierto: }' + n(a, 2) + '-' + n(d, 2) + '\\lt x\\lt ' + n(a, 2) + '+' + n(d, 2) + Q + '\\text{las cuentas: }' + n(a, 2) + '-' + n(d, 2) + '=' + n(lo, 2) + '\\text{ y }' + n(a, 2) + '+' + n(d, 2) + '=' + n(hi, 2) + Q + '\\text{queda }' + n(lo, 2) + '\\lt x\\lt ' + n(hi, 2) + '\\text{: ahí solo vale }x^{2}' + Q + '\\text{el lugar está dentro del trozo izquierdo}',
          '\\text{sustitución directa, con }x^{2}:' + Q + '\\lim_{x\\to a}f(x)=\\lim_{x\\to a}x^{2}=a^{2}' + Q + '\\text{se reemplaza }a\\text{ por }' + n(a, 2) + ':\\ ' + n(a, 2) + '^{2}' + Q + '\\text{potencia: }' + n(a, 2) + '^{2}=' + n(a, 2) + '\\cdot ' + n(a, 2) + '=' + n(q, 4),
          '\\text{resultado: el límite de }f\\text{ en }' + n(a, 2) + '\\text{ es }' + n(q, 4) + Q + '\\text{qué significa: cerca de }' + n(a, 2) + '\\text{, por los dos}' + Q + '\\text{lados, los valores de }f\\text{ se acercan a }' + n(q, 4)]); }
      d = (A100 - 200)/100; lo = (A100 - (A100 - 200))/100; hi = (A100 + (A100 - 200))/100; q = (A100 - 100)/100;
      return dtPasos([DAT,
        n(a, 2) + '\\gt 2\\text{: el lugar está a la derecha de }2' + Q + '\\text{distancia al punto de unión: }' + n(a, 2) + '-2=' + n(d, 2) + Q + '\\text{intervalo abierto: }' + n(a, 2) + '-' + n(d, 2) + '\\lt x\\lt ' + n(a, 2) + '+' + n(d, 2) + Q + '\\text{las cuentas: }' + n(a, 2) + '-' + n(d, 2) + '=' + n(lo, 2) + '\\text{ y }' + n(a, 2) + '+' + n(d, 2) + '=' + n(hi, 2) + Q + '\\text{queda }' + n(lo, 2) + '\\lt x\\lt ' + n(hi, 2) + '\\text{: ahí solo vale }x-1' + Q + '\\text{el lugar está dentro del trozo derecho}',
        '\\text{sustitución directa, con }x-1:' + Q + '\\lim_{x\\to a}f(x)=\\lim_{x\\to a}(x-1)=a-1' + Q + '\\text{se reemplaza }a\\text{ por }' + n(a, 2) + ':\\ ' + n(a, 2) + '-1' + Q + '\\text{resta: }' + n(a, 2) + '-1=' + n(q, 2),
        '\\text{resultado: el límite de }f\\text{ en }' + n(a, 2) + '\\text{ es }' + n(q, 2) + Q + '\\text{qué significa: cerca de }' + n(a, 2) + '\\text{, por los dos}' + Q + '\\text{lados, los valores de }f\\text{ se acercan a }' + n(q, 2)]); }
  };
})());
