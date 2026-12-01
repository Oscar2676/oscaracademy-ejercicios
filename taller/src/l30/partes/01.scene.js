/* L30 H01 · propiedades de límites: el límite de una suma es la suma de los límites. Con f(x) = x/2 + 1 y g(x) = x + 1 (x ≠ 2) en a = 2, las alturas de g se apilan sobre las de f y la punta se acerca a 2 + 3 = 5 (por pasos) */
OA.scene('prop-idea', (function(){
  var N = 7, Q = '\\\\&\\qquad ';
  function f(x){ return x/2 + 1; }
  function g(x){ return x + 1; }
  function s(x){ return f(x) + g(x); }
  function p(x){ return f(x)*g(x); }
  /* lugar, los dos límites y los dos lugares donde se dibujan las alturas (uno a cada lado de a) */
  var A = 2, L = 2, LM = 3, LP = 6, XS = [1.9, 2.1];
  /* el marco muestra solo la zona cercana a x = 2: 1,5 ≤ x ≤ 2,5 y 0 ≤ y ≤ 7; su borde de abajo es el eje x */
  var M = lmMarco(-0.6, 0.85, 5.5, 4.4, 1.5, 2.5, 0, 7);
  var PZ = [['Q', '\\text{¿a qué altura se acerca }f(x)+g(x)\\text{?}', '¿a qué altura se acerca f(x) + g(x)?', 'pt'], ['F', '\\Longrightarrow\\ 2+3=5', '⟹ 2 + 3 = 5', 'diff'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''],
    ['CF', 'y=f(x)', 'y = f(x)', 'c-sec'], ['CG', 'y=g(x)', 'y = g(x)', 'c-alt'], ['CS', 'y=f(x)+g(x)', 'y = f(x) + g(x)', 'diff'],
    ['LA', 'a=2', 'a = 2', ''], ['LL', 'L=2', 'L = 2', 'c-sec'], ['LG', 'M=3', 'M = 3', 'c-alt'], ['LS', 'L+M=5', 'L + M = 5', 'diff'],
    ['PR', 'L\\cdot M=2\\cdot 3=6', 'L · M = 2 · 3 = 6', 'c-tan'],
    ['R1', 'f(x)=\\tfrac{x}{2}+1;\\ \\ g(x)=x+1;\\ \\ x\\ne 2', 'f(x) = x/2 + 1; g(x) = x + 1; x ≠ 2', ''],
    ['R2', 'f(1{,}9)=1{,}95;\\ \\ f(2{,}1)=2{,}05;\\ \\ L=2', 'f(1,9) = 1,95; f(2,1) = 2,05; L = 2', 'c-sec'],
    ['R3', 'g(1{,}9)=2{,}9;\\ \\ g(2{,}1)=3{,}1;\\ \\ M=3', 'g(1,9) = 2,9; g(2,1) = 3,1; M = 3', 'c-alt'],
    ['R4', '1{,}95+2{,}9=4{,}85;\\ \\ 2{,}05+3{,}1=5{,}15', '1,95 + 2,9 = 4,85; 2,05 + 3,1 = 5,15', ''],
    ['R5', 'f(x)+g(x)=\\tfrac{3x}{2}+2;\\ \\ x\\ne 2', 'f(x) + g(x) = 3x/2 + 2; x ≠ 2', 'diff'],
    ['R6', '\\lim_{x\\to 2}[f(x)+g(x)]=2+3=5', 'lím [f(x) + g(x)] = 2 + 3 = 5', 'diff'],
    ['R7', '\\lim_{x\\to 2}[f(x)\\cdot g(x)]=2\\cdot 3=6', 'lím [f(x) · g(x)] = 2 · 3 = 6', 'c-tan']];
  var TXT = [['Dos rectas, cada una con un hueco sobre el 2:', 'ahí no están definidas. Importa lo de cerca.'],
    ['Trazos azules: alturas de f a cada lado del 2.', 'Miden 1,95 y 2,05: se acercan a 2.'],
    ['Trazos verdes: alturas de g en los mismos', 'lugares. Miden 2,9 y 3,1: se acercan a 3.'],
    ['Una copia de cada trazo verde va sobre el', 'azul: las puntas quedan a 4,85 y a 5,15.'],
    ['Apilando en cada lugar sale la recta naranja:', 'es la gráfica de la suma, con su hueco.'],
    ['Sobre el 2 se apilan los límites: 2 y, encima,', '3. Llegan al hueco naranjo, a la altura 5.'],
    ['Puntos burdeos: los productos de las alturas,', '5,655 y 6,355. Se acercan a 2 por 3, que es 6.']];
  return {
    world:{x0:-1.3, x1:5.3, y0:-6.3, y1:7.2}, aspect:13.5/6.6,
    aria:'Arriba, una franja dice qué muestra: el límite de una suma es la suma de los límites. Animación en siete pasos, en una vista ampliada con x entre 1,5 y 2,5. Uno: dos rectas, la azul es la gráfica de f de x igual a x medios más 1 y la verde la de g de x igual a x más 1; cada una tiene un círculo vacío sobre x igual a 2. Dos: trazos verticales azules en x igual a 1,9 y 2,1 marcan las alturas de f, 1,95 y 2,05, y una punteada horizontal marca L igual a 2. Tres: trazos verdes en los mismos lugares marcan las alturas de g, 2,9 y 3,1, y una punteada marca M igual a 3. Cuatro: una copia de cada trazo verde se pone encima del trazo azul; las puntas quedan a 4,85 y 5,15. Cinco: la recta naranja, gráfica de la suma, pasa por esas puntas y tiene un círculo vacío a la altura 5. Seis: sobre x igual a 2 se apilan con trazo segmentado los límites 2 y 3, que llegan al círculo vacío naranjo: el límite de la suma es 2 más 3, igual a 5. Siete: dos puntos burdeos marcan los productos de las alturas, 5,655 y 6,355; entre ellos, sobre x igual a 2, un círculo vacío a la altura 6, con su punteada y un rótulo: con el producto pasa lo mismo, 2 por 3 igual a 6. Bajo el círculo vacío azul, la palabra hueco. Bajo la figura, un registro numerado guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> \\(f\\) y sus alturas</span><span><i class="sw alt"></i> \\(g\\) y sus alturas</span><span><i class="sw rise"></i> la suma \\(f+g\\)</span><span><i class="sw tan"></i> el producto \\(f\\cdot g\\): dos puntos y su hueco</span>',
    anim:{run:42000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), a, b, mu = C.muted || '#6b6b6b', F = '"Source Sans 3", system-ui, sans-serif';
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function frase(t, x, y, dx, dy, col, al){ c.font = '600 11px ' + F; c.textBaseline = 'middle'; c.textAlign = al || 'left'; var w = c.measureText(t).width, px = X(M.gx(x)) + dx, py = Y(M.gy(y)) + dy, l = al === 'right' ? px - w : (al === 'center' ? px - w/2 : px); c.globalAlpha = 0.9; c.fillStyle = C.bg || '#fff'; c.fillRect(l - 2, py - 7, w + 4, 14); c.globalAlpha = 1; c.fillStyle = col; c.fillText(t, px, py); }
      /* trazo vertical (una altura) en el lugar x, de ya a yb, corrido dx píxeles; seg: segmentado (para los límites, que no son valores) */
      function trazo(x, ya, yb, col, dx, w, seg){ if (yb <= ya) return; c.strokeStyle = col; c.lineWidth = w || 3; c.setLineDash(seg ? [4, 3] : []); c.beginPath(); c.moveTo(X(M.gx(x)) + (dx || 0), Y(M.gy(ya))); c.lineTo(X(M.gx(x)) + (dx || 0), Y(M.gy(yb))); c.stroke(); c.setLineDash([]); }
      function marca(x, y, t, col, abajo){ var px = X(M.gx(x)), py = Y(M.gy(y)); c.strokeStyle = col; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); if (abajo){ c.moveTo(px, py); c.lineTo(px, py + 4); c.stroke(); if (t) lmNum(S, M, t, x, y, 0, 11, col); } else { c.moveTo(px, py); c.lineTo(px - 4, py); c.stroke(); if (t) lmNum(S, M, t, x, y, -7, 0, col, 'right'); } }
      /* número de una altura, junto a su trazo: a la izquierda del lugar 1,9 y a la derecha del lugar 2,1 */
      function num(t, i, y, col, d){ frase(t, XS[i], y, i ? (d || 9) : -(d || 9), 0, col, i ? 'left' : 'right'); }
      dtQue(S, 'el límite de una suma es la suma de los', 'límites: las alturas se apilan.');
      /* marco de la vista ampliada, con sus marcas y números (el borde de abajo es el eje x) */
      c.setLineDash([]); c.strokeStyle = mu; c.lineWidth = 1; c.strokeRect(X(M.gx(M.x0)), Y(M.gy(M.y1)), X(M.gx(M.x1)) - X(M.gx(M.x0)), Y(M.gy(M.y0)) - Y(M.gy(M.y1)));
      [1.5, 1.6, 1.7, 1.8, 1.9, 2, 2.1, 2.2, 2.3, 2.4, 2.5].forEach(function(x){ marca(x, M.y0, [1.5, 1.9, 2, 2.1, 2.5].indexOf(x) >= 0 ? lmT(x, 2) : '', x === 2 ? C.ink : mu, true); });
      [1, 2, 3, 4, 5, 6].forEach(function(y){ marca(M.x0, y, lmT(y, 2), mu); });
      lmEtq(T, M, 'EX', M.x1, M.y0, 0, 7, 0); lmEtq(T, M, 'EY', M.x0, M.y1, -100, -7, 3);
      /* paso 6 (al fondo): las punteadas de la altura 5 y, sobre x = 2, los dos límites apilados con trazo segmentado */
      a = ap(6);
      if (a > 0){ trazo(A, 0, L*Math.min(1, a*2.5), C.sec, 0, 2.4, true); if (a > 0.4) trazo(A, L, L + LM*Math.min(1, (a - 0.4)*2.5), C.alt, 0, 2.4, true); }
      if (a > 0.8) lmSeg(S, M, A, L + LM, M.x0, L + LM, C.rise, 1);
      /* paso 1: las dos rectas, con su círculo vacío sobre x = 2 */
      a = ap(1);
      lmCurva(S, M, f, M.x0, M.x0 + (M.x1 - M.x0)*Math.min(1, a*2), C.sec, 2);
      lmCurva(S, M, g, M.x0, M.x0 + (M.x1 - M.x0)*Math.min(1, a*2), C.alt, 2);
      if (a > 0.9){ lmEtq(T, M, 'CF', 2.48, 1.72, -100); lmEtq(T, M, 'CG', 2.48, 3.92, -100); lmEtq(T, M, 'LA', A, M.y0, -50, 0, 25); frase('hueco', A, 1.5, 0, 0, C.sec, 'center'); }
      /* paso 2: alturas de f en 1,9 y 2,1 (trazos azules) y la punteada de L = 2 */
      a = ap(2);
      XS.forEach(function(x){ trazo(x, 0, f(x)*a, C.sec, 0, 3); });
      if (a > 0.6){ lmSeg(S, M, A, L, M.x0, L, C.sec, 1); num('1,95', 0, 0.8, C.sec, 13); num('2,05', 1, 0.8, C.sec, 13); lmEtq(T, M, 'LL', M.x0, 2.27, 0, 6, 0); }
      /* paso 3: alturas de g en los mismos lugares (trazos verdes, corridos 8 px hacia afuera para que no tapen a los azules) y la punteada de M = 3 */
      a = ap(3);
      XS.forEach(function(x, i){ trazo(x, 0, g(x)*a, C.alt, i ? 8 : -8, 3); });
      if (a > 0.6){ lmSeg(S, M, A, LM, M.x0, LM, C.alt, 1); num('2,9', 0, 2.52, C.alt, 15); num('3,1', 1, 2.52, C.alt, 15); lmEtq(T, M, 'LG', M.x0, 3.32, 0, 6, 0); }
      /* paso 4: una copia de cada trazo verde sube y queda sobre el trazo azul; el original sigue en su sitio */
      a = ap(4);
      if (a > 0) XS.forEach(function(x, i){ trazo(x, f(x)*a, f(x)*a + g(x), C.alt, (i ? 8 : -8)*(1 - a), 3); });
      if (a > 0.7){ num('4,85', 0, 5.2, C.rise, 7); num('5,15', 1, 4.78, C.rise, 7); }
      /* paso 5: la gráfica de la suma pasa por todas las puntas */
      a = ap(5);
      lmCurva(S, M, s, M.x0, M.x0 + (M.x1 - M.x0)*a, C.rise, 2);
      if (a > 0.9) lmEtq(T, M, 'CS', 2.48, 6.2, -100);
      /* puntos: los de las rectas donde se midió, las puntas apiladas y los círculos vacíos sobre x = 2 */
      if (ap(2) >= 1) XS.forEach(function(x){ lmPunto(S, M, x, f(x), C.sec, false, 2.6); });
      if (ap(3) >= 1) XS.forEach(function(x){ lmPunto(S, M, x, g(x), C.alt, false, 2.6); });
      if (ap(4) >= 1) XS.forEach(function(x){ lmPunto(S, M, x, s(x), C.rise, false, 3); });
      if (ap(1) > 0.5){ lmPunto(S, M, A, L, C.sec, true, 3.4); lmPunto(S, M, A, LM, C.alt, true, 3.4); }
      if (ap(5) > 0.55) lmPunto(S, M, A, L + LM, C.rise, true, 3.4);
      /* paso 6: el rótulo de la altura 5 */
      a = ap(6);
      if (a > 0.8){ lmFondo(S, M, 'LS', M.x0, 5.32, 0, 6, 0); lmEtq(T, M, 'LS', M.x0, 5.32, 0, 6, 0); }
      /* paso 7: el producto. Dos puntos burdeos a la altura de los productos de las alturas, el círculo vacío a la altura 6 y su punteada (las cuentas van en la lectura) */
      a = ap(7);
      if (a > 0.15) frase('con el producto, lo mismo:', M.x0, 6.78, 6, 0, C.tan);
      if (a > 0.3) XS.forEach(function(x){ lmPunto(S, M, x, p(x), C.tan, false, 3); });
      if (a > 0.45){ num('5,655', 0, 5.7, C.tan, 7); frase('6,355', XS[1], p(XS[1]), 0, -11, C.tan, 'center'); }
      if (a > 0.6){ lmSeg(S, M, A, LP, M.x0, LP, C.tan, 1); lmPunto(S, M, A, LP, C.tan, true, 3.4); }
      if (a > 0.75) lmEtq(T, M, 'PR', M.x0, 6.32, 0, 6, 0);
      /* pregunta arriba; al final, a su lado, la respuesta */
      T.L('Q', -1.2, 5.86, 0); if (k >= 6 && ap(6) > 0.5) T.L('F', 5.2, 5.86, -100);
      lmTxt(S, TXT[k - 1][0], -1.2, -0.3); lmTxt(S, TXT[k - 1][1], -1.2, -0.3 - 21/(X(1) - X(0)));
      c.font = '600 11px ' + F; c.fillStyle = mu; c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillText('paso ' + k + ' de ' + N, X(5.2), Y(-1.85) - 26);
      T.fin();
      oaReg(S, k, N, -1.2, -1.85, [0, 34, 68, 102, 136, 170, 204]);
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      'f(x)=\\tfrac{x}{2}+1;\\ \\ g(x)=x+1;\\ \\ \\text{las dos con }x\\ne 2' + Q + '\\text{lugar: }a=2\\text{ (ahí ninguna está definida)}' + Q + '\\text{suma: }s(x)=f(x)+g(x)' + Q + '\\text{pregunta: ¿a qué altura se acerca }s(x)\\text{?}',
      '\\text{alturas de }f\\text{ cerca de }2:' + Q + 'f(1{,}9)=\\tfrac{1{,}9}{2}+1=0{,}95+1=1{,}95' + Q + 'f(2{,}1)=\\tfrac{2{,}1}{2}+1=1{,}05+1=2{,}05' + Q + '\\text{más cerca:}' + Q + 'f(1{,}99)=\\tfrac{1{,}99}{2}+1=0{,}995+1=1{,}995' + Q + 'f(2{,}01)=\\tfrac{2{,}01}{2}+1=1{,}005+1=2{,}005' + Q + '\\text{distancias a }2\\text{, cada vez menores:}' + Q + '|1{,}95-2|=0{,}05;\\ \\ |2{,}05-2|=0{,}05' + Q + '|1{,}995-2|=0{,}005;\\ \\ |2{,}005-2|=0{,}005' + Q + '\\text{se acercan a }2:\\ \\ \\lim_{x\\to 2}f(x)=L=2',
      '\\text{alturas de }g\\text{ en los mismos lugares:}' + Q + 'g(1{,}9)=1{,}9+1=2{,}9' + Q + 'g(2{,}1)=2{,}1+1=3{,}1' + Q + 'g(1{,}99)=1{,}99+1=2{,}99' + Q + 'g(2{,}01)=2{,}01+1=3{,}01' + Q + '\\text{distancias a }3\\text{, cada vez menores:}' + Q + '|2{,}9-3|=0{,}1;\\ \\ |3{,}1-3|=0{,}1' + Q + '|2{,}99-3|=0{,}01;\\ \\ |3{,}01-3|=0{,}01' + Q + '\\text{se acercan a }3:\\ \\ \\lim_{x\\to 2}g(x)=M=3',
      '\\text{se apilan: la altura de }g\\text{ sobre la de }f' + Q + 's(1{,}9)=1{,}95+2{,}9=4{,}85' + Q + 's(2{,}1)=2{,}05+3{,}1=5{,}15' + Q + 's(1{,}99)=1{,}995+2{,}99=4{,}985' + Q + 's(2{,}01)=2{,}005+3{,}01=5{,}015',
      '\\text{en cualquier lugar }x\\ne 2:' + Q + 's(x)=\\tfrac{x}{2}+1+x+1' + Q + '\\text{se juntan los términos con }x\\text{ y los números:}' + Q + '\\tfrac{x}{2}+x=\\tfrac{x}{2}+\\tfrac{2x}{2}=\\tfrac{3x}{2};\\ \\ 1+1=2' + Q + 's(x)=\\tfrac{3x}{2}+2' + Q + '\\text{prueba con el lugar }1{,}9:' + Q + 's(1{,}9)=\\tfrac{3\\cdot 1{,}9}{2}+2=\\tfrac{5{,}7}{2}+2=4{,}85' + Q + '\\text{su gráfica: la recta naranja, con un hueco}' + Q + '\\text{sobre el }2',
      '\\text{sobre el }2\\text{ se apilan los límites, no valores:}' + Q + 'L+M=2+3=5' + Q + '\\text{distancias de las sumas a }5:' + Q + '|4{,}85-5|=0{,}15;\\ \\ |5{,}15-5|=0{,}15' + Q + '|4{,}985-5|=0{,}015;\\ \\ |5{,}015-5|=0{,}015' + Q + '\\text{la suma se acerca a }5:' + Q + '\\lim_{x\\to 2}[f(x)+g(x)]' + Q + '=\\lim_{x\\to 2}f(x)+\\lim_{x\\to 2}g(x)=2+3=5',
      '\\text{con el producto }p(x)=f(x)\\cdot g(x)\\text{ pasa lo mismo:}' + Q + 'p(1{,}9)=1{,}95\\cdot 2{,}9=5{,}655' + Q + 'p(2{,}1)=2{,}05\\cdot 3{,}1=6{,}355' + Q + 'p(1{,}99)=1{,}995\\cdot 2{,}99=5{,}96505' + Q + 'p(2{,}01)=2{,}005\\cdot 3{,}01=6{,}03505' + Q + '\\text{distancias de los productos a }6:' + Q + '|5{,}655-6|=0{,}345;\\ \\ |6{,}355-6|=0{,}355' + Q + '|5{,}96505-6|=0{,}03495' + Q + '|6{,}03505-6|=0{,}03505' + Q + '\\text{se achican: los productos se acercan a}' + Q + 'L\\cdot M=2\\cdot 3=6' + Q + '\\text{(propiedad del producto: aquí no se demuestra)}']; return dtPasos(R.slice(0, k)); }
  };
})());
/* L30 H01 v003 · la definición exacta de límite (ε–δ), pedida por Óscar junto al párrafo de la entradilla. Ayudantes propios (prefijo pe) */
function peRect(S, M, xa, ya, xb, yb, col, al){ var c = S.ctx; if (xb <= xa || yb <= ya) return; c.globalAlpha = al; c.fillStyle = col; c.fillRect(S.X(M.gx(xa)), S.Y(M.gy(yb)), S.X(M.gx(xb)) - S.X(M.gx(xa)), S.Y(M.gy(ya)) - S.Y(M.gy(yb))); c.globalAlpha = 1; }
/* cota: segmento fino con topes en los dos extremos (mide la tolerancia, en vertical, o la distancia, en horizontal) */
function peCota(S, M, xa, ya, xb, yb, col){ var c = S.ctx, hx = ya === yb ? 0 : 3, hy = ya === yb ? 3 : 0; lmSeg(S, M, xa, ya, xb, yb, col, 1.4, 0); c.strokeStyle = col; c.lineWidth = 1.4; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(xa)) - hx, S.Y(M.gy(ya)) - hy); c.lineTo(S.X(M.gx(xa)) + hx, S.Y(M.gy(ya)) + hy); c.moveTo(S.X(M.gx(xb)) - hx, S.Y(M.gy(yb)) - hy); c.lineTo(S.X(M.gx(xb)) + hx, S.Y(M.gy(yb)) + hy); c.stroke(); }
/* círculo abierto chico, corrido (dx, dy) píxeles: un valor que NO entra (el lugar a, los bordes de una banda) */
function peHueco(S, M, x, y, dx, dy, col, r){ var c = S.ctx; c.setLineDash([]); c.beginPath(); c.arc(S.X(M.gx(x)) + (dx || 0), S.Y(M.gy(y)) + (dy || 0), r || 2.6, 0, 6.2832); c.fillStyle = S.C.bg || '#fff'; c.fill(); c.lineWidth = 1.4; c.strokeStyle = col; c.stroke(); }
/* punto lleno chico, corrido (dx, dy) píxeles */
function pePto(S, M, x, y, dx, dy, col, r){ var c = S.ctx; c.setLineDash([]); c.beginPath(); c.arc(S.X(M.gx(x)) + (dx || 0), S.Y(M.gy(y)) + (dy || 0), r || 2.6, 0, 6.2832); c.fillStyle = col; c.fill(); }
/* frase corta con fondo, en coordenadas del marco */
function peFrase(S, M, t, x, y, dx, dy, col, al){ var c = S.ctx, w, px, py, l; c.font = '600 11px "Source Sans 3", system-ui, sans-serif'; c.textBaseline = 'middle'; c.textAlign = al || 'left'; w = c.measureText(t).width; px = S.X(M.gx(x)) + (dx || 0); py = S.Y(M.gy(y)) + (dy || 0); l = al === 'right' ? px - w : (al === 'center' ? px - w/2 : px); c.globalAlpha = 0.9; c.fillStyle = S.C.bg || '#fff'; c.fillRect(l - 2, py - 7, w + 4, 14); c.globalAlpha = 1; c.fillStyle = col; c.fillText(t, px, py); }
/* marca con su número: en el borde de abajo (eje x), o en el borde izquierdo (eje y) si iz vale 1 */
function peMarca(S, M, x, y, t, col, iz){ var c = S.ctx, px = S.X(M.gx(x)), py = S.Y(M.gy(y)); c.strokeStyle = col; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); if (!iz){ c.moveTo(px, py); c.lineTo(px, py + 4); c.stroke(); if (t) lmNum(S, M, t, x, y, 0, 11, col); } else { c.moveTo(px, py); c.lineTo(px - 4, py); c.stroke(); if (t) lmNum(S, M, t, x, y, -7, 0, col, 'right'); } }
/* etiqueta TeX con fondo (tapa las líneas que le pasan por detrás) */
function peEtq(S, T, M, id, x, y, ax, dx, dy, h){ var c = S.ctx, w = S.labW(id), px = S.X(M.gx(x)) + (dx || 0), py = S.Y(M.gy(y)) + (dy || 0), l = px + (ax == null ? -50 : ax)/100*w; h = h || 9; if (w){ c.globalAlpha = 0.9; c.fillStyle = S.C.bg || '#fff'; c.fillRect(l - 3, py - h, w + 6, 2*h); c.globalAlpha = 1; } lmEtq(T, M, id, x, y, ax, dx, dy); }

/* «prop-eps»: la definición, por pasos, con f(x) = x/2 + 1 (x ≠ 2) en a = 2 y L = 2. Se elige ε (banda verde horizontal), se busca δ = 2ε (banda azul vertical), se prueba un lugar, se achica ε y δ responde */
OA.scene('prop-eps', (function(){
  var N = 6, Q = '\\\\&\\qquad ';
  function f(x){ return x/2 + 1; }
  /* lugar, límite, las tres tolerancias y la distancia que responde a cada una (el doble), y los dos lugares de prueba */
  var A = 2, L = 2, EPS = [0.5, 0.25, 0.1], DEL = [1, 0.5, 0.2], XP = [2.8, 1.6];
  /* marco cuadrado, misma escala en los dos ejes: 0 ≤ x ≤ 4 y 0 ≤ y ≤ 4; sus bordes de abajo y de la izquierda son los ejes */
  var M = lmMarco(-0.6, 1, 5.5, 5.5, 0, 4, 0, 4);
  var PZ = [['Q', '\\text{¿qué pide la definición?}', '¿qué pide la definición?', 'pt'], ['F', '\\Longrightarrow\\ \\text{cada }\\varepsilon\\text{, su }\\delta', '⟹ cada ε, su δ', 'diff'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''],
    ['CF', 'y=\\tfrac{x}{2}+1', 'y = x/2 + 1', 'c-tan'], ['LA', 'a=2', 'a = 2', ''], ['LL', 'L=2', 'L = 2', ''], ['P0', '(2,\\ 2)', '(2, 2)', 'c-tan'],
    ['TU', 'L+\\varepsilon', 'L + ε', 'c-alt'], ['TD', 'L-\\varepsilon', 'L − ε', 'c-alt'], ['E1', '\\varepsilon=0{,}5', 'ε = 0,5', 'c-alt'], ['E2', '\\varepsilon=0{,}25', 'ε = 0,25', 'c-alt'],
    ['AI', 'a-\\delta', 'a − δ', 'c-sec'], ['AD', 'a+\\delta', 'a + δ', 'c-sec'], ['D1', '\\delta=1', 'δ = 1', 'c-sec'], ['D2', '\\delta=0{,}5', 'δ = 0,5', 'c-sec'],
    ['P1', '(2{,}8,\\ 2{,}4)', '(2,8, 2,4)', 'diff'], ['P2', '(1{,}6,\\ 1{,}8)', '(1,6, 1,8)', 'diff'],
    ['E3', '\\varepsilon=0{,}1', 'ε = 0,1', 'c-alt'], ['D3', '\\delta=0{,}2', 'δ = 0,2', 'c-sec'], ['GEN', '\\text{regla: }\\delta=2\\,\\varepsilon', 'regla: δ = 2ε', 'diff'],
    ['R1', 'f(x)=\\tfrac{x}{2}+1,\\ x\\ne 2;\\ \\ a=2;\\ \\ L=2', 'f(x) = x/2 + 1, x ≠ 2; a = 2; L = 2', ''],
    ['R2', '\\text{se elige }\\varepsilon=0{,}5:\\ \\ 1{,}5\\lt y\\lt 2{,}5', 'se elige ε = 0,5: 1,5 < y < 2,5', 'c-alt'],
    ['R3', '\\text{se busca }\\delta:\\ \\ \\delta=1;\\ \\ 1\\lt x\\lt 3,\\ x\\ne 2', 'se busca δ: δ = 1; 1 < x < 3, x ≠ 2', 'c-sec'],
    ['R4', 'f(2{,}8)=2{,}4;\\ \\ |2{,}4-2|=0{,}4\\lt 0{,}5', 'f(2,8) = 2,4; |2,4 − 2| = 0,4 < 0,5', 'diff'],
    ['R5', '\\varepsilon=0{,}25:\\ \\ \\delta=0{,}5;\\ \\ f(1{,}6)=1{,}8', 'ε = 0,25: δ = 0,5; f(1,6) = 1,8', ''],
    ['R6', '0\\lt |x-2|\\lt 2\\,\\varepsilon\\ \\Rightarrow\\ |f(x)-2|\\lt \\varepsilon', '0 < |x − 2| < 2ε ⟹ |f(x) − 2| < ε', 'diff']];
  var TXT = [['La recta es la gráfica de la función. Círculo', 'abierto (hueco) sobre el 2: ahí no hay valor.'],
    ['Se elige una tolerancia, épsilon: 0,5. Banda', 'verde: las alturas entre 1,5 y 2,5.'],
    ['Se busca una distancia, delta: sirve 1. Banda', 'azul: los lugares entre 1 y 3, salvo el 2.'],
    ['Prueba: el lugar 2,8 está en la banda azul.', 'Su altura, 2,4, cae dentro de la banda verde.'],
    ['Épsilon más chico, 0,25: la altura 2,4 queda', 'fuera. Delta responde: 0,5. Prueba con 1,6.'],
    ['Con cualquier épsilon, delta es su doble.', 'Todo épsilon tiene su delta: el límite es 2.']];
  return {
    world:{x0:-1.3, x1:5.5, y0:-6.2, y1:8.4}, aspect:14.6/6.8,
    aria:'Arriba, una franja dice qué muestra: la definición exacta de límite; a cada épsilon, un delta. Animación en seis pasos sobre la gráfica de f de x igual a x medios más 1, con x distinto de 2, en un marco de 0 a 4 en los dos ejes. Uno: la recta, con un círculo abierto (hueco) en el punto de coordenadas 2 y 2, y punteadas hacia a igual a 2 en el eje x y hacia L igual a 2 en el eje y. Dos: se elige épsilon igual a 0,5: una banda verde horizontal entre las alturas 1,5 y 2,5, con una cota que mide épsilon. Tres: se busca delta: una banda azul vertical entre los lugares 1 y 3, con una cota que mide delta igual a 1; sobre el eje x, un trazo azul grueso con un círculo abierto en 2. Cuatro: un punto naranja en el lugar 2,8 sube hasta la gráfica, al punto de coordenadas 2,8 y 2,4, y va hasta el eje y: la altura 2,4 cae dentro de la banda verde. Cinco: épsilon se achica a 0,25, banda verde entre 1,75 y 2,25; delta responde con 0,5, banda azul entre 1,5 y 2,5; se prueba el lugar 1,6, de altura 1,8. Seis: una tercera pareja de bandas más finas, épsilon 0,1 (alturas entre 1,9 y 2,1) y delta 0,2 (lugares entre 1,8 y 2,2), cada una con su cota, y la regla: delta igual a 2 épsilon; arriba, junto a la pregunta «¿qué pide la definición?», la respuesta: cada épsilon, su delta. Bajo la figura, un registro numerado guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw tan"></i> gráfica de \\(f\\), con círculo abierto en \\((2, 2)\\)</span><span><i class="sw alt"></i> tolerancia \\(\\varepsilon\\): banda de alturas</span><span><i class="sw sec"></i> distancia \\(\\delta\\): banda de lugares</span><span><i class="sw rise"></i> lugares de prueba y sus alturas</span>',
    anim:{run:42000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), a, b, mu = C.muted || '#6b6b6b', F = '"Source Sans 3", system-ui, sans-serif';
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function cl(z){ return Math.max(0, Math.min(1, z)); }
      /* banda verde de la tolerancia e (horizontal): crece de izquierda a derecha, con sus bordes segmentados */
      function verde(e, al){ if (al <= 0) return; var xb = M.x0 + (M.x1 - M.x0)*al; peRect(S, M, M.x0, L - e, xb, L + e, C.alt, 0.13); lmSeg(S, M, M.x0, L - e, xb, L - e, C.alt, 1, [4, 3]); lmSeg(S, M, M.x0, L + e, xb, L + e, C.alt, 1, [4, 3]); }
      /* banda azul de la distancia d (vertical): crece de abajo hacia arriba, con sus bordes segmentados */
      function azul(d, al){ if (al <= 0) return; var yb = M.y0 + (M.y1 - M.y0)*al; peRect(S, M, A - d, M.y0, A + d, yb, C.sec, 0.11); lmSeg(S, M, A - d, M.y0, A - d, yb, C.sec, 1, [4, 3]); lmSeg(S, M, A + d, M.y0, A + d, yb, C.sec, 1, [4, 3]); }
      /* lugares permitidos: trazo azul grueso sobre el eje x, de a − d a a + d, sin a ni los extremos (círculos abiertos) */
      function lugares(d, al){ if (al <= 0) return; c.strokeStyle = C.sec; c.lineWidth = 3.2; c.setLineDash([]); c.beginPath(); c.moveTo(X(M.gx(A - d*al)), Y(M.gy(0)) - 2); c.lineTo(X(M.gx(A + d*al)), Y(M.gy(0)) - 2); c.stroke(); if (al >= 1){ peHueco(S, M, A - d, 0, 0, -2, C.sec); peHueco(S, M, A + d, 0, 0, -2, C.sec); } }
      /* lugar de prueba x: sube punteado hasta la gráfica y va, punteado, hasta el eje y */
      function prueba(x, al){ if (al <= 0) return; var y = f(x), b1 = cl(al*2), b2 = cl(al*2 - 1); lmSeg(S, M, x, 0, x, y*b1, C.rise, 1.2, [2, 3]); if (b2 > 0) lmSeg(S, M, x, y, x - (x - M.x0)*b2, y, C.rise, 1.2, [2, 3]); pePto(S, M, x, 0, 0, -2, C.rise, 3); if (b2 > 0) lmPunto(S, M, x, y, C.rise, false, 3.2); if (b2 >= 1) pePto(S, M, M.x0, y, 2, 0, C.rise, 3); }
      dtQue(S, 'la definición exacta de límite:', 'a cada épsilon (verde), un delta (azul).');
      /* bandas, al fondo: pasos 2 y 3; paso 5 (más angostas) y paso 6 (más angostas aún) */
      verde(EPS[0], ap(2)); azul(DEL[0], ap(3));
      a = ap(5); verde(EPS[1], cl(a*2.5)); azul(DEL[1], cl(a*2.5 - 1));
      a = ap(6); verde(EPS[2], cl(a*2.5)); azul(DEL[2], cl(a*2.5 - 1));
      /* marco con marcas y números: el borde de abajo es el eje x y el de la izquierda, el eje y */
      c.setLineDash([]); c.strokeStyle = mu; c.lineWidth = 1; c.strokeRect(X(M.gx(M.x0)), Y(M.gy(M.y1)), X(M.gx(M.x1)) - X(M.gx(M.x0)), Y(M.gy(M.y0)) - Y(M.gy(M.y1)));
      [0, 1, 2, 3, 4].forEach(function(x){ peMarca(S, M, x, 0, '' + x, x === 2 ? C.ink : ((x === 1 || x === 3) && ap(3) > 0.6 ? C.sec : mu)); });
      [1, 2, 3, 4].forEach(function(y){ peMarca(S, M, 0, y, '' + y, y === 2 ? C.ink : mu, 1); });
      lmEtq(T, M, 'EX', M.x1, 0, 0, 7, 0); lmEtq(T, M, 'EY', 0, M.y1, -100, -7, 16);
      /* paso 1: la recta y las punteadas desde el círculo abierto hacia a = 2 y hacia L = 2 */
      a = ap(1);
      lmCurva(S, M, f, M.x0, M.x0 + (M.x1 - M.x0)*cl(a*2), C.tan, 2);
      if (a > 0.5){ b = cl(a*2 - 1); lmSeg(S, M, A, L, A, L - L*b, mu, 1); lmSeg(S, M, A, L, A - A*b, L, mu, 1); }
      /* paso 2: números de los bordes de la banda verde y cota de ε (de L − ε a L) */
      a = ap(2);
      if (a > 0.6){ peMarca(S, M, 0, L - EPS[0], lmT(L - EPS[0], 2), C.alt, 1); peMarca(S, M, 0, L + EPS[0], lmT(L + EPS[0], 2), C.alt, 1); peCota(S, M, 3.9, L - EPS[0], 3.9, L, C.alt); }
      /* paso 3: lugares permitidos sobre el eje x y cota de δ (de a a a + δ) */
      a = ap(3); lugares(DEL[0], cl(a*1.6));
      if (a > 0.6) peCota(S, M, A, 0.2, A + DEL[0], 0.2, C.sec);
      /* paso 4: el lugar de prueba 2,8 */
      prueba(XP[0], ap(4));
      /* paso 5: números de las bandas nuevas, sus cotas y el lugar de prueba 1,6 */
      a = ap(5);
      if (a > 0.4){ peMarca(S, M, 0, L - EPS[1], lmT(L - EPS[1], 2), C.alt, 1); peMarca(S, M, 0, L + EPS[1], lmT(L + EPS[1], 2), C.alt, 1); peCota(S, M, 2.92, L, 2.92, L + EPS[1], C.alt); }
      if (a > 0.6){ peMarca(S, M, A - DEL[1], 0, lmT(A - DEL[1], 2), C.sec); peMarca(S, M, A + DEL[1], 0, lmT(A + DEL[1], 2), C.sec); peCota(S, M, A, 0.65, A + DEL[1], 0.65, C.sec); }
      prueba(XP[1], cl(a*2.2 - 1.2));
      /* paso 6: la tercera pareja, con los números de sus bordes (los de las alturas, en el borde derecho, y los de los lugares, en el borde de arriba: ahí hay sitio) y sus cotas */
      a = ap(6);
      if (a > 0.4){ [L - EPS[2], L + EPS[2]].forEach(function(y){ c.strokeStyle = C.alt; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(X(M.gx(M.x1)), Y(M.gy(y))); c.lineTo(X(M.gx(M.x1)) + 4, Y(M.gy(y))); c.stroke(); lmNum(S, M, lmT(y, 2), M.x1, y, 6, 0, C.alt, 'left'); }); peCota(S, M, 0.75, L, 0.75, L + EPS[2], C.alt); }
      if (a > 0.6){ [A - DEL[2], A + DEL[2]].forEach(function(x){ c.strokeStyle = C.sec; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(X(M.gx(x)), Y(M.gy(M.y1))); c.lineTo(X(M.gx(x)), Y(M.gy(M.y1)) - 4); c.stroke(); lmNum(S, M, lmT(x, 2), x, M.y1, 0, -10, C.sec); }); peCota(S, M, A, 1.1, A + DEL[2], 1.1, C.sec); }
      /* el círculo abierto de la gráfica, encima de todo, y el del lugar a sobre el eje x */
      if (ap(1) > 0.5) lmPunto(S, M, A, L, C.tan, true, 3.6);
      if (ap(3) >= 0.62) peHueco(S, M, A, 0, 0, -2, C.sec);
      /* rótulos (con fondo, para que ninguna línea los cruce) */
      a = ap(1);
      if (a > 0.9){ lmEtq(T, M, 'CF', 3.95, 3.38, -100); lmEtq(T, M, 'LA', A, 0, -50, 0, 26); peEtq(S, T, M, 'LL', 0, L, 0, 6, 0); peEtq(S, T, M, 'P0', A, L, -100, -7, -12, 8); peFrase(S, M, 'círculo abierto', A, L, 8, 12, C.tan); peFrase(S, M, '(hueco)', A, L, 8, 25, C.tan); }
      a = ap(2);
      if (a > 0.6){ lmEtq(T, M, 'TU', 0.3, L + EPS[0], 0, 0, -10); peEtq(S, T, M, 'TD', 0.3, L - EPS[0], 0, 0, -9, 7); peEtq(S, T, M, 'E1', 3.85, L - EPS[0], -100, 0, 11); }
      a = ap(3);
      if (a > 0.6){ lmEtq(T, M, 'AI', A - DEL[0], 0, -50, 0, 26); lmEtq(T, M, 'AD', A + DEL[0], 0, -50, 0, 26); peEtq(S, T, M, 'D1', A + 0.75, 0.2, -50, 0, -11); }
      if (ap(4) > 0.9) peEtq(S, T, M, 'P1', XP[0] - 0.05, f(XP[0]), -100, 0, -17);
      a = ap(5);
      if (a > 0.4) peEtq(S, T, M, 'E2', 3.04, L + EPS[1]/2, 0, 0, 0, 8);
      if (a > 0.6) peEtq(S, T, M, 'D2', A + DEL[1]/2, 0.65, -50, 0, -11);
      if (a > 0.95) peEtq(S, T, M, 'P2', XP[1] + 0.06, f(XP[1]), 0, 0, 27, 8);
      a = ap(6);
      if (a > 0.4) peEtq(S, T, M, 'E3', 0.75, L + EPS[2], -50, 0, -11, 8);
      if (a > 0.6) peEtq(S, T, M, 'D3', A + DEL[2], 1.1, 0, 6, 0);
      if (a > 0.8){ peFrase(S, M, 'tercera pareja de bandas, más fina', 0.08, 3.8, 0, 0, C.ink); peEtq(S, T, M, 'GEN', 0.08, 3.48, 0); }
      /* pregunta arriba; al final, a su lado, la respuesta */
      T.L('Q', -1.2, 7.05, 0); if (k >= 6 && ap(6) > 0.6) T.L('F', 5.2, 7.05, -100);
      lmTxt(S, TXT[k - 1][0], -1.2, -0.05); lmTxt(S, TXT[k - 1][1], -1.2, -0.05 - 21/(X(1) - X(0)));
      c.font = '600 11px ' + F; c.fillStyle = mu; c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillText('paso ' + k + ' de ' + N, X(5.2), Y(-1.6) - 26);
      T.fin();
      oaReg(S, k, N, -1.2, -1.6, [0, 34, 68, 102, 136, 170]);
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '\\text{datos: }f(x)=\\tfrac{x}{2}+1\\text{ si }x\\ne 2' + Q + '\\text{lugar: }a=2\\text{ (ahí }f\\text{ no está definida)}' + Q + '\\text{candidato a límite: }L=2' + Q + '\\text{hay que revisar la definición:}' + Q + '\\text{para todo }\\varepsilon\\gt 0\\text{ existe }\\delta\\gt 0\\text{ tal que}' + Q + '0\\lt |x-2|\\lt \\delta\\ \\Rightarrow\\ |f(x)-2|\\lt \\varepsilon',
      '\\text{se elige una tolerancia: }\\varepsilon=0{,}5' + Q + '\\text{banda verde, alturas entre}' + Q + 'L-\\varepsilon=2-0{,}5=1{,}5' + Q + 'L+\\varepsilon=2+0{,}5=2{,}5' + Q + '\\text{se quiere }|f(x)-2|\\lt 0{,}5',
      '\\text{distancia de }f(x)\\text{ a }2\\text{, línea por línea:}' + Q + '|f(x)-2|=\\left|\\tfrac{x}{2}+1-2\\right|' + Q + '=\\left|\\tfrac{x}{2}-1\\right|\\quad\\text{porque }1-2=-1' + Q + '=\\left|\\tfrac{x}{2}-\\tfrac{2}{2}\\right|\\quad\\text{porque }1=\\tfrac{2}{2}' + Q + '=\\left|\\tfrac{x-2}{2}\\right|\\quad\\text{resta de fracciones}' + Q + '=\\tfrac{|x-2|}{2}\\quad\\text{el divisor es positivo}' + Q + '\\text{se quiere }\\tfrac{|x-2|}{2}\\lt 0{,}5' + Q + '\\text{se multiplican los dos lados por }2:' + Q + '|x-2|\\lt 1\\quad\\text{porque }0{,}5\\cdot 2=1' + Q + '\\text{sirve }\\delta=1:' + Q + '0\\lt |x-2|\\lt 1\\ \\Rightarrow\\ |f(x)-2|\\lt 0{,}5' + Q + '\\text{banda azul, lugares entre}' + Q + 'a-\\delta=2-1=1' + Q + 'a+\\delta=2+1=3',
      '\\text{prueba con el lugar }2{,}8\\text{ (no es }2\\text{):}' + Q + '|2{,}8-2|=0{,}8\\text{, menor que }1' + Q + 'f(2{,}8)=\\tfrac{2{,}8}{2}+1=1{,}4+1=2{,}4' + Q + '|2{,}4-2|=0{,}4\\text{, menor que }0{,}5' + Q + '\\text{la altura cae dentro de la banda verde}',
      '\\text{otra tolerancia, más chica: }\\varepsilon=0{,}25' + Q + 'L-\\varepsilon=2-0{,}25=1{,}75' + Q + 'L+\\varepsilon=2+0{,}25=2{,}25' + Q + '\\text{el lugar }2{,}8\\text{ ya no sirve:}' + Q + '0{,}4\\text{ no es menor que }0{,}25' + Q + '\\text{se quiere }\\tfrac{|x-2|}{2}\\lt 0{,}25' + Q + '|x-2|\\lt 0{,}5\\quad\\text{porque }0{,}25\\cdot 2=0{,}5' + Q + '\\text{sirve }\\delta=0{,}5:' + Q + '0\\lt |x-2|\\lt 0{,}5\\ \\Rightarrow\\ |f(x)-2|\\lt 0{,}25' + Q + 'a-\\delta=2-0{,}5=1{,}5' + Q + 'a+\\delta=2+0{,}5=2{,}5' + Q + '\\text{prueba con el lugar }1{,}6:' + Q + '|1{,}6-2|=|-0{,}4|=0{,}4\\text{, menor que }0{,}5' + Q + 'f(1{,}6)=\\tfrac{1{,}6}{2}+1=0{,}8+1=1{,}8' + Q + '|1{,}8-2|=|-0{,}2|=0{,}2\\text{, menor que }0{,}25',
      '\\text{con cualquier }\\varepsilon\\gt 0\\text{ se elige }\\delta=2\\,\\varepsilon' + Q + '\\text{ejemplo: }\\varepsilon=0{,}1\\text{ da }\\delta=2\\cdot 0{,}1=0{,}2' + Q + 'L-\\varepsilon=2-0{,}1=1{,}9;\\ \\ L+\\varepsilon=2+0{,}1=2{,}1' + Q + 'a-\\delta=2-0{,}2=1{,}8;\\ \\ a+\\delta=2+0{,}2=2{,}2' + Q + '\\text{si }0\\lt |x-2|\\lt 2\\,\\varepsilon:' + Q + '|f(x)-2|=\\tfrac{|x-2|}{2}\\lt \\tfrac{2\\,\\varepsilon}{2}=\\varepsilon' + Q + '\\text{todo }\\varepsilon\\text{ tiene su }\\delta\\text{. Eso significa:}' + Q + '\\lim_{x\\to 2}f(x)=2' + Q + '\\text{(un }\\delta\\text{ más chico también sirve)}']; return dtPasos(R.slice(0, k)); }
  };
})());

/* «prop-eps-vivo»: número ↔ figura. El deslizador mueve ε entre 0,1 y 0,7 (de 0,05 en 0,05; cuando corre sola, de centésima en centésima: la figura se dibuja SIEMPRE con el mismo valor que muestran los números); cambian la banda verde, la banda azul (δ = 2ε) y la cuenta. Todo se calcula en centésimas enteras (I = 100·ε), para que cada línea calce */
function peI(v){ var e = v == null || v.eps == null ? 0.5 : +v.eps; return Math.max(10, Math.min(70, v != null && v.q != null ? Math.round(e*100) : Math.round(e*20)*5)); }
OA.scene('prop-eps-vivo', (function(){
  var Q = '\\\\&\\qquad ', A = 2, L = 2, i, PZ;
  function f(x){ return x/2 + 1; }
  var M = lmMarco(-0.6, 1, 5.5, 5.5, 0, 4, 0, 4);
  PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['CF', 'y=\\tfrac{x}{2}+1', 'y = x/2 + 1', 'c-tan'], ['LA', 'a=2', 'a = 2', ''], ['LL', 'L=2', 'L = 2', ''],
    ['TU', 'L+\\varepsilon', 'L + ε', 'c-alt'], ['TD', 'L-\\varepsilon', 'L − ε', 'c-alt'], ['AI', 'a-\\delta', 'a − δ', 'c-sec'], ['AD', 'a+\\delta', 'a + δ', 'c-sec']];
  /* una etiqueta por posición del deslizador: ε, δ y las coordenadas del punto de prueba (lugar 2 + ε, altura 2 + ε/2) */
  for (i = 10; i <= 70; i++){
    PZ.push(['TE' + i, '\\varepsilon=' + lmN(i/100, 2), 'ε = ' + lmT(i/100, 2), 'c-alt']);
    PZ.push(['TG' + i, '\\delta=' + lmN(2*i/100, 2), 'δ = ' + lmT(2*i/100, 2), 'c-sec']);
    PZ.push(['PV' + i, '(' + lmN((200 + i)/100, 2) + ',\\ ' + lmN((2000 + 5*i)/1000, 3) + ')', '(' + lmT((200 + i)/100, 2) + ', ' + lmT((2000 + 5*i)/1000, 3) + ')', 'diff']); }
  return {
    world:{x0:-1.3, x1:5.3, y0:-2.2, y1:7.9}, aspect:10.1/6.6,
    aria:'Arriba, una franja dice qué muestra: al mover épsilon cambian las dos bandas y la cuenta. Gráfica de f de x igual a x medios más 1, con un círculo abierto (hueco) en el punto de coordenadas 2 y 2, en un marco de 0 a 4 en los dos ejes. Un deslizador mueve épsilon entre 0,1 y 0,7. La banda verde horizontal va de la altura 2 menos épsilon a 2 más épsilon; la banda azul vertical va del lugar 2 menos delta al lugar 2 más delta, con delta igual al doble de épsilon. El trozo de la recta que está sobre la banda azul se dibuja en naranjo: entra y sale por las esquinas del rectángulo donde se cruzan las dos bandas, sin salirse de la banda verde. Un punto naranja de prueba, en el lugar 2 más épsilon, muestra su altura. Bajo el dibujo se desarrolla la cuenta, paso a paso.',
    labels:PZ,
    sliders:[{id:'eps', tex:'\\varepsilon', min:0.1, max:0.7, step:0.05, value:0.5}],
    legend:'<span><i class="sw tan"></i> gráfica de \\(f\\)</span><span><i class="sw alt"></i> tolerancia \\(\\varepsilon\\)</span><span><i class="sw sec"></i> distancia \\(\\delta=2\\,\\varepsilon\\)</span><span><i class="sw rise"></i> trozo de gráfica sobre la banda azul y punto de prueba</span>',
    anim:{run:30000, hold:3000, still:1, apply:function(p, v){ v.q = p;
      v.eps = p < 0.12 ? 0.5 : (p < 0.3 ? 0.5 + 0.2*dtSuave((p - 0.12)/0.18) : (p < 0.42 ? 0.7 : (p < 0.82 ? 0.7 - 0.6*dtSuave((p - 0.42)/0.4) : 0.1))); }},
    onInput:function(v){ v.q = null; },
    draw:function(S, v){
      var C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), I = peI(v), mu = C.muted || '#6b6b6b', dy = 21/(X(1) - X(0)), w,
        e = I/100, d = 2*e, xt = A + e, n = lmT;
      dtQue(S, 'al mover épsilon cambian las', 'dos bandas y la cuenta; delta es su doble.');
      /* bandas */
      peRect(S, M, 0, L - e, 4, L + e, C.alt, 0.14); lmSeg(S, M, 0, L - e, 4, L - e, C.alt, 1, [4, 3]); lmSeg(S, M, 0, L + e, 4, L + e, C.alt, 1, [4, 3]);
      peRect(S, M, A - d, 0, A + d, 4, C.sec, 0.12); lmSeg(S, M, A - d, 0, A - d, 4, C.sec, 1, [4, 3]); lmSeg(S, M, A + d, 0, A + d, 4, C.sec, 1, [4, 3]);
      /* marco, marcas y números (los enteros que quedarían encima de un número de banda no se escriben) */
      c.setLineDash([]); c.strokeStyle = mu; c.lineWidth = 1; c.strokeRect(X(M.gx(0)), Y(M.gy(4)), X(M.gx(4)) - X(M.gx(0)), Y(M.gy(0)) - Y(M.gy(4)));
      [0, 1, 2, 3, 4].forEach(function(x){ peMarca(S, M, x, 0, x === 2 || (Math.abs(x - (A - d)) > 0.3 && Math.abs(x - (A + d)) > 0.3) ? '' + x : '', x === 2 ? C.ink : mu); });
      [1, 3, 4].forEach(function(y){ peMarca(S, M, 0, y, Math.abs(y - (L - e)) > 0.2 && Math.abs(y - (L + e)) > 0.2 ? '' + y : '', mu, 1); });
      /* números de los bordes de las bandas: junto a su marca; si las bandas son muy angostas, se separan lo justo para no encimarse */
      peMarca(S, M, 0, L - e, '', C.alt, 1); peMarca(S, M, 0, L + e, '', C.alt, 1); peMarca(S, M, A - d, 0, '', C.sec); peMarca(S, M, A + d, 0, '', C.sec);
      c.font = '600 10.5px "Source Sans 3", system-ui, sans-serif'; c.textBaseline = 'middle'; c.fillStyle = C.alt; c.textAlign = 'right';
      c.fillText(n((200 + I)/100, 2), X(M.gx(0)) - 7, Math.min(Y(M.gy(L + e)), Y(M.gy(L)) - 7)); c.fillText(n((200 - I)/100, 2), X(M.gx(0)) - 7, Math.max(Y(M.gy(L - e)), Y(M.gy(L)) + 7));
      c.fillStyle = C.sec; w = Y(M.gy(0)) + 11;
      if (X(M.gx(A + d)) - X(M.gx(A)) < 26){ c.textAlign = 'right'; c.fillText(n((200 - 2*I)/100, 2), X(M.gx(A)) - 7, w); c.textAlign = 'left'; c.fillText(n((200 + 2*I)/100, 2), X(M.gx(A)) + 7, w); }
      else { c.textAlign = 'center'; c.fillText(n((200 - 2*I)/100, 2), X(M.gx(A - d)), w); c.fillText(n((200 + 2*I)/100, 2), X(M.gx(A + d)), w); }
      lmEtq(T, M, 'EX', 4, 0, 0, 7, 0); lmEtq(T, M, 'EY', 0, 4, -100, -7, 16);
      /* gráfica, punteadas del círculo abierto, y el trozo naranjo que queda sobre la banda azul */
      lmCurva(S, M, f, 0, 4, C.tan, 2); lmSeg(S, M, A, L, A, 0, mu, 1); lmSeg(S, M, A, L, 0, L, mu, 1);
      lmCurva(S, M, f, A - d, A + d, C.rise, 3.2);
      /* lugares permitidos sobre el eje x, cotas de ε y de δ */
      c.strokeStyle = C.sec; c.lineWidth = 3.2; c.setLineDash([]); c.beginPath(); c.moveTo(X(M.gx(A - d)), Y(M.gy(0)) - 2); c.lineTo(X(M.gx(A + d)), Y(M.gy(0)) - 2); c.stroke();
      peHueco(S, M, A - d, 0, 0, -2, C.sec); peHueco(S, M, A + d, 0, 0, -2, C.sec); peHueco(S, M, A, 0, 0, -2, C.sec);
      peCota(S, M, 3.9, L, 3.9, L + e, C.alt); peCota(S, M, A, 0.3, A + d, 0.3, C.sec);
      /* punto de prueba: lugar 2 + ε, altura 2 + ε/2 */
      lmSeg(S, M, xt, 0, xt, f(xt), C.rise, 1.2, [2, 3]); lmSeg(S, M, xt, f(xt), 0, f(xt), C.rise, 1.2, [2, 3]); pePto(S, M, xt, 0, 0, -2, C.rise, 3); pePto(S, M, 0, f(xt), 2, 0, C.rise, 3);
      /* esquinas del rectángulo (la gráfica no las toca: círculos abiertos), el punto de prueba y el círculo abierto de (2, 2) */
      lmPunto(S, M, A - d, L - e, C.rise, true, 2.8); lmPunto(S, M, A + d, L + e, C.rise, true, 2.8); lmPunto(S, M, xt, f(xt), C.rise, false, 3.2); lmPunto(S, M, A, L, C.tan, true, 3.6);
      /* rótulos */
      lmEtq(T, M, 'CF', 3.95, 3.38, -100); lmEtq(T, M, 'LA', A, 0, -50, 0, 26); peEtq(S, T, M, 'LL', 0, L, 0, 6, 0);
      lmEtq(T, M, 'TU', 0.75, L + e, 0, 0, -10); peEtq(S, T, M, 'TD', 3.97, L - e, -100, 0, 11);
      T.L('AI', M.gx(A - d), M.gy(0), -100, 2, 45); T.L('AD', M.gx(A + d), M.gy(0), 0, -2, 45);
      peEtq(S, T, M, 'TE' + I, 3.84, L + e/2, -100);
      if (d >= 0.9) peEtq(S, T, M, 'TG' + I, A + d/2, 0.3, -50, 0, -11); else peEtq(S, T, M, 'TG' + I, A + d, 0.3, 0, 7, 0);
      lmTxt(S, 'Épsilon ' + n(I/100, 2) + ': alturas entre ' + n((200 - I)/100, 2) + ' y ' + n((200 + I)/100, 2) + '.', -1.2, -0.8, C.alt);
      lmTxt(S, 'Delta ' + n(2*I/100, 2) + ': lugares entre ' + n((200 - 2*I)/100, 2) + ' y ' + n((200 + 2*I)/100, 2) + ', salvo 2.', -1.2, -0.8 - dy, C.sec);
      lmTxt(S, 'punto de prueba, sobre la gráfica:', -1.2, -0.8 - 2*dy, C.rise); c.font = '600 12.5px "Source Sans 3", system-ui, sans-serif'; w = c.measureText('punto de prueba, sobre la gráfica:').width; T.L('PV' + I, -1.2, -0.8 - 2*dy, 0, w + 6, 0);
      T.fin();
    },
    caption:function(v){ var I = peI(v), n = lmT; return 'Con épsilon ' + n(I/100, 2) + ', delta es ' + n(2*I/100, 2) + ': todo lugar entre ' + n((200 - 2*I)/100, 2) + ' y ' + n((200 + 2*I)/100, 2) + ', salvo 2, tiene su altura entre ' + n((200 - I)/100, 2) + ' y ' + n((200 + I)/100, 2) + '.'; },
    readout:function(v){ var I = peI(v), n = lmN, E = n(I/100, 2), D = n(2*I/100, 2), XT = n((200 + I)/100, 2), H = n((1000 + 5*I)/1000, 3), FT = n((2000 + 5*I)/1000, 3), DF = n(5*I/1000, 3);
      return dtPasos([
        '\\text{datos: }f(x)=\\tfrac{x}{2}+1\\text{ si }x\\ne 2' + Q + 'a=2;\\ \\ L=2' + Q + '\\text{tolerancia elegida: }\\varepsilon=' + E,
        '\\text{banda verde, alturas entre}' + Q + 'L-\\varepsilon=2-' + E + '=' + n((200 - I)/100, 2) + Q + 'L+\\varepsilon=2+' + E + '=' + n((200 + I)/100, 2),
        '\\text{distancia que responde: }\\delta=2\\,\\varepsilon' + Q + '\\delta=2\\cdot ' + E + '=' + D + Q + '\\text{banda azul, lugares entre}' + Q + 'a-\\delta=2-' + D + '=' + n((200 - 2*I)/100, 2) + Q + 'a+\\delta=2+' + D + '=' + n((200 + 2*I)/100, 2),
        '\\text{prueba con el lugar }' + XT + '\\text{ (no es }2\\text{):}' + Q + '|' + XT + '-2|=' + E + '\\text{, menor que }' + D + Q + 'f(' + XT + ')=\\tfrac{' + XT + '}{2}+1=' + H + '+1=' + FT + Q + '|' + FT + '-2|=' + DF + '\\text{, menor que }' + E,
        '\\text{por qué sirve con todos los lugares:}' + Q + '|f(x)-2|=\\tfrac{|x-2|}{2}' + Q + '\\text{si }0\\lt |x-2|\\lt ' + D + ':' + Q + '\\tfrac{|x-2|}{2}\\lt \\tfrac{' + D + '}{2}=' + E + Q + '\\text{el trozo naranjo de la gráfica queda}' + Q + '\\text{entero dentro de la banda verde}']); }
  };
})());
