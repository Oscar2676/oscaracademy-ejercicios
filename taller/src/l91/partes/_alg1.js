/* L31 H01 · ayudantes propios (prefijo a1). Copia, con otro prefijo, de los ayudantes de L30 H11 (tg*): trazos en coordenadas del mundo, letra de 15 px (13 px en teléfono) y ubicación de rótulos por medición */
var A10 = lmMarco(0, 0, 1, 1, 0, 1, 0, 1);   /* marco identidad: las coordenadas del marco son las del mundo */
function a1Seg(S, x1, y1, x2, y2, col, w, dash){ lmSeg(S, A10, x1, y1, x2, y2, col, w, dash); }
function a1Pt(S, x, y, col, r, hueco){ lmPunto(S, A10, x, y, col, hueco, r); }
/* v003 (regla H17): el lienzo lleva solo el gráfico, a todo el ancho. En pantalla ancha (600 px o más) el dibujo es apaisado; en teléfono, el mismo dibujo más alto, para que el círculo no quede chico. «Qué muestra», la frase de cada paso y la cuenta numerada van fuera del lienzo, debajo (HTML). Letra del lienzo: 15 px (13 px en teléfono) */
var A1ANCHO = typeof window === 'undefined' || !window.innerWidth || window.innerWidth >= 600;
function a1Fs(S){ return S.w >= 600 ? 15 : 13; }
/* número o palabra en el lienzo, con fondo opcional, en píxeles */
function a1Tx(S, t, px, py, col, al, fondo){ var c = S.ctx, fs = a1Fs(S), w; c.font = '600 ' + fs + 'px "Source Sans 3", system-ui, sans-serif'; c.textBaseline = 'middle'; c.textAlign = al || 'center'; if (fondo){ w = c.measureText(t).width; c.globalAlpha = 0.9; c.fillStyle = S.C.bg || '#fff'; c.fillRect((al === 'left' ? px : (al === 'right' ? px - w : px - w/2)) - 3, py - fs*0.5 - 2, w + 6, fs + 4); c.globalAlpha = 1; } c.fillStyle = col || S.C.muted || '#6b6b6b'; c.fillText(t, px, py); }
/* v005 (preguntas 12 y 18): ubicación de los rótulos por medición. Cada escena se dibuja primero en su estado final (último paso: nada se borra, así que todo lo anterior está ahí) y se mira el lienzo píxel a píxel. Cada rótulo queda a 6 px o más de todo trazo y de todo otro rótulo, y a 12 px o menos de lo que nombra (el punto (x, y) que se le da). Si eso no se puede, va donde su línea guía hasta lo que nombra no cruce ningún trazo ni rótulo (la más corta). La ubicación se guarda y vale para todos los pasos. Los rótulos que no nombran un punto (fórmulas y frases, A1NOG) solo cuidan los 6 px */
var A1C = {}, A1REC = null, A1FIJO = false, A1GAP = 6, A1CERCA = 12;
var A1NOG = {};   /* los rótulos cuyo id empieza con F son fórmulas o frases que no nombran un punto: sin línea guía */
function a1NoG(id){ return A1NOG[id] || /^F/.test(id); }
function a1Etq(S, PZ, clave){ var on = {}, esc = String(clave).split('|')[0].replace(/\d+$/, '');
  if (typeof window !== 'undefined' && !A1REC){ window.A1OBJ = window.A1OBJ || {}; window.A1OBJ[esc] = {}; }   /* para la medición (qa): qué nombra cada rótulo y su guía */
  return { L:function(id, x, y, ax, dx, dy, ob){ var px = S.X(x) + (dx || 0), py = S.Y(y) + (dy || 0), q, sg = ob && ob.seg ? [S.X(ob.seg[0]), S.Y(ob.seg[1]), S.X(ob.seg[2]), S.Y(ob.seg[3])] : null, ro = ob && ob.r ? ob.r : 0; ax = ax == null ? -50 : ax;   /* ob: lo que nombra, si no es solo el punto (x, y): {r: radio en px de su marca} o {seg: trazo [x0, y0, x1, y1] del mundo} */
      if (A1REC){ A1REC.push({id:id, px:px, py:py, ax:ax, ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, fijo:A1FIJO}); A1FIJO = false; return; }
      q = A1C[clave] && A1C[clave][id]; if (q && q.oculto) return;
      if (q){ px += q.dx; py += q.dy; if (q.g) a1GuiaS(S, q.g); }
      if (typeof window !== 'undefined' && window.A1OBJ) window.A1OBJ[esc][id] = {ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, g:q && q.g ? q.g : null, nog:a1NoG(id)};
      on[id] = 1; S.lab(id, px, py, ax, -50, true); },
    fin:function(){ if (A1REC) return; PZ.forEach(function(e){ if (!on[e[0]]) S.lab(e[0], 0, 0, 0, 0, false); }); } }; }
/* línea guía ya calculada: g = [x0, y0, x1, y1] */
function a1GuiaS(S, g){ var c = S.ctx; if (typeof window !== 'undefined' && window.A1MIDE) return; c.strokeStyle = S.C.muted || '#6b6b6b'; c.lineWidth = 0.9; c.setLineDash([]); c.beginPath(); c.moveTo(g[0], g[1]); c.lineTo(g[2], g[3]); c.stroke(); }
function a1Dibuja(S, v, vf, clave, DIB, PZ){ var c = S.ctx, cv = c.canvas, plot = cv.parentNode, labs = plot ? plot.querySelectorAll('.lab') : [], firma = 0, i;
  for (i = 0; i < labs.length; i++) firma += labs[i].offsetWidth*7 + labs[i].offsetHeight;
  clave = clave + '|' + Math.round(S.w) + '|' + firma;
  if (!A1C[clave] && labs.length === PZ.length && typeof document !== 'undefined'){
    A1REC = []; DIB(S, vf, clave); var req = A1REC; A1REC = null;
    var dpr = cv.width/S.w, W = cv.width, H = cv.height, d = c.getImageData(0, 0, W, H).data, INK = new Uint8Array(W*H), I = new Int32Array((W + 1)*(H + 1)), x, y, j, fila;
    for (y = 0; y < H; y++){ fila = 0; for (x = 0; x < W; x++){ j = (y*W + x)*4; INK[y*W + x] = d[j + 3] > 60 && !(d[j] > 235 && d[j + 1] > 235 && d[j + 2] > 235) ? 1 : 0; fila += INK[y*W + x]; I[(y + 1)*(W + 1) + x + 1] = I[y*(W + 1) + x + 1] + fila; } }
    function tinta(l, t, r, b){ l = Math.max(0, Math.floor(l*dpr)); t = Math.max(0, Math.floor(t*dpr)); r = Math.min(W, Math.ceil(r*dpr)); b = Math.min(H, Math.ceil(b*dpr)); if (r <= l || b <= t) return 0; return I[b*(W + 1) + r] - I[t*(W + 1) + r] - I[b*(W + 1) + l] + I[t*(W + 1) + l]; }
    var idx = {}; PZ.forEach(function(e, n){ idx[e[0]] = n; });
    var puestos = [], guias = [], res = {}, G = A1GAP;
    function caja(q, ox, oy){ var e = labs[idx[q.id]], w = e.offsetWidth, h = e.offsetHeight, l = q.px + ox + q.ax/100*w, t = q.py + oy - h/2; return [l, t, l + w, t + h]; }
    function dcaja(b, x0, y0){ var dx = Math.max(b[0] - x0, 0, x0 - b[2]), dy = Math.max(b[1] - y0, 0, y0 - b[3]); return Math.hypot(dx, dy); }
    function dobj(b, q){ var m = dcaja(b, q.ox, q.oy), k; if (q.seg) for (k = 0; k <= 40; k++) m = Math.min(m, dcaja(b, q.seg[0] + (q.seg[2] - q.seg[0])*k/40, q.seg[1] + (q.seg[3] - q.seg[1])*k/40)); return m - (q.r || 0); }
    function enGuia(b){ for (var n = 0; n < guias.length; n++){ var g = guias[n], k; for (k = 0; k <= 20; k++){ var gx = g[0] + (g[2] - g[0])*k/20, gy = g[1] + (g[3] - g[1])*k/20; if (gx > b[0] - 3 && gx < b[2] + 3 && gy > b[1] - 3 && gy < b[3] + 3) return true; } } return false; }
    function libre(b){ if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return false; if (tinta(b[0] - G - 0.5, b[1] - G - 0.5, b[2] + G + 0.5, b[3] + G + 0.5) > 0) return false;
      for (var n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G + 1 && p[0] < b[2] + G + 1 && b[1] < p[3] + G + 1 && p[1] < b[3] + G + 1) return false; } return !enGuia(b); }   /* v002: entre rótulos, 1 px de margen sobre los 6 (redondeos de MathJax) */
    /* guía del objeto (x0, y0; marca de radio r0) al punto más cercano de la caja b: 5 px libres junto a la marca del objeto y 4 junto al rótulo; no puede pasar por tinta ni por otro rótulo */
    function guia(b, x0, y0, r0){ r0 = r0 || 0; var x1 = Math.max(b[0], Math.min(x0, b[2])), y1 = Math.max(b[1], Math.min(y0, b[3])), L = Math.hypot(x1 - x0, y1 - y0), ux, uy, k, gx, gy, n, p, A, B;
      if (L < 10 + r0) return null; ux = (x1 - x0)/L; uy = (y1 - y0)/L; A = [x0 + ux*(5 + r0), y0 + uy*(5 + r0)];   /* v002: la guía parte 5 px fuera de la marca del objeto (anillo de radio r0), no de su centro */ B = [x1 - ux*4, y1 - uy*4];
      for (k = 0; k <= L; k += 0.7){ gx = A[0] + ux*k; gy = A[1] + uy*k; if (k > L - 9) break; var px = Math.round(gx*dpr), py = Math.round(gy*dpr); if (px < 0 || py < 0 || px >= W || py >= H) return null; if (INK[py*W + px]) return null;
        for (n = 0; n < puestos.length; n++){ p = puestos[n]; if (gx > p[0] - 2 && gx < p[2] + 2 && gy > p[1] - 2 && gy < p[3] + 2) return null; } }
      return [A[0], A[1], B[0], B[1]]; }
    var CAND = []; for (var ry = -90; ry <= 90; ry += 2) for (var rx = -110; rx <= 110; rx += 2) CAND.push([rx, ry]); CAND.sort(function(a, b){ return (a[0]*a[0] + 1.3*a[1]*a[1]) - (b[0]*b[0] + 1.3*b[1]*b[1]); });
    var vistos = {}; req = req.filter(function(q){ if (vistos[q.id] || idx[q.id] == null) return false; vistos[q.id] = 1; return true; });
    req.sort(function(a, b){ return idx[a.id] - idx[b.id]; });   /* se ubican en el orden de la lista de rótulos: primero los principales */
    function costo(b){ var n, k = 0; if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return 1e9; k = tinta(b[0] - G, b[1] - G, b[2] + G, b[3] + G)*10; for (n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G && p[0] < b[2] + G && b[1] < p[3] + G && p[1] < b[3] + G) k += 5000; } return k; }
    /* v003: una corrida ubica los rótulos en un orden dado y cuenta los que no hallaron lugar (paso 3) */
    function corrida(orden){ var fallas = [], largo = 0; puestos = []; guias = []; res = {};
      orden.filter(function(q){ return q.fijo; }).forEach(function(q){ puestos.push(caja(q, 0, 0)); res[q.id] = {dx:0, dy:0}; });
      orden.filter(function(q){ return !q.fijo; }).forEach(function(q){ var n, b, o = null, g = null, mejor = 1e18, kk, ng = a1NoG(q.id);
        for (n = 0; n < CAND.length && !o; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (libre(b) && (ng || dobj(b, q) <= A1CERCA - 1)) o = CAND[n]; }   /* 1) libre y cerca */
        if (!o && !ng) for (n = 0; n < CAND.length; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (!libre(b)) continue; var gg = guia(b, q.ox, q.oy, q.r); if (!gg) continue; kk = Math.hypot(gg[2] - gg[0], gg[3] - gg[1]); if (kk < mejor){ mejor = kk; o = CAND[n]; g = gg; } }   /* 2) libre, con la guía más corta que no cruza nada */
        if (!o){ fallas.push(q.id); mejor = 1e18; for (n = 0; n < CAND.length; n++){ kk = costo(caja(q, CAND[n][0], CAND[n][1])) + Math.abs(CAND[n][0]) + Math.abs(CAND[n][1]); if (kk < mejor){ mejor = kk; o = CAND[n]; } } }   /* 3) el de menos tinta (la medición lo informa) */
        if (g) largo += Math.hypot(g[2] - g[0], g[3] - g[1]);
        puestos.push(caja(q, o[0], o[1])); if (g) guias.push(g); res[q.id] = {dx:o[0], dy:o[1], g:g, caja:caja(q, o[0], o[1])}; });
      return {res:res, fallas:fallas, nota:fallas.length*1e4 + largo}; }
    /* si algún rótulo no halló lugar, se repite pasándolo al frente del orden (hasta 12 veces) y se queda la mejor corrida */
    var orden = req.slice(), mejorC = corrida(orden), intento, cc;
    for (intento = 0; intento < 12 && mejorC.fallas.length && mejorC.fallas.length <= 6; intento++){ var fl = (intento === 0 ? mejorC : cc).fallas; if (!fl.length) break;
      orden = orden.filter(function(q){ return fl.indexOf(q.id) >= 0; }).concat(orden.filter(function(q){ return fl.indexOf(q.id) < 0; }));
      cc = corrida(orden); if (cc.nota < mejorC.nota) mejorC = cc; }
    res = mejorC.res; if (typeof window !== 'undefined') (window.A1FALLAS = window.A1FALLAS || {})[clave] = mejorC.fallas;
    A1C[clave] = res; c.clearRect(0, 0, S.w, S.h); c.fillStyle = S.C.bg; c.fillRect(0, 0, S.w, S.h); }
  DIB(S, v, clave); }

/* Molde común de las escenas de un cociente 0/0 (L31 H01). K: a (lugar), L (límite), win [x0, x1, y0, y1] (ventana matemática), fn, fd, fg (numerador, denominador, función simplificada), xt, yt (marcas de los ejes), XV (vertical del paso 4), pd, pi (valores por los que pasan los puntos que se acercan, por la derecha y por la izquierda), tex (rótulos), TXT (frase de cada paso), R (cuenta de cada paso), aria, legend, run.
   Siete pasos; nada se borra: 1 numerador (azul), 2 denominador (verde) y el 0/0 en a, 3 cociente (burdeo) con su hueco, 4 vertical en XV con las tres alturas rotuladas, 5 función simplificada (naranja segmentada) encima del cociente, 6 dos puntos que se acercan a a (cada valor recorrido, con su x en el eje; su altura está en la cuenta), 7 el límite junto al hueco. xvArr: el número de la vertical del paso 4 va arriba del eje; aiArr: el del punto de la izquierda también. ytx: texto opcional de las marcas del eje vertical. El lienzo lleva solo el gráfico; la frase y la cuenta van debajo (HTML) */
function a1Escena(K){
  if (!A1ANCHO && K.winT){ K.win = K.winT; K.xt = K.xtT || K.xt; }
  if (!A1ANCHO && K.huT) K.tex.hu = K.huT;   /* v003: en teléfono, sin espacio para las coordenadas junto al hueco de alg-conj: solo «hueco» (su altura, 1/2, está en «límite: 1/2» y en la lectura) */
  if (!A1ANCHO && K.tel) Object.keys(K.tel).forEach(function(k){ K[k] = K.tel[k]; });   /* v003: en teléfono, otros puntos de anclaje de los nombres de las curvas (no cambia ningún número) */   /* en teléfono, una ventana más angosta: más píxeles por unidad */
  var N = 7, A = K.a, L = K.L, W = K.win, HW = A1ANCHO ? (K.HW || 4.6) : (K.HWT || 11.5);   /* v002: alto propio por escena (alg-doble, más alta: sus curvas pasan cerca del eje a los dos lados del 0) */
  var M = A1ANCHO ? lmMarco(0.45, 0.5, 9.1, HW - 0.85, W[0], W[1], W[2], W[3]) : lmMarco(0.55, 0.5, 8.95, HW - 0.85, W[0], W[1], W[2], W[3]);
  var PZ = [], esT = function(z){ return K.xt.some(function(w){ return Math.abs(w - z) < 1e-9; }); };
  K.xt.forEach(function(z, i){ PZ.push(['X' + i, lmN(z, 2), lmT(z, 2), '']); });
  K.yt.forEach(function(z, i){ PZ.push(['Y' + i, K.ytx && K.ytx[i] ? K.ytx[i] : lmN(z, 2), lmT(z, 2), '']); });
  PZ = PZ.concat([['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['AD', K.tex.ad, K.tex.ad, ''], ['AI', K.tex.ai, K.tex.ai, '']]);
  /* v002 (R3-5): la x de la vertical del paso 4 queda marcada en el eje si no es ya una marca */
  if (!esT(K.XV)) PZ.push(['XV', K.tex.xv || lmN(K.XV, 2), lmT(K.XV, 2), '']);
  /* v002 (R3-10): los puntos intermedios del paso 6 llevan su x en el eje (si no es ya una marca). Los números de los ejes se ubican antes que los demás rótulos: van pegados a su marca */
  K.pd.forEach(function(q, i){ if (i < K.pd.length - 1 && !esT(q)){ PZ.push(['PD' + i, lmN(q, 2), lmT(q, 2), '']); PZ.push(['PI' + i, lmN(-q, 2), lmT(-q, 2), '']); } });
  /* v003 (R3-2, regla H6): cada punto del paso 6 lleva su altura junto a él (la de la cuenta de abajo). Se ubican después del hueco y del límite y antes que los nombres de las curvas, pegados a su punto. El punto que cae en la vertical del paso 4 ya lleva su altura (el rótulo de la división): no se repite */
  function enXV(q){ return Math.abs(q - K.XV) < 1e-9; }
  PZ = PZ.concat([['HU', K.tex.hu, K.tex.hu, 'c-tan'], ['LM', K.tex.fl, K.tex.fl, 'diff']]);
  K.pd.forEach(function(q, i){ if (!enXV(q)) PZ.push(['HD' + i, K.ht[i], K.ht[i], '']); if (!enXV(K.pi[i])) PZ.push(['HI' + i, K.ht[i], K.ht[i], '']); });
  PZ = PZ.concat([['CN', K.tex.fn, K.tex.fn, 'c-sec'], ['CD', K.tex.fd, K.tex.fd, 'c-alt'], ['ZA', K.tex.z, K.tex.z, ''],
    ['CF', K.tex.ff, K.tex.ff, 'c-tan'], ['VN', K.tex.vn, K.tex.vn, 'c-sec'], ['VD', K.tex.vd, K.tex.vd, 'c-alt'], ['VF', K.tex.vf, K.tex.vf, 'c-tan'], ['CG', K.tex.fg, K.tex.fg, 'diff']]);
  function DIB(S, v, clave){
    var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = a1Etq(S, PZ, clave), c = S.ctx, mu = C.muted || '#6b6b6b', t, x, ppx = S.X(M.gx(1)) - S.X(M.gx(0));
    function ap(n){ return k > n ? 1 : (k === n ? u : 0); }   /* cuánto ha aparecido lo del paso n; nada se borra después */
    function tr(n, lo, hi){ var z = ap(n); return z <= lo ? 0 : (z >= hi ? 1 : (z - lo)/(hi - lo)); }
    function E(id, x, y, ax, dx, dy, ob){ T.L(id, M.gx(x), M.gy(y), ax, dx, dy, ob); }
    /* v003: cada curva se recorta a la ventana: a mitad de un paso la curva a medio dibujar no sale por arriba de la ventana (antes tocaba un rótulo en ese instante) */
    function cur(f, x0, x1, col, w, dash){ var X0 = S.X(M.gx(W[0])), X1 = S.X(M.gx(W[1])), Y0 = S.Y(M.gy(W[3])), Y1 = S.Y(M.gy(W[2])), h = (W[1] - W[0])/900, n = Math.floor((x1 - x0)/h + 1e-9), i, x, y, pen = false;
      if (x1 <= x0) return; c.save(); c.beginPath(); c.rect(Math.min(X0, X1), Math.min(Y0, Y1), Math.abs(X1 - X0), Math.abs(Y1 - Y0)); c.clip();   /* v003: pasos fijos desde el borde izquierdo y recorte a la ventana: la curva a medio dibujar es la misma que al final (antes, a mitad de un paso, llegaba más arriba y tocaba un rótulo) */
      c.strokeStyle = col; c.lineWidth = w || 2; c.setLineDash(dash || []); c.beginPath();
      for (i = 0; i <= n + 1; i++){ x = i <= n ? x0 + i*h : x1; y = f(x); if (!isFinite(y) || Math.abs(y) > 60){ pen = false; continue; } if (pen) c.lineTo(S.X(M.gx(x)), S.Y(M.gy(y))); else { c.moveTo(S.X(M.gx(x)), S.Y(M.gy(y))); pen = true; } }
      c.stroke(); c.setLineDash([]); c.restore(); }
    /* ejes, con sus marcas; los números de las marcas son rótulos (fórmulas dibujadas) */
    dtFlecha(S, M.gx(W[0]), M.gy(0), M.gx(W[1]) + 0.12, M.gy(0), C.ink, 1); dtFlecha(S, M.gx(0), M.gy(W[2]), M.gx(0), M.gy(W[3]) + 0.12, C.ink, 1);
    c.strokeStyle = C.ink; c.lineWidth = 1; c.setLineDash([]);
    K.xt.forEach(function(z, i){ c.beginPath(); c.moveTo(S.X(M.gx(z)), S.Y(M.gy(0)) - 3); c.lineTo(S.X(M.gx(z)), S.Y(M.gy(0)) + 3); c.stroke(); E('X' + i, z, 0, -50, 0, 14, {r:3}); });
    K.yt.forEach(function(z, i){ c.beginPath(); c.moveTo(S.X(M.gx(0)) - 3, S.Y(M.gy(z))); c.lineTo(S.X(M.gx(0)) + 3, S.Y(M.gy(z))); c.stroke(); E('Y' + i, 0, z, -100, -8, 0, {r:3}); });   /* v003 (R3-1): la altura del hueco ya no se numera en el eje vertical: la curva pasa horizontal por el hueco y el número quedaba despegado de su marca. Sus coordenadas van en el rótulo «hueco» */
    E('EX', W[1], 0, -100, 4, -14); E('EY', 0, W[3], -100, -8, 6);
    /* paso 1: el numerador (azul) */
    t = tr(1, 0, 0.7); if (t > 0) cur(K.fn, W[0], W[0] + (W[1] - W[0])*t, C.sec, 3);
    if (ap(1) > 0.7) E('CN', K.xn, K.fn(K.xn), -50, 0, -16, {r:1.5});
    /* paso 2: el denominador (verde) y el 0/0 en a */
    t = tr(2, 0, 0.6); if (t > 0) cur(K.fd, W[0], W[0] + (W[1] - W[0])*t, C.alt, 3);
    if (ap(2) > 0.6) E('CD', K.xd, K.fd(K.xd), -50, 0, -16, {r:1.5});
    if (ap(2) > 0.85){ prAnillo(S, M, A, 0, C.ink, 6); E('ZA', A, 0, 0, 10, -24, {r:6}); }
    /* paso 3: el cociente (burdeo), con su hueco en (a, L): ahí no está definido */
    t = tr(3, 0, 0.7); if (t > 0) cur(function(z){ return Math.abs(z - A) < 1e-9 ? NaN : K.fn(z)/K.fd(z); }, W[0], W[0] + (W[1] - W[0])*t, C.tan, 3);
    if (ap(3) > 0.7){ E('CF', K.xf, K.fn(K.xf)/K.fd(K.xf), -50, 0, -16, {r:1.5}); }
    /* paso 4: la vertical en XV, con la altura del numerador, la del denominador y la del cociente */
    t = tr(4, 0, 0.6);
    if (t > 0 && !esT(K.XV)){ c.strokeStyle = C.ink; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(K.XV)), S.Y(M.gy(0)) - 3); c.lineTo(S.X(M.gx(K.XV)), S.Y(M.gy(0)) + 3); c.stroke(); var sV = {r:3, seg:[M.gx(K.XV), M.gy(0), M.gx(K.XV), M.gy(Math.max(K.fn(K.XV), K.fd(K.XV)))]}; if (K.xvArr && !A1ANCHO) E('XV', K.XV, Math.max(K.fn(K.XV), K.fd(K.XV)), 0, 9, -16, sV); else if (K.xvArr) E('XV', K.XV, 0, 0, 9, -14, sV); else E('XV', K.XV, 0, -50, 0, 14, sV); }   /* el rótulo «x = …» nombra la vertical: va junto a su marca en el eje o junto al trazo de arriba (xvArr: arriba del eje, a la derecha del trazo; en teléfono, sobre el extremo de arriba del trazo, con guía si hace falta) */
    if (t > 0){ var nv = K.fn(K.XV), dv = K.fd(K.XV), fv = nv/dv, o = 3.5/ppx;
      lmSeg(S, M, K.XV - o, 0, K.XV - o, nv*t, C.sec, 2.4, 0); lmSeg(S, M, K.XV + o, 0, K.XV + o, dv*t, C.alt, 2.4, 0);
      if (ap(4) > 0.6){ lmPunto(S, M, K.XV - o, nv, C.sec, false, 3.2); lmPunto(S, M, K.XV + o, dv, C.alt, false, 3.2); lmPunto(S, M, K.XV, fv, C.tan, false, 3.4);
        E('VN', K.XV - o, nv, -100, -8, 0, {r:3.2, seg:[M.gx(K.XV - o), M.gy(0), M.gx(K.XV - o), M.gy(nv)]}); E('VD', K.XV + o, dv, 0, 8, 0, {r:3.2, seg:[M.gx(K.XV + o), M.gy(0), M.gx(K.XV + o), M.gy(dv)]});   /* v002 (R3-4): la altura azul y la verde, rotuladas junto a su trazo (a 12 px o menos de algún punto del trazo) */
        E('VF', K.XV, fv, 0, 8, -10, {r:3.4}); } }   /* el rótulo del punto burdeo es la división de la altura azul por la verde (sus números, en la cuenta de abajo) */
    /* paso 5: la función simplificada (naranja segmentada), que coincide con el cociente salvo en a */
    t = tr(5, 0, 0.7); if (t > 0) cur(K.fg, W[0], W[0] + (W[1] - W[0])*t, C.rise, 2.2, [7, 5]);
    if (ap(5) > 0.7) E('CG', K.xg, K.fg(K.xg), -50, 0, 18, {r:1.5});
    /* paso 6: dos puntos del cociente se acercan a a, uno por la derecha y otro por la izquierda; cada valor recorrido queda marcado */
    t = tr(6, 0.05, 0.85);
    if (ap(6) > 0){ [[K.pd, 'AD', 'PD', 'HD'], [K.pi, 'AI', 'PI', 'HI']].forEach(function(w){ var P = w[0], z = P[0] + (P[P.length - 1] - P[0])*t, dere = P[0] > A;
        P.forEach(function(q, i){ if (dere ? z <= q + 1e-9 : z >= q - 1e-9){ lmPunto(S, M, q, K.fg(q), C.ink, false, 2.2); if (!enXV(q)) E(w[3] + i, q, K.fg(q), -50, 0, -14, {r:3.6});   /* v003: su altura, junto al punto */
          if (i < P.length - 1 && !esT(q)){ c.strokeStyle = C.ink; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(q)), S.Y(M.gy(0)) - 3); c.lineTo(S.X(M.gx(q)), S.Y(M.gy(0)) + 3); c.stroke(); E(w[2] + i, q, 0, -50, 0, 14, {r:3}); }   /* v002 (R3-10): su x en el eje */
          } });
        lmPunto(S, M, z, K.fg(z), C.ink, false, 3.6);
        if (t >= 1){ c.strokeStyle = C.ink; c.lineWidth = 1.4; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(z)), S.Y(M.gy(0)) - 4); c.lineTo(S.X(M.gx(z)), S.Y(M.gy(0)) + 4); c.stroke(); E(w[1], z, 0, -50, 0, w[1] === 'AI' && K.aiArr ? -15 : 15, {r:4}); } }); }   /* aiArr: a la izquierda las curvas pasan bajo el eje, pegadas a él: ese número va arriba (lleva «x=») */   /* al detenerse, una marca en el eje dice su x */
    /* el hueco, encima de todo lo que pasa por ahí */
    if (ap(3) > 0.7){ lmPunto(S, M, A, L, C.tan, true, 4.2); E('HU', A, L, 0, 12, 18, {r:11});   /* v002: «hueco» bajo la curva, a la derecha; «límite» arriba */   /* al final, el anillo naranjo (radio 11) rodea el hueco */ }
    /* paso 7: el anillo naranjo en el hueco y el rótulo del límite junto a él (v002, R3-3 y R3-11: sin el trazo de largo 0; la altura L queda numerada en el eje vertical) */
    if (ap(7) > 0.5){ prAnillo(S, M, A, L, C.rise, 11); E('LM', A, L, 0, 12, -20, {r:11}); }
    T.fin();
  }
  return {
    world:{x0:0, x1:10, y0:0, y1:HW}, aspect:HW/10, aria:K.aria, labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:K.legend,
    anim:{run:K.run || 49000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ a1Dibuja(S, v, {paso:N, u:1}, K.clave, DIB, PZ); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + K.TXT[k - 1] + ' ' + K.preg + (k < N ? ' La respuesta llega en el último paso.' : ' Respuesta: ' + K.resp); },   /* v003 (R3-3, regla G-4): la pregunta y su respuesta quedan juntas, bajo el lienzo */
    readout:function(v){ var k = Math.round(v.paso || 1); return dtPasos(K.R.slice(0, k)); }
  };
}
