/* L31 H02 · límites por medio de racionalización. Ayudantes: _txt.js _det.js _lim.js _prop.js _alg2.js (prefijo a2) */

/* Escena 1 (rac-idea): a la izquierda (en teléfono, arriba) el numerador y = √x − 2, el denominador y = x − 4, el conjugado y = √x + 2 y su producto, que cae sobre y = x − 4;
   a la derecha (en teléfono, abajo) el cociente f(x) = (√x − 2)/(x − 4), con hueco en x = 4, y la función simplificada 1/(√x + 2), que llena el hueco con (4, 1/4). Por pasos */
OA.scene('rac-idea', (function(){
  var N = 8, Q = '\\\\&\\qquad ', NOG = {LP:1, LM:1};
  function nu(x){ return Math.sqrt(x) - 2; } function de(x){ return x - 4; } function co(x){ return Math.sqrt(x) + 2; } function pr(x){ return nu(x)*co(x); } function g(x){ return 1/co(x); }
  var M1 = A2ANCHO ? lmMarco(0.35, 1.4, 5.6, 5.4, 0, 8.3, -4.4, 5.3) : lmMarco(0.45, 7.1, 5.5, 4.6, 0, 8.3, -4.4, 5.3);
  var M2 = A2ANCHO ? lmMarco(7.35, 0.3, 5.0, 8.1, 0, 7.2, 0, 0.9) : lmMarco(0.45, 0.25, 5.5, 6.3, 0, 7.2, 0, 0.9);   /* (v003) más alto: arriba de la curva, filas para el valor de cada parada, el hueco y el límite */
  var FILA = A2ANCHO ? [0.43, 0.49, 0.55, 0.64, 0.75] : [0.42, 0.485, 0.55, 0.645, 0.775];   /* alturas de las filas de rótulos: paradas (3), hueco y (4, 1/4), la simplificada y el límite */
  var TL = [1.5, 1.8, 1.9], TR = [2.5, 2.2, 2.1];   /* raíces exactas de los valores de x de la cuenta: x = 2,25; 3,24; 3,61 (izquierda) y 6,25; 4,84; 4,41 (derecha) */
  var PZ = [['EX1', 'x', 'x', ''], ['EY1', 'y', 'y', ''], ['EX2', 'x', 'x', ''], ['EY2', 'y', 'y', ''], ['Z4', '(4,\\ 0)', '(4, 0)', ''], ['LN', 'y=\\sqrt{x}-2', 'y = √x − 2', 'c-sec'], ['LD', 'y=x-4', 'y = x − 4', 'c-tan'],
    ['LK', 'y=\\sqrt{x}+2', 'y = √x + 2', 'c-alt'], ['K0', '(0,\\ 2)', '(0, 2)', 'c-alt'],
    ['LP', 'y=(\\sqrt{x}-2)(\\sqrt{x}+2)', 'y = (√x − 2)(√x + 2)', 'diff'],
    ['LF', 'y=\\dfrac{\\sqrt{x}-2}{x-4}', 'y = (√x − 2)/(x − 4)', ''],
    ['HU', '\\text{hueco: }f(4)\\text{ no existe}', 'hueco: f(4) no existe', ''],
    ['Q0', '\\approx 0{,}286', '≈ 0,286', 'c-sec'], ['Q1', '\\approx 0{,}263', '≈ 0,263', 'c-sec'],
    ['PI', '\\approx 0{,}256', '≈ 0,256', 'c-sec'], ['Q5', '\\approx 0{,}222', '≈ 0,222', 'c-tan'], ['Q4', '\\approx 0{,}238', '≈ 0,238', 'c-tan'], ['PD', '\\approx 0{,}244', '≈ 0,244', 'c-tan'],
    ['G4', '\\left(4,\\ \\dfrac{1}{4}\\right)', '(4, 1/4)', 'diff'],
    ['LG', 'y=\\dfrac{1}{\\sqrt{x}+2}', 'y = 1/(√x + 2)', 'c-alt'],
    ['LM', '\\displaystyle\\lim_{\\textstyle x\\to 4}\\dfrac{\\sqrt{x}-2}{x-4}=\\dfrac{1}{4}', 'lím x→4 (√x − 2)/(x − 4) = 1/4', 'diff']];
  var TXT = [['El numerador (azul) y el denominador (burdeo)', 'valen \\(0\\) en \\(x=4\\): reemplazar da \\(\\dfrac{0}{0}\\).'],
    ['El cociente existe a los dos lados del \\(4\\),', 'pero en \\(x=4\\) tiene un hueco.'],
    ['El conjugado \\(\\sqrt{x}+2\\) (verde) parte en el punto \\((0,\\ 2)\\)', 'y sube: nunca vale \\(0\\).'],
    ['Numerador por conjugado (naranjo) cae justo', 'sobre la recta \\(y=x-4\\): es \\(x-4\\).'],
    ['Simplificada, la función es \\(\\dfrac{1}{\\sqrt{x}+2}\\) (verde):', 'la misma curva salvo en \\(4\\), donde tiene el punto \\(\\left(4,\\ \\dfrac{1}{4}\\right)\\), a la altura \\(0{,}25\\) del hueco.'],
    ['Por la izquierda (azul), los valores', 'se acercan a \\(0{,}25\\); cada parada queda con su valor.'],
    ['Por la derecha (burdeo), los valores', 'también se acercan a \\(0{,}25\\); cada parada queda con su valor.'],
    ['El límite es \\(\\dfrac{1}{4}\\): la altura del hueco,', 'que da la función simplificada.']];
  /* posición del punto que se acerca, en el paso: se detiene en cada valor de la lista (raíz t; x = t·t) */
  function rec(L, z){ var tr = [0.15, 0.4, 0.5, 0.75], i; if (z <= tr[0]) return L[0]; if (z <= tr[1]) return L[0] + (L[1] - L[0])*dtSuave((z - tr[0])/(tr[1] - tr[0])); if (z <= tr[2]) return L[1]; if (z <= tr[3]) return L[1] + (L[2] - L[1])*dtSuave((z - tr[2])/(tr[3] - tr[2])); return L[2]; }
  function vis(L, z){ var n = 1; if (z > 0.4) n = 2; if (z > 0.75) n = 3; return n; }
  function DIB(S, v, clave){
    var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = a2Etq(S, PZ, clave, NOG), c = S.ctx, mu = C.muted || '#6b6b6b', a, t, z, i, n;
    function ap(n){ return a2Ap(k, u, n); } function tr(n, lo, hi){ return a2Tr(k, u, n, lo, hi); }
    /* marcos: ejes */
    a2Ejes(S, M1, [1, 2, 3, 4, 5, 6, 7, 8], [-4, -3, -2, -1, 1, 2, 3, 4, 5], [4, 6, 8], [-4, -2, 2, 4]);
    T.L('EX1', M1.gx(8.3), M1.gy(0), 0, 8, 0, {r:6}); T.L('EY1', M1.gx(0), M1.gy(5.3), 0, 8, 0, {r:6});   /* nombre de cada eje, junto a su punta */
    if (ap(2) > 0.3){ T.L('EX2', M2.gx(7.2), M2.gy(0), 0, 8, 0, {r:6}); T.L('EY2', M2.gx(0), M2.gy(0.9), 0, 8, 0, {r:6}); }
    a = tr(2, 0, 0.3); if (a > 0){ c.globalAlpha = a; a2Ejes(S, M2, [1, 2, 3, 4, 5, 6, 7], [0.1, 0.2, 0.3, 0.4, 0.5], [2, 4, 6], [0.1, 0.5]); c.globalAlpha = 1; }
    /* paso 4 (debajo): el producto, segmentado naranjo, sobre la recta */
    /* paso 1: numerador (curva azul) y denominador (recta burdeo) */
    t = tr(1, 0, 0.6); if (t > 0){ lmCurva(S, M1, de, 0, 8.3*t, C.tan, 3); lmCurva(S, M1, nu, 0, 8.3*t, C.sec, 3); }
    /* paso 3: el conjugado (curva verde) */
    t = tr(3, 0, 0.6); if (t > 0) lmCurva(S, M1, co, 0, 8.3*t, C.alt, 3);
    t = tr(4, 0, 0.7); if (t > 0) lmCurva(S, M1, pr, 0, 8.3*t, C.rise, 3, [9, 7]);
    if (ap(1) > 0.6){ lmPunto(S, M1, 4, 0, C.ink, false, 3.6); T.L('Z4', M1.gx(4), M1.gy(0), -50, 0, 0, {r:3.6}); T.L('LN', M1.gx(7.6), M1.gy(nu(7.6)), -50, 0, 0); T.L('LD', M1.gx(6.6), M1.gy(de(6.6)), -50, 0, 0); }
    if (ap(3) > 0.6){ lmPunto(S, M1, 0, 2, C.alt, false, 3.4); T.L('K0', M1.gx(0), M1.gy(2), -50, 0, 0, {r:3.4}); T.L('LK', M1.gx(3.2), M1.gy(co(3.2)), -50, 0, 0); }
    if (ap(4) > 0.7) T.L('LP', M1.gx(2.0), M1.gy(de(2.0)), -50, 0, 0);
    /* paso 2: el cociente f, con hueco en x = 4 */
    t = tr(2, 0.2, 0.8); if (t > 0){ lmCurva(S, M2, function(x){ return Math.abs(x - 4) < 1e-9 ? NaN : nu(x)/de(x); }, 0, 7.2*t, C.ink, 3); }
    /* paso 5: la simplificada, segmentada verde, encima, y su punto (4, 1/4) */
    t = tr(5, 0, 0.6); if (t > 0) lmCurva(S, M2, g, 0, 7.2*t, C.alt, 2.4, [8, 6]);
    if (ap(2) > 0.8){ var lfh = a2Alto(S, PZ, 'LF'), lfw = a2Ancho(S, PZ, 'LF'), lfr = S.X(M2.gx(7.2)) + 4, lfx = (lfr - lfw/2 - S.X(M2.gx(0)))/(S.X(M2.gx(1)) - S.X(M2.gx(0))), lfy = S.Y(M2.gy(g(7.2))) + 10 + lfh/2;
      T.L('LF', M2.gx(lfx), M2.gy(g(lfx)), -50, 0, lfy - S.Y(M2.gy(g(lfx))), {fijo:true, seg:[M2.gx(5), M2.gy(g(5)), M2.gx(7.2), M2.gy(g(7.2))]}); }   /* nombra la curva: debajo de su trazo final, a 10 px de su punto más bajo (el del extremo derecho) */
    if (ap(5) > 0.6){ lmSeg(S, M2, 4, 0, 4, 0.25, mu, 1); lmSeg(S, M2, 0, 0.25, 4, 0.25, mu, 1); a2Marca(S, M2, 4, C.rise); a2MarcaY(S, M2, 0.25, C.rise); a2Tx(S, '0,25', S.X(M2.gx(0)) - 7, S.Y(M2.gy(0.25)), C.rise, 'right'); var lgx = S.X(M2.gx(0.45)), lgy = S.Y(M2.gy(FILA[4])), lgg = [lgx, S.Y(M2.gy(g(0.45))) - 5, lgx, lgy + a2Alto(S, PZ, 'LG')/2]; a2GuiaS(S, lgg); T.L('LG', M2.gx(0.45), M2.gy(g(0.45)), 0, -8, lgy - S.Y(M2.gy(g(0.45))), {fijo:true, g:lgg}); }   /* el punto (4, 1/4) llevado a los dos ejes; la simplificada, nombrada arriba a la izquierda con guía hasta su trazo */
    /* pasos 6 y 7: los puntos que se acercan; quedan marcas (círculos chicos sin relleno) en cada valor de la cuenta */
    function lado(paso, L, col, id, ids){ var z = ap(paso), tt, xx, yy, m; if (z <= 0) return; tt = rec(L, z); xx = tt*tt; yy = g(tt*tt); m = vis(L, z);
      for (i = 0; i < m; i++){ var xi = L[i]*L[i]; if (Math.abs(xi - xx) > 1e-6 || z >= 1) lmPunto(S, M2, xi, g(xi), col, true, 3.4); fila(xi, i, ids[i]); }   /* cada parada con su valor, que queda hasta el final */
      if (z >= 1) lmSeg(S, M2, xx, 0, xx, yy, col, 1, [3, 3]); a2Marca(S, M2, xx, col);   /* la punteada al eje, cuando el punto se detiene */ lmPunto(S, M2, xx, yy, col, false, 3.6);
      if (z >= 1){ lmFlecha(S, M2, L[0]*L[0], 0.035, L[2]*L[2], 0.035, col, 1.6);
        var oy = S.Y(M2.gy(0)), fs = a2Fs(S), y2 = oy + fs*1.55 + 8, px = S.X(M2.gx(xx)); c.strokeStyle = col; c.lineWidth = 1; c.setLineDash([3, 3]); c.beginPath(); c.moveTo(px, oy + 6); c.lineTo(px, y2 - fs*0.5 - 1); c.stroke(); c.setLineDash([]);
        a2Tx(S, lmT(xx, 2), px + (xx < 4 ? 3 : -3), y2, col, xx < 4 ? 'right' : 'left'); } }   /* abscisa de la última parada, escrita bajo el eje */
    if (A2REC){ lmCurva(S, M2, g, 2.0, 3.4, C.ink, 14); lmCurva(S, M2, g, 4.65, 6.5, C.ink, 14); }   /* solo para ubicar rótulos: el camino de los puntos que se mueven queda libre */
    /* el valor de cada parada, en filas arriba de la curva: la parada más cercana a 4 va más arriba; cada rótulo con su línea guía vertical, que no cruza nada
       (los de la izquierda terminan en su guía y los de la derecha empiezan en ella) */
    function fila(xi, n, id){ var px = S.X(M2.gx(xi)), py = S.Y(M2.gy(g(xi))), iz = xi < 4, ry = S.Y(M2.gy(FILA[n])), hh = a2Fs(S)*0.75, gg = [px, py - 6, px, ry + hh];
      a2GuiaS(S, gg); T.L(id, M2.gx(xi), M2.gy(g(xi)), iz ? -100 : 0, iz ? -2 : 2, ry - py, {fijo:true, r:3.4, g:gg}); }
    lado(6, TL, C.sec, 'PI', ['Q0', 'Q1', 'PI']); lado(7, TR, C.tan, 'PD', ['Q5', 'Q4', 'PD']);
    /* el hueco (paso 2) y el punto lleno de la simplificada (paso 5) */
    if (ap(2) > 0.8 && ap(5) <= 0.6) lmPunto(S, M2, 4, 0.25, C.ink, true, 4.2);
    /* el hueco, rotulado (queda hasta el final), y el punto (4, 1/4): los dos en la fila de arriba de las paradas, con una sola guía vertical desde x = 4 */
    var p4 = [S.X(M2.gx(4)), S.Y(M2.gy(0.25)) - 12, S.X(M2.gx(4)), S.Y(M2.gy(FILA[3])) + a2Fs(S)*0.75];
    if (ap(2) > 0.8){ a2GuiaS(S, p4); T.L('HU', M2.gx(4), M2.gy(0.25), 0, 3, S.Y(M2.gy(FILA[3])) - S.Y(M2.gy(0.25)), {fijo:true, r:10, g:p4}); }
    if (ap(5) > 0.6){ lmPunto(S, M2, 4, 0.25, C.ink, true, 5.2); lmPunto(S, M2, 4, 0.25, C.rise, false, 3.2); T.L('G4', M2.gx(4), M2.gy(0.25), -100, -3, S.Y(M2.gy(FILA[3])) - S.Y(M2.gy(0.25)), {fijo:true, r:10, g:p4}); }
    /* paso 8: el límite */
    if (ap(8) > 0.2) prAnillo(S, M2, 4, 0.25, C.rise, 9);
    if (ap(8) > 0.5) T.L('LM', M2.gx(7.2), M2.gy(FILA[4]), -100, 8, 0, {fijo:true});
    T.fin(); }
  return {
    world:A2ANCHO ? {x0:-0.45, x1:13.1, y0:-0.45, y1:8.85} : {x0:-0.55, x1:6.35, y0:-0.45, y1:12.05}, aspect:A2ANCHO ? 9.3/13.55 : 12.5/6.9,
    aria:'Animación en ocho pasos con dos gráficas. Izquierda (en teléfono, arriba): la curva azul y igual a raíz de x menos 2 y la recta burdeo y igual a x menos 4 pasan las dos por el punto 4 coma 0; la curva verde y igual a raíz de x más 2, el conjugado, parte en 0 coma 2 y nunca vale 0; la curva naranja segmentada, producto del numerador por el conjugado, cae sobre la recta y igual a x menos 4. Derecha (en teléfono, abajo): la curva y igual a raíz de x menos 2 partido por x menos 4, con un hueco en x igual a 4; encima, segmentada verde, la función simplificada 1 partido por raíz de x más 2, que llena el hueco con el punto 4 coma un cuarto; un punto azul se acerca por la izquierda y uno burdeo por la derecha; al final, el límite cuando x tiende a 4 es un cuarto. Bajo la figura, la frase de cada paso y la cuenta numerada, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> azul: numerador y punto que llega por la izquierda</span><span><i class="sw tan"></i> burdeo: denominador y punto que llega por la derecha</span><span><i class="sw alt"></i> verde: conjugado y simplificada</span><span><i class="sw rise"></i> naranjo: producto, punto del hueco y límite</span>',
    anim:{run:60000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.25); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ a2Dibuja(S, v, {paso:N, u:1}, 'idea', DIB, PZ, NOG); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '\\text{numerador: }\\sqrt{x}-2' + Q + '\\text{se reemplaza }x=4:\\ \\sqrt{4}-2' + Q + '\\sqrt{4}=2\\text{, porque }2\\cdot 2=4:' + Q + '\\sqrt{4}-2=2-2' + Q + '\\text{resta: }2-2=0' + Q + '\\text{denominador: }x-4' + Q + '\\text{se reemplaza }x=4:\\ 4-4' + Q + '\\text{resta: }4-4=0' + Q + '\\text{queda }\\tfrac{0}{0}\\text{: no es un número}',
      '\\text{cociente: }f(x)=\\dfrac{\\sqrt{x}-2}{x-4}' + Q + '\\text{raíz: existe si }x\\ge 0' + Q + '\\text{denominador: }x-4\\ne 0' + Q + '\\text{se suma }4\\text{: }x\\ne 4' + Q + '\\text{en }x=4\\text{ no hay punto: hueco}' + Q + '\\text{¿a qué se acerca }f(x)\\text{?}',
      '\\text{conjugado de }\\sqrt{x}-2:' + Q + '\\sqrt{x}+2\\text{ (cambia el signo)}' + Q + '\\text{la raíz no es negativa: }\\sqrt{x}\\ge 0' + Q + '\\text{se suma }2:\\ \\sqrt{x}+2\\ge 0+2' + Q + '\\text{suma: }0+2=2' + Q + '\\text{entonces }\\sqrt{x}+2\\ge 2\\text{: no es }0',
      '\\text{numerador por conjugado:}' + Q + '(\\sqrt{x}-2)(\\sqrt{x}+2)' + Q + '\\text{diferencia de cuadrados:}' + Q + '=(\\sqrt{x})^{2}-2^{2}' + Q + '\\text{definición de raíz: }(\\sqrt{x})^{2}=x' + Q + '=x-2^{2}' + Q + '\\text{cuadrado: }2^{2}=2\\cdot 2=4' + Q + '=x-4' + Q + '\\text{la curva naranja cae}' + Q + '\\text{sobre la recta burdeo}',
      '\\text{se amplifica por el conjugado}' + Q + '\\text{(arriba y abajo por él;}' + Q + '\\text{no es }0\\text{, paso 3):}' + Q + 'f(x)=\\dfrac{(\\sqrt{x}-2)(\\sqrt{x}+2)}{(x-4)(\\sqrt{x}+2)}' + Q + '\\text{arriba, el paso 4:}' + Q + '=\\dfrac{x-4}{(x-4)(\\sqrt{x}+2)}' + Q + '\\text{arriba, por }1\\text{:}' + Q + '=\\dfrac{(x-4)\\cdot 1}{(x-4)(\\sqrt{x}+2)}' + Q + '\\text{se simplifica }x-4\\text{ (}x\\ne 4\\text{):}' + Q + '=\\dfrac{1}{\\sqrt{x}+2}' + Q + '\\text{simplificada: }g(x)=\\dfrac{1}{\\sqrt{x}+2}' + Q + '\\text{en }g\\text{ (no en }f\\text{, que no existe en }4\\text{)}' + Q + '\\text{se reemplaza }x=4:\\ g(4)=\\dfrac{1}{\\sqrt{4}+2}' + Q + '\\sqrt{4}=2:\\ g(4)=\\dfrac{1}{2+2}' + Q + '\\text{suma: }g(4)=\\dfrac{1}{4}' + Q + '\\text{en decimal: }\\dfrac{1}{4}=0{,}25',
      '\\text{izquierda (azul), }x=2{,}25:' + Q + '\\sqrt{2{,}25}=1{,}5\\ \\ (1{,}5\\cdot 1{,}5=2{,}25)' + Q + '\\text{arriba: }1{,}5-2=-0{,}5' + Q + '\\text{abajo: }2{,}25-4=-1{,}75' + Q + '\\text{división: }\\dfrac{-0{,}5}{-1{,}75}\\approx 0{,}286' + Q + '\\text{en }x=3{,}24:\\ \\sqrt{3{,}24}=1{,}8' + Q + '\\text{arriba: }1{,}8-2=-0{,}2' + Q + '\\text{abajo: }3{,}24-4=-0{,}76' + Q + '\\text{división: }\\dfrac{-0{,}2}{-0{,}76}\\approx 0{,}263' + Q + '\\text{en }x=3{,}61:\\ \\sqrt{3{,}61}=1{,}9' + Q + '\\text{arriba: }1{,}9-2=-0{,}1' + Q + '\\text{abajo: }3{,}61-4=-0{,}39' + Q + '\\text{división: }\\dfrac{-0{,}1}{-0{,}39}\\approx 0{,}256',
      '\\text{derecha (burdeo), }x=6{,}25:' + Q + '\\sqrt{6{,}25}=2{,}5\\ \\ (2{,}5\\cdot 2{,}5=6{,}25)' + Q + '\\text{arriba: }2{,}5-2=0{,}5' + Q + '\\text{abajo: }6{,}25-4=2{,}25' + Q + '\\text{división: }\\dfrac{0{,}5}{2{,}25}\\approx 0{,}222' + Q + '\\text{en }x=4{,}84:\\ \\sqrt{4{,}84}=2{,}2' + Q + '\\text{arriba: }2{,}2-2=0{,}2' + Q + '\\text{abajo: }4{,}84-4=0{,}84' + Q + '\\text{división: }\\dfrac{0{,}2}{0{,}84}\\approx 0{,}238' + Q + '\\text{en }x=4{,}41:\\ \\sqrt{4{,}41}=2{,}1' + Q + '\\text{arriba: }2{,}1-2=0{,}1' + Q + '\\text{abajo: }4{,}41-4=0{,}41' + Q + '\\text{división: }\\dfrac{0{,}1}{0{,}41}\\approx 0{,}244',
      '\\text{izquierda: }\\approx 0{,}286;\\ \\approx 0{,}263;\\ \\approx 0{,}256' + Q + '\\text{derecha: }\\approx 0{,}222;\\ \\approx 0{,}238;\\ \\approx 0{,}244' + Q + '\\text{las dos listas se acercan a }0{,}25' + Q + '\\text{(los valores solo lo sugieren)}' + Q + '\\text{primero, el límite de abajo:}' + Q + '\\lim_{x\\to 4}(\\sqrt{x}+2)' + Q + '\\text{propiedad de la suma:}' + Q + '=\\lim_{x\\to 4}\\sqrt{x}+\\lim_{x\\to 4}2' + Q + '\\text{límite de la raíz (}c=4\\gt 0\\text{):}' + Q + '=\\sqrt{4}+\\lim_{x\\to 4}2' + Q + '\\text{límite de la constante:}' + Q + '=\\sqrt{4}+2' + Q + '\\sqrt{4}=2:\\ =2+2' + Q + '\\text{suma: }=4\\text{, que no es }0' + Q + '\\text{ahora el cociente:}' + Q + '\\lim_{x\\to 4}\\dfrac{1}{\\sqrt{x}+2}' + Q + '\\text{propiedad del cociente}' + Q + '\\text{(arriba y abajo existen;}' + Q + '\\text{abajo, }4\\ne 0\\text{):}' + Q + '=\\dfrac{\\lim_{x\\to 4}1}{\\lim_{x\\to 4}(\\sqrt{x}+2)}' + Q + '\\text{límite de la constante:}' + Q + '=\\dfrac{1}{\\lim_{x\\to 4}(\\sqrt{x}+2)}' + Q + '\\text{el límite de abajo, recién:}' + Q + '=\\dfrac{1}{4}' + Q + '\\text{funciones iguales: }f(x)=g(x)' + Q + '\\text{si }x\\ge 0\\text{ y }x\\ne 4\\text{; con }r=4\\text{,}' + Q + '\\text{si }0\\lt|x-4|\\lt 4\\text{:}' + Q + '\\lim_{x\\to 4}f(x)=\\lim_{x\\to 4}g(x)=\\dfrac{1}{4}' + Q + '\\text{(demostración: recuadros de abajo)}']; return dtPasos(R.slice(0, k)); }
  };
})());

/* Escena 2 (rac-cuad): la diferencia de cuadrados en una figura. Cuadrado de lado p; se saca el cuadrado de lado q de su esquina; lo que queda se corta en dos rectángulos
   y el de la izquierda gira un cuarto de vuelta y se pega a la derecha: queda un rectángulo de lados p + q y p − q, con la misma área p² − q². El hueco del trozo movido queda dibujado. Por pasos */
OA.scene('rac-cuad', (function(){
  var N = 5, Q = '\\\\&\\qquad ', P = 3, QQ = 2, D = P - QQ, NOG = {AQ:1, AL:1};   /* p = 3 y q = 2: los números de la cuenta */
  var PZ = [['CP1', 'p', 'p', ''], ['CP2', 'p', 'p', ''], ['CQ1', 'q', 'q', 'c-sec'], ['CQ2', 'q', 'q', 'c-sec'], ['AQ', 'q^{2}', 'q²', 'c-sec'], ['AL', 'p^{2}-q^{2}', 'p² − q²', 'c-alt'],
    ['CR1', 'p-q', 'p − q', 'c-alt'], ['CR2', 'p-q', 'p − q', 'c-alt'], ['CQ3', 'q', 'q', 'c-sec'], ['CS', 'p+q', 'p + q', 'diff'], ['CR3', 'p-q', 'p − q', 'c-alt'],
    ['PV', '\\text{punto de giro}', 'punto de giro', 'c-alt']];
  var TXT = [['Un cuadrado de lado \\(p\\): su área es \\(p\\cdot p=p^{2}\\).', ''],
    ['Se saca el cuadrado de lado \\(q\\) de la esquina:', 'queda una figura en L, de área \\(p^{2}-q^{2}\\).'],
    ['La L se corta en dos rectángulos: el de abajo', 'mide \\(p\\) por \\(p-q\\); el otro, \\(p-q\\) por \\(q\\).'],
    ['El de la izquierda gira un cuarto de vuelta alrededor del punto de giro', 'y se pega a la derecha; su hueco queda marcado.'],
    ['Queda un rectángulo de \\(p+q\\) por \\(p-q\\),', 'con la misma área: \\((p+q)(p-q)=p^{2}-q^{2}\\).']];
  /* cota: trazo fino con flecha en los dos extremos y marcas en los bordes */
  function cota(S, x1, y1, x2, y2, col){ var mx = (x1 + x2)/2, my = (y1 + y2)/2, c = S.ctx; dtFlecha(S, mx, my, x1, y1, col, 1); dtFlecha(S, mx, my, x2, y2, col, 1); }
  function caja(S, x0, y0, x1, y1, col, fill, dash, w){ var c = S.ctx; if (fill && !A2REC) S.poly([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], {fill:fill, alpha:0.22}); c.strokeStyle = col; c.lineWidth = w || 2; c.setLineDash(dash || []); c.strokeRect(S.X(x0), S.Y(y1), S.X(x1) - S.X(x0), S.Y(y0) - S.Y(y1)); c.setLineDash([]); }
  function DIB(S, v, clave){
    var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = a2Etq(S, PZ, clave, NOG), c = S.ctx, a, t, i;
    function ap(n){ return a2Ap(k, u, n); } function tr(n, lo, hi){ return a2Tr(k, u, n, lo, hi); }
    var g = A2ANCHO ? 0.75 : 0.9, gx = A2ANCHO ? 0.75 : 0.75;   /* separación de las cotas (gx: las verticales) */
    /* paso 1: el cuadrado grande, con sus cotas p */
    var m5 = tr(5, 0.3, 0.7);   /* paso 5: los bordes que quedan adentro del rectángulo nuevo se adelgazan, pero no se borran */
    a = tr(1, 0, 0.5); if (a > 0){ c.globalAlpha = a; c.strokeStyle = C.ink; c.lineWidth = 2; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(P), S.Y(D)); c.lineTo(S.X(P), S.Y(P)); c.lineTo(S.X(0), S.Y(P)); c.lineTo(S.X(0), S.Y(0)); c.lineTo(S.X(P), S.Y(0)); c.stroke();
      c.lineWidth = 2 - 0.8*m5; c.beginPath(); c.moveTo(S.X(P), S.Y(0)); c.lineTo(S.X(P), S.Y(D)); c.stroke(); c.globalAlpha = 1; }   /* el cuadrado de lado p */
    if (ap(1) > 0.5){ cota(S, 0, -g, P, -g, C.ink); T.L('CP1', P/2, -g, -50, 0, 0, {seg:[0, -g, P, -g]}); cota(S, -gx, 0, -gx, P, C.ink); T.L('CP2', -gx, P/2, -50, 0, 0, {seg:[-gx, 0, -gx, P]}); }
    /* paso 2: el cuadrado chico de la esquina (se saca: queda su hueco, con trazos) y la L */
    a = tr(2, 0, 0.5);
    if (a > 0){ c.globalAlpha = a; if (!A2REC){ if (ap(4) > 0) S.poly([[0, 0], [P, 0], [P, D], [0, D]], {fill:C.alt, alpha:0.18}); else S.poly([[0, 0], [P, 0], [P, D], [D, D], [D, P], [0, P]], {fill:C.alt, alpha:0.18}); } caja(S, D, D, P, P, C.sec, null, [6, 4], 1.6); c.globalAlpha = 1; }
    if (ap(2) > 0.5){ cota(S, D, P + g, P, P + g, C.sec); T.L('CQ1', D + QQ/2, P + g, -50, 0, 0, {seg:[D, P + g, P, P + g]}); cota(S, P + gx, D, P + gx, P, C.sec); T.L('CQ2', P + gx, D + QQ/2, -50, 0, 0, {seg:[P + gx, D, P + gx, P]});
      T.L('AQ', D + QQ/2 - 0.15, D + QQ/2 - 0.15, -50, 0, 0); T.L('AL', 1.5 + 1.0*m5, D/2, -50, 0, 0); }   /* en el paso 5 va al centro del rectángulo de p + q por p − q */   /* el área de la L; en el paso 5, la del rectángulo que forman sus trozos */
    /* paso 3: el corte (línea burdeo segmentada) y las cotas p − q */
    a = tr(3, 0, 0.5); if (a > 0){ c.strokeStyle = C.tan; c.lineWidth = 2; c.setLineDash([7, 5]); c.beginPath(); c.moveTo(S.X(0), S.Y(D)); c.lineTo(S.X(D*a), S.Y(D)); c.stroke(); c.setLineDash([]); }
    if (ap(3) > 0.5){ cota(S, 0, P + g, D, P + g, C.alt); T.L('CR1', D/2, P + g, -50, 0, 0, {seg:[0, P + g, D, P + g]}); cota(S, -2*gx, 0, -2*gx, D, C.alt); T.L('CR2', -2*gx, D/2, -100, -11, 0, {seg:[-2*gx, 0, -2*gx, D], fijo:true}); }   /* al costado de la cota, a media altura */
    /* paso 4: el rectángulo de la izquierda (p − q por q) gira un cuarto de vuelta (contra los punteros del reloj) y se pega a la derecha del de abajo */
    /* giro de un cuarto de vuelta, contra los punteros del reloj, alrededor del punto de giro (p, p): lleva [0, p − q] × [p − q, p] a [p, p + q] × [0, p − q] */
    t = tr(4, 0.1, 0.9);
    if (ap(4) > 0){ caja(S, 0, D, D, P, C.alt, null, [3, 3], 1.2);   /* su hueco */
      var th = Math.PI/2*t, pts = [], mg = tr(5, 0.3, 0.7);
      [[0, D], [D, D], [D, P], [0, P]].forEach(function(q){ var dx = q[0] - P, dy = q[1] - P; pts.push([P + dx*Math.cos(th) - dy*Math.sin(th), P + dx*Math.sin(th) + dy*Math.cos(th)]); });
      if (!A2REC) S.poly(pts, {fill:C.alt, alpha:0.18}); S.poly(pts, {color:C.alt, width:2 - 0.8*mg});   /* paso 5: sus bordes quedan, más finos: separan los dos trozos de la L */
      var ra = A2ANCHO ? 0.55 : 0.7, a0 = Math.PI*1.06, a1 = Math.PI*1.36, arc = [], kk; for (kk = 0; kk <= 24; kk++){ var aa = a0 + (a1 - a0)*kk/24; arc.push([P + ra*Math.cos(aa), P + ra*Math.sin(aa)]); }
      S.poly(arc, {color:C.alt, width:1.6, open:true}); dtFlecha(S, arc[22][0], arc[22][1], P + ra*Math.cos(a1 + 0.12), P + ra*Math.sin(a1 + 0.12), C.alt, 1.6);   /* flecha curva: sentido del giro */
      c.fillStyle = C.alt; c.beginPath(); c.arc(S.X(P), S.Y(P), 4.2, 0, 6.2832); c.fill(); T.L('PV', P, P, -50, 0, 0, {r:4.2}); }
    /* paso 5: el rectángulo largo, con sus cotas p + q y p − q */
    if (ap(5) > 0.3){ caja(S, 0, 0, P + QQ, D, C.rise, null, null, 2.6); cota(S, P, -g, P + QQ, -g, C.sec); T.L('CQ3', P + QQ/2, -g, -50, 0, 0, {seg:[P, -g, P + QQ, -g]}); cota(S, 0, -2*g, P + QQ, -2*g, C.rise); T.L('CS', (P + QQ)/2, -2*g, -50, 0, 0, {seg:[0, -2*g, P + QQ, -2*g]});
      cota(S, P + QQ + gx, 0, P + QQ + gx, D, C.alt); T.L('CR3', P + QQ + gx, D/2, 0, 11, 0, {seg:[P + QQ + gx, 0, P + QQ + gx, D], fijo:true}); }   /* al costado de la cota, a media altura */
    /* (v002) la lista de lo obtenido salió del lienzo: está en la cuenta de abajo */
    T.fin(); }
  return {
    world:A2ANCHO ? {x0:-2.55, x1:6.95, y0:-2.15, y1:4.55} : {x0:-2.95, x1:7.15, y0:-2.45, y1:4.75}, aspect:A2ANCHO ? 6.7/9.5 : 7.2/10.1,
    aria:'Animación en cinco pasos. Uno: un cuadrado de lado p, con sus cotas p; su área es p al cuadrado. Dos: de su esquina de arriba a la derecha se saca un cuadrado de lado q, que queda dibujado con trazos azules; queda una figura en L de área p al cuadrado menos q al cuadrado. Tres: una línea de corte separa la L en dos rectángulos: el de abajo mide p por p menos q y el de la izquierda mide p menos q por q. Cuatro: el rectángulo de la izquierda gira un cuarto de vuelta, contra los punteros del reloj, alrededor del punto de giro, que es la esquina de arriba a la derecha del cuadrado grande, y se pega a la derecha del de abajo; su hueco queda marcado. Cinco: los dos trozos forman un rectángulo de lados p más q y p menos q, con la misma área: p más q por p menos q es igual a p al cuadrado menos q al cuadrado.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> el cuadrado de lado \\(q\\)</span><span><i class="sw alt"></i> la figura en L, sus partes y el punto de giro</span><span><i class="sw rise"></i> el rectángulo \\(p+q\\) por \\(p-q\\)</span>',
    anim:{run:40000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.25); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ a2Dibuja(S, v, {paso:N, u:1}, 'cuad', DIB, PZ, NOG); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + (TXT[k - 1][1] ? ' ' + TXT[k - 1][1] : ''); },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '\\text{cuadrado de lado }p' + Q + '\\text{área: lado por lado}' + Q + 'p\\cdot p=p^{2}' + Q + '\\text{con }p=3:\\ 3\\cdot 3=9',
      '\\text{se saca el cuadrado de lado }q' + Q + '\\text{área: }q\\cdot q=q^{2}' + Q + '\\text{con }q=2:\\ 2\\cdot 2=4' + Q + '\\text{queda la L: }p^{2}-q^{2}' + Q + '\\text{con números: }9-4=5',
      '\\text{la L, en dos rectángulos:}' + Q + '\\text{abajo: }p\\text{ por }p-q' + Q + '\\text{izquierda: }p-q\\text{ por }q' + Q + '\\text{con números, resta: }3-2=1' + Q + '\\text{área de abajo: }3\\cdot 1=3' + Q + '\\text{área de la izquierda: }1\\cdot 2=2' + Q + '\\text{suma: }3+2=5',
      '\\text{el de la izquierda gira}' + Q + '\\text{un cuarto de vuelta}' + Q + '\\text{alrededor del punto de giro:}' + Q + '\\text{ahora mide }q\\text{ por }p-q' + Q + '\\text{se pega a la derecha}' + Q + '\\text{(girarlo no cambia su área)}' + Q + '\\text{donde estaba, queda su hueco}',
      '\\text{base: }p+q\\text{; altura: }p-q' + Q + '\\text{área: base por altura}' + Q + '(p+q)(p-q)' + Q + '\\text{son los dos trozos de la L}' + Q + '\\text{(la línea fina verde los separa):}' + Q + '\\text{es la misma área de la L:}' + Q + '(p+q)(p-q)=p^{2}-q^{2}' + Q + '\\text{con números: }(3+2)(3-2)' + Q + '\\text{suma: }3+2=5' + Q + '\\text{resta: }3-2=1' + Q + '\\text{producto: }5\\cdot 1=5' + Q + '\\text{y la L: }9-4=5' + Q + '\\text{(la figura pide }p\\gt q\\gt 0\\text{;}' + Q + '\\text{el álgebra vale siempre)}']; return dtPasos(R.slice(0, k)); }
  };
})());

/* Escena 3 (rac-vivo, número ↔ figura): f(x) = (x − 9)/(√x − 3), raíz en el denominador. Su gráfica es la curva y = √x + 3 sin el punto de x = 9 (hueco).
   Un punto se acerca a 9 por la izquierda (azul) y por la derecha (burdeo), en valores con raíz exacta; el deslizador «x» elige uno de los nueve valores. Por pasos */
OA.scene('rac-vivo', (function(){
  var N = 5, Q = '\\\\&\\qquad ', NOG = {LM:1};
  var TT = [2.5, 2.8, 2.9, 2.95, 3, 3.1, 3.2, 3.3, 3.5];   /* raíces exactas: x = t·t */
  var M = A2ANCHO ? lmMarco(0, 0, 12, 8.6, 0, 13, 0, 11) : lmMarco(0, 0, 11.2, 18, 0, 13, 0, 10.6);   /* arriba de la curva, filas para las coordenadas de cada parada */
  function fx(x){ return Math.sqrt(x) + 3; }
  function X(i){ return Math.round(TT[i]*TT[i]*1e6)/1e6; }
  /* orden de ubicación: primero el hueco y su punto, que no se mueven (en la medición no se dibujan las punteadas del punto elegido, para que no cambien de lugar con el deslizador); después el punto elegido */
  var PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['P9', '(9;\\ 6)', '(9; 6)', 'diff'], ['LF', A2ANCHO ? 'y=\\dfrac{x-9}{\\sqrt{x}-3}\\ \\ \\left(\\text{en }9:\\ \\dfrac{0}{0}\\right)' : '\\begin{gathered}y=\\dfrac{x-9}{\\sqrt{x}-3}\\\\ \\left(\\text{en }9:\\ \\dfrac{0}{0}\\right)\\end{gathered}', 'y = (x − 9)/(√x − 3) (en 9: 0/0)', ''], ['LG', 'y=\\sqrt{x}+3', 'y = √x + 3', 'c-alt']];
  TT.forEach(function(t, i){ if (i !== 4) PZ.push(['V' + i, '(' + lmN(X(i), 4) + ';\\ ' + lmN(t + 3, 2) + ')', '(' + lmT(X(i), 4) + '; ' + lmT(t + 3, 2) + ')', i < 4 ? 'c-sec' : 'c-tan']); });
  PZ.push(['HU', '\\text{hueco: }f(9)\\text{ no existe}', 'hueco: f(9) no existe', '']); PZ.push(['LM', A2ANCHO ? '\\displaystyle\\lim_{\\textstyle x\\to 9}\\dfrac{x-9}{\\sqrt{x}-3}=6' : '\\begin{gathered}\\lim_{\\textstyle x\\to 9}\\dfrac{x-9}{\\sqrt{x}-3}\\\\ =6\\end{gathered}', 'lím x→9 (x − 9)/(√x − 3) = 6', 'diff']);
  var TXT = [['La curva del cociente: en \\(x=9\\) reemplazar', 'da \\(\\dfrac{0}{0}\\), y ahí tiene un hueco.'],
    ['Con el conjugado del denominador queda \\(\\sqrt{x}+3\\)', '(verde): la misma curva salvo en \\(9\\), donde tiene el punto \\((9;\\ 6)\\).'],
    ['Un punto azul se acerca a \\(9\\) por la izquierda:', 'su altura se acerca a \\(6\\).'],
    ['Un punto burdeo se acerca a \\(9\\) por la derecha:', 'su altura también se acerca a \\(6\\).'],
    ['En \\(x=9\\) el cociente no existe, pero el límite', 'existe: es \\(6\\), la altura del hueco.']];
  /* el deslizador «x» va por los nueve valores (índice 0 a 8); en la animación se mueve sin saltos y se detiene en cada uno */
  function seg(z, a, b){ var tr = [0.12, 0.3, 0.4, 0.58, 0.68, 0.86], L = [a, a + (b - a)/3, a + 2*(b - a)/3, b], i; if (z <= tr[0]) return L[0]; for (i = 0; i < 3; i++){ if (z <= tr[2*i + 1]) return L[i] + (L[i + 1] - L[i])*dtSuave((z - tr[2*i])/(tr[2*i + 1] - tr[2*i])); if (i < 2 && z <= tr[2*i + 2]) return L[i + 1]; } return L[3]; }
  function DIB(S, v, clave){
    var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = a2Etq(S, PZ, clave, NOG), c = S.ctx, mu = C.muted || '#6b6b6b', a, t, i, ps = v.pos == null ? 0 : v.pos, pi = Math.round(ps), quieto = Math.abs(ps - pi) < 0.02;
    function ap(n){ return a2Ap(k, u, n); } function tr(n, lo, hi){ return a2Tr(k, u, n, lo, hi); }
    a2Ejes(S, M, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], A2ANCHO ? [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [3, 6, 12], A2ANCHO ? [2, 4, 8, 10] : [2, 4, 8, 10]);
    T.L('EX', M.gx(13), M.gy(0), 0, 8, 0, {r:6}); T.L('EY', M.gx(0), M.gy(A2ANCHO ? 11 : 10.6), 0, 8, 0, {r:6});
    /* paso 1: la curva del cociente, con hueco en 9 */
    t = tr(1, 0, 0.6); if (t > 0) lmCurva(S, M, function(x){ return Math.abs(x - 9) < 1e-9 ? NaN : (x - 9)/(Math.sqrt(x) - 3); }, 0, 13*t, C.ink, 3);
    /* paso 2: la simplificada, segmentada verde, y su punto (9; 6) */
    t = tr(2, 0, 0.6); if (t > 0) lmCurva(S, M, fx, 0, 13*t, C.alt, 2.4, [8, 6]);
    if (ap(1) > 0.6){ T.L('LF', M.gx(3.5), M.gy(fx(3.5)), -50, 0, 0, {seg:[M.gx(2), M.gy(fx(2)), M.gx(5.5), M.gy(fx(5.5))]}); }   /* nombra la curva: su trazo entre 2 y 5,5 (casi recto) */
    if (ap(2) > 0.6){ lmSeg(S, M, 9, 0, 9, 6, mu, 1); a2Marca(S, M, 9, C.rise); c.strokeStyle = C.rise; c.lineWidth = 1.6; c.beginPath(); c.moveTo(S.X(M.gx(0)) - 5, S.Y(M.gy(6))); c.lineTo(S.X(M.gx(0)) + 5, S.Y(M.gy(6))); c.stroke(); a2Tx(S, '9', S.X(M.gx(9)), S.Y(M.gy(0)) + a2Fs(S)*0.5 + 6, C.rise); a2Tx(S, '6', S.X(M.gx(0)) - 7, S.Y(M.gy(6)), C.rise, 'right'); T.L('LG', M.gx(1.2), M.gy(fx(1.2)), -50, 0, 0); }
    /* pasos 3 y 4: el punto que se acerca, con marcas en los valores ya recorridos */
    /* coordenadas de cada parada, en filas arriba de la curva: la parada más cercana a 9 va más arriba; cada rótulo con su línea guía vertical, que no cruza nada */
    var ST = A2ANCHO ? 30 : 25, YT = S.Y(M.gy(A2ANCHO ? 10.85 : 10.3)), HH = A2ANCHO ? 11 : 10;
    function vlab(i){ var px = S.X(M.gx(X(i))), py = S.Y(M.gy(TT[i] + 3)), k = i < 4 ? 3 - i : i - 5, ry = YT + (k + 1)*ST, iz = i < 4, g = [px, py - (Math.abs(px - S.X(M.gx(9))) < 11 ? 15 : 6), px, ry + HH];   /* junto a 9, la guía parte sobre el anillo */
      a2GuiaS(S, g); T.L('V' + i, M.gx(X(i)), M.gy(TT[i] + 3), iz ? -100 : 0, iz ? -2 : 2, ry - py, {fijo:true, r:3.4, g:g}); }
    function marca(i, col){ lmPunto(S, M, X(i), TT[i] + 3, col, true, A2REC ? 4.6 : 3.4);   /* al medir, del tamaño del punto que se mueve */
      vlab(i); }   /* cada parada con sus coordenadas, que quedan hasta el final */
    if (ap(3) > 0){ for (i = 0; i < 4; i++) if (k > 3 || i <= ps + 1e-6) marca(i, C.sec); }
    if (ap(4) > 0){ for (i = 5; i < 9; i++) if (k > 4 || i >= ps - 1e-6) marca(i, C.tan); }
    if (k >= 3){ var tt = ps <= 4 ? TT[Math.floor(ps)] + (TT[Math.min(8, Math.floor(ps) + 1)] - TT[Math.floor(ps)])*(ps - Math.floor(ps)) : TT[Math.floor(ps)] + (TT[Math.min(8, Math.floor(ps) + 1)] - TT[Math.floor(ps)])*(ps - Math.floor(ps)), xx = tt*tt, yy = tt + 3, col = ps < 3.999 ? C.sec : (ps > 4.001 ? C.tan : C.rise);
      if (!(quieto && pi === 4)){ if (!A2REC) lmSeg(S, M, xx, 0, xx, yy, col, 1, [3, 3]);   /* punteada al eje x; la altura se lee en el rótulo del punto */ a2Marca(S, M, xx, col); lmPunto(S, M, xx, yy, col, false, 3.6); } }
    /* en la medición se dibujan las ocho punteadas posibles del punto elegido: así ningún rótulo queda donde pasará una, y los rótulos fijos no cambian de lugar con el deslizador */
    if (A2REC) for (i = 0; i < 9; i++) if (i !== 4) lmSeg(S, M, X(i), 0, X(i), TT[i] + 3, C.ink, 1, 0);
    /* el hueco (paso 1) y el punto lleno de la simplificada (paso 2) */
    if (ap(1) > 0.6 && ap(2) <= 0.6) lmPunto(S, M, 9, 6, C.ink, true, 4.2);
    /* el hueco, rotulado (queda hasta el final): en la fila de arriba, a la izquierda de la guía vertical que sube desde x = 9; (9; 6) va a la derecha de la misma guía */
    var p9 = [S.X(M.gx(9)), S.Y(M.gy(6)) - 12, S.X(M.gx(9)), YT + HH];
    if (ap(1) > 0.6){ a2GuiaS(S, p9); T.L('HU', M.gx(9), M.gy(6), -100, -3, YT - S.Y(M.gy(6)), {fijo:true, r:10, g:p9}); }
    if (ap(2) > 0.6){ lmPunto(S, M, 9, 6, C.ink, true, 5.2); lmPunto(S, M, 9, 6, C.rise, false, 3.2); T.L('P9', M.gx(9), M.gy(6), 0, 3, YT - S.Y(M.gy(6)), {fijo:true, r:10, g:p9}); }   /* arriba de todas las filas, a la derecha de la guía */

    if (ap(5) > 0.2) prAnillo(S, M, 9, 6, C.rise, 9);
    if (ap(5) > 0.5) T.L('LM', M.gx(5.2), M.gy(2.0), -50, 0, 0);
    T.fin(); }
  /* la altura de cada parada, una operación por línea: raíz y suma (con la simplificada, paso 2) */
  function alt(L){ return L.map(function(i){ var t = TT[i], xs = lmN(X(i), 4), ts = lmN(t, 2); return Q + 'x=' + xs + '\\text{, raíz: }\\sqrt{' + xs + '}=' + ts + Q + '\\text{suma: }' + ts + '+3=' + lmN(t + 3, 2); }).join(''); }
  function cuenta(i){ var t = TT[i], x = X(i), xs = lmN(x, 4), ts = lmN(t, 2), nn = Math.round((x - 9)*1e6)/1e6, dd = Math.round((t - 3)*100)/100, fs = lmN(t + 3, 2);
    if (i === 4) return ['\\text{caso límite: }x=9' + Q + '\\text{arriba: }9-9=0' + Q + '\\sqrt{9}=3\\text{, porque }3\\cdot 3=9' + Q + '\\text{abajo: }3-3=0' + Q + '\\text{queda }\\tfrac{0}{0}\\text{: el cociente no existe}' + Q + '\\text{simplificada: }\\sqrt{9}+3=3+3' + Q + '\\text{suma: }3+3=6'];
    return ['\\text{elegido: }x=' + xs + Q + '\\text{raíz: }\\sqrt{' + xs + '}=' + ts + Q + '\\text{porque }' + ts + '\\cdot ' + ts + '=' + xs + Q + '\\text{arriba: }' + xs + '-9=' + lmN(nn, 4) + Q + '\\text{abajo: }' + ts + '-3=' + lmN(dd, 2) + Q + '\\text{división: }\\dfrac{' + lmN(nn, 4) + '}{' + lmN(dd, 2) + '}=' + fs + Q + (t < 3 ? '\\text{(dos negativos: da positivo)}' + Q : '') + '\\text{simplificada: }' + ts + '+3=' + fs + Q + '\\text{distancia a }6:\\ ' + (t < 3 ? '6-' + fs : fs + '-6') + '=' + lmN(Math.abs(t - 3), 2)]; }
  return {
    world:A2ANCHO ? {x0:-0.9, x1:13.9, y0:-0.75, y1:8.95} : {x0:-1.3, x1:13.9, y0:-0.9, y1:18.4}, aspect:A2ANCHO ? 9.7/14.8 : 19.3/15.2,
    aria:'Animación en cinco pasos y un deslizador. Uno: la curva y igual a x menos 9 partido por raíz de x menos 3, con un hueco en x igual a 9, porque ahí reemplazar da 0 partido por 0. Dos: encima, segmentada verde, la función simplificada y igual a raíz de x más 3, que llena el hueco con el punto 9 punto y coma 6. Tres: un punto azul se acerca a 9 por la izquierda, en x igual a 6,25; 7,84; 8,41 y 8,7025; su altura se acerca a 6. Cuatro: un punto burdeo se acerca por la derecha, en x igual a 12,25; 10,89; 10,24 y 9,61. Cinco: el límite cuando x tiende a 9 es 6. El deslizador x elige uno de los nueve valores, y la cuenta de abajo hace la división para ese valor.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}, {id:'pos', tex:'x', min:0, max:8, step:1, value:0}],
    legend:'<span><i class="sw alt"></i> la simplificada \\(\\sqrt{x}+3\\)</span><span><i class="sw sec"></i> desde la izquierda</span><span><i class="sw tan"></i> desde la derecha</span><span><i class="sw rise"></i> el punto \\((9;\\ 6)\\) y el límite</span>',
    anim:{run:56000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N), k = 1 + Math.floor(t), z = dtSuave(Math.min(1, (t - Math.floor(t))*1.15)); v.q = p; v.paso = k; v.u = dtSuave((t - Math.floor(t))*1.25);
      v.pos = k < 3 ? 0 : (k === 3 ? seg(z, 0, 3) : (k === 4 ? seg(z, 8, 5) : 5 - dtSuave(Math.min(1, z*2.5)))); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ a2Dibuja(S, v, {paso:N, u:1, pos:0}, 'vivo', DIB, PZ, NOG); },   /* los rótulos no dependen del valor elegido */
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), ps = v.pos == null ? 0 : v.pos, R = [
      'f(x)=\\dfrac{x-9}{\\sqrt{x}-3}' + Q + '\\text{raíz: existe si }x\\ge 0' + Q + '\\text{abajo: }\\sqrt{x}-3\\ne 0' + Q + '\\text{recuadro de la raíz: }x\\ne 9' + Q + '\\text{en }x=9\\text{, arriba: }9-9=0' + Q + '\\sqrt{9}=3\\text{, porque }3\\cdot 3=9' + Q + '\\text{abajo: }3-3=0' + Q + '\\text{queda }\\tfrac{0}{0}',
      '\\text{conjugado del denominador:}' + Q + '\\sqrt{x}+3\\ge 3\\text{: no es }0' + Q + '\\text{se amplifica por él:}' + Q + 'f(x)=\\dfrac{(x-9)(\\sqrt{x}+3)}{(\\sqrt{x}-3)(\\sqrt{x}+3)}' + Q + '\\text{abajo, diferencia de cuadrados:}' + Q + '=\\dfrac{(x-9)(\\sqrt{x}+3)}{(\\sqrt{x})^{2}-3^{2}}' + Q + '\\text{definición de raíz: }(\\sqrt{x})^{2}=x' + Q + '=\\dfrac{(x-9)(\\sqrt{x}+3)}{x-3^{2}}' + Q + '\\text{cuadrado: }3\\cdot 3=9' + Q + '=\\dfrac{(x-9)(\\sqrt{x}+3)}{x-9}' + Q + '\\text{abajo, por }1\\text{:}' + Q + '=\\dfrac{(x-9)(\\sqrt{x}+3)}{(x-9)\\cdot 1}' + Q + '\\text{se simplifica }x-9\\text{ (}x\\ne 9\\text{):}' + Q + '=\\dfrac{\\sqrt{x}+3}{1}' + Q + '\\text{dividir por }1\\text{ no lo cambia:}' + Q + '=\\sqrt{x}+3',
      '\\text{por la izquierda: la altura}' + Q + '\\text{con la simplificada (}x\\ne 9\\text{)}' + alt([0, 1, 2, 3]),
      '\\text{por la derecha: la altura}' + Q + '\\text{con la simplificada (}x\\ne 9\\text{)}' + alt([8, 7, 6, 5]) + Q + '\\text{las dos listas se acercan a }6',
      '\\text{funciones iguales: }f(x)=\\sqrt{x}+3' + Q + '\\text{si }x\\ge 0\\text{ y }x\\ne 9\\text{; con }r=9\\text{,}' + Q + '\\text{si }0\\lt|x-9|\\lt 9\\text{:}' + Q + '\\lim_{x\\to 9}f(x)=\\lim_{x\\to 9}(\\sqrt{x}+3)' + Q + '\\text{propiedad de la suma:}' + Q + '=\\lim_{x\\to 9}\\sqrt{x}+\\lim_{x\\to 9}3' + Q + '\\text{límite de la raíz (}c=9\\gt 0\\text{):}' + Q + '=\\sqrt{9}+\\lim_{x\\to 9}3' + Q + '\\text{límite de la constante:}' + Q + '=\\sqrt{9}+3' + Q + '\\sqrt{9}=3:\\ =3+3' + Q + '\\text{suma: }=6' + Q + '\\text{en }x=9\\text{ el cociente no existe,}' + Q + '\\text{pero el límite sí: es }6'];
      var out = dtPasos(R.slice(0, k)); if (k >= 3 && Math.abs(ps - Math.round(ps)) < 0.02) out.push(['', '\\begin{aligned}&\\textbf{Con el deslizador:}' + Q + cuenta(Math.round(ps))[0] + '\\end{aligned}']); return out; }
  };
})());
