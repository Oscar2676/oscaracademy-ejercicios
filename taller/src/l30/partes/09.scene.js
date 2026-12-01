/* número de un eje con fondo (se vuelve a escribir encima de una guía punteada para que no quede tachado) */
function vaNum(S, M, t, x, y, dx, dy, al){ var c = S.ctx, px, py, w; c.font = '600 10.5px "Source Sans 3", system-ui, sans-serif'; w = c.measureText(t).width; px = S.X(M.gx(x)) + (dx || 0); py = S.Y(M.gy(y)) + (dy || 0); c.fillStyle = S.C.bg || '#fff'; c.fillRect(al === 'right' ? px - w - 2 : px - w/2 - 2, py - 7, w + 4, 14); lmNum(S, M, t, x, y, dx, dy, null, al); }
/* L30 H09 · límite de la función valor absoluto. Escena 1 (va-idea): la V de y = |x| con sus dos trozos; |−2| = 2 y |3| = 3 como largos de trazos sobre el eje; el límite en −2 (2), en 3 (3) y en 0 (laterales 0 y 0): siempre |a| (por pasos) */
OA.scene('va-idea', (function(){
  var N = 7, Q = '\\\\&\\qquad ', U = 6.2/8;
  function f(x){ return x < 0 ? -x : x; }   /* |x| por trozos */
  /* lugares donde se calcula el límite: uno negativo, uno positivo y el 0 */
  var A1 = -2, A2 = 3;
  /* un solo marco: ventana −4 ≤ x ≤ 4 y −0,9 ≤ y ≤ 3,8, con la misma escala en los dos ejes */
  var M = lmMarco(-1.1, 2.9 + 0.1*U, 6.2, 4.7*U, -4, 4, -0.9, 3.8);
  var PZ = [['Q', '\\text{¿límite de }|x|\\text{ en }{-2},\\ 3\\text{ y }0\\text{?}', '¿límite de |x| en −2, 3 y 0?', 'pt'], ['F', '\\Longrightarrow\\ 2,\\ 3\\text{ y }0', '⟹ 2, 3 y 0', 'diff'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''],
    ['CI', 'y=-x\\text{ si }x\\lt 0', 'y = −x si x < 0', ''], ['CD', 'y=x\\text{ si }x\\ge 0', 'y = x si x ≥ 0', ''],
    ['V0', '(0,\\ 0)', '(0, 0)', ''], ['P1', '({-2},\\ 2)', '(−2, 2)', ''], ['P2', '(3,\\ 3)', '(3, 3)', ''],
    ['D1', '\\text{largo }|{-2}|=2', 'largo |−2| = 2', 'c-tan'], ['D2', '\\text{largo }|3|=3', 'largo |3| = 3', 'c-tan'],
    ['L1', '\\lim_{x\\to -2}|x|=-(-2)=2', 'lím x→−2 |x| = −(−2) = 2', 'diff'], ['L2', '\\lim_{x\\to 3}|x|=3', 'lím x→3 |x| = 3', 'diff'],
    ['L3', '\\lim_{x\\to 0^{-}}|x|=-0=0', 'lím x→0⁻ |x| = −0 = 0', 'c-sec'], ['L4', '\\lim_{x\\to 0^{+}}|x|=0', 'lím x→0⁺ |x| = 0', 'c-alt'],
    ['LG', '\\lim_{x\\to a}|x|=|a|', 'lím x→a |x| = |a|', 'diff'],
    ['R1', '|x|=x\\text{ si }x\\ge 0;\\ \\ |x|=-x\\text{ si }x\\lt 0', '|x| = x si x ≥ 0; |x| = −x si x < 0', ''],
    ['R2', '|{-2}|=-(-2)=2\\text{: largo del trazo burdeo}', '|−2| = −(−2) = 2: largo del trazo burdeo', 'c-tan'],
    ['R3', '\\lim_{x\\to -2}|x|=\\lim_{x\\to -2}(-x)=-(-2)=2', 'lím x→−2 |x| = lím x→−2 (−x) = −(−2) = 2', 'diff'],
    ['R4', '|3|=3;\\ \\ \\lim_{x\\to 3}|x|=\\lim_{x\\to 3}x=3', '|3| = 3; lím x→3 |x| = lím x→3 x = 3', 'diff'],
    ['R5', '\\lim_{x\\to 0^{-}}|x|=\\lim_{x\\to 0^{-}}(-x)=-0=0', 'lím x→0⁻ |x| = lím x→0⁻ (−x) = −0 = 0', 'c-sec'],
    ['R6', '\\lim_{x\\to 0^{+}}|x|=\\lim_{x\\to 0^{+}}x=0', 'lím x→0⁺ |x| = lím x→0⁺ x = 0', 'c-alt'],
    ['R7', '\\lim_{x\\to 0}|x|=0=|0|;\\ \\ \\lim_{x\\to a}|x|=|a|', 'lím x→0 |x| = 0 = |0|; lím x→a |x| = |a|', 'diff']];
  var TXT = [['La gráfica es una V con dos trozos rectos', 'que se juntan en el vértice, sobre el 0.'],
    ['El trazo burdeo va del 0 al −2: su largo, 2,', 'es el valor absoluto de −2 y la altura del punto.'],
    ['Cerca del −2, por los dos lados, la altura', 'se acerca a 2: el límite es 2.'],
    ['En el 3 pasa lo mismo: el trazo mide 3,', 'la altura se acerca a 3 y el límite es 3.'],
    ['En el 0 cambia la fórmula. Por la izquierda', '(flecha azul) la altura baja hacia 0.'],
    ['Por la derecha del 0 (flecha verde)', 'la altura también baja hacia 0.'],
    ['Los dos laterales valen 0: el límite en 0', 'es 0. Siempre salió la distancia del lugar al 0.']];
  return {
    world:{x0:-1.3, x1:5.3, y0:-5.95, y1:8.7}, aspect:14.65/6.6,
    aria:'Arriba, una franja dice qué muestra: el valor absoluto tiene límite en todo lugar, y es la distancia de ese lugar al 0. Animación en siete pasos con una gráfica. Uno: la gráfica de y igual a valor absoluto de x es una V con vértice en el origen, el punto 0 coma 0: el trozo izquierdo es la recta y igual a menos x, para x menor que 0, en el segundo cuadrante; el trozo derecho es la recta y igual a x, para x mayor o igual que 0, en el primer cuadrante. Dos: sobre el eje x, un trazo burdeo va del 0 al menos 2 y está rotulado largo valor absoluto de menos 2 igual a 2; sobre el menos 2, la gráfica tiene el punto menos 2 coma 2. Tres: una flecha azul por la izquierda y una verde por la derecha recorren el trozo izquierdo hacia ese punto; bajo la gráfica queda escrito: en menos 2, el límite es menos menos 2, igual a 2. Cuatro: otro trazo burdeo va del 0 al 3, de largo 3; aparece el punto 3 coma 3 y dos flechas hacia él: en 3, el límite es 3. Cinco: una flecha azul baja por el trozo izquierdo hacia el vértice: por la izquierda de 0 el límite es 0. Seis: una flecha verde baja por el trozo derecho hacia el vértice: por la derecha de 0 el límite es 0. Siete: los dos laterales coinciden, el límite en 0 es 0, y queda la fórmula: el límite del valor absoluto de x cuando x tiende a a es el valor absoluto de a. Bajo la figura, un registro numerado guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw tan"></i> distancia al \\(0\\): el valor absoluto</span><span><i class="sw sec"></i> \\(x\\) se acerca por la izquierda</span><span><i class="sw alt"></i> \\(x\\) se acerca por la derecha</span><span><i class="sw rise"></i> el límite</span>',
    anim:{run:49000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = dtEtq(S, PZ), a, w, mu = C.muted || '#6b6b6b';
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function tr(n, lo, hi){ var z = ap(n); return z <= lo ? 0 : (z >= hi ? 1 : (z - lo)/(hi - lo)); } /* parte de la aparición del paso n, entre lo y hi */
      function frase(t, x, y, dx, dy, col, al){ prFr(S, M, t, x, y, dx, dy, col, al); }
      function marca(x, col){ var c = S.ctx; c.strokeStyle = col; c.lineWidth = 1.6; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(x)), S.Y(M.gy(0)) - 5); c.lineTo(S.X(M.gx(x)), S.Y(M.gy(0)) + 5); c.stroke(); }
      dtQue(S, 'el valor absoluto tiene límite en', 'todo lugar: la distancia de ese lugar al 0.');
      /* marco: ejes con marcas y números */
      lmEjes(S, M);
      lmEtq(T, M, 'EX', 4, 0, -100, 4, -10); lmEtq(T, M, 'EY', 0, 3.8, -50, 0, -13);
      /* paso 1: la V con sus dos trozos, cada uno con su nombre y su fórmula en su cuadrante; el vértice con sus coordenadas */
      a = tr(1, 0, 0.6);
      lmCurva(S, M, f, -4*a, -1e-6, C.ink, 2); lmCurva(S, M, f, 0, 4*a, C.ink, 2);
      if (ap(1) > 0.7){ frase('trozo izquierdo', -1.5, 3.7, 0, 0, C.ink, 'center'); lmEtq(T, M, 'CI', -1.5, 3.34); frase('trozo derecho', 1.5, 3.7, 0, 0, C.ink, 'center'); lmEtq(T, M, 'CD', 1.5, 3.34); lmFondo(S, M, 'V0', 0, 0, -50, 0, 24); lmEtq(T, M, 'V0', 0, 0, -50, 0, 24); frase('vértice', 0, 0, 0, 40, C.ink, 'center'); }
      /* paso 2: el valor absoluto como distancia: trazo burdeo del 0 al −2, rotulado con su largo; el punto (−2, 2) con sus guías */
      a = tr(2, 0, 0.5);
      if (a > 0){ lmSeg(S, M, 0, 0, A1*a, 0, C.tan, 3, 0); marca(0, C.tan); marca(A1*a, C.tan); }
      if (ap(2) > 0.5){ lmSeg(S, M, A1, 0, A1, f(A1), mu, 1); lmSeg(S, M, A1, f(A1), 0, f(A1), mu, 1); lmEtq(T, M, 'D1', -0.7, 0, -100, 0, 24); lmEtq(T, M, 'P1', A1, f(A1), -100, -8, 10); vaNum(S, M, '2', 0, 2, -7, 0, 'right'); }
      /* paso 3: x se acerca a −2 por los dos lados, sobre el trozo izquierdo: flecha azul (por la izquierda) y flecha verde (por la derecha) */
      a = ap(3);
      if (a > 0){ lmFlecha(S, M, -2.9, 2.9, -2.9 + 0.6*a, 2.9 - 0.6*a, C.sec, 1.6, 5, -5); lmFlecha(S, M, -1.1, 1.1, -1.1 - 0.65*a, 1.1 + 0.65*a, C.alt, 1.6, 5, -5); }
      if (a > 0.5){ w = prNota(S, 'en −2:', -1.2, 2.45, C.rise); T.L('L1', -1.2, 2.45, 0, w + 6, 0); }
      /* paso 4: lo mismo en el 3, sobre el trozo derecho */
      a = tr(4, 0, 0.35);
      if (a > 0){ lmSeg(S, M, 0, 0, A2*a, 0, C.tan, 3, 0); marca(0, C.tan); marca(A2*a, C.tan); }
      if (ap(4) > 0.35){ lmSeg(S, M, A2, 0, A2, f(A2), mu, 1); lmSeg(S, M, A2, f(A2), 0, f(A2), mu, 1); lmEtq(T, M, 'D2', 0.7, 0, 0, 0, 24); lmEtq(T, M, 'P2', A2, f(A2), 0, 8, 10); }
      a = tr(4, 0.4, 1);
      if (a > 0){ lmFlecha(S, M, 2.0, 2.0, 2.0 + 0.75*a, 2.0 + 0.75*a, C.sec, 1.6, -5, -5); lmFlecha(S, M, 3.75, 3.75, 3.75 - 0.5*a, 3.75 - 0.5*a, C.alt, 1.6, -5, -5); }
      if (ap(4) > 0.7){ w = prNota(S, 'en 3:', -1.2, 2.0, C.rise); T.L('L2', -1.2, 2.0, 0, w + 6, 0); }
      /* paso 5: en el 0, por la izquierda (flecha azul que baja por el trozo izquierdo) */
      a = ap(5);
      if (a > 0) lmFlecha(S, M, -1.0, 1.0, -1.0 + 0.65*a, 1.0 - 0.65*a, C.sec, 1.6, 5, -5);
      if (a > 0.5){ w = prNota(S, 'en 0, por la izquierda:', -1.2, 1.55, C.sec); T.L('L3', -1.2, 1.55, 0, w + 6, 0); }
      /* paso 6: en el 0, por la derecha (flecha verde que baja por el trozo derecho) */
      a = ap(6);
      if (a > 0) lmFlecha(S, M, 1.0, 1.0, 1.0 - 0.65*a, 1.0 - 0.65*a, C.alt, 1.6, -5, -5);
      if (a > 0.5){ w = prNota(S, 'en 0, por la derecha:', -1.2, 1.1, C.alt); T.L('L4', -1.2, 1.1, 0, w + 6, 0); }
      /* puntos llenos (la función vale eso): el vértice y los dos puntos de la gráfica, encima de las guías */
      if (ap(1) > 0.5) lmPunto(S, M, 0, 0, C.ink, false, 3);
      if (ap(2) > 0.5) lmPunto(S, M, A1, f(A1), C.ink, false, 3);
      if (ap(4) > 0.35) lmPunto(S, M, A2, f(A2), C.ink, false, 3);
      /* paso 7: los laterales en 0 coinciden; en los tres lugares el límite fue el valor absoluto del lugar */
      a = ap(7);
      if (a > 0.2) prAnillo(S, M, 0, 0, C.rise, 7);
      if (a > 0.5){ lmFondo(S, M, 'LG', 0, 2.5); lmEtq(T, M, 'LG', 0, 2.5); }
      /* pregunta arriba; al final, a su lado, la respuesta */
      T.L('Q', -1.2, 7.35, 0); if (k >= 7 && ap(7) > 0.5) T.L('F', 5.2, 7.35, -100);
      prPie(S, k, N, TXT, 0.45, -1.1);
      T.fin();
      oaReg(S, k, N, -1.2, -1.1, [0, 34, 68, 102, 136, 170, 204]);
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '|x|=x\\text{ si }x\\ge 0\\text{ (trozo derecho: recta }y=x)' + Q + '|x|=-x\\text{ si }x\\lt 0\\text{ (trozo izquierdo: recta }y=-x)' + Q + '\\text{vértice: }|0|=0\\text{, punto }(0,\\ 0)' + Q + '\\text{pregunta: ¿límite de }|x|\\text{ en }{-2},\\ 3\\text{ y }0\\text{?}',
      '{-2}\\lt 0\\text{: se usa }|x|=-x' + Q + '\\text{se reemplaza }x\\text{ por }{-2}:\\ |{-2}|=-(-2)=2' + Q + '\\text{largo del trazo del }0\\text{ al }{-2}:\\ 0-(-2)=2' + Q + '\\text{punto de la gráfica: }({-2},\\ 2)',
      '\\text{cerca de }{-2}\\text{ todo }x\\text{ es negativo: }|x|=-x' + Q + '|{-2{,}1}|=-(-2{,}1)=2{,}1' + Q + '\\text{distancia a }2:\\ 2{,}1-2=0{,}1' + Q + '|{-1{,}9}|=-(-1{,}9)=1{,}9' + Q + '\\text{distancia a }2:\\ 2-1{,}9=0{,}1' + Q + '\\lim_{x\\to -2}|x|=\\lim_{x\\to -2}(-x)' + Q + '\\text{se reemplaza }x\\text{ por }{-2}\\text{ (polinomio):}' + Q + '\\lim_{x\\to -2}(-x)=-(-2)=2',
      '3\\gt 0\\text{: se usa }|x|=x\\text{; entonces }|3|=3' + Q + '\\text{largo del trazo del }0\\text{ al }3:\\ 3-0=3' + Q + '\\text{cerca de }3\\text{ todo }x\\text{ es positivo: }|x|=x' + Q + '|2{,}9|=2{,}9' + Q + '\\text{distancia a }3:\\ 3-2{,}9=0{,}1' + Q + '|3{,}1|=3{,}1' + Q + '\\text{distancia a }3:\\ 3{,}1-3=0{,}1' + Q + '\\lim_{x\\to 3}|x|=\\lim_{x\\to 3}x=3',
      '\\text{en }0\\text{ cambia la fórmula: se separan los lados}' + Q + '\\text{por la izquierda, }x\\lt 0\\text{: se usa }|x|=-x' + Q + '|{-0{,}1}|=-(-0{,}1)=0{,}1' + Q + '|{-0{,}01}|=-(-0{,}01)=0{,}01' + Q + '\\lim_{x\\to 0^{-}}|x|=\\lim_{x\\to 0^{-}}(-x)' + Q + '\\text{se reemplaza }x\\text{ por }0\\text{ (polinomio): }{-0}=0',
      '\\text{por la derecha, }x\\gt 0\\text{: se usa }|x|=x' + Q + '|0{,}1|=0{,}1' + Q + '|0{,}01|=0{,}01' + Q + '\\lim_{x\\to 0^{+}}|x|=\\lim_{x\\to 0^{+}}x' + Q + '\\text{se reemplaza }x\\text{ por }0\\text{ (polinomio): }0',
      '\\text{lateral izquierdo: }0\\text{; lateral derecho: }0' + Q + '\\text{laterales: }0\\text{ y }0\\text{, iguales}' + Q + '\\text{criterio de los laterales: }\\lim_{x\\to 0}|x|=0' + Q + '|0|=0\\text{: también aquí el límite es }|a|' + Q + '\\text{en }{-2}:\\ 2=|{-2}|;\\ \\ \\text{en }3:\\ 3=|3|;\\ \\ \\text{en }0:\\ 0=|0|' + Q + '\\text{en los tres lugares: }\\lim_{x\\to a}|x|=|a|']; return dtPasos(R.slice(0, k)); }
  };
})());

/* Escena 2 (va-dist): la desigualdad ||u| − |v|| ≤ |u − v| en la recta numérica, con u = −3 y v = 2: |u| = 3 y |v| = 2 como trazos desde el 0, |u − v| = 5 como trazo de u a v, y la distancia entre los valores absolutos, 1, como lo que sobra al poner los dos largos desde el 0 (por pasos) */
OA.scene('va-dist', (function(){
  var N = 6, Q = '\\\\&\\qquad ', U = 6.2/9, UU = -3, VV = 2;
  /* recta numérica: ventana −4,5 ≤ x ≤ 4,5; hacia arriba y hacia abajo queda sitio para las cotas (misma escala en los dos sentidos) */
  var M = lmMarco(-1.1, 1.2, 6.2, 4.9*U, -4.5, 4.5, -1.9, 3.0);
  var PZ = [['Q', '\\text{¿}\\big|\\,|u|-|v|\\,\\big|\\le |u-v|\\text{?}', '¿||u| − |v|| ≤ |u − v|?', 'pt'], ['F', '\\Longrightarrow\\ \\text{sí: }1\\le 5', '⟹ sí: 1 ≤ 5', 'diff'],
    ['PU', 'u=-3', 'u = −3', 'c-tan'], ['PV', 'v=2', 'v = 2', 'c-alt'],
    ['DU', '|u|=|{-3}|=3', '|u| = |−3| = 3', 'c-tan'], ['DV', '|v|=|2|=2', '|v| = |2| = 2', 'c-alt'],
    ['DW', '|u-v|=|{-3}-2|=|{-5}|=5', '|u − v| = |−3 − 2| = |−5| = 5', 'c-sec'],
    ['DF', '\\big|\\,|u|-|v|\\,\\big|=|3-2|=1', '||u| − |v|| = |3 − 2| = 1', 'diff'],
    ['R1', 'u=-3,\\ \\ v=2', 'u = −3, v = 2', ''],
    ['R2', '|u|=|{-3}|=-(-3)=3', '|u| = |−3| = −(−3) = 3', 'c-tan'],
    ['R3', '|v|=|2|=2', '|v| = |2| = 2', 'c-alt'],
    ['R4', '|u-v|=|{-3}-2|=|{-5}|=5', '|u − v| = |−3 − 2| = |−5| = 5', 'c-sec'],
    ['R5', '\\big|\\,|u|-|v|\\,\\big|=|3-2|=|1|=1', '||u| − |v|| = |3 − 2| = |1| = 1', 'diff'],
    ['R6', '1\\le 5:\\ \\ \\big|\\,|u|-|v|\\,\\big|\\le |u-v|', '1 ≤ 5: ||u| − |v|| ≤ |u − v|', 'diff']];
  var TXT = [['En la recta numérica se marcan dos números:', 'uno negativo (burdeo) y uno positivo (verde).'],
    ['Trazo burdeo, del 0 al −3: su largo, 3,', 'es el valor absoluto del primer número.'],
    ['Trazo verde, del 0 al 2: su largo, 2,', 'es el valor absoluto del segundo número.'],
    ['Trazo azul, de un número al otro: su largo, 5,', 'es la distancia entre los dos números.'],
    ['Abajo, los dos largos puestos desde el 0:', 'lo que sobra (naranjo) mide 3 menos 2, que es 1.'],
    ['El naranjo (1) es más corto que el azul (5):', 'los valores absolutos quedaron más cerca.']];
  return {
    world:{x0:-1.3, x1:5.3, y0:-5.5, y1:6.5}, aspect:12/6.6,
    aria:'Arriba, una franja dice qué muestra: con valor absoluto, dos números no quedan más lejos entre sí que antes. Animación en seis pasos sobre una recta numérica de menos 4 a 4. Uno: se marcan dos puntos, u igual a menos 3, en burdeo, y v igual a 2, en verde. Dos: sobre la recta, un trazo burdeo va del 0 al menos 3 y está rotulado valor absoluto de u igual a 3. Tres: un trazo verde va del 0 al 2, rotulado valor absoluto de v igual a 2. Cuatro: más arriba, un trazo azul va de menos 3 a 2, rotulado valor absoluto de u menos v igual a 5. Cinco: bajo la recta se ponen los dos largos desde el 0 hacia la derecha, uno burdeo de 3 y uno verde de 2; lo que sobra, entre 2 y 3, es un trazo naranjo de largo 1, rotulado valor absoluto de 3 menos 2 igual a 1. Seis: la respuesta: 1 es menor o igual que 5. Bajo la figura, un registro numerado guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw tan"></i> \\(|u|\\): del \\(0\\) a \\(u\\)</span><span><i class="sw alt"></i> \\(|v|\\): del \\(0\\) a \\(v\\)</span><span><i class="sw sec"></i> \\(|u-v|\\): de \\(u\\) a \\(v\\)</span><span><i class="sw rise"></i> distancia entre \\(|u|\\) y \\(|v|\\)</span>',
    anim:{run:42000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = dtEtq(S, PZ), a, i, mu = C.muted || '#6b6b6b';
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function frase(t, x, y, dx, dy, col, al){ prFr(S, M, t, x, y, dx, dy, col, al); }
      /* trazo con sus dos topes, a la altura y, desde x1 hasta x1 + (x2 − x1)·fr */
      function cota(x1, x2, y, col, fr, w){ var c = S.ctx, xb = x1 + (x2 - x1)*fr; if (fr <= 0) return; lmSeg(S, M, x1, y, xb, y, col, w || 3, 0); c.strokeStyle = col; c.lineWidth = 1.6; c.setLineDash([]); [x1, xb].forEach(function(x){ c.beginPath(); c.moveTo(S.X(M.gx(x)), S.Y(M.gy(y)) - 5); c.lineTo(S.X(M.gx(x)), S.Y(M.gy(y)) + 5); c.stroke(); }); }
      dtQue(S, 'con valor absoluto, dos números', 'no quedan más lejos entre sí que antes.');
      /* recta numérica con marcas y números, también el 0 */
      lmSeg(S, M, -4.5, 0, 4.5, 0, C.ink, 1, 0);
      for (i = -4; i <= 4; i++){ lmSeg(S, M, i, -0.08, i, 0.08, C.ink, 1, 0); lmNum(S, M, lmT(i, 0), i, 0, 0, 12); }
      /* paso 1: los dos números, cada uno con su rótulo */
      if (ap(1) > 0.3){ lmEtq(T, M, 'PU', UU, 0, -50, 0, -14); }
      if (ap(1) > 0.6){ lmEtq(T, M, 'PV', VV, 0, -50, 0, -14); }
      /* paso 2: |u|, trazo burdeo del 0 a u */
      cota(0, UU, 0.95, C.tan, Math.min(1, ap(2)*1.6));
      if (ap(2) > 0.6) lmEtq(T, M, 'DU', UU/2, 0.95, -50, 0, -14);
      /* paso 3: |v|, trazo verde del 0 a v */
      cota(0, VV, 0.95, C.alt, Math.min(1, ap(3)*1.6));
      if (ap(3) > 0.6) lmEtq(T, M, 'DV', 0, 0.95, 0, 5, -14);
      /* paso 4: |u − v|, trazo azul de u a v */
      cota(UU, VV, 2.25, C.sec, Math.min(1, ap(4)*1.6));
      if (ap(4) > 0.6) lmEtq(T, M, 'DW', (UU + VV)/2, 2.25, -50, 0, -14);
      /* paso 5: los dos largos puestos desde el 0 hacia la derecha; lo que sobra es el trazo naranjo */
      a = ap(5);
      if (a > 0){ cota(0, -UU, -0.75, C.tan, Math.min(1, a*2), 2); cota(0, VV, -1.05, C.alt, Math.min(1, a*2), 2); }
      if (a > 0.5){ cota(VV, -UU, -1.05, C.rise, Math.min(1, (a - 0.5)*3), 3.5); frase('los dos largos:', 0, -0.9, -9, 0, C.ink, 'right'); }
      if (a > 0.8) lmEtq(T, M, 'DF', 3.4, -1.05, -100, 0, 17);
      /* los dos puntos, encima de la recta */
      if (ap(1) > 0.3) lmPunto(S, M, UU, 0, C.tan, false, 3.4);
      if (ap(1) > 0.6) lmPunto(S, M, VV, 0, C.alt, false, 3.4);
      /* pregunta arriba; al final, a su lado, la respuesta */
      T.L('Q', -1.2, 5.1, 0); if (k >= 6 && ap(6) > 0.5) T.L('F', 5.2, 5.1, -100);
      prPie(S, k, N, TXT, 0.45, -1.1);
      T.fin();
      oaReg(S, k, N, -1.2, -1.1, [0, 34, 68, 102, 136, 170]);
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '\\text{datos: }u=-3\\text{ y }v=2' + Q + '\\text{pregunta: ¿}\\big|\\,|u|-|v|\\,\\big|\\le |u-v|\\text{?}',
      '{-3}\\lt 0\\text{: se le cambia el signo}' + Q + '|u|=|{-3}|=-(-3)=3' + Q + '\\text{largo del trazo burdeo, del }0\\text{ al }{-3}:\\ 0-(-3)=3',
      '2\\gt 0\\text{: se deja igual}' + Q + '|v|=|2|=2' + Q + '\\text{largo del trazo verde, del }0\\text{ al }2:\\ 2-0=2',
      '\\text{resta de los números: }u-v=-3-2=-5' + Q + '|u-v|=|{-5}|=-(-5)=5' + Q + '\\text{largo del trazo azul, de }{-3}\\text{ a }2:\\ 2-(-3)=5',
      '\\text{resta de los largos: }|u|-|v|=3-2=1' + Q + '\\big|\\,|u|-|v|\\,\\big|=|1|=1' + Q + '\\text{largo del trazo naranjo, de }2\\text{ a }3:\\ 3-2=1',
      '\\text{comparación: }1\\le 5' + Q + '\\big|\\,|u|-|v|\\,\\big|\\le |u-v|\\text{ con }u=-3\\text{ y }v=2' + Q + '\\text{entre los números hay }5\\text{; entre sus valores absolutos, }1']; return dtPasos(R.slice(0, k)); }
  };
})());

/* Escena 3 (va-vivo, número ↔ figura): el cociente c(x) = |x − a|/(x − a), con x ≠ a. Deslizador a (−1,5 a 1,5): a la izquierda de a vale −1, a la derecha vale 1; laterales −1 y 1, salto de tamaño 2: no hay límite en a. Sin el valor absoluto valdría 1 a los dos lados (por pasos) */
OA.scene('va-vivo', (function(){
  var N = 7, Q = '\\\\&\\qquad ', AS = [-1.5, -1, -0.5, 0, 0.5, 1, 1.5], DT = 1.2, U = 5.95/8.4;   /* DT: distancia de los dos puntos de prueba al lugar a */
  function n(z){ return lmN(z, 2); }
  function g(z){ return z < 0 ? '{' + lmN(z, 2) + '}' : lmN(z, 2); }   /* número suelto después de un texto: el signo menos va pegado */
  function p(z){ return lmP(z, 2); }
  /* un solo marco: ventana −3,9 ≤ x ≤ 4,5 y −1,95 ≤ y ≤ 1,95, con la MISMA escala en los dos ejes (una unidad mide lo mismo a lo ancho y a lo alto) */
  var M = lmMarco(-0.85, 3.4, 5.95, 3.9*U, -3.9, 4.5, -1.95, 1.95);
  var PZ = [['Q', '\\text{¿tiene límite }\\dfrac{|x-a|}{x-a}\\text{ en }a\\text{?}', '¿tiene límite |x − a|/(x − a) en a?', 'pt'], ['F', '\\Longrightarrow\\ \\text{no}', '⟹ no', 'diff'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''],
    ['CI', 'y=-1\\text{ si }x\\lt a', 'y = −1 si x < a', 'c-sec'], ['CD', 'y=1\\text{ si }x\\gt a', 'y = 1 si x > a', 'c-alt'],
    ['DI', '|x-a|=1{,}2', '|x − a| = 1,2', 'c-tan'], ['DD', '|x-a|=1{,}2', '|x − a| = 1,2', 'c-tan'],
    ['SL', '\\text{salto: }2', 'salto: 2', 'c-tan'],
    ['LI', '\\lim_{x\\to a^{-}}c(x)=-1', 'lím x→a⁻ c(x) = −1', 'c-sec'], ['LD', '\\lim_{x\\to a^{+}}c(x)=1', 'lím x→a⁺ c(x) = 1', 'c-alt'],
    ['NE', '{-1}\\ne 1\\text{: no hay límite en }a', '−1 ≠ 1: no hay límite en a', 'c-tan'],
    ['SB', '\\dfrac{x-a}{x-a}=1\\text{ si }x\\ne a', '(x − a)/(x − a) = 1 si x ≠ a', ''],
    ['R1', 'c(x)=\\dfrac{|x-a|}{x-a}\\text{ si }x\\ne a\\text{; en }a\\text{, sin valor}', 'c(x) = |x − a|/(x − a) si x ≠ a; en a, sin valor', ''],
    ['R2', 'x\\lt a:\\ \\ |x-a|=-(x-a)', 'x < a: |x − a| = −(x − a)', 'c-sec'],
    ['R3', '\\dfrac{-(x-a)}{x-a}=-1;\\ \\ \\lim_{x\\to a^{-}}c(x)=-1', '−(x − a)/(x − a) = −1; lím x→a⁻ c(x) = −1', 'c-sec'],
    ['R4', 'x\\gt a:\\ \\ |x-a|=x-a', 'x > a: |x − a| = x − a', 'c-alt'],
    ['R5', '\\dfrac{x-a}{x-a}=1;\\ \\ \\lim_{x\\to a^{+}}c(x)=1', '(x − a)/(x − a) = 1; lím x→a⁺ c(x) = 1', 'c-alt'],
    ['R6', '{-1}\\ne 1\\text{: el límite de }c\\text{ en }a\\text{ no existe}', '−1 ≠ 1: el límite de c en a no existe', 'c-tan'],
    ['R7', '\\text{sin barras: }\\dfrac{x-a}{x-a}=1\\text{; su límite en }a:\\ 1', 'sin barras: (x − a)/(x − a) = 1; su límite en a: 1', '']];
  AS.forEach(function(A, i){ PZ.push(['A' + i, 'a=' + n(A), 'a = ' + lmT(A, 2), '']); PZ.push(['PI' + i, '(' + g(A - DT) + ',\\ {-1})', '(' + lmT(A - DT, 2) + ', −1)', 'c-sec']); PZ.push(['PD' + i, '(' + g(A + DT) + ',\\ 1)', '(' + lmT(A + DT, 2) + ', 1)', 'c-alt']); });
  var TXT = [['La punteada vertical marca el lugar elegido:', 'ahí el cociente no tiene valor (división por 0).'],
    ['Un punto a la izquierda del lugar, a distancia', '1,2: la resta es negativa y el cociente vale −1.'],
    ['Todo el trozo izquierdo está a la altura −1:', 'por la izquierda (azul), el límite es −1.'],
    ['Un punto a la derecha del lugar, a distancia', '1,2: la resta es positiva y el cociente vale 1.'],
    ['Todo el trozo derecho está a la altura 1:', 'por la derecha (verde), el límite es 1.'],
    ['Los laterales son distintos: hay un salto', 'de tamaño 2 y en ese lugar no hay límite.'],
    ['Sin el valor absoluto, el cociente vale 1', 'a los dos lados del lugar: su límite sería 1.']];
  return {
    world:{x0:-1.3, x1:5.3, y0:-6.65, y1:8.75}, aspect:15.4/6.6,
    aria:'Arriba, una franja dice qué muestra: el cociente vale menos 1 a la izquierda del lugar y 1 a la derecha, y no tiene límite. Animación en siete pasos con una gráfica, con la misma escala en los dos ejes, y un deslizador que mueve el lugar a entre menos 1 coma 5 y 1 coma 5. Uno: una vertical punteada marca el lugar a, donde el cociente no tiene valor porque se dividiría por 0; dos líneas grises muy finas marcan las alturas 1 y menos 1. Dos: un trazo burdeo sobre el eje x, de largo 1 coma 2, va desde un punto a la izquierda hasta a; ahí el cociente vale menos 1 y aparece ese punto de la gráfica con sus coordenadas. Tres: el trozo izquierdo de la gráfica es la recta horizontal y igual a menos 1, en azul, que termina en un círculo vacío sobre a; una flecha azul va hacia él: el límite por la izquierda es menos 1. Cuatro: otro trazo burdeo de largo 1 coma 2 va desde a hasta un punto a la derecha; ahí el cociente vale 1. Cinco: el trozo derecho es la recta horizontal y igual a 1, en verde, que empieza en un círculo vacío sobre a; el límite por la derecha es 1. Seis: una cota burdeo vertical va de un círculo vacío al otro y marca el salto, de tamaño 2: menos 1 es distinto de 1 y el límite no existe. Siete: una recta segmentada gris a la altura 1, a la izquierda de a, muestra el cociente sin valor absoluto, que vale 1 a los dos lados. Bajo la figura, un registro numerado guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}, {id:'a', tex:'a', min:-1.5, max:1.5, step:0.5, value:1}],
    legend:'<span><i class="sw sec"></i> a la izquierda de \\(a\\): altura \\(-1\\)</span><span><i class="sw alt"></i> a la derecha de \\(a\\): altura \\(1\\)</span><span><i class="sw tan"></i> la distancia \\(|x-a|\\) y el salto</span><span><i class="sw rise"></i> la respuesta</span>',
    anim:{run:49000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = dtEtq(S, PZ), a, w, xa, mu = C.muted || '#6b6b6b', A = v.a == null ? 1 : Math.round(v.a*2)/2, i = Math.round((A + 1.5)*2);
      function ap(m){ return k > m ? 1 : (k === m ? u : 0); } /* cuánto ha aparecido lo del paso m; nada se borra después */
      function tr(m, lo, hi){ var z = ap(m); return z <= lo ? 0 : (z >= hi ? 1 : (z - lo)/(hi - lo)); }
      function frase(t, x, y, dx, dy, col, al){ prFr(S, M, t, x, y, dx, dy, col, al); }
      function marca(x, col){ var c = S.ctx; c.strokeStyle = col; c.lineWidth = 1.6; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(x)), S.Y(M.gy(0)) - 5); c.lineTo(S.X(M.gx(x)), S.Y(M.gy(0)) + 5); c.stroke(); }
      function etq(id, x, y, ax, dx, dy){ lmFondo(S, M, id, x, y, ax, dx, dy); lmEtq(T, M, id, x, y, ax, dx, dy); }
      dtQue(S, 'el cociente vale −1 a la izquierda', 'del lugar y 1 a la derecha: no tiene límite.');
      /* marco: ejes con marcas; las alturas 1 y −1 van como líneas grises finas, con su número en el margen izquierdo */
      lmSeg(S, M, -3.9, 1, 4.5, 1, C.grid, 1, 0); lmSeg(S, M, -3.9, -1, 4.5, -1, C.grid, 1, 0);
      lmEjes(S, M, {sy:[-1, 1]}); lmNum(S, M, '1', -3.9, 1, -6, 0, null, 'right'); lmNum(S, M, '−1', -3.9, -1, -6, 0, null, 'right');
      lmEtq(T, M, 'EX', 4.5, 0, -100, 4, -10); lmEtq(T, M, 'EY', 0, 1.95, -50, 0, -13);
      /* paso 7 (se dibuja primero, debajo de lo demás): sin el valor absoluto, el cociente vale 1 también a la izquierda (recta segmentada gris) */
      a = ap(7);
      if (a > 0) lmSeg(S, M, -3.9, 1, -3.9 + (A + 3.9)*a, 1, mu, 1.6, [5, 4]);
      if (a > 0.5){ frase('sin barras', -3.8, 1, 0, 0, mu); w = prNota(S, 'sin el valor absoluto:', -1.2, 0.95, C.ink); T.L('SB', -1.2, 0.95, 0, w + 6, 0); }
      /* paso 1: el lugar a (vertical punteada), con su rótulo: ahí no hay valor; el número del eje que queda bajo la punteada se vuelve a escribir encima */
      a = ap(1);
      lmSeg(S, M, A, -1.95, A, -1.95 + 3.9*Math.min(1, a*2), mu, 1, [2, 4]);
      if (A !== 0 && A === Math.round(A)) vaNum(S, M, lmT(A, 0), A, 0, 0, 11, 'center');
      lmEtq(T, M, 'A' + i, A, -1.95, -50, 0, 10);
      if (a > 0.5) frase('división por 0: sin valor', A, -1.95, 0, 25, mu, 'center');
      /* paso 6 (antes que los trazos y los círculos): la cota del salto va sobre la vertical, exactamente de un círculo vacío al otro */
      a = ap(6);
      if (a > 0){ lmFlecha(S, M, A, 0, A, 0.91*a, C.tan, 1.6, 0, 0); lmFlecha(S, M, A, 0, A, -0.91*a, C.tan, 1.6, 0, 0); }
      if (a > 0.5){ etq('SL', A, 0.47, 0, 9, 0); w = prNota(S, 'laterales distintos:', -1.2, 1.55, C.tan); T.L('NE', -1.2, 1.55, 0, w + 6, 0); }
      /* paso 2: un punto a la izquierda, a distancia 1,2 (trazo burdeo sobre el eje, rotulado con su largo); ahí el cociente vale −1 */
      a = tr(2, 0, 0.5);
      if (a > 0){ lmSeg(S, M, A, 0, A - DT*a, 0, C.tan, 3, 0); marca(A, C.tan); marca(A - DT*a, C.tan); }
      if (ap(2) > 0.5){ etq('DI', A, 0, -100, -7, -14); etq('PI' + i, A - DT, -1, -50, 0, 14); }
      /* paso 3: todo el trozo izquierdo, a la altura −1, hasta el círculo vacío; flecha azul hacia a */
      a = tr(3, 0, 0.5);
      if (a > 0) lmSeg(S, M, -3.9, -1, -3.9 + (A + 3.9)*a, -1, C.sec, 2, 0);
      if (ap(3) > 0.5){ etq('CI', -3.85, -1, 0, 0, 31); frase('círculo vacío', A, -1, 8, 12, C.ink); }
      a = tr(3, 0.5, 1); xa = Math.max(-3.8, A - 2.2);
      if (a > 0) lmFlecha(S, M, xa, -1, xa + (A - 0.3 - xa)*a, -1, C.sec, 1.6, 0, -7);
      if (ap(3) > 0.7){ w = prNota(S, 'lateral izquierdo:', -1.2, 2.45, C.sec); T.L('LI', -1.2, 2.45, 0, w + 6, 0); }
      /* paso 4: un punto a la derecha, a distancia 1,2; ahí el cociente vale 1 */
      a = tr(4, 0, 0.5);
      if (a > 0){ lmSeg(S, M, A, 0, A + DT*a, 0, C.tan, 3, 0); marca(A, C.tan); marca(A + DT*a, C.tan); }
      if (ap(4) > 0.5){ etq('DD', A, 0, 0, 9, 27); etq('PD' + i, A + DT, 1, -50, 0, -14); }
      /* paso 5: todo el trozo derecho, a la altura 1, desde el círculo vacío; flecha verde hacia a */
      a = tr(5, 0, 0.5);
      if (a > 0) lmSeg(S, M, A, 1, A + (4.5 - A)*a, 1, C.alt, 2, 0);
      if (ap(5) > 0.5){ etq('CD', 4.45, 1, -100, 0, -31); frase('círculo vacío', A, 1, -8, -14, C.ink, 'right'); }
      a = tr(5, 0.5, 1); xa = Math.min(4.4, A + 2.2);
      if (a > 0) lmFlecha(S, M, xa, 1, xa - (xa - A - 0.3)*a, 1, C.alt, 1.6, 0, 7);
      if (ap(5) > 0.7){ w = prNota(S, 'lateral derecho:', -1.2, 2.0, C.alt); T.L('LD', -1.2, 2.0, 0, w + 6, 0); }
      /* puntos: llenos donde la función vale eso; círculos vacíos sobre a, donde la gráfica no tiene punto */
      if (ap(2) > 0.5) lmPunto(S, M, A - DT, -1, C.sec, false, 3);
      if (ap(3) > 0.5) lmPunto(S, M, A, -1, C.sec, true, 3.6);
      if (ap(4) > 0.5) lmPunto(S, M, A + DT, 1, C.alt, false, 3);
      if (ap(5) > 0.5) lmPunto(S, M, A, 1, C.alt, true, 3.6);
      /* pregunta arriba; al final, a su lado, la respuesta */
      T.L('Q', -1.2, 7.3, 0); if (k >= 6 && ap(6) > 0.5) T.L('F', 5.2, 7.3, -100);
      prPie(S, k, N, TXT, 0.3, -1.25);
      T.fin();
      oaReg(S, k, N, -1.2, -1.25, [0, 38, 76, 114, 152, 190, 228]);
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), A = v.a == null ? 1 : Math.round(v.a*2)/2, xi = lmR2(A - DT), xd = lmR2(A + DT), xn = lmR2(A - 0.1), xm = lmR2(A + 0.1), XA = 'x-' + p(A), R = [
      '\\text{dato: }a=' + n(A) + Q + 'c(x)=\\dfrac{|x-a|}{x-a}=\\dfrac{|' + XA + '|}{' + XA + '}\\text{ si }x\\ne ' + n(A) + Q + '\\text{en }x=' + n(A) + '\\text{ la resta es }' + n(A) + '-' + p(A) + '=0' + Q + '\\text{no se divide por }0\\text{: ahí }c\\text{ no tiene valor}' + Q + '\\text{pregunta: ¿tiene límite }c\\text{ en }' + g(A) + '\\text{?}',
      '\\text{a la izquierda, a distancia }1{,}2:\\ x=' + n(xi) + Q + '\\text{resta: }x-a=' + n(xi) + '-' + p(A) + '=-1{,}2' + Q + '{-1{,}2}\\lt 0\\text{: se le cambia el signo}' + Q + '|{-1{,}2}|=-(-1{,}2)=1{,}2' + Q + 'c(' + n(xi) + ')=\\dfrac{|{-1{,}2}|}{-1{,}2}=\\dfrac{1{,}2}{-1{,}2}=-1' + Q + '\\text{más cerca: }x=' + n(xn) + Q + '\\text{resta: }' + g(xn) + '-' + p(A) + '=-0{,}1' + Q + '|{-0{,}1}|=-(-0{,}1)=0{,}1' + Q + 'c(' + n(xn) + ')=\\dfrac{0{,}1}{-0{,}1}=-1',
      '\\text{para todo }x\\lt ' + n(A) + '\\text{ se resta }' + p(A) + '\\text{ a los dos lados:}' + Q + XA + '\\lt 0\\text{: la resta es negativa}' + Q + '|' + XA + '|=-(' + XA + ')' + Q + 'c(x)=\\dfrac{-(' + XA + ')}{' + XA + '}=-1' + Q + '\\text{trozo izquierdo: recta }y=-1' + Q + '\\text{límite de la constante }{-1}\\text{: lateral izquierdo }{-1}',
      '\\text{a la derecha, a distancia }1{,}2:\\ x=' + n(xd) + Q + '\\text{resta: }x-a=' + n(xd) + '-' + p(A) + '=1{,}2' + Q + '1{,}2\\gt 0\\text{: se deja igual}' + Q + '|1{,}2|=1{,}2' + Q + 'c(' + n(xd) + ')=\\dfrac{|1{,}2|}{1{,}2}=\\dfrac{1{,}2}{1{,}2}=1' + Q + '\\text{más cerca: }x=' + n(xm) + Q + '\\text{resta: }' + g(xm) + '-' + p(A) + '=0{,}1' + Q + '|0{,}1|=0{,}1' + Q + 'c(' + n(xm) + ')=\\dfrac{0{,}1}{0{,}1}=1',
      '\\text{para todo }x\\gt ' + n(A) + '\\text{ se resta }' + p(A) + '\\text{ a los dos lados:}' + Q + XA + '\\gt 0\\text{: la resta es positiva}' + Q + '|' + XA + '|=' + XA + Q + 'c(x)=\\dfrac{' + XA + '}{' + XA + '}=1' + Q + '\\text{trozo derecho: recta }y=1' + Q + '\\text{límite de la constante }1\\text{: lateral derecho }1',
      '\\text{lateral izquierdo: }{-1}\\text{; lateral derecho: }1' + Q + '{-1}\\ne 1\\text{: laterales distintos}' + Q + '\\text{tamaño del salto: }1-(-1)=1+1=2' + Q + '\\text{criterio de los laterales:}' + Q + '\\text{el límite de }c\\text{ en }' + g(A) + '\\text{ no existe}',
      '\\text{sin valor absoluto: }s(x)=\\dfrac{' + XA + '}{' + XA + '}\\text{ si }x\\ne ' + n(A) + Q + 's(' + n(xi) + ')=\\dfrac{-1{,}2}{-1{,}2}=1' + Q + 's(' + n(xd) + ')=\\dfrac{1{,}2}{1{,}2}=1' + Q + '\\text{a los dos lados vale }1\\text{: su límite es }1' + Q + '\\text{con valor absoluto no hay límite:}' + Q + '\\text{el valor absoluto cambió el resultado}']; return dtPasos(R.slice(0, k)); }
  };
})());
