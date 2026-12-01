/* L30 H10 · límites indefinidos por sustitución directa: f(x) = (x + 1)/(x − 2) en el lugar 2. Al reemplazar, el numerador da 3 y el denominador da 0: la división queda indefinida. Cerca de 2 los valores superan cualquier tope (a la derecha suben, a la izquierda bajan) y no hay límite. Tres escenas: la idea por pasos (ind-idea), el tope K y su banda (ind-tope) y x que se mueve hacia el 2 (ind-vivo, número ↔ figura) */
function inF(x){ return (x + 1)/(x - 2); }
/* vista ampliada 1,5 ≤ x ≤ 2,5: eje x con una marca por décima y, a la izquierda, una escala de alturas (el eje y de verdad, x = 0, queda fuera de la vista). Los números del eje x van sobre el eje a la izquierda de 2 y bajo el eje a la derecha: así no los cruza la curva. o = {dy: paso de la escala de alturas, xn: décimas que se numeran} */
function inEjes(S, M, o){ o = o || {}; var c = S.ctx, C = S.C, i, y, dy = o.dy || 10, X0 = S.X(M.gx(M.x0)), X1 = S.X(M.gx(M.x1)), Y0 = S.Y(M.gy(M.y0)), Y1 = S.Y(M.gy(M.y1)), oy = S.Y(M.gy(0));
  c.setLineDash([]); c.strokeStyle = C.ink; c.lineWidth = 1; c.beginPath(); c.moveTo(X0, oy); c.lineTo(X1, oy); c.moveTo(X0, Y0); c.lineTo(X0, Y1); c.stroke();
  c.fillStyle = C.ink; c.beginPath(); c.moveTo(X1 + 5, oy); c.lineTo(X1 - 2, oy - 3); c.lineTo(X1 - 2, oy + 3); c.closePath(); c.fill(); c.beginPath(); c.moveTo(X0, Y1 - 5); c.lineTo(X0 - 3, Y1 + 2); c.lineTo(X0 + 3, Y1 + 2); c.closePath(); c.fill();
  for (i = 16; i <= 24; i++){ c.strokeStyle = C.ink; c.beginPath(); c.moveTo(S.X(M.gx(i/10)), oy - 3); c.lineTo(S.X(M.gx(i/10)), oy + 3); c.stroke(); if (i !== 20 && (!o.xn || o.xn.indexOf(i) >= 0)) lmNum(S, M, lmT(i/10, 1), i/10, 0, 0, i < 20 ? -10 : 11); }
  for (y = Math.ceil(M.y0/dy + 1e-9)*dy; y <= M.y1 - dy*0.2; y += dy){ c.strokeStyle = C.ink; c.beginPath(); c.moveTo(X0 - 3, S.Y(M.gy(y))); c.lineTo(X0 + 3, S.Y(M.gy(y))); c.stroke(); lmNum(S, M, lmT(y, 0), M.x0, y, -6, 0, null, 'right'); } }
/* banda sobre el eje x (los lugares entre xa y xb), con extremos abiertos opcionales */
function inBanda(S, M, xa, xb, col, ea, eb){ var c = S.ctx, y = S.Y(M.gy(0)); if (xb - xa < 1e-9) return; c.setLineDash([]); c.globalAlpha = 0.4; c.strokeStyle = col; c.lineWidth = 6; c.beginPath(); c.moveTo(S.X(M.gx(xa)), y); c.lineTo(S.X(M.gx(xb)), y); c.stroke(); c.globalAlpha = 1; if (ea) lmPunto(S, M, xa, 0, col, true, 2.6); if (eb) lmPunto(S, M, xb, 0, col, true, 2.6); }
/* las dos partes de la gráfica dentro del marco: cada una llega justo hasta el borde (alturas ±ym); pa y pb dicen cuánto se ha dibujado de cada una (0 a 1) */
function inGraf(S, M, ym, col, w, pa, pb){ var xr = 2 + 3/(ym - 1), xl = 2 - 3/(ym + 1); pa = pa == null ? 1 : pa; pb = pb == null ? 1 : pb;
  if (pa > 0) lmCurva(S, M, inF, M.x0, M.x0 + (xl - M.x0)*pa, col, w); if (pb > 0) lmCurva(S, M, inF, xr + (M.x1 - xr)*(1 - pb), M.x1, col, w); }
/* cota horizontal entre xa y xb, a la altura y: línea fina con una punta de flecha en cada extremo y dos líneas auxiliares cortas */
function inCota(S, M, xa, xb, y, col){ var c = S.ctx, X0 = S.X(M.gx(xa)), X1 = S.X(M.gx(xb)), Y = S.Y(M.gy(y)), h = Math.min(4.5, (X1 - X0)/3); if (X1 - X0 < 3) return; c.setLineDash([]); c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 1; c.beginPath(); c.moveTo(X0, Y); c.lineTo(X1, Y); c.moveTo(X0, Y - 5); c.lineTo(X0, Y + 5); c.moveTo(X1, Y - 5); c.lineTo(X1, Y + 5); c.stroke(); c.beginPath(); c.moveTo(X0, Y); c.lineTo(X0 + h, Y - h*0.55); c.lineTo(X0 + h, Y + h*0.55); c.closePath(); c.fill(); c.beginPath(); c.moveTo(X1, Y); c.lineTo(X1 - h, Y - h*0.55); c.lineTo(X1 - h, Y + h*0.55); c.closePath(); c.fill(); }
/* número del eje x con un fondo claro (se dibuja al final, para que las líneas de la figura no lo crucen) */
function inNumF(S, M, t, x, dx, dy){ var c = S.ctx, px = S.X(M.gx(x)) + dx, py = S.Y(M.gy(0)) + dy, w; c.font = '600 10.5px "Source Sans 3", system-ui, sans-serif'; w = c.measureText(t).width; c.globalAlpha = 0.88; c.fillStyle = S.C.bg || '#fff'; c.fillRect(px - w/2 - 1.5, py - 6, w + 3, 12); c.globalAlpha = 1; lmNum(S, M, t, x, 0, dx, dy); }
/* nota bajo el marco: una frase y, a continuación, su expresión como rótulo TeX */
function inNota(S, T, t, id, y, col){ var w = prNota(S, t, -1.2, y, col); T.L(id, -1.2, y, 0, w + 6, 0); }

OA.scene('ind-idea', (function(){
  var N = 7, Q = '\\\\&\\quad ', A = 2, YM = 35;
  /* un solo marco: vista ampliada 1,5 ≤ x ≤ 2,5 y alturas entre −35 y 35 */
  var M = lmMarco(-0.6, 2.3, 5.2, 4.5, 1.5, 2.5, -YM, YM);
  var PZ = [['Q', '\\text{¿}\\lim_{x\\to 2}\\dfrac{x+1}{x-2}\\text{?}', '¿lím x→2 (x + 1)/(x − 2)?', 'pt'], ['F', '\\Longrightarrow\\ \\text{no existe}', '⟹ no existe', 'c-tan'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['XA', 'x=2', 'x = 2', ''], ['CF', 'y=\\dfrac{x+1}{x-2}', 'y = (x + 1)/(x − 2)', ''],
    ['N1', '2+1=3', '2 + 1 = 3', 'diff'], ['N2', '2-2=0', '2 − 2 = 0', 'diff'], ['N3', '\\dfrac{3}{0}\\text{: indefinido}', '3/0: indefinido', 'diff'],
    ['PD1', '(2{,}2;\\ 16)', '(2,2; 16)', 'c-alt'], ['PD2', '(2{,}1;\\ 31)', '(2,1; 31)', 'c-alt'],
    ['PI1', '(1{,}8;\\ {-14})', '(1,8; −14)', 'c-sec'], ['PI2', '(1{,}9;\\ {-29})', '(1,9; −29)', 'c-sec'],
    ['BL', '1{,}85', '1,85', 'c-tan'], ['BR', '2{,}15', '2,15', 'c-tan'], ['T10', '\\text{tope }10', 'tope 10', 'c-tan'], ['TM10', '-10', '−10', 'c-tan'],
    ['N4', '0\\lt |x-2|\\lt 0{,}15\\ \\Rightarrow\\ |f(x)|\\gt 10', '0 < |x − 2| < 0,15 ⇒ |f(x)| > 10', 'c-tan'],
    ['N5', '\\lim_{x\\to 2^{+}}f(x)=+\\infty', 'lím x→2⁺ f(x) = +∞', 'c-alt'], ['N6', '\\lim_{x\\to 2^{-}}f(x)=-\\infty', 'lím x→2⁻ f(x) = −∞', 'c-sec'],
    ['N7', '\\text{no hay límite en }2', 'no hay límite en 2', 'c-tan'],
    ['R1', 'f(x)=\\dfrac{x+1}{x-2};\\ \\ \\text{lugar: }2', 'f(x) = (x + 1)/(x − 2); lugar: 2', ''],
    ['R2', '2+1=3;\\ \\ 2-2=0;\\ \\ \\dfrac{3}{0}\\text{ indefinido}', '2 + 1 = 3; 2 − 2 = 0; 3/0 indefinido', 'diff'],
    ['R3', 'f(2{,}2)=16;\\ \\ f(2{,}1)=31:\\ \\text{sube}', 'f(2,2) = 16; f(2,1) = 31: sube', 'c-alt'],
    ['R4', 'f(1{,}8)=-14;\\ \\ f(1{,}9)=-29:\\ \\text{baja}', 'f(1,8) = −14; f(1,9) = −29: baja', 'c-sec'],
    ['R5', '0\\lt |x-2|\\lt 0{,}15\\ \\Rightarrow\\ |f(x)|\\gt 10', '0 < |x − 2| < 0,15 ⇒ |f(x)| > 10', 'c-tan'],
    ['R6', '\\lim_{x\\to 2^{+}}f(x)=+\\infty;\\ \\ \\lim_{x\\to 2^{-}}f(x)=-\\infty', 'lím x→2⁺ f(x) = +∞; lím x→2⁻ f(x) = −∞', ''],
    ['R7', '\\text{ningún número sirve: no hay límite en }2', 'ningún número sirve: no hay límite en 2', 'c-tan']];
  var TXT = [['La gráfica tiene dos partes. Sobre el 2', 'no hay gráfica: ahí va la recta punteada.'],
    ['Al reemplazar por 2, el numerador da 3', 'y el denominador da 0: no se puede dividir.'],
    ['A la derecha del 2, mientras más cerca,', 'más alta la gráfica: sube sin tope.'],
    ['A la izquierda del 2, mientras más cerca,', 'más abajo la gráfica: baja sin tope.'],
    ['Se elige un tope, el 10. Dentro de la banda', 'burdeo, la gráfica pasa más allá del tope.'],
    ['Por la derecha se escribe más infinito;', 'por la izquierda, menos infinito.'],
    ['Los valores no se acercan a ningún número:', 'el límite en 2 no existe.']];
  return {
    world:{x0:-1.3, x1:5.3, y0:-8.0, y1:8.8}, aspect:16.8/6.6,
    aria:'Arriba, una franja dice qué muestra: numerador 3 y denominador 0 en el 2; los valores no tienen tope y no hay límite. Animación en siete pasos con una gráfica en vista ampliada, para x entre 1,5 y 2,5 y alturas entre menos 35 y 35. Uno: la gráfica de f de x igual a x más 1, partido por x menos 2, tiene dos partes separadas por la recta vertical punteada x igual a 2; sobre esa recta no hay gráfica. Dos: bajo el dibujo se reemplaza x por 2: el numerador da 2 más 1, igual a 3; el denominador da 2 menos 2, igual a 0; queda 3 partido por 0, indefinido; un anillo naranjo marca el lugar 2 sobre el eje x. Tres: a la derecha de 2 aparecen los puntos 2,2 coma 16 y 2,1 coma 31, con una flecha verde hacia arriba: sube sin tope. Cuatro: a la izquierda aparecen los puntos 1,8 coma menos 14 y 1,9 coma menos 29, con una flecha azul hacia abajo: baja sin tope. Cinco: dos horizontales punteadas burdeo marcan las alturas 10 y menos 10, y una banda burdeo sobre el eje x marca los lugares entre 1,85 y 2,15: ahí el valor absoluto de f de x es mayor que 10. Seis: queda escrito que el límite por la derecha es más infinito y por la izquierda menos infinito. Siete: ningún número sirve, no hay límite en 2, y junto a la pregunta de arriba queda la respuesta: no existe. Bajo la figura, un registro numerado guarda lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw rise"></i> la sustitución directa en \\(2\\)</span><span><i class="sw alt"></i> a la derecha de \\(2\\)</span><span><i class="sw sec"></i> a la izquierda de \\(2\\)</span><span><i class="sw tan"></i> el tope, su banda y la conclusión</span>',
    anim:{run:56000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = dtEtq(S, PZ), a, b, mu = C.muted || '#6b6b6b';
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function frase(t, x, y, dx, dy, col, al){ prFr(S, M, t, x, y, dx, dy, col, al); }
      dtQue(S, 'numerador 3 y denominador 0 en el 2:', 'los valores no tienen tope y no hay límite.');
      /* marco: eje x, escala de alturas y la vertical punteada x = 2, donde el denominador vale 0 */
      inEjes(S, M); lmSeg(S, M, A, -YM, A, YM, mu, 1, [2, 4]);
      lmEtq(T, M, 'EX', 2.5, 0, 0, 9, 0); lmEtq(T, M, 'EY', 1.5, YM, -50, 0, -13);
      lmNum(S, M, '2', A, 0, -7, -10); lmNum(S, M, '0', 1.5, 0, -6, 0, null, 'right');
      /* paso 5 (va debajo de la curva): el tope 10, con sus dos horizontales, y la banda de los lugares a menos de 0,15 de 2 */
      a = ap(5);
      if (a > 0){ lmSeg(S, M, 1.5, 10, 1.5 + Math.min(1, a*1.6), 10, C.tan, 1, [4, 3]); lmSeg(S, M, 1.5, -10, 1.5 + Math.min(1, a*1.6), -10, C.tan, 1, [4, 3]); }
      if (a > 0.3){ b = Math.min(1, (a - 0.3)/0.5); inBanda(S, M, A - 0.15*b, A + 0.15*b, C.tan, b >= 1, b >= 1); }
      if (a > 0.6){ lmEtq(T, M, 'T10', 1.5, 10, 0, 6, -9); lmEtq(T, M, 'TM10', 2.5, -10, -100, -3, 9); }
      if (a > 0.85){ lmEtq(T, M, 'BL', A - 0.15, 0, -100, -2, 12); lmEtq(T, M, 'BR', A + 0.15, 0, 0, 2, -12); inNota(S, T, 'con el tope 10:', 'N4', 0.15, C.tan); }
      /* paso 1: las dos partes de la gráfica, con su fórmula, y el rótulo de la vertical */
      a = Math.min(1, ap(1)*1.6); inGraf(S, M, YM, C.ink, 2, a, a);
      if (ap(1) > 0.6){ lmEtq(T, M, 'CF', 1.56, 27, 0); lmEtq(T, M, 'XA', A, YM, -100, -6, 10); frase('sobre el 2', A, 21, -6, 0, mu, 'right'); frase('no hay gráfica', A, 16.5, -6, 0, mu, 'right'); }   /* en dos líneas cortas: en un teléfono, una sola línea llegaba hasta la escala de alturas */
      /* paso 2: la sustitución directa: numerador 3, denominador 0, cociente indefinido; el anillo marca el lugar 2 */
      a = ap(2);
      if (a > 0.15) inNota(S, T, 'numerador en 2:', 'N1', 1.8, C.rise);
      if (a > 0.4) inNota(S, T, 'denominador en 2:', 'N2', 1.35, C.rise);
      if (a > 0.7){ inNota(S, T, 'sustitución directa:', 'N3', 0.75, C.rise); prAnillo(S, M, A, 0, C.rise, 6); }
      /* paso 3: a la derecha de 2, más cerca es más alto */
      a = ap(3);
      if (a > 0.1){ lmPunto(S, M, 2.2, 16, C.alt, false, 3.2); lmEtq(T, M, 'PD1', 2.2, 16, 0, 8, -9); }
      if (a > 0.45){ lmPunto(S, M, 2.1, 31, C.alt, false, 3.2); lmEtq(T, M, 'PD2', 2.1, 31, 0, 8, 0); }
      if (a > 0.6){ lmFlecha(S, M, 2.47, 20, 2.47, 20 + 13*Math.min(1, (a - 0.6)/0.4), C.alt, 1.5); frase('sube sin tope', 2.44, 25, 0, 0, C.alt, 'right'); }
      /* paso 4: a la izquierda de 2, más cerca es más abajo */
      a = ap(4);
      if (a > 0.1){ lmPunto(S, M, 1.8, -14, C.sec, false, 3.2); lmEtq(T, M, 'PI1', 1.8, -14, -100, -8, 8); }
      if (a > 0.45){ lmPunto(S, M, 1.9, -29, C.sec, false, 3.2); lmEtq(T, M, 'PI2', 1.9, -29, -100, -8, 6); }
      if (a > 0.6){ lmFlecha(S, M, 1.54, -21, 1.54, -21 - 12*Math.min(1, (a - 0.6)/0.4), C.sec, 1.5); frase('baja sin tope', 1.57, -24.5, 0, 0, C.sec); }
      /* paso 6: cómo se escribe el comportamiento de cada lado */
      a = ap(6);
      if (a > 0.2) inNota(S, T, 'por la derecha:', 'N5', -0.4, C.alt);
      if (a > 0.6) inNota(S, T, 'por la izquierda:', 'N6', -0.95, C.sec);
      /* paso 7: la conclusión; la respuesta queda junto a la pregunta */
      a = ap(7);
      if (a > 0.3) inNota(S, T, 'ningún número sirve:', 'N7', -1.45, C.tan);
      T.L('Q', -1.2, 7.42, 0); if (k >= 7 && a > 0.5) T.L('F', 5.2, 7.42, -100);
      prPie(S, k, N, TXT, -2.05, -3.6);
      T.fin();
      oaReg(S, k, N, -1.2, -3.6, [0, 34, 68, 102, 136, 170, 204]);
    },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      'f(x)=\\dfrac{x+1}{x-2}' + Q + '\\text{numerador: }x+1' + Q + '\\text{denominador: }x-2' + Q + '\\text{lugar: }2' + Q + '\\text{pregunta: ¿hay límite en }2\\text{?}',
      '\\text{sustitución directa:}' + Q + '\\text{se reemplaza }x\\text{ por }2' + Q + '\\text{numerador: }2+1=3' + Q + '\\text{denominador: }2-2=0' + Q + '\\text{queda }\\dfrac{3}{0}\\text{: no es ningún número,}' + Q + '\\text{porque todo número por }0\\text{ da }0' + Q + 'f(2)\\text{ no existe:}' + Q + '\\text{la sustitución queda indefinida}',
      '\\text{a la derecha de }2\\text{, en }2{,}2:' + Q + '\\text{numerador: }2{,}2+1=3{,}2' + Q + '\\text{denominador: }2{,}2-2=0{,}2' + Q + 'f(2{,}2)=\\dfrac{3{,}2}{0{,}2}=16' + Q + '\\text{más cerca, en }2{,}1:' + Q + '\\text{numerador: }2{,}1+1=3{,}1' + Q + '\\text{denominador: }2{,}1-2=0{,}1' + Q + 'f(2{,}1)=\\dfrac{3{,}1}{0{,}1}=31' + Q + '\\text{más cerca de }2\\text{, más alto: sube}',
      '\\text{a la izquierda de }2\\text{, en }1{,}8:' + Q + '\\text{numerador: }1{,}8+1=2{,}8' + Q + '\\text{denominador: }1{,}8-2=-0{,}2' + Q + 'f(1{,}8)=\\dfrac{2{,}8}{-0{,}2}=-14' + Q + '\\text{más cerca, en }1{,}9:' + Q + '\\text{numerador: }1{,}9+1=2{,}9' + Q + '\\text{denominador: }1{,}9-2=-0{,}1' + Q + 'f(1{,}9)=\\dfrac{2{,}9}{-0{,}1}=-29' + Q + '\\text{más cerca de }2\\text{, más abajo: baja}',
      '\\text{se elige un tope: }K=10' + Q + '\\text{distancia: sale de la demostración}' + Q + '\\text{(recuadro de más abajo): }\\dfrac{b}{2\\cdot K}' + Q + 'b=3\\text{: el número al que}' + Q + '\\text{va el numerador (}2+1=3\\text{)}' + Q + '\\text{se reemplaza: }\\dfrac{3}{2\\cdot 10}' + Q + '\\text{producto: }2\\cdot 10=20' + Q + '\\text{división: }\\dfrac{3}{20}=0{,}15' + Q + '\\text{banda: }0\\lt |x-2|\\lt 0{,}15' + Q + '\\text{desde }2-0{,}15=1{,}85' + Q + '\\text{hasta }2+0{,}15=2{,}15' + Q + '\\text{dentro de la banda: }|f(x)|\\gt 10' + Q + '\\text{prueba en }2{,}1:\\ 2{,}1-2=0{,}1' + Q + '0{,}1\\lt 0{,}15\\text{: dentro de la banda}' + Q + 'f(2{,}1)=31\\text{ y }31\\gt 10' + Q + '\\text{prueba en }1{,}9:\\ 2-1{,}9=0{,}1' + Q + '0{,}1\\lt 0{,}15\\text{: dentro de la banda}' + Q + 'f(1{,}9)=-29\\text{; }|{-29}|=29' + Q + '29\\gt 10',
      '\\text{a la derecha de }2:' + Q + '\\text{denominador }x-2\\gt 0\\text{, positivo}' + Q + '\\text{numerador cerca de }3\\text{, positivo}' + Q + '\\text{positivo entre positivo: }f(x)\\gt 0' + Q + '\\text{sube sobre todo tope }K:' + Q + '\\lim_{x\\to 2^{+}}f(x)=+\\infty' + Q + '\\text{a la izquierda de }2\\text{, cerca de }2:' + Q + '\\text{denominador }x-2\\lt 0\\text{, negativo}' + Q + '\\text{numerador cerca de }3\\text{, positivo}' + Q + '\\text{positivo entre negativo: }f(x)\\lt 0' + Q + '\\text{baja bajo }{-K}\\text{, el opuesto}' + Q + '\\text{de todo tope }K:' + Q + '\\lim_{x\\to 2^{-}}f(x)=-\\infty',
      '{+\\infty}\\text{ y }{-\\infty}\\text{ no son números:}' + Q + '\\text{dicen cómo se comportan los valores}' + Q + '\\text{los valores no se acercan}' + Q + '\\text{a ningún número}' + Q + '\\text{respuesta: no hay límite en }2' + Q + '\\text{la señal: numerador }3\\ne 0' + Q + '\\text{sobre denominador }0']; return dtPasos(R.slice(0, k)); }
  };
})());

/* la demostración, en una figura: para cada tope K hay una banda de lugares alrededor de 2 (a menos de δ = 3/(2K)) donde |f(x)| > K */
OA.scene('ind-tope', (function(){
  var Q = '\\\\&\\quad ', A = 2, YM = 80, KS = [10, 15, 20, 25, 30], i, o;
  /* vista ampliada 1,5 ≤ x ≤ 2,5 y alturas entre −80 y 80 */
  var M = lmMarco(-0.6, 1.25, 5.2, 5.2, 1.5, 2.5, -YM, YM);
  /* todo en milésimas enteras: δ = 1500/K; los lugares de prueba están a 1200/K de 2 (dentro de la banda) */
  function dat(K){ var d = 1500/K, e = 1200/K; return {K:K, d:d/1000, lo:(2000 - d)/1000, hi:(2000 + d)/1000, e:e/1000, xr:(2000 + e)/1000, xl:(2000 - e)/1000, nr:(3000 + e)/1000, nl:(3000 - e)/1000, yr:(3000 + e)/e, yl:-(3000 - e)/e}; }
  function tope(v){ var K = v.K == null ? 10 : +v.K; return Math.max(10, Math.min(30, Math.round(K/5)*5)); }   /* el tope, en uno de sus cinco valores */
  var PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['XA', 'x=2', 'x = 2', ''], ['CF', 'y=\\dfrac{x+1}{x-2}', 'y = (x + 1)/(x − 2)', '']];
  for (i = 0; i < KS.length; i++){ o = dat(KS[i]);
    PZ.push(['TK' + o.K, 'K=' + o.K, 'K = ' + o.K, 'c-tan'], ['TM' + o.K, '-K=-' + o.K, '−K = −' + o.K, 'c-tan'],
      ['BL' + o.K, '2-\\delta=' + lmN(o.lo, 3), '2 − δ = ' + lmT(o.lo, 3), 'diff'], ['BR' + o.K, '2+\\delta=' + lmN(o.hi, 3), '2 + δ = ' + lmT(o.hi, 3), 'diff'],
      ['PR' + o.K, '(' + lmN(o.xr, 3) + ';\\ ' + lmN(o.yr, 1) + ')', '(' + lmT(o.xr, 3) + '; ' + lmT(o.yr, 1) + ')', 'diff'], ['PL' + o.K, '(' + lmN(o.xl, 3) + ';\\ {' + lmN(o.yl, 1) + '})', '(' + lmT(o.xl, 3) + '; ' + lmT(o.yl, 1) + ')', 'diff'],
      ['CD' + o.K, '\\delta=' + lmN(o.d, 3), 'δ = ' + lmT(o.d, 3), 'diff'], ['NB' + o.K, '0\\lt |x-2|\\lt ' + lmN(o.d, 3), '0 < |x − 2| < ' + lmT(o.d, 3), 'diff'], ['NF' + o.K, '|f(x)|\\gt ' + o.K, '|f(x)| > ' + o.K, 'c-tan']); }
  return {
    world:{x0:-1.3, x1:5.3, y0:-0.3, y1:7.95}, aspect:8.25/6.6,
    aria:'Arriba, una franja dice qué muestra: para cada tope K hay una banda alrededor del 2 donde la gráfica supera ese tope. Bajo el eje x, una cota naranja con una flecha en cada extremo marca la distancia delta entre el 2 y el borde derecho de la banda, con su valor. Gráfica de f de x igual a x más 1, partido por x menos 2, en vista ampliada, para x entre 1,5 y 2,5 y alturas entre menos 80 y 80, con la recta vertical punteada x igual a 2. Un deslizador cambia el tope K entre 10 y 30. Una franja horizontal burdeo cubre las alturas entre menos K y K. Una banda vertical naranja cubre los lugares a menos de delta de 2, con delta igual a 3 partido por 2 K; sus extremos, 2 menos delta y 2 más delta, están rotulados abajo. Dentro de la banda, la gráfica, en trazo naranjo grueso, queda fuera de la franja horizontal: arriba a la derecha de 2 y abajo a la izquierda. Dos puntos naranjos, uno a cada lado, muestran lugares de prueba con sus coordenadas. Bajo el dibujo se desarrolla la cuenta, paso a paso.',
    labels:PZ,
    sliders:[{id:'K', tex:'\\text{tope }K', min:10, max:30, step:5, value:10}],
    legend:'<span><i class="sw tan"></i> el tope \\(K\\): alturas entre \\(-K\\) y \\(K\\)</span><span><i class="sw rise"></i> la banda de los lugares a menos de \\(\\delta\\) de \\(2\\), la cota de \\(\\delta\\), la gráfica dentro de la banda y los puntos de prueba</span>',
    /* el tope se detiene en cada uno de sus cinco valores y pasa al siguiente con una transición suave; termina en 30 */
    anim:{run:32000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(5 - 1e-6, p*5), j = Math.floor(t), fr = t - j; v.q = p; v.K = 10 + 5*j + (j < 4 && fr > 0.72 ? 5*dtSuave((fr - 0.72)/0.28) : 0); }},
    onInput:function(v){ v.q = null; },
    draw:function(S, v){
      var C = S.C, T = dtEtq(S, PZ), K = tope(v), Kc = v.q == null ? K : Math.max(10, Math.min(30, +v.K)), dc = 1.5/Kc, ec = 1.2/Kc, c = S.ctx, mu = C.muted || '#6b6b6b', xr = A + 3/(YM - 1), xl = A - 3/(YM + 1), i,
        par = Math.abs(Kc - K) < 1e-9;   /* el tope está detenido en uno de sus cinco valores: solo entonces van los rótulos con números (mientras se mueve, la figura cambia y los números todavía no corresponden) */
      dtQue(S, 'para cada tope hay una banda alrededor', 'del 2 donde la gráfica supera ese tope.');
      /* franja horizontal: las alturas entre −K y K (las que no superan el tope) */
      S.poly([[M.gx(1.5), M.gy(-Kc)], [M.gx(2.5), M.gy(-Kc)], [M.gx(2.5), M.gy(Kc)], [M.gx(1.5), M.gy(Kc)]], {fill:C.tan, alpha:0.1});
      /* banda vertical: los lugares a menos de δ de 2 */
      S.poly([[M.gx(A - dc), M.gy(-YM)], [M.gx(A + dc), M.gy(-YM)], [M.gx(A + dc), M.gy(YM)], [M.gx(A - dc), M.gy(YM)]], {fill:C.rise, alpha:0.12});
      inEjes(S, M, {dy:20, xn:[]});   /* los números del eje x van al final, con fondo, sobre las líneas de la franja y de la banda */ lmSeg(S, M, A, -YM, A, YM, mu, 1, [2, 4]);
      lmEtq(T, M, 'EX', 2.5, 0, 0, 9, 0); lmEtq(T, M, 'EY', 1.5, YM, -50, 0, -13); lmNum(S, M, '0', 1.5, 0, -6, 0, null, 'right');
      lmSeg(S, M, 1.5, Kc, 2.5, Kc, C.tan, 1, [4, 3]); lmSeg(S, M, 1.5, -Kc, 2.5, -Kc, C.tan, 1, [4, 3]);
      lmSeg(S, M, A - dc, -YM, A - dc, YM, C.rise, 1, [3, 3]); lmSeg(S, M, A + dc, -YM, A + dc, YM, C.rise, 1, [3, 3]);
      inGraf(S, M, YM, C.ink, 2);
      /* la parte de la gráfica que está dentro de la banda */
      lmCurva(S, M, inF, A - dc, xl, C.rise, 3.2); lmCurva(S, M, inF, xr, A + dc, C.rise, 3.2);
      lmEtq(T, M, 'CF', 1.54, 62, 0); lmEtq(T, M, 'XA', A, -YM, 0, 6, -10);
      /* el eje x numerado: una marca por décima; se salta el número que queda justo bajo un borde de la banda (ese valor lo dice el rótulo del borde) */
      for (i = 16; i <= 24; i++) if (i !== 20 && Math.abs(Math.abs(i/10 - A) - dc) > 0.012) inNumF(S, M, lmT(i/10, 1), i/10, 0, i < 20 ? -10 : 11);
      inNumF(S, M, '2', A, -7, -10);
      /* la cota de δ: la distancia entre el 2 y el borde derecho de la banda, bajo el eje */
      inCota(S, M, A, A + dc, -56, C.rise);
      /* un lugar de prueba a cada lado, dentro de la banda */
      lmPunto(S, M, A + ec, inF(A + ec), C.rise, false, 3.4); lmPunto(S, M, A - ec, inF(A - ec), C.rise, false, 3.4);
      if (par){ lmEtq(T, M, 'TK' + K, 1.5, Kc, 0, 6, -10); lmEtq(T, M, 'TM' + K, 2.5, -Kc, -100, -4, 10);
        lmEtq(T, M, 'BL' + K, A - dc, -YM, -100, 0, 12); lmEtq(T, M, 'BR' + K, A + dc, -YM, 0, 0, 12); lmEtq(T, M, 'CD' + K, A + dc, -56, 0, 6, 0);
        lmEtq(T, M, 'PR' + K, A + ec, inF(A + ec), 0, 8, 0); lmEtq(T, M, 'PL' + K, A - ec, inF(A - ec), -100, -8, 0);
        inNota(S, T, 'banda:', 'NB' + K, 0.5, C.rise); inNota(S, T, 'dentro de la banda:', 'NF' + K, 0.05, C.tan); }
      T.fin();
    },
    caption:function(v){ var o = dat(tope(v)); return 'Tope \\(K=' + o.K + '\\): dentro de la banda \\(0\\lt |x-2|\\lt ' + lmN(o.d, 3) + '\\), todos los valores cumplen \\(|f(x)|\\gt ' + o.K + '\\).'; },
    readout:function(v){ var o = dat(tope(v)), n = function(z){ return lmN(z, 3); };
      return dtPasos([
        'f(x)=\\dfrac{x+1}{x-2}' + Q + '\\text{lugar: }2' + Q + '\\text{numerador en }2:\\ b=2+1=3' + Q + '\\text{tope elegido: }K=' + o.K,
        '\\text{distancia de la demostración:}' + Q + '\\dfrac{b}{2K}=\\dfrac{3}{2\\cdot ' + o.K + '}' + Q + '\\text{producto: }2\\cdot ' + o.K + '=' + 2*o.K + Q + '\\text{división: }\\dfrac{3}{' + 2*o.K + '}=' + n(o.d) + Q + '\\delta=\\min\\{1{,}5;\\ ' + n(o.d) + ';\\ 1\\}=' + n(o.d),
        '\\text{banda: }0\\lt |x-2|\\lt ' + n(o.d) + Q + '\\text{desde }2-' + n(o.d) + '=' + n(o.lo) + Q + '\\text{hasta }2+' + n(o.d) + '=' + n(o.hi),
        '\\text{prueba a la derecha de }2:' + Q + '\\text{en }x=' + n(o.xr) + Q + '\\text{distancia a }2:\\ ' + n(o.xr) + '-2=' + n(o.e) + Q + n(o.e) + '\\lt ' + n(o.d) + '\\text{: dentro de la banda}' + Q + '\\text{numerador: }' + n(o.xr) + '+1=' + n(o.nr) + Q + '\\text{denominador: }' + n(o.xr) + '-2=' + n(o.e) + Q + 'f(' + n(o.xr) + ')=\\dfrac{' + n(o.nr) + '}{' + n(o.e) + '}' + Q + '\\text{división: }\\dfrac{' + n(o.nr) + '}{' + n(o.e) + '}=' + n(o.yr) + Q + n(o.yr) + '\\gt ' + o.K + '\\text{: supera el tope}',
        '\\text{prueba a la izquierda de }2:' + Q + '\\text{en }x=' + n(o.xl) + Q + '\\text{distancia a }2:\\ 2-' + n(o.xl) + '=' + n(o.e) + Q + n(o.e) + '\\lt ' + n(o.d) + '\\text{: dentro de la banda}' + Q + '\\text{numerador: }' + n(o.xl) + '+1=' + n(o.nl) + Q + '\\text{denominador: }' + n(o.xl) + '-2=' + n(-o.e) + Q + 'f(' + n(o.xl) + ')=\\dfrac{' + n(o.nl) + '}{' + n(-o.e) + '}' + Q + '\\text{división: }\\dfrac{' + n(o.nl) + '}{' + n(-o.e) + '}=' + n(o.yl) + Q + '|{' + n(o.yl) + '}|=' + n(-o.yl) + Q + n(-o.yl) + '\\gt ' + o.K + '\\text{: supera el tope}',
        '\\text{qué significa:}' + Q + '\\text{a menos de }' + n(o.d) + '\\text{ de }2\\text{,}' + Q + '\\text{la gráfica queda fuera}' + Q + '\\text{de la franja del tope}' + Q + '\\text{con un tope mayor,}' + Q + '\\text{la banda se angosta,}' + Q + '\\text{pero siempre hay una banda:}' + Q + '\\text{ningún tope sirve}']); }
  };
})());

/* número ↔ figura: x se mueve hacia el 2 por quince posiciones; cambian el numerador, el denominador y el cociente; en x = 2 (caso especial: el único lugar sin valor) la división queda indefinida */
OA.scene('ind-vivo', (function(){
  var Q = '\\\\&\\quad ', A = 2, YM = 35, D = [0, 10, 20, 50, 100, 150, 200, 300], i, o, sx;
  var M = lmMarco(-0.6, 1.75, 5.2, 4.5, 1.5, 2.5, -YM, YM);
  /* posición n (de −7 a 7): x está a D[|n|] milésimas de 2, a la derecha si n > 0 y a la izquierda si n < 0; todo en milésimas enteras */
  function dat(n){ var s = n < 0 ? -1 : 1, d = D[Math.abs(n)]; return {n:n, s:s, d:d/1000, x:(2000 + s*d)/1000, nu:(3000 + s*d)/1000, de:s*d/1000, y:n ? (3000 + s*d)/(s*d) : null}; }
  function pos(v){ return Math.max(-7, Math.min(7, Math.round(v.n == null ? 4 : +v.n))); }
  /* el mismo recorrido, sin escalones, para el movimiento del punto */
  function xcont(s){ var a = Math.min(7, Math.abs(s)), j = Math.min(6, Math.floor(a)); return A + (s < 0 ? -1 : 1)*(D[j] + (D[j + 1] - D[j])*(a - j))/1000; }
  var PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['CF', 'y=\\dfrac{x+1}{x-2}', 'y = (x + 1)/(x − 2)', '']];
  for (i = -7; i <= 7; i++){ o = dat(i); sx = lmN(o.x, 2);
    PZ.push(['XV' + (i + 7), 'x=' + sx, 'x = ' + lmT(o.x, 2), i ? 'diff' : 'c-tan'],
      ['DI' + (i + 7), i > 0 ? sx + '-2=' + lmN(o.d, 2) : '2-' + sx + '=' + lmN(o.d, 2), i > 0 ? lmT(o.x, 2) + ' − 2 = ' + lmT(o.d, 2) : '2 − ' + lmT(o.x, 2) + ' = ' + lmT(o.d, 2), i ? 'diff' : 'c-tan'],
      ['NU' + (i + 7), sx + '+1=' + lmN(o.nu, 2), lmT(o.x, 2) + ' + 1 = ' + lmT(o.nu, 2), i ? 'diff' : 'c-tan'],
      ['DE' + (i + 7), sx + '-2=' + lmN(o.de, 2), lmT(o.x, 2) + ' − 2 = ' + lmT(o.de, 2), i ? 'diff' : 'c-tan'],
      ['CO' + (i + 7), i ? 'f(' + sx + ')=\\dfrac{' + lmN(o.nu, 2) + '}{' + lmN(o.de, 2) + '}=' + lmN(o.y, 1) : '\\dfrac{3}{0}\\text{: indefinido; }f(2)\\text{ no existe}', i ? 'f(' + lmT(o.x, 2) + ') = ' + lmT(o.nu, 2) + '/' + lmT(o.de, 2) + ' = ' + lmT(o.y, 1) : '3/0: indefinido; f(2) no existe', i ? 'diff' : 'c-tan']);
    if (i) PZ.push(['PP' + (i + 7), '(' + sx + ';\\ ' + (i < 0 ? '{' + lmN(o.y, 1) + '}' : lmN(o.y, 1)) + ')', '(' + lmT(o.x, 2) + '; ' + lmT(o.y, 1) + ')', 'diff']); }
  return {
    world:{x0:-1.3, x1:5.3, y0:-0.75, y1:7.75}, aspect:8.5/6.6,
    aria:'Arriba, una franja dice qué muestra: al acercar x al 2, el numerador va a 3, el denominador a 0 y el cociente no tiene tope. Gráfica de f de x igual a x más 1, partido por x menos 2, en vista ampliada, para x entre 1,5 y 2,5 y alturas entre menos 35 y 35, con la recta vertical punteada x igual a 2. Un deslizador mueve x por quince posiciones, de 1,7 a 2,3, pasando por 2. Para cada posición, un trazo naranjo sobre el eje marca la distancia de x al 2 y un punto naranjo sobre la gráfica, con sus coordenadas, marca el cociente; si la altura no cabe en el dibujo, una punteada con punta de flecha sale por el borde y las coordenadas quedan escritas en una esquina. Bajo el dibujo, cuatro líneas dan la distancia al 2, el numerador, el denominador y el cociente. Con x igual a 2, el numerador es 3, el denominador es 0, el cociente 3 partido por 0 es indefinido y un anillo burdeo marca que sobre el 2 no hay punto. Bajo el dibujo se desarrolla la cuenta, paso a paso.',
    labels:PZ,
    sliders:[{id:'n', tex:'\\text{posición de }x', min:-7, max:7, step:1, value:4}],
    legend:'<span><i class="sw rise"></i> el valor \\(x\\), su distancia al \\(2\\), el punto de la gráfica y sus cuentas</span><span><i class="sw tan"></i> el caso \\(x=2\\): cociente indefinido</span>',
    /* x se acerca al 2 por la derecha (de 2,3 a 2,01), deteniéndose en cada posición; cruza al otro lado y se aleja hasta 1,7; se acerca por la izquierda (hasta 1,99), deteniéndose en cada posición; termina en el 2 */
    anim:{run:56000, hold:3000, still:1, apply:function(p, v){ v.q = p;
      /* de la posición a a la b, con una parada en cada posición: 62 % del tiempo quieto y 38 % en pasar, suave, a la siguiente */
      function esc(t, a, b){ var m = Math.abs(b - a), z = Math.max(0, Math.min(m - 1e-9, t*m)), i = Math.floor(z), f = z - i; return a + (b > a ? 1 : -1)*(i + (f > 0.62 ? dtSuave((f - 0.62)/0.38) : 0)); }
      v.n = p < 0.33 ? esc(p/0.33, 7, 1) : (p < 0.38 ? 1 : (p < 0.47 ? 1 - 8*dtSuave((p - 0.38)/0.09) : (p < 0.51 ? -7 : (p < 0.84 ? esc((p - 0.51)/0.33, -7, -1) : (p < 0.89 ? -1 : (p < 0.95 ? -1 + dtSuave((p - 0.89)/0.06) : 0)))))); }},
    onInput:function(v){ v.q = null; },
    draw:function(S, v){
      var C = S.C, T = dtEtq(S, PZ), n = pos(v), o = dat(n), j = n + 7, mu = C.muted || '#6b6b6b', xa = n === 0 ? A : (v.q == null ? o.x : xcont(+v.n)), ya, fu, col = n ? C.rise : C.tan,
        par = v.q == null || Math.abs(+v.n - n) < 1e-9;   /* x está detenido en una de las quince posiciones: solo entonces van los rótulos con números (mientras el punto se mueve, los números todavía no le corresponden) */
      function frase(t, x, y, dx, dy, c2, al){ prFr(S, M, t, x, y, dx, dy, c2, al); }
      if (n !== 0 && Math.abs(xa - A) < 0.004) xa = o.x;
      dtQue(S, 'al acercar x al 2, el numerador va a 3,', 'el denominador a 0 y el cociente no tiene tope.');
      inEjes(S, M); lmSeg(S, M, A, -YM, A, YM, mu, 1, [2, 4]);
      lmEtq(T, M, 'EX', 2.5, 0, 0, 9, 0); lmEtq(T, M, 'EY', 1.5, YM, -50, 0, -13); lmNum(S, M, '2', A, 0, n > 0 ? -7 : 7, n > 0 ? -10 : 11); lmNum(S, M, '0', 1.5, 0, -6, 0, null, 'right');
      inGraf(S, M, YM, C.ink, 2); lmEtq(T, M, 'CF', 1.56, 27, 0);
      if (n !== 0){ ya = inF(xa); fu = Math.abs(ya) > YM;
        inBanda(S, M, Math.min(xa, A), Math.max(xa, A), C.rise, false, false);
        if (!fu){ lmSeg(S, M, xa, 0, xa, ya, C.rise, 1); lmPunto(S, M, xa, ya, C.rise, false, 3.4);
          if (!par){ }
          else if (n > 0){ if (o.y >= 16) lmEtq(T, M, 'PP' + j, xa, ya, 0, 8, -9); else lmEtq(T, M, 'PP' + j, xa, ya, -100, -5, 13); }
          else { if (o.y <= -14) lmEtq(T, M, 'PP' + j, xa, ya, -100, -8, 8); else lmEtq(T, M, 'PP' + j, xa, ya, 0, 7, -12); } }
        else { /* la altura no cabe: la punteada sale por el borde, con punta de flecha, y las coordenadas van en la esquina libre */
          lmSeg(S, M, xa, 0, xa, n > 0 ? YM - 4 : -YM + 4, C.rise, 1); lmFlecha(S, M, xa, n > 0 ? YM - 8 : -YM + 8, xa, n > 0 ? YM : -YM, C.rise, 1.4);
          /* la frase va en dos líneas cortas, en la esquina que la curva no cruza */
          if (!par){ }
          else if (n > 0){ frase('punto fuera', 2.5, 32, -2, 0, C.rise, 'right'); frase('del dibujo:', 2.5, 28, -2, 0, C.rise, 'right'); lmEtq(T, M, 'PP' + j, 2.5, 23, -100, -2, 0); }
          else { frase('punto fuera', 1.5, -21.5, 8, 0, C.rise); frase('del dibujo:', 1.5, -25.5, 8, 0, C.rise); lmEtq(T, M, 'PP' + j, 1.5, -31, 0, 8, 0); } }
        lmPunto(S, M, xa, 0, C.rise, false, 2.6); }
      else { prAnillo(S, M, A, 0, C.tan, 6); if (par){ frase('sobre el 2', A, 17, -6, 0, C.tan, 'right'); frase('no hay punto', A, 13, -6, 0, C.tan, 'right'); } }
      /* el valor de x junto al eje: a la derecha de 2 va bajo el eje y a la izquierda, sobre el eje (lejos de la curva) */
      if (par){ lmEtq(T, M, 'XV' + j, xa, 0, n >= 0 ? (n > 4 ? -50 : 0) : (n < -4 ? -50 : -100), n >= 0 ? (n > 4 ? 0 : 2) : (n < -4 ? 0 : -2), n >= 0 ? 26 : -25);
        inNota(S, T, 'distancia al 2:', 'DI' + j, 1.3, col); inNota(S, T, 'numerador:', 'NU' + j, 0.88, col); inNota(S, T, 'denominador:', 'DE' + j, 0.46, col); inNota(S, T, 'cociente:', 'CO' + j, -0.15, col); }
      T.fin();
    },
    caption:function(v){ var o = dat(pos(v)); return o.n ? 'Con \\(x=' + lmN(o.x, 2) + '\\), a \\(' + lmN(o.d, 2) + '\\) de \\(2\\): numerador \\(' + lmN(o.nu, 2) + '\\), denominador \\(' + lmN(o.de, 2) + '\\) y cociente \\(' + lmN(o.y, 1) + '\\).' : 'Con \\(x=2\\): numerador \\(3\\) y denominador \\(0\\). La división por \\(0\\) no está definida: \\(f(2)\\) no existe.'; },
    readout:function(v){ var o = dat(pos(v)), n = function(z){ return lmN(z, 2); }, x = n(o.x), y = lmN(o.y == null ? 0 : o.y, 1), DAT = 'f(x)=\\dfrac{x+1}{x-2}' + Q + '\\text{lugar: }2' + Q + '\\text{valor elegido: }x=' + x;
      if (o.n === 0) return dtPasos([DAT + Q + '\\text{(el lugar mismo)}',
        '\\text{numerador: }2+1=3' + Q + '\\text{denominador: }2-2=0',
        '\\text{cociente: }\\dfrac{3}{0}' + Q + '\\text{sería un número }c\\text{ con }c\\cdot 0=3' + Q + '\\text{pero todo número por }0\\text{ da }0' + Q + '\\text{y }0\\ne 3\\text{: no hay tal número}',
        'f(2)\\text{ no existe:}' + Q + '\\text{la sustitución queda indefinida}' + Q + '\\text{en la gráfica no hay punto}' + Q + '\\text{sobre }x=2',
        '\\text{el límite mira los valores}' + Q + '\\text{cercanos, no }f(2)' + Q + '\\text{a la derecha suben sin tope}' + Q + '\\text{a la izquierda bajan sin tope}' + Q + '\\text{ningún número sirve:}' + Q + '\\text{no hay límite en }2']);
      return dtPasos([DAT,
        (o.s > 0 ? x + '\\gt 2\\text{: está a la derecha de }2' + Q + '\\text{distancia a }2:\\ ' + x + '-2=' + n(o.d) : x + '\\lt 2\\text{: está a la izquierda de }2' + Q + '\\text{distancia a }2:\\ 2-' + x + '=' + n(o.d)),
        '\\text{numerador: }x+1' + Q + '\\text{se reemplaza }x\\text{ por }' + x + ':' + Q + x + '+1=' + n(o.nu) + Q + '\\text{distancia a }3:\\ ' + (o.s > 0 ? n(o.nu) + '-3=' : '3-' + n(o.nu) + '=') + n(o.d) + Q + '\\text{es positivo y está cerca de }3',
        '\\text{denominador: }x-2' + Q + '\\text{se reemplaza }x\\text{ por }' + x + ':' + Q + x + '-2=' + n(o.de) + Q + '\\text{es ' + (o.s > 0 ? 'positivo' : 'negativo') + ' y está a }' + n(o.d) + '\\text{ de }0',
        '\\text{cociente: }f(' + x + ')=\\dfrac{' + n(o.nu) + '}{' + n(o.de) + '}' + Q + '\\text{división: }\\dfrac{' + n(o.nu) + '}{' + n(o.de) + '}=' + y + Q + '\\text{comprobación:}' + Q + y + '\\cdot ' + (o.s > 0 ? n(o.de) : '(' + n(o.de) + ')') + '=' + n(o.nu),
        '\\text{qué significa: a }' + n(o.d) + '\\text{ de }2\\text{,}' + Q + '\\text{la altura es }{' + y + '}' + (Math.abs(o.y) > YM ? Q + '\\text{no cabe en el dibujo,}' + Q + '\\text{que llega hasta }' + (o.s > 0 ? '35' : '{-35}') : '') + Q + '\\text{más cerca de }2\\text{,}' + Q + (o.s > 0 ? '\\text{el valor sube sin tope}' : '\\text{el valor baja sin tope}')]); }
  };
})());
