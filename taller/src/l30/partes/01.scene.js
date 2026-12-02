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

/* v006 (Óscar: «no se puede ver absolutamente nada»): en las dos escenas con curva el lienzo lleva SOLO el gráfico, apaisado y a todo el ancho de la columna; la cuenta numerada, el pie y «Qué muestra» van fuera, en HTML. Geometría en píxeles: mundo 100 × 66; el marco deja márgenes fijos para los números de los ejes */
function peG(S, ymax, r3){ var w = S.X(100) - S.X(0), h = S.Y(0) - S.Y(66), big = w >= 600, u = 100/w, iz = big ? 72 : 86, ab = big ? 54 : (r3 ? 64 : 44), ar = big ? 12 : 8, de = big ? 28 : 22;
  return {w:w, big:big, fs:big ? 15 : 13, M:lmMarco(iz*u, ab*u, (w - iz - de)*u, (h - ar - ab)*u, 0, 7, 0, ymax)}; }
/* texto (solo palabras y números) de tamaño fs, en píxeles del lienzo */
function peT(S, t, px, py, col, al, fs, peso, fondo){ var c = S.ctx, w; c.font = (peso || '600') + ' ' + fs + 'px "Source Sans 3", system-ui, sans-serif'; if (fondo){ w = c.measureText(t).width; c.globalAlpha = 0.9; c.fillStyle = S.C.bg || '#fff'; c.fillRect((al === 'left' ? px : (al === 'right' ? px - w : px - w/2)) - 3, py - fs*0.5 - 2, w + 6, fs + 4); c.globalAlpha = 1; } c.fillStyle = col; c.textAlign = al || 'center'; c.textBaseline = 'middle'; c.fillText(t, px, py); }
/* número junto al eje x (fila 1) o junto al eje y, en coordenadas del marco, corrido (dx, dy) píxeles */
function peNX(S, G, t, x, col, al, dx){ peT(S, t, S.X(G.M.gx(x)) + (dx || 0), S.Y(G.M.gy(0)) + G.fs*0.5 + 7, col, al || 'center', G.fs); }
function peNY(S, G, t, y, col, dy){ peT(S, t, S.X(G.M.gx(0)) - 8, S.Y(G.M.gy(y)) + (dy || 0), col, 'right', G.fs); }
/* marca corta sobre un eje */
function peMk(S, M, x, y, col, iz){ var c = S.ctx, px = S.X(M.gx(x)), py = S.Y(M.gy(y)); c.strokeStyle = col; c.lineWidth = 1.4; c.setLineDash([]); c.beginPath(); if (iz){ c.moveTo(px, py); c.lineTo(px - 5, py); } else { c.moveTo(px, py); c.lineTo(px, py + 5); } c.stroke(); }
/* cota gruesa: trazo con un tope en cada extremo */
function peCt(S, M, xa, ya, xb, yb, col){ var c = S.ctx, hx = ya === yb ? 0 : 4, hy = ya === yb ? 4 : 0; lmSeg(S, M, xa, ya, xb, yb, col, 1.8, 0); c.strokeStyle = col; c.lineWidth = 1.8; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(xa)) - hx, S.Y(M.gy(ya)) - hy); c.lineTo(S.X(M.gx(xa)) + hx, S.Y(M.gy(ya)) + hy); c.moveTo(S.X(M.gx(xb)) - hx, S.Y(M.gy(yb)) - hy); c.lineTo(S.X(M.gx(xb)) + hx, S.Y(M.gy(yb)) + hy); c.stroke(); }
/* v007: número en el segundo renglón bajo el eje x, unido a su marca por una línea guía fina (para que no se encime con sus vecinos del primer renglón) */
function peNX2(S, G, t, x, col, dx, al){ var px = S.X(G.M.gx(x)), y0 = S.Y(G.M.gy(0)), y2 = y0 + G.fs*1.5 + 14; dx = dx || 0; lmSegP(S, px, y0 + 6, px + dx, y2 - G.fs*0.5 - 2, col); peT(S, t, px + dx, y2, col, al || 'center', G.fs, null, 1); }
function lmSegP(S, xa, ya, xb, yb, col){ var c = S.ctx; c.setLineDash([]); c.strokeStyle = col; c.lineWidth = 1.2; c.beginPath(); c.moveTo(xa, ya); c.lineTo(xb, yb); c.stroke(); }
/* v008: rótulo TeX en el margen izquierdo, a la izquierda del número t del eje y (fuera del área de trazado) */
function peIzq(S, T, G, id, t, y, dy){ var c = S.ctx; c.font = '600 ' + G.fs + 'px "Source Sans 3", system-ui, sans-serif'; T.L(id, G.M.gx(0), G.M.gy(y), -100, -8 - c.measureText(t).width - 5, dy || 0); }
/* marco del gráfico y nombres de los ejes */
function peMarco(S, G, T){ var c = S.ctx, M = G.M; c.setLineDash([]); c.strokeStyle = S.C.muted || '#6b6b6b'; c.lineWidth = 1.2; c.strokeRect(S.X(M.gx(0)), S.Y(M.gy(M.y1)), S.X(M.gx(M.x1)) - S.X(M.gx(0)), S.Y(M.gy(0)) - S.Y(M.gy(M.y1))); lmEtq(T, M, 'EX', M.x1, 0, 0, 5, 0); lmEtq(T, M, 'EY', 0, M.y1, 0, 7, G.fs*0.75); }

/* «prop-eps»: la definición, por pasos, con f(x) = √x (x ≥ 0, x ≠ 4), a = 4 y L = 2. Se elige ε = 0,5 (banda verde); la curva corta sus bordes en 1,5² = 2,25 y 2,5² = 6,25; las distancias a 4 son 1,75 y 2,25; δ es la menor (banda azul); se prueba un lugar; se achica ε a 0,2 y δ pasa a ser 0,76 */
OA.scene('prop-eps', (function(){
  var N = 7, Q = '\\\\&\\qquad ';
  function f(x){ return Math.sqrt(x); }
  /* lugar, límite; para cada tolerancia: los dos cortes (cuadrados de L − ε y de L + ε) y la distancia elegida (la menor); lugar de prueba (5,29 = 2,3²) */
  var A = 4, L = 2, EPS = [0.5, 0.2], XI = [2.25, 3.24], XS = [6.25, 4.84], DEL = [1.75, 0.76], XP = 5.29;
  var PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''],
    ['CF', 'y=\\sqrt{x}', 'y = √x', 'c-tan'], ['PA', '(a,\\ L)=(4,\\ 2)', '(a, L) = (4, 2)', 'c-tan'], ['LA', 'a', 'a', ''], ['LL', 'L=2', 'L = 2', ''],
    ['TU', 'L+\\varepsilon', 'L + ε', 'c-alt'], ['TD', 'L-\\varepsilon', 'L − ε', 'c-alt'], ['EA', '\\varepsilon', 'ε', 'c-alt'], ['EB', '\\varepsilon', 'ε', 'c-alt'],
    ['K1', '1{,}75', '1,75', 'c-tan'], ['K2', '2{,}25', '2,25', 'c-tan'],
    ['AI', 'a-\\delta', 'a − δ', 'c-sec'], ['AD', 'a+\\delta', 'a + δ', 'c-sec'], ['DA', '\\delta', 'δ', 'c-sec'], ['DB', '\\delta', 'δ', 'c-sec'],
    ['P1', '(5{,}29,\\ 2{,}3)', '(5,29, 2,3)', 'diff'],
    ['E2', '\\varepsilon=0{,}2', 'ε = 0,2', 'c-alt'], ['K3', '\\delta=0{,}76', 'δ = 0,76', 'c-sec'], ['K4', '0{,}84', '0,84', 'c-tan']];
  var TXT = [['La curva es la gráfica de la función. Círculo', 'abierto (hueco) sobre el 4: ese valor no cuenta.'],
    ['Se elige épsilon: 0,5. Banda verde: alturas', 'entre 1,5 y 2,5. Cada cota verde mide épsilon.'],
    ['La curva corta el borde de abajo en el lugar', '2,25 y el borde de arriba en el lugar 6,25.'],
    ['Distancias de esos lugares al 4: 1,75 a la', 'izquierda y 2,25 a la derecha. No son iguales.'],
    ['Delta es la menor, 1,75: banda azul, de 2,25', 'a 5,75. Trozo naranjo y prueba con 5,29.'],
    ['Épsilon más chico, 0,2: la altura 2,3 queda', 'fuera. Nuevos cortes; delta pasa a ser 0,76.'],
    ['Cada épsilon tuvo su delta: la menor de las', 'dos distancias. Eso pide la definición.']];
  return {
    world:{x0:0, x1:100, y0:0, y1:66}, aspect:0.66,
    aria:'Animación en siete pasos sobre la gráfica de f de x igual a raíz cuadrada de x, con x distinto de 4: una curva creciente desde el origen hasta x igual a 7. Uno: la curva, con un círculo abierto (hueco) en el punto de coordenadas a y L, que es 4 y 2, y punteadas hacia a en el eje x y hacia L en el eje y. Dos: se elige épsilon igual a 0,5: banda verde horizontal entre las alturas L menos épsilon, 1,5, y L más épsilon, 2,5, con dos cotas verdes que miden épsilon. Tres: la curva corta el borde de abajo en el lugar 2,25 y el borde de arriba en el lugar 6,25; una punteada baja de cada corte al eje x. Cuatro: dos cotas burdeos miden las distancias de esos lugares a 4: 1,75 a la izquierda y 2,25 a la derecha. Cinco: delta es la menor, 1,75: banda azul vertical entre a menos delta, 2,25, y a más delta, 5,75, con dos cotas azules que miden delta; el trozo de la curva sobre la banda azul, en naranjo, queda dentro de la banda verde y a la derecha no alcanza a tocar el borde de arriba; se prueba el lugar 5,29, de altura 2,3. Seis: épsilon se achica a 0,2: banda verde entre 1,8 y 2,2; la curva corta sus bordes en 3,24 y 4,84; las distancias a 4 son 0,76 y 0,84; delta pasa a ser la menor, 0,76: banda azul entre 3,24 y 4,76. Siete: la conclusión, escrita bajo el dibujo: cada épsilon tuvo su delta. Bajo el dibujo, la cuenta numerada guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw tan"></i> gráfica de \\(f\\), cortes con los bordes y sus distancias a \\(a\\)</span><span><i class="sw alt"></i> tolerancia \\(\\varepsilon\\): banda de alturas</span><span><i class="sw sec"></i> distancia \\(\\delta\\): banda de lugares</span><span><i class="sw rise"></i> trozo de curva sobre la banda azul y lugar de prueba</span>',
    anim:{run:49000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), a, b, mu = C.muted || '#6b6b6b', G = peG(S, 3.1, true), M = G.M, fs = G.fs, hm = fs*0.5 + 2, up = fs*0.5 + 7, sep = fs + 2, ang = G.w < 500, pu, H, ue, xe, d5; /* ang: lienzo angosto (teléfono): L ± ε van en el margen izquierdo y a − δ, a, a + δ en un tercer renglón bajo el eje x; nada se oculta */
      pu = Y(M.gy(0)) - Y(M.gy(1)); H = ang ? [6/pu, 27/pu, 53/pu] : [0.18, 0.62, 1.06]; d5 = ang ? Math.max(0, 2*sep - 0.5*pu) : 0; /* en teléfono, 2,5 y 1,5 se separan lo justo de 2,2 y 1,8 */ ue = ang ? hm + 3 : up; xe = ang ? 0.12 : 0.3; /* v008: alturas de las tres filas de cotas (en teléfono, fijas en píxeles), separación de sus rótulos y lugar de la cota de ε = 0,2 */
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function cl(z){ return Math.max(0, Math.min(1, z)); }
      function verde(e, al){ if (al <= 0) return; var xb = M.x1*al; peRect(S, M, 0, L - e, xb, L + e, C.alt, 0.14); lmSeg(S, M, 0, L - e, xb, L - e, C.alt, 1.6, [6, 4]); lmSeg(S, M, 0, L + e, xb, L + e, C.alt, 1.6, [6, 4]); }
      function azul(d, al){ if (al <= 0) return; var yb = M.y1*al; peRect(S, M, A - d, 0, A + d, yb, C.sec, 0.12); lmSeg(S, M, A - d, 0, A - d, yb, C.sec, 1.6, [6, 4]); lmSeg(S, M, A + d, 0, A + d, yb, C.sec, 1.6, [6, 4]); }
      /* cortes de la curva con los bordes de una banda verde: puntos burdeos y punteadas hasta el eje x */
      function cortes(i, al){ if (al <= 0) return; var e = EPS[i], q = 1 - cl(al*1.5); lmSeg(S, M, XI[i], L - e, XI[i], (L - e)*q, C.tan, 1.5, [3, 4]); if (i){ c.save(); c.lineCap = 'round'; lmSeg(S, M, XS[i], L + e, XS[i], (L + e)*q, C.tan, 2.2, [0.1, 5]); c.restore(); } else lmSeg(S, M, XS[i], L + e, XS[i], (L + e)*q, C.tan, 1.5, [3, 4]); pePto(S, M, XI[i], L - e, 0, 0, C.tan, 4); pePto(S, M, XS[i], L + e, 0, 0, C.tan, 4); if (al > 0.7){ peMk(S, M, XI[i], 0, C.tan); peMk(S, M, XS[i], 0, C.tan); } }
      /* trozo de curva sobre la banda azul de la distancia d: naranjo; sus extremos no entran (anillo sobre el corte izquierdo, círculo abierto a la derecha) */
      function trozo(i, al, w){ if (al <= 0) return; var d = DEL[i]; lmCurva(S, M, f, A - d, A - d + 2*d*al, C.rise, w); if (al >= 1){ lmPunto(S, M, A + d, f(A + d), C.rise, true, 4); c.setLineDash([]); c.strokeStyle = C.rise; c.lineWidth = 1.8; c.beginPath(); c.arc(X(M.gx(A - d)), Y(M.gy(L - EPS[i])), 7.5, 0, 6.2832); c.stroke(); pePto(S, M, A - d, L - EPS[i], 0, 0, C.tan, 4); } }
      /* bandas, al fondo */
      verde(EPS[0], ap(2)); azul(DEL[0], cl(ap(5)*2.5));
      a = ap(6); verde(EPS[1], cl(a*3)); azul(DEL[1], cl(a*3 - 1.6));
      /* marco con marcas y números (en el eje x solo se numeran 0, 1 y 4: entre ellos van los cortes y los bordes de las bandas azules; en el eje y, 1 y 3, y junto a la marca del 2 va «L = 2») */
      peMarco(S, G, T);
      [0, 1, 2, 3, 4, 5, 6, 7].forEach(function(x){ peMk(S, M, x, 0, x === 4 ? C.ink : mu); }); [1, 2, 3].forEach(function(y){ peMk(S, M, 0, y, y === 2 ? C.ink : mu, 1); });
      peNX(S, G, '0', 0, mu); peNX(S, G, '1', 1, mu); peNX(S, G, '4', 4, C.ink); peNY(S, G, '1', 1, mu); peNY(S, G, '3', 3, mu);
      /* paso 1: la curva y las punteadas desde el círculo abierto hacia a y hacia L */
      a = ap(1);
      lmCurva(S, M, f, 0, M.x1*cl(a*2), C.tan, 3);
      if (a > 0.5){ b = cl(a*2 - 1); lmSeg(S, M, A, L, A, L - L*b, mu, 1.3, [4, 4]); lmSeg(S, M, A, L, A - A*b, L, mu, 1.3, [4, 4]); }
      /* paso 2: números de los bordes de la banda verde y las dos cotas de ε */
      a = ap(2);
      if (a > 0.6){ peMk(S, M, 0, L - EPS[0], C.alt, 1); peMk(S, M, 0, L + EPS[0], C.alt, 1); peNY(S, G, lmT(L - EPS[0], 2), L - EPS[0], C.alt, d5); peNY(S, G, lmT(L + EPS[0], 2), L + EPS[0], C.alt, -d5); peCt(S, M, 2, L, 2, L + EPS[0], C.alt); peCt(S, M, 2, L - EPS[0], 2, L, C.alt); }
      /* paso 3: dónde corta la curva cada borde; sus lugares quedan escritos en el eje x */
      a = ap(3); cortes(0, a);
      if (a > 0.7){ peNX(S, G, lmT(XI[0], 2), XI[0], C.tan, 'right', ang ? 4 : 8); peNX(S, G, lmT(XS[0], 2), XS[0], C.tan, 'left', -5); }
      /* paso 4: las dos distancias al lugar a */
      a = ap(4);
      if (a > 0.3){ peCt(S, M, XI[0] + (A - XI[0])*(1 - cl(a*2 - 0.6)), H[1], A, H[1], C.tan); peCt(S, M, A, H[1], A + (XS[0] - A)*cl(a*2 - 0.6), H[1], C.tan); }
      /* paso 5: lugares permitidos sobre el eje x, las dos cotas de δ, el trozo naranjo y el lugar de prueba */
      a = ap(5);
      if (a > 0){ b = cl(a*2.5); c.strokeStyle = C.sec; c.lineWidth = 4; c.setLineDash([]); c.beginPath(); c.moveTo(X(M.gx(A - DEL[0]*b)), Y(M.gy(0)) - 2); c.lineTo(X(M.gx(A + DEL[0]*b)), Y(M.gy(0)) - 2); c.stroke(); }
      if (a > 0.4){ peHueco(S, M, A - DEL[0], 0, 0, -2, C.sec, 4); peHueco(S, M, A + DEL[0], 0, 0, -2, C.sec, 4); peHueco(S, M, A, 0, 0, -2, C.sec, 4); peNX(S, G, lmT(A + DEL[0], 2), A + DEL[0], C.sec, 'right', ang ? 4 : 8); peCt(S, M, A - DEL[0], H[0], A, H[0], C.sec); peCt(S, M, A, H[0], A + DEL[0], H[0], C.sec); }
      trozo(0, cl(a*2.5 - 0.8), 4.4);
      b = cl(a*2.5 - 1.5);
      if (b > 0){ lmSeg(S, M, XP, 0, XP, f(XP)*cl(b*2), C.rise, 1.5, [3, 4]); pePto(S, M, XP, 0, 0, -2, C.rise, 4); if (b > 0.5){ lmSeg(S, M, XP, f(XP), XP*(1 - cl(b*2 - 1)), f(XP), C.rise, 1.5, [3, 4]); lmPunto(S, M, XP, f(XP), C.rise, false, 4.5); } if (b >= 1) pePto(S, M, 0, f(XP), 2, 0, C.rise, 4); }
      /* paso 6: tolerancia más chica; sus números (separados lo justo de «L = 2»), sus cortes, sus dos distancias y el trozo naranjo más corto */
      a = ap(6);
      if (a > 0.3){ peMk(S, M, 0, L - EPS[1], C.alt, 1); peMk(S, M, 0, L + EPS[1], C.alt, 1); b = Math.max(0, sep - (Y(M.gy(L)) - Y(M.gy(L + EPS[1])))); peNY(S, G, lmT(L + EPS[1], 2), L + EPS[1], C.alt, -b); peNY(S, G, lmT(L - EPS[1], 2), L - EPS[1], C.alt, b); peCt(S, M, xe, L, xe, L + EPS[1], C.alt); }
      cortes(1, cl(a*3 - 0.9));
      if (a > 0.55){ peCt(S, M, XI[1], H[2], A, H[2], C.sec); peCt(S, M, A, H[2], XS[1], H[2], C.tan); }
      if (a > 0.75){ peNX(S, G, lmT(A - DEL[1], 2), A - DEL[1], C.sec); if (ang){ peNX2(S, G, lmT(A + DEL[1], 2), A + DEL[1], C.sec, -6, 'right'); peNX2(S, G, lmT(XS[1], 2), XS[1], C.tan, 6, 'left'); } else { peNX(S, G, lmT(XS[1], 2), XS[1], C.tan, 'left', 2); peNX2(S, G, lmT(A + DEL[1], 2), A + DEL[1], C.sec); } /* teléfono: 4,76 y 4,84 bajan un renglón, cada uno con su línea guía, a cada lado */ /* v007: el corte 4,84 lleva su número junto a su marca; el borde azul 4,76 baja un renglón, con línea guía */ peHueco(S, M, A - DEL[1], 0, 0, -2, C.sec, 4); peHueco(S, M, A + DEL[1], 0, 0, -2, C.sec, 4); }
      trozo(1, cl(a*3 - 2), 6.4);
      /* el círculo abierto (hueco) de la gráfica, encima de todo */
      if (ap(1) > 0.5) lmPunto(S, M, A, L, C.tan, true, 5.5);
      /* rótulos (con fondo, para que ninguna línea los cruce) */
      a = ap(1);
      if (a > 0.9){ lmEtq(T, M, 'CF', ang ? 6.9 : 6.95, ang ? 2.88 : 2.96, -100); lmEtq(T, M, 'LA', A, 0, -50, 0, ang ? fs*2.5 + 21 : fs*1.5 + 14); lmEtq(T, M, 'LL', 0, L, -100, -8, 0); if (!ang) peEtq(S, T, M, 'PA', A, L, 0, 10, up + 2, hm); /* teléfono: «(a, L) = (4, 2)» no cabe junto al punto sin tocar la curva; no va (el texto lo dice) */ }
      a = ap(2);
      if (a > 0.6){ if (ang){ peIzq(S, T, G, 'TU', lmT(L + EPS[0], 2), L + EPS[0], -d5); peIzq(S, T, G, 'TD', lmT(L - EPS[0], 2), L - EPS[0], d5); } else { lmEtq(T, M, 'TU', 0.75, L + EPS[0], 0, 0, -up); lmEtq(T, M, 'TD', 0.04, L - EPS[0], 0, 0, up - 2); } peEtq(S, T, M, 'EA', 2, L + 0.37, 0, 8, 0, hm - 1); peEtq(S, T, M, 'EB', 2, L - 0.37, -100, -8, 0, hm - 1); }
      a = ap(4);
      if (a > 0.8){ peEtq(S, T, M, 'K1', (XI[0] + A)/2, H[1], -50, 0, -ue, hm - 1); peEtq(S, T, M, 'K2', (A + XS[0])/2 + (ang ? 0.18 : 0.25), H[1], -50, 0, -ue, hm - 1); }
      a = ap(5);
      if (a > 0.4){ lmEtq(T, M, 'AI', A - DEL[0], 0, -50, 0, ang ? fs*2.5 + 21 : fs*1.5 + 14); lmEtq(T, M, 'AD', A + DEL[0], 0, -50, 0, ang ? fs*2.5 + 21 : fs*1.5 + 14); peEtq(S, T, M, 'DA', A - DEL[0]/2, H[0], -50, 0, -ue, hm - 1); peEtq(S, T, M, 'DB', A + DEL[0]/2 + 0.35, H[0], -50, 0, -ue, hm - 1); }
      if (a >= 1) peEtq(S, T, M, 'P1', 5.35, L + EPS[0], -100, ang ? -12 : 0, -up, hm);
      a = ap(6);
      if (a > 0.3) if (ang) peEtq(S, T, M, 'E2', xe, L + EPS[1], 0, 3, -hm - 2, hm - 1); else peEtq(S, T, M, 'E2', xe, L + EPS[1]/2, 0, 8, 0, hm - 1); /* teléfono: «ε = 0,2» sobre el borde 2,2, junto al tope de su cota (no alcanza a la cota de ε = 0,5) */
      if (a > 0.55){ if (ang){ peEtq(S, T, M, 'K3', (XI[1] + A)/2, H[2], -50, 0, -ue - 2, hm - 1); peEtq(S, T, M, 'K4', XS[1], H[2], 0, 5, -ue, hm - 1); } else { peEtq(S, T, M, 'K3', A, H[2], -100, -6, -ue, hm - 1); peEtq(S, T, M, 'K4', A, H[2], 0, 7, -ue, hm - 1); } /* teléfono: δ = 0,76 centrado en su cota (lejos del anillo del corte 2,25) y 0,84 al final de la suya */ }
      T.fin();
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + ' de ' + N + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '\\text{datos: }f(x)=\\sqrt{x}\\text{ si }x\\ge 0\\text{ y }x\\ne 4' + Q + '\\text{lugar: }a=4' + Q + '\\text{candidato a límite: }L=2\\text{, porque }2\\cdot 2=4' + Q + '\\text{hay que revisar la definición:}' + Q + '\\text{para todo }\\varepsilon\\gt 0\\text{ existe }\\delta\\gt 0\\text{ tal que}' + Q + '0\\lt |x-4|\\lt \\delta\\ \\Rightarrow\\ |f(x)-2|\\lt \\varepsilon' + Q + '\\text{(}\\Rightarrow\\text{ se lee «entonces» o «implica»)}',
      '\\text{se elige una tolerancia: }\\varepsilon=0{,}5' + Q + 'L-\\varepsilon=2-0{,}5=1{,}5' + Q + 'L+\\varepsilon=2+0{,}5=2{,}5' + Q + '\\text{se quiere }1{,}5\\lt \\sqrt{x}\\lt 2{,}5',
      '\\text{¿en qué lugar tiene la curva cada altura?}' + Q + '\\text{altura }1{,}5:\\ x=1{,}5^{2}=1{,}5\\cdot 1{,}5=2{,}25' + Q + '\\text{altura }2{,}5:\\ x=2{,}5^{2}=2{,}5\\cdot 2{,}5=6{,}25' + Q + '\\text{la raíz es creciente (se usa sin demostrar):}' + Q + '\\text{entre esos dos lugares, la altura está}' + Q + '\\text{entre }1{,}5\\text{ y }2{,}5',
      '\\text{distancias de esos lugares al lugar }4:' + Q + '\\text{a la izquierda: }4-2{,}25=1{,}75' + Q + '\\text{a la derecha: }6{,}25-4=2{,}25' + Q + '\\text{no son iguales: la curva no es recta}',
      '\\delta\\text{ no puede pasar de ninguna de las dos}' + Q + '\\text{se elige la menor: }\\delta=1{,}75' + Q + 'a-\\delta=4-1{,}75=2{,}25' + Q + 'a+\\delta=4+1{,}75=5{,}75' + Q + '5{,}75\\text{ es menor que }6{,}25\\text{: a la derecha}' + Q + '\\text{la curva no llega al borde: }\\sqrt{5{,}75}\\approx 2{,}40' + Q + '\\text{prueba con el lugar }5{,}29\\text{ (no es }4\\text{):}' + Q + '|5{,}29-4|=1{,}29\\text{, menor que }1{,}75' + Q + '\\sqrt{5{,}29}=2{,}3\\text{, porque }2{,}3\\cdot 2{,}3=5{,}29' + Q + '|2{,}3-2|=0{,}3\\text{, menor que }0{,}5' + Q + '\\text{con la distancia mayor, }2{,}25\\text{, fallaría:}' + Q + '\\text{entraría el lugar }2:\\ |2-4|=|-2|=2' + Q + '\\sqrt{2}\\approx 1{,}41\\text{, que queda bajo }1{,}5',
      '\\text{otra tolerancia, más chica: }\\varepsilon=0{,}2' + Q + 'L-\\varepsilon=2-0{,}2=1{,}8;\\ \\ L+\\varepsilon=2+0{,}2=2{,}2' + Q + '\\text{el lugar }5{,}29\\text{ ya no sirve:}' + Q + '0{,}3\\text{ no es menor que }0{,}2' + Q + '\\text{cortes: }1{,}8^{2}=1{,}8\\cdot 1{,}8=3{,}24' + Q + '2{,}2^{2}=2{,}2\\cdot 2{,}2=4{,}84' + Q + '\\text{distancias: }4-3{,}24=0{,}76' + Q + '4{,}84-4=0{,}84' + Q + '\\text{la menor: }\\delta=0{,}76' + Q + 'a-\\delta=4-0{,}76=3{,}24' + Q + 'a+\\delta=4+0{,}76=4{,}76' + Q + '4{,}76\\text{ es menor que }4{,}84\\text{: cabe}',
      '\\text{cada tolerancia tuvo su distancia:}' + Q + '\\varepsilon=0{,}5:\\ \\ \\delta=1{,}75' + Q + '\\varepsilon=0{,}2:\\ \\ \\delta=0{,}76' + Q + '\\delta\\text{ fue la menor de las dos distancias}' + Q + '\\text{la definición lo pide para todo }\\varepsilon\\gt 0:' + Q + '0\\lt |x-4|\\lt \\delta\\ \\Rightarrow\\ |\\sqrt{x}-2|\\lt \\varepsilon' + Q + '\\text{aquí se revisaron dos tolerancias:}' + Q + '\\text{es una ilustración, no una demostración}']; return dtPasos(R.slice(0, k)); }
  };
})());

/* «prop-eps-vivo»: número ↔ figura con la misma curva. El deslizador mueve ε entre 0,1 y 0,6 (de 0,05 en 0,05; cuando corre sola, de centésima en centésima). La curva corta los bordes de la banda verde en (2 − ε)² y (2 + ε)²; δ es la menor de las dos distancias a 4 (siempre la izquierda). Todo se calcula con enteros (I = 100·ε; los lugares, en diezmilésimas), para que cada línea sea exacta, y la figura se dibuja SIEMPRE con el mismo valor que muestran los números */
function peI(v){ var e = v == null || v.eps == null ? 0.4 : +v.eps; return Math.max(10, Math.min(60, v != null && v.q != null ? Math.round(e*100) : Math.round(e*20)*5)); }
/* cuenta exacta para I centésimas: cortes, distancias, δ y borde derecho (en diezmilésimas); lugar de prueba 4 + ε y su altura con 2 decimales (r centésimas; ex dice si esa raíz es exacta) */
function peC(I){ var xl = (200 - I)*(200 - I), xr = (200 + I)*(200 + I), dl = 40000 - xl, dr = xr - 40000, r = Math.round(Math.sqrt((400 + I)*100)); return {xl:xl, xr:xr, dl:dl, dr:dr, xd:40000 + dl, r:r, ex:r*r === (400 + I)*100}; }
OA.scene('prop-eps-vivo', (function(){
  var Q = '\\\\&\\qquad ', A = 4, L = 2, i, PZ, k;
  function f(x){ return Math.sqrt(x); }
  PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['CF', 'y=\\sqrt{x}', 'y = √x', 'c-tan'], ['LA', 'a=4', 'a = 4', ''], ['LL', 'L=2', 'L = 2', ''],
    ['TU', 'L+\\varepsilon', 'L + ε', 'c-alt'], ['TD', 'L-\\varepsilon', 'L − ε', 'c-alt'], ['AI', 'a-\\delta', 'a − δ', 'c-sec'], ['AD', 'a+\\delta', 'a + δ', 'c-sec']];
  /* una terna de etiquetas por centésima: ε, δ y las coordenadas del punto de prueba (con «≈» si la raíz no es exacta) */
  for (i = 10; i <= 60; i++){ k = peC(i);
    PZ.push(['TE' + i, '\\varepsilon=' + lmN(i/100, 2), 'ε = ' + lmT(i/100, 2), 'c-alt']);
    PZ.push(['TG' + i, '\\delta=' + lmN(k.dl/10000, 4), 'δ = ' + lmT(k.dl/10000, 4), 'c-sec']);
    PZ.push(['PV' + i, '(' + lmN((400 + i)/100, 2) + ',\\ ' + (k.ex ? '' : '\\approx ') + lmN(k.r/100, 2) + ')', '(' + lmT((400 + i)/100, 2) + ', ' + (k.ex ? '' : '≈ ') + lmT(k.r/100, 2) + ')', 'diff']); }
  return {
    world:{x0:0, x1:100, y0:0, y1:66}, aspect:0.66,
    aria:'Gráfica de f de x igual a raíz cuadrada de x, una curva creciente, con un círculo abierto (hueco) en el punto de coordenadas 4 y 2. Un deslizador mueve épsilon entre 0,1 y 0,6. La banda verde horizontal va de la altura 2 menos épsilon a 2 más épsilon. Dos puntos burdeos marcan dónde la curva corta los bordes de esa banda, con una punteada de cada uno al eje x y una cota que mide su distancia al lugar 4: el de abajo está más cerca del lugar 4 que el de arriba. La banda azul vertical va del lugar 4 menos delta al lugar 4 más delta, y delta es la menor de las dos distancias, la de la izquierda. El trozo de la curva que está sobre la banda azul se dibuja en naranjo: queda entero dentro de la banda verde y a la derecha no alcanza a tocar el borde de arriba. Un punto naranja de prueba, en el lugar 4 más épsilon, muestra su altura. Bajo el dibujo se desarrolla la cuenta, paso a paso.',
    labels:PZ,
    sliders:[{id:'eps', tex:'\\varepsilon', min:0.1, max:0.6, step:0.05, value:0.4}],
    legend:'<span><i class="sw tan"></i> gráfica de \\(f\\) y sus cortes con los bordes de la banda verde</span><span><i class="sw alt"></i> tolerancia \\(\\varepsilon\\)</span><span><i class="sw sec"></i> distancia \\(\\delta\\): la menor</span><span><i class="sw rise"></i> trozo de curva sobre la banda azul y punto de prueba</span>',
    anim:{run:30000, hold:3000, still:1, apply:function(p, v){ v.q = p;
      v.eps = p < 0.12 ? 0.4 : (p < 0.3 ? 0.4 + 0.2*dtSuave((p - 0.12)/0.18) : (p < 0.42 ? 0.6 : (p < 0.82 ? 0.6 - 0.5*dtSuave((p - 0.42)/0.4) : 0.1))); }},
    onInput:function(v){ v.q = null; },
    draw:function(S, v){
      var C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), I = peI(v), K = peC(I), mu = C.muted || '#6b6b6b', n = lmT, G = peG(S, 3.1), M = G.M, fs = G.fs, hm = fs*0.5 + 2, up = fs*0.5 + 7, sep = fs + 2, w, b,
        e = I/100, lo = L - e, hi = L + e, xl = K.xl/10000, xr = K.xr/10000, d = K.dl/10000, xd = K.xd/10000, xt = A + e, yt = f(xt), yd = f(xd), ang = G.w < 500, bn = 0; /* ang: lienzo angosto (teléfono): L ± ε van en el margen izquierdo, a la izquierda de sus números; nada se oculta */
      /* bandas: alturas entre L − ε y L + ε (verde) y lugares entre a − δ y a + δ (azul) */
      peRect(S, M, 0, lo, 7, hi, C.alt, 0.14); lmSeg(S, M, 0, lo, 7, lo, C.alt, 1.6, [6, 4]); lmSeg(S, M, 0, hi, 7, hi, C.alt, 1.6, [6, 4]);
      peRect(S, M, xl, 0, xd, M.y1, C.sec, 0.12); lmSeg(S, M, xl, 0, xl, M.y1, C.sec, 1.6, [6, 4]); lmSeg(S, M, xd, 0, xd, M.y1, C.sec, 1.6, [6, 4]);
      /* marco, marcas y números (en el eje x solo se numeran 0, 1 y 4: entre ellos van los bordes de la banda azul; los números de las bandas angostas se separan lo justo para no encimarse) */
      peMarco(S, G, T);
      [0, 1, 2, 3, 4, 5, 6, 7].forEach(function(x){ peMk(S, M, x, 0, x === 4 ? C.ink : mu); }); [1, 2, 3].forEach(function(y){ peMk(S, M, 0, y, y === 2 ? C.ink : mu, 1); });
      peNX(S, G, '0', 0, mu); peNX(S, G, '1', 1, mu); peNX(S, G, '4', 4, C.ink); peNY(S, G, '1', 1, mu); peNY(S, G, '3', 3, mu);
      peMk(S, M, 0, lo, C.alt, 1); peMk(S, M, 0, hi, C.alt, 1); peMk(S, M, xl, 0, C.sec); peMk(S, M, xd, 0, C.sec); peMk(S, M, xr, 0, C.tan);
      b = Math.max(0, sep - (Y(M.gy(L)) - Y(M.gy(hi)))); bn = b; peNY(S, G, n(hi, 2), hi, C.alt, -b); peNY(S, G, n(lo, 2), lo, C.alt, b);
      w = fs*1.9; /* ancho aproximado de medio número de 4 decimales */
      if (X(M.gx(xd)) - X(M.gx(A)) < w + 12){ peNX(S, G, n(xl, 4), A, C.sec, 'right', -13); peNX(S, G, n(xd, 4), A, C.sec, 'left', 13); } else { peNX(S, G, n(xl, 4), xl, C.sec); peNX(S, G, n(xd, 4), xd, C.sec); }
      /* curva, punteadas del círculo abierto, el corte de arriba con su punteada al eje x y su número (dentro del marco, junto al eje), y el trozo naranjo sobre la banda azul */
      lmCurva(S, M, f, 0, 7, C.tan, 3); lmSeg(S, M, A, L, A, 0, mu, 1.3, [4, 4]); lmSeg(S, M, A, L, 0, L, mu, 1.3, [4, 4]);
      lmSeg(S, M, xr, hi, xr, 0, C.tan, 1.5, [3, 4]);
      lmCurva(S, M, f, xl, xd, C.rise, 4.4);
      /* lugares permitidos sobre el eje x; cota de ε; cotas de las dos distancias a 4 (la de la izquierda es δ) */
      c.strokeStyle = C.sec; c.lineWidth = 4; c.setLineDash([]); c.beginPath(); c.moveTo(X(M.gx(xl)), Y(M.gy(0)) - 2); c.lineTo(X(M.gx(xd)), Y(M.gy(0)) - 2); c.stroke();
      peHueco(S, M, xl, 0, 0, -2, C.sec, 4); peHueco(S, M, xd, 0, 0, -2, C.sec, 4); peHueco(S, M, A, 0, 0, -2, C.sec, 4);
      peCt(S, M, 1, L, 1, hi, C.alt); peCt(S, M, xl, 0.62, A, 0.62, C.sec); peCt(S, M, A, 0.62, xr, 0.62, C.tan);
      /* punto de prueba: lugar 4 + ε */
      lmSeg(S, M, xt, 0, xt, yt, C.rise, 1.5, [3, 4]); lmSeg(S, M, xt, yt, 0, yt, C.rise, 1.5, [3, 4]); pePto(S, M, xt, 0, 0, -2, C.rise, 4); pePto(S, M, 0, yt, 2, 0, C.rise, 4);
      /* números del corte de arriba (junto al eje x, dentro del marco: a la derecha de su punteada, o a la izquierda si no cabe) y de su distancia a 4 */
      c.font = '600 ' + fs + 'px "Source Sans 3", system-ui, sans-serif'; if (X(M.gx(xr)) + 7 + c.measureText(n(xr, 4)).width > X(M.gx(M.x1)) - 4) peT(S, n(xr, 4), X(M.gx(xr)) - 7, Y(M.gy(0)) - fs*0.5 - 9, C.tan, 'right', fs, null, 1); else peT(S, n(xr, 4), X(M.gx(xr)) + 7, Y(M.gy(0)) - fs*0.5 - 9, C.tan, 'left', fs, null, 1);
      peT(S, n(K.dr/10000, 4), X(M.gx(A)) + 8, Y(M.gy(0.62)) - up, C.tan, 'left', fs, null, 1);
      /* cortes (burdeo), extremos del trozo naranjo (no entran: anillo a la izquierda, círculo abierto a la derecha), punto de prueba y círculo abierto de (4, 2) */
      pePto(S, M, xr, hi, 0, 0, C.tan, 4); pePto(S, M, xl, lo, 0, 0, C.tan, 4); c.setLineDash([]); c.strokeStyle = C.rise; c.lineWidth = 1.8; c.beginPath(); c.arc(X(M.gx(xl)), Y(M.gy(lo)), 7.5, 0, 6.2832); c.stroke();
      lmPunto(S, M, xd, yd, C.rise, true, 4); lmPunto(S, M, xt, yt, C.rise, false, 4.5); lmPunto(S, M, A, L, C.tan, true, 5.5);
      /* rótulos */
      lmEtq(T, M, 'CF', ang ? 6.9 : 6.95, ang ? 2.88 : 2.96, -100); lmEtq(T, M, 'LL', 0, L, -100, -14, 0); /* v008: «L = 2» a 14 px del eje: a 6 px o más del punto naranjo del eje y */
      if (ang){ peIzq(S, T, G, 'TU', n(hi, 2), hi, -bn); peIzq(S, T, G, 'TD', n(lo, 2), lo, bn); } else { lmEtq(T, M, 'TU', hi > 2.45 ? 0.75 : 0.04, hi, 0, 0, -up); lmEtq(T, M, 'TD', 0.04, lo, 0, 0, Y(M.gy(lo)) - Y(M.gy(L)) >= fs + 12 ? -up + 1 : up - 2); } /* «L − ε»: dentro de la banda si cabe; si la banda es angosta, bajo su borde (ahí la curva queda lejos) */
      b = fs*1.5 + 14; T.L('LA', M.gx(A), M.gy(0), -50, 0, b); w = S.labW('LA')/2 + 10;
      { T.L('AI', M.gx(xl), M.gy(0), -100, Math.min(S.labW('AI')/2, X(M.gx(A)) - w - X(M.gx(xl))), b); T.L('AD', M.gx(xd), M.gy(0), 0, Math.max(-S.labW('AD')/2, X(M.gx(A)) + w - X(M.gx(xd))), b); }
      if (ang && Y(M.gy(lo)) - Y(M.gy(hi)) < 2*hm + 8){ lmSegP(S, X(M.gx(1)), Y(M.gy(hi)) - 1, X(M.gx(1)), Y(M.gy(hi)) - 4, C.alt); peEtq(S, T, M, 'TE' + I, 1, hi, -50, 0, -hm - 6, hm); } else peEtq(S, T, M, 'TE' + I, 1, L + e/2, 0, 9, 0, hm); /* banda fina en teléfono: ε sobre la banda, sobre su cota */
      peEtq(S, T, M, 'TG' + I, A, 0.62, -100, -8, -up, hm - 1);
      peEtq(S, T, M, 'PV' + I, xt, L, 0, Math.min(10, X(M.gx(M.x1)) - 5 - S.labW('PV' + I) - X(M.gx(xt))), ang ? Math.max(up + 2, Y(M.gy(lo)) - Y(M.gy(L)) + hm + 4) : up + 2, hm); /* en teléfono, bajo la banda verde si es fina */ /* si no cabe a la derecha del punto, se corre lo justo hacia la izquierda */
      T.fin();
    },
    caption:function(v){ var I = peI(v), K = peC(I), n = lmT; return 'Con épsilon ' + n(I/100, 2) + ', las distancias son ' + n(K.dl/10000, 4) + ' a la izquierda y ' + n(K.dr/10000, 4) + ' a la derecha; delta es la menor, ' + n(K.dl/10000, 4) + ': todo lugar entre ' + n(K.xl/10000, 4) + ' y ' + n(K.xd/10000, 4) + ', salvo 4, tiene su altura entre ' + n((200 - I)/100, 2) + ' y ' + n((200 + I)/100, 2) + '.'; },
    readout:function(v){ var I = peI(v), K = peC(I), n = lmN, E = n(I/100, 2), LO = n((200 - I)/100, 2), HI = n((200 + I)/100, 2), XL = n(K.xl/10000, 4), XR = n(K.xr/10000, 4), DL = n(K.dl/10000, 4), DR = n(K.dr/10000, 4), XD = n(K.xd/10000, 4), XT = n((400 + I)/100, 2), HT = n(K.r/100, 2);
      return dtPasos([
        '\\text{datos: }f(x)=\\sqrt{x}\\text{ si }x\\ge 0\\text{ y }x\\ne 4' + Q + 'a=4;\\ \\ L=2' + Q + '\\text{tolerancia elegida: }\\varepsilon=' + E,
        '\\text{banda verde, alturas entre}' + Q + 'L-\\varepsilon=2-' + E + '=' + LO + Q + 'L+\\varepsilon=2+' + E + '=' + HI,
        '\\text{lugares donde la curva corta cada borde:}' + Q + '\\text{abajo: }' + LO + '^{2}=' + LO + '\\cdot ' + LO + '=' + XL + Q + '\\text{arriba: }' + HI + '^{2}=' + HI + '\\cdot ' + HI + '=' + XR,
        '\\text{distancias de esos lugares al lugar }4:' + Q + '\\text{a la izquierda: }4-' + XL + '=' + DL + Q + '\\text{a la derecha: }' + XR + '-4=' + DR + Q + DL + '\\text{ es menor que }' + DR,
        '\\text{se elige la menor: }\\delta=' + DL + Q + '\\text{banda azul, lugares entre}' + Q + 'a-\\delta=4-' + DL + '=' + XL + Q + 'a+\\delta=4+' + DL + '=' + XD + Q + XD + '\\text{ es menor que }' + XR + '\\text{:}' + Q + '\\text{a la derecha la curva no llega al borde}',
        '\\text{prueba con el lugar }' + XT + '\\text{ (no es }4\\text{):}' + Q + '|' + XT + '-4|=' + E + '\\text{, menor que }' + DL + Q + '\\text{altura: }\\sqrt{' + XT + '}' + (K.ex ? '=' : '\\approx ') + HT + Q + '\\text{como }' + XL + '\\lt ' + XT + '\\lt ' + XR + '\\text{,}' + Q + '\\text{y la raíz es creciente (avisado):}' + Q + LO + '\\lt \\sqrt{' + XT + '}\\lt ' + HI]); }
  };
})());
