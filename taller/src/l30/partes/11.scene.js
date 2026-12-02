/* L30 H11 · límites de funciones trigonométricas. Ayudantes propios (prefijo tg): círculo goniométrico en coordenadas del mundo */
var TG0 = lmMarco(0, 0, 1, 1, 0, 1, 0, 1);   /* marco identidad: las coordenadas del marco son las del mundo */
/* arco de círculo: centro (cx, cy), radio Rw en unidades del mundo, del ángulo a0 al a1 (radianes; positivo = contrario a los punteros del reloj); con punta de flecha si se pide (regla H11) */
function tgArco(S, cx, cy, Rw, a0, a1, col, w, flecha, dash){ var c = S.ctx, px = S.X(cx), py = S.Y(cy), rp = Rw*(S.X(1) - S.X(0)), s = a1 > a0 ? 1 : -1, ex, ey, tx, ty, af; if (Math.abs(a1 - a0) < 1e-4) return;
  af = flecha && Math.abs(a1 - a0)*rp > 12 ? a1 - s*6/rp : a1;
  c.strokeStyle = col; c.lineWidth = w || 1.4; c.setLineDash(dash || []); c.beginPath(); c.arc(px, py, rp, -a0, -af, a1 > a0); c.stroke(); c.setLineDash([]);
  if (flecha && Math.abs(a1 - a0)*rp > 12){ ex = px + rp*Math.cos(a1); ey = py - rp*Math.sin(a1); tx = -Math.sin(a1)*s; ty = -Math.cos(a1)*s;
    c.fillStyle = col; c.beginPath(); c.moveTo(ex, ey); c.lineTo(ex - tx*8 - ty*3.5, ey - ty*8 + tx*3.5); c.lineTo(ex - tx*8 + ty*3.5, ey - ty*8 - tx*3.5); c.closePath(); c.fill(); } }
/* trazo en coordenadas del mundo (dash: 0 = continuo; sin dato = punteado) y punto */
function tgSeg(S, x1, y1, x2, y2, col, w, dash){ lmSeg(S, TG0, x1, y1, x2, y2, col, w, dash); }
function tgPt(S, x, y, col, r, hueco){ lmPunto(S, TG0, x, y, col, hueco, r); }
/* etiqueta TeX con fondo, en coordenadas del mundo */
function tgEtq(S, T, id, x, y, ax, dx, dy){ lmFondo(S, TG0, id, x, y, ax, dx, dy); T.L(id, x, y, ax, dx, dy); }
/* ejes finos con punta de flecha, que se cruzan en (ox, oy) */
function tgEjes(S, ox, oy, xa, xb, ya, yb){ dtFlecha(S, xa, oy, xb, oy, S.C.ink, 1); dtFlecha(S, ox, ya, ox, yb, S.C.ink, 1); }
/* marca corta en un eje: v = 1 si el eje es vertical */
function tgMarca(S, x, y, col, v){ var c = S.ctx; c.strokeStyle = col; c.lineWidth = 1.4; c.setLineDash([]); c.beginPath(); if (v){ c.moveTo(S.X(x) - 4, S.Y(y)); c.lineTo(S.X(x) + 4, S.Y(y)); } else { c.moveTo(S.X(x), S.Y(y) - 4); c.lineTo(S.X(x), S.Y(y) + 4); } c.stroke(); }

/* línea guía fina de un rótulo: va del punto (x, y) del mundo, corrido (ax, ay) píxeles, hasta ese mismo punto corrido (bx, by) píxeles (y hacia abajo) */
function tgGuia(S, x, y, ax, ay, bx, by, col){ var c = S.ctx; if (typeof TGREC !== 'undefined' && TGREC) TGFIJO = true; if (typeof window !== 'undefined' && window.TGMIDE) return;   /* TGMIDE: solo para la medición de distancias rótulo-trazo (qa); en la hoja nunca está */ c.strokeStyle = col; c.lineWidth = 0.9; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(x) + ax, S.Y(y) + ay); c.lineTo(S.X(x) + bx, S.Y(y) + by); c.stroke(); }

/* v003 (regla H17): el lienzo lleva solo el gráfico, a todo el ancho. En pantalla ancha (600 px o más) el dibujo es apaisado; en teléfono, el mismo dibujo más alto, para que el círculo no quede chico. «Qué muestra», la frase de cada paso y la cuenta numerada van fuera del lienzo, debajo (HTML). Letra del lienzo: 15 px (13 px en teléfono) */
var TGANCHO = typeof window === 'undefined' || !window.innerWidth || window.innerWidth >= 600;
function tgFs(S){ return S.w >= 600 ? 15 : 13; }
/* número o palabra en el lienzo, con fondo opcional, en píxeles */
function tgTx(S, t, px, py, col, al, fondo){ var c = S.ctx, fs = tgFs(S), w; c.font = '600 ' + fs + 'px "Source Sans 3", system-ui, sans-serif'; c.textBaseline = 'middle'; c.textAlign = al || 'center'; if (fondo){ w = c.measureText(t).width; c.globalAlpha = 0.9; c.fillStyle = S.C.bg || '#fff'; c.fillRect((al === 'left' ? px : (al === 'right' ? px - w : px - w/2)) - 3, py - fs*0.5 - 2, w + 6, fs + 4); c.globalAlpha = 1; } c.fillStyle = col || S.C.muted || '#6b6b6b'; c.fillText(t, px, py); }
/* ejes de una gráfica en un marco M, con marcas cada dx y dy y sus números (salvo los de las listas sx y sy), con letra de 15 px (13 px en teléfono) */
function tgEjesG(S, M, dx, dy, sx, sy){ var c = S.ctx, C = S.C, i, fs = tgFs(S), X0 = S.X(M.gx(M.x0)), X1 = S.X(M.gx(M.x1)), Y0 = S.Y(M.gy(M.y0)), Y1 = S.Y(M.gy(M.y1)), ox = S.X(M.gx(0)), oy = S.Y(M.gy(0));
  c.setLineDash([]); c.strokeStyle = C.ink; c.lineWidth = 1; c.beginPath(); c.moveTo(X0, oy); c.lineTo(X1, oy); c.moveTo(ox, Y0); c.lineTo(ox, Y1); c.stroke();
  c.fillStyle = C.ink; c.beginPath(); c.moveTo(X1 + 5, oy); c.lineTo(X1 - 2, oy - 3); c.lineTo(X1 - 2, oy + 3); c.closePath(); c.fill(); c.beginPath(); c.moveTo(ox, Y1 - 5); c.lineTo(ox - 3, Y1 + 2); c.lineTo(ox + 3, Y1 + 2); c.closePath(); c.fill();
  for (i = 1; i*dx <= M.x1 - dx*0.2; i++){ c.strokeStyle = C.ink; c.beginPath(); c.moveTo(S.X(M.gx(i*dx)), oy - 3); c.lineTo(S.X(M.gx(i*dx)), oy + 3); c.stroke(); if (sx.indexOf(i*dx) < 0) tgTx(S, lmT(i*dx, 2), S.X(M.gx(i*dx)), oy + fs*0.5 + 5); }
  for (i = 1; i*dy <= M.y1 - dy*0.2; i++){ c.strokeStyle = C.ink; c.beginPath(); c.moveTo(ox - 3, S.Y(M.gy(i*dy))); c.lineTo(ox + 3, S.Y(M.gy(i*dy))); c.stroke(); if (sy.indexOf(i*dy) < 0) tgTx(S, lmT(i*dy, 2), ox - 7, S.Y(M.gy(i*dy)), null, 'right'); } }

/* v005 (preguntas 12 y 18): ubicación de los rótulos por medición. Cada escena se dibuja primero en su estado final (último paso: nada se borra, así que todo lo anterior está ahí) y se mira el lienzo píxel a píxel. Cada rótulo queda a 6 px o más de todo trazo y de todo otro rótulo, y a 12 px o menos de lo que nombra (el punto (x, y) que se le da). Si eso no se puede, va donde su línea guía hasta lo que nombra no cruce ningún trazo ni rótulo (la más corta). La ubicación se guarda y vale para todos los pasos. Los rótulos que no nombran un punto (fórmulas y frases, TGNOG) solo cuidan los 6 px */
var TGC = {}, TGREC = null, TGFIJO = false, TGGAP = 6, TGCERCA = 12;
var TGNOG = {LM:1, LS:1, LC:1, K3:1, K4:1, K5:1, K6:1, D1:1, D2:1, N1:1, N2:1, RV:1};   /* rótulos que no nombran un punto (fórmulas, frases): sin línea guía */
function tgNoG(id){ return TGNOG[id] || /^Q\d/.test(id); }
function tgEtq(S, PZ, clave){ var on = {}, esc = String(clave).split('|')[0].replace(/\d+$/, '');
  if (typeof window !== 'undefined' && !TGREC){ window.TGOBJ = window.TGOBJ || {}; window.TGOBJ[esc] = {}; }   /* para la medición (qa): qué nombra cada rótulo y su guía */
  return { L:function(id, x, y, ax, dx, dy, ob){ var px = S.X(x) + (dx || 0), py = S.Y(y) + (dy || 0), q, sg = ob && ob.seg ? [S.X(ob.seg[0]), S.Y(ob.seg[1]), S.X(ob.seg[2]), S.Y(ob.seg[3])] : null, ro = ob && ob.r ? ob.r : 0; ax = ax == null ? -50 : ax;   /* ob: lo que nombra, si no es solo el punto (x, y): {r: radio en px de su marca} o {seg: trazo [x0, y0, x1, y1] del mundo} */
      if (TGREC){ TGREC.push({id:id, px:px, py:py, ax:ax, ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, fijo:TGFIJO}); TGFIJO = false; return; }
      q = TGC[clave] && TGC[clave][id]; if (q && q.oculto) return;
      if (q){ px += q.dx; py += q.dy; if (q.g) tgGuiaS(S, q.g); }
      if (typeof window !== 'undefined' && window.TGOBJ) window.TGOBJ[esc][id] = {ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, g:q && q.g ? q.g : null, nog:tgNoG(id)};
      on[id] = 1; S.lab(id, px, py, ax, -50, true); },
    fin:function(){ if (TGREC) return; PZ.forEach(function(e){ if (!on[e[0]]) S.lab(e[0], 0, 0, 0, 0, false); }); } }; }
/* línea guía ya calculada: g = [x0, y0, x1, y1] */
function tgGuiaS(S, g){ var c = S.ctx; if (typeof window !== 'undefined' && window.TGMIDE) return; c.strokeStyle = S.C.muted || '#6b6b6b'; c.lineWidth = 0.9; c.setLineDash([]); c.beginPath(); c.moveTo(g[0], g[1]); c.lineTo(g[2], g[3]); c.stroke(); }
function tgDibuja(S, v, vf, clave, DIB, PZ){ var c = S.ctx, cv = c.canvas, plot = cv.parentNode, labs = plot ? plot.querySelectorAll('.lab') : [], firma = 0, i;
  for (i = 0; i < labs.length; i++) firma += labs[i].offsetWidth*7 + labs[i].offsetHeight;
  clave = clave + '|' + Math.round(S.w) + '|' + firma;
  if (!TGC[clave] && labs.length === PZ.length && typeof document !== 'undefined'){
    TGREC = []; DIB(S, vf, clave); var req = TGREC; TGREC = null;
    var dpr = cv.width/S.w, W = cv.width, H = cv.height, d = c.getImageData(0, 0, W, H).data, INK = new Uint8Array(W*H), I = new Int32Array((W + 1)*(H + 1)), x, y, j, fila;
    for (y = 0; y < H; y++){ fila = 0; for (x = 0; x < W; x++){ j = (y*W + x)*4; INK[y*W + x] = d[j + 3] > 60 && !(d[j] > 235 && d[j + 1] > 235 && d[j + 2] > 235) ? 1 : 0; fila += INK[y*W + x]; I[(y + 1)*(W + 1) + x + 1] = I[y*(W + 1) + x + 1] + fila; } }
    function tinta(l, t, r, b){ l = Math.max(0, Math.floor(l*dpr)); t = Math.max(0, Math.floor(t*dpr)); r = Math.min(W, Math.ceil(r*dpr)); b = Math.min(H, Math.ceil(b*dpr)); if (r <= l || b <= t) return 0; return I[b*(W + 1) + r] - I[t*(W + 1) + r] - I[b*(W + 1) + l] + I[t*(W + 1) + l]; }
    var idx = {}; PZ.forEach(function(e, n){ idx[e[0]] = n; });
    var puestos = [], guias = [], res = {}, G = TGGAP;
    function caja(q, ox, oy){ var e = labs[idx[q.id]], w = e.offsetWidth, h = e.offsetHeight, l = q.px + ox + q.ax/100*w, t = q.py + oy - h/2; return [l, t, l + w, t + h]; }
    function dcaja(b, x0, y0){ var dx = Math.max(b[0] - x0, 0, x0 - b[2]), dy = Math.max(b[1] - y0, 0, y0 - b[3]); return Math.hypot(dx, dy); }
    function dobj(b, q){ var m = dcaja(b, q.ox, q.oy), k; if (q.seg) for (k = 0; k <= 40; k++) m = Math.min(m, dcaja(b, q.seg[0] + (q.seg[2] - q.seg[0])*k/40, q.seg[1] + (q.seg[3] - q.seg[1])*k/40)); return m - (q.r || 0); }
    function enGuia(b){ for (var n = 0; n < guias.length; n++){ var g = guias[n], k; for (k = 0; k <= 20; k++){ var gx = g[0] + (g[2] - g[0])*k/20, gy = g[1] + (g[3] - g[1])*k/20; if (gx > b[0] - 3 && gx < b[2] + 3 && gy > b[1] - 3 && gy < b[3] + 3) return true; } } return false; }
    function libre(b){ if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return false; if (tinta(b[0] - G - 0.5, b[1] - G - 0.5, b[2] + G + 0.5, b[3] + G + 0.5) > 0) return false;
      for (var n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G && p[0] < b[2] + G && b[1] < p[3] + G && p[1] < b[3] + G) return false; } return !enGuia(b); }
    /* guía del objeto (x0, y0) al punto más cercano de la caja b: 5 px libres junto al objeto y 4 junto al rótulo; no puede pasar por tinta ni por otro rótulo */
    function guia(b, x0, y0){ var x1 = Math.max(b[0], Math.min(x0, b[2])), y1 = Math.max(b[1], Math.min(y0, b[3])), L = Math.hypot(x1 - x0, y1 - y0), ux, uy, k, gx, gy, n, p, A, B;
      if (L < 10) return null; ux = (x1 - x0)/L; uy = (y1 - y0)/L; A = [x0 + ux*5, y0 + uy*5]; B = [x1 - ux*4, y1 - uy*4];
      for (k = 0; k <= L; k += 0.7){ gx = A[0] + ux*k; gy = A[1] + uy*k; if (k > L - 9) break; var px = Math.round(gx*dpr), py = Math.round(gy*dpr); if (px < 0 || py < 0 || px >= W || py >= H) return null; if (INK[py*W + px]) return null;
        for (n = 0; n < puestos.length; n++){ p = puestos[n]; if (gx > p[0] - 2 && gx < p[2] + 2 && gy > p[1] - 2 && gy < p[3] + 2) return null; } }
      return [A[0], A[1], B[0], B[1]]; }
    var CAND = []; for (var ry = -90; ry <= 90; ry += 2) for (var rx = -110; rx <= 110; rx += 2) CAND.push([rx, ry]); CAND.sort(function(a, b){ return (a[0]*a[0] + 1.3*a[1]*a[1]) - (b[0]*b[0] + 1.3*b[1]*b[1]); });
    var vistos = {}; req = req.filter(function(q){ if (vistos[q.id] || idx[q.id] == null) return false; vistos[q.id] = 1; return true; });
    req.sort(function(a, b){ return idx[a.id] - idx[b.id]; });   /* se ubican en el orden de la lista de rótulos: primero los principales */
    req.filter(function(q){ return q.fijo; }).forEach(function(q){ puestos.push(caja(q, 0, 0)); res[q.id] = {dx:0, dy:0}; });
    function costo(b){ var n, k = 0; if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return 1e9; k = tinta(b[0] - G, b[1] - G, b[2] + G, b[3] + G)*10; for (n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G && p[0] < b[2] + G && b[1] < p[3] + G && p[1] < b[3] + G) k += 5000; } return k; }
    req.filter(function(q){ return !q.fijo; }).forEach(function(q){ var n, b, o = null, g = null, mejor = 1e18, kk, ng = tgNoG(q.id);
      for (n = 0; n < CAND.length && !o; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (libre(b) && (ng || dobj(b, q) <= TGCERCA - 1)) o = CAND[n]; }   /* 1) libre y cerca */
      if (!o && !ng) for (n = 0; n < CAND.length; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (!libre(b)) continue; var gg = guia(b, q.ox, q.oy); if (!gg) continue; kk = Math.hypot(gg[2] - gg[0], gg[3] - gg[1]); if (kk < mejor){ mejor = kk; o = CAND[n]; g = gg; } }   /* 2) libre, con la guía más corta que no cruza nada */
      if (!o && (q.id === 'RU' || q.id === 'AL' || (q.id === 'OO' && q.r > 5))){ res[q.id] = {oculto:1}; return; }   /* «r = 1», la letra a y la O sobre el anillo: si no caben junto a lo que nombran, no se escriben (el texto lo dice) */
      if (!o){ mejor = 1e18; for (n = 0; n < CAND.length; n++){ kk = costo(caja(q, CAND[n][0], CAND[n][1])) + Math.abs(CAND[n][0]) + Math.abs(CAND[n][1]); if (kk < mejor){ mejor = kk; o = CAND[n]; } } }   /* 3) el de menos tinta (la medición lo informa) */
      puestos.push(caja(q, o[0], o[1])); if (g) guias.push(g); res[q.id] = {dx:o[0], dy:o[1], g:g}; });
    TGC[clave] = res; c.clearRect(0, 0, S.w, S.h); c.fillStyle = S.C.bg; c.fillRect(0, 0, S.w, S.h); }
  DIB(S, v, clave); }

/* Escena 1 (trig-idea): arriba, el I cuadrante del círculo goniométrico con el ángulo a = π/6 y su punto A; abajo, la gráfica de y = sen x. Un ángulo mayor (verde) y uno menor (azul) se acercan a a: sus alturas se acercan a sen a = 1/2 (por pasos) */
OA.scene('trig-idea', (function(){
  var N = 7, Q = '\\\\&\\qquad ', SEN = '\\operatorname{sen}', AA = Math.PI/6;
  var OX = 0.2, OY = TGANCHO ? 1.0 : 5.0, R = 2.4;  /* círculo: centro y radio, en unidades del mundo (v003: en pantalla ancha, a la izquierda; en teléfono, arriba) */
  var XD = 0.72, XD0 = 1.25, XI = 0.22, XI0 = 0.03; /* ángulo mayor que a (verde: parte en XD0 y baja a XD) y menor que a (azul: parte en XI0 y sube a XI) */
  var PD = [1.25, 0.9, 0.72], PI_ = [0.03, 0.12, 0.22];   /* v004: los tres valores de la cuenta de abajo; el dibujo deja una marca (círculo abierto) en cada uno al pasar */
  var M = TGANCHO ? lmMarco(5.2, OY, 5.2, 1.05*R, 0, 1.7, 0, 1.05) : lmMarco(OX, 1.45, 4.8, 1.05*R, 0, 1.7, 0, 1.05);   /* gráfica de y = sen x, con la misma escala vertical que el círculo (en pantalla ancha, a la derecha y con el eje x a la altura del centro O) */
  var PZ = [['OO', 'O', 'O', ''], ['RR', 'r=1', 'r = 1', ''], ['AL', 'a', 'a', 'diff'], ['UY', '1', '1', ''], ['U1', '1', '1', ''], ['U15', '1{,}5', '1,5', ''],
    ['SA', SEN + 'a=\\tfrac{1}{2}', 'sen a = 1/2', 'diff'], ['CA', '\\cos a=\\tfrac{\\sqrt{3}}{2}', 'cos a = √3/2', 'c-tan'],
    ['PA', 'A\\left(\\tfrac{\\sqrt{3}}{2},\\ \\tfrac{1}{2}\\right)', 'A(√3/2, 1/2)', 'diff'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['CU', 'y=' + SEN + 'x', 'y = sen x', ''],
    ['TA', '\\tfrac{\\pi}{6}', 'π/6', 'diff'], ['G12', '\\tfrac{1}{2}', '1/2', 'diff'], ['GA', '\\left(\\tfrac{\\pi}{6},\\ \\tfrac{1}{2}\\right)', '(π/6, 1/2)', 'diff'],
    ['XD', 'x', 'x', 'c-alt'], ['SD', SEN + 'x', 'sen x', 'c-alt'], ['PD', '(\\cos x,\\ ' + SEN + 'x)', '(cos x, sen x)', 'c-alt'],
    ['GXD', 'x', 'x', 'c-alt'], ['GSD', SEN + 'x', 'sen x', 'c-alt'], ['GPD', '(x,\\ ' + SEN + 'x)', '(x, sen x)', 'c-alt'],
    ['XI', 'x', 'x', 'c-sec'], ['SI', SEN + 'x', 'sen x', 'c-sec'], ['PI', '(\\cos x,\\ ' + SEN + 'x)', '(cos x, sen x)', 'c-sec'],
    ['GXI', 'x', 'x', 'c-sec'], ['GSI', SEN + 'x', 'sen x', 'c-sec'], ['GPI', '(x,\\ ' + SEN + 'x)', '(x, sen x)', 'c-sec'],
    ['LM', '\\lim_{x\\to \\pi/6}' + SEN + 'x=\\tfrac{1}{2}', 'lím x→π/6 sen x = 1/2', 'diff'],
    ['LS', '\\lim_{x\\to a}' + SEN + 'x=' + SEN + 'a', 'lím x→a sen x = sen a', 'diff'], ['LC', '\\lim_{x\\to a}\\cos x=\\cos a', 'lím x→a cos x = cos a', 'diff']];
  var TXT = [['Un cuarto de círculo de radio 1. El arco naranjo', 'con flecha marca el ángulo, desde el eje.'],
    ['El trazo naranjo es la altura del punto: el seno.', 'El trazo burdeo, en el eje, es el coseno.'],
    ['La gráfica del seno: encima de cada ángulo,', 'su altura. El trazo naranjo mide lo mismo.'],
    ['Un ángulo mayor (verde) baja hacia el naranjo:', 'su altura baja hacia la altura naranja.'],
    ['Un ángulo menor (azul) sube hacia el naranjo:', 'su altura sube hacia la altura naranja.'],
    ['Por los dos lados, la altura se acerca a la', 'del punto naranjo: ese es el límite del seno.'],
    ['Pasa en todo ángulo, y también con la abscisa:', 'el límite se calcula reemplazando el ángulo.']];
  function DIB(S, v, clave){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = tgEtq(S, PZ, clave), c = S.ctx, mu = C.muted || '#6b6b6b', a, t, xd, xi;
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function tr(n, lo, hi){ var z = ap(n); return z <= lo ? 0 : (z >= hi ? 1 : (z - lo)/(hi - lo)); }
      function cx(z){ return OX + R*Math.cos(z); } function cy(z){ return OY + R*Math.sin(z); }
      /* un ángulo que se mueve: en el círculo (arco con flecha a radio ra, radio, punto, altura y guía) y en la gráfica (punto, altura y guías) */
      function angulo(z, col, ra, ids, dyp, may, fin, P){ var s = Math.sin(z), zr;
        P.forEach(function(q){ if (may ? z <= q + 1e-9 : z >= q - 1e-9){ tgPt(S, cx(q), cy(q), col, 3, true); if (ap(3) > 0) lmPunto(S, M, q, Math.sin(q), col, true, 3); } });   /* marcas de los valores ya recorridos */
        if (fin) tgSeg(S, cx(z), cy(z), OX, cy(z), mu, 1); tgSeg(S, OX, OY, cx(z), cy(z), col, 1.2, 0);   /* v004: las punteadas de lo que se mueve, al detenerse */ tgArco(S, OX, OY, ra, 0, z, col, 1.5, true);
        tgSeg(S, cx(z), OY, cx(z), cy(z), col, 2.2, 0); tgPt(S, cx(z), cy(z), col, 3.2);
        /* el rótulo del ángulo: el del mayor (verde), pasada la punta de su flecha, donde no hay otros trazos; el del menor (azul), bajo el arranque de su arco, con una línea guía corta */
        if (may){ zr = Math.min(z + 0.36, 1.36); if (fin) T.L(ids[0], OX + (ra + 0.02)*Math.cos(zr), OY + (ra + 0.02)*Math.sin(zr)); }
        else T.L(ids[0], OX + ra, OY, -50, 0, 15);
        if (fin){ T.L(ids[1], OX, cy(z), -100, -7, 0); T.L(ids[2], cx(z), cy(z), 0, 9, dyp, {r:3.2}); }   /* v004: los rótulos de lo que se mueve aparecen cuando el ángulo se detiene */
        if (ap(3) > 0){ lmSeg(S, M, z, 0, z, s, col, 2.2, 0); lmPunto(S, M, z, s, col, false, 3.2); if (fin) tgMarca(S, M.gx(z), M.gy(0), col);
          if (fin) lmEtq(T, M, ids[3], z, 0, -50, 0, 13);   /* v003: en pantalla ancha, la altura de cada punto de la gráfica se lee en su rótulo (x, sen x): junto al eje no cabe sin chocar con el rótulo del círculo */
        } }   /* v004: en pantalla ancha la gráfica no cabe con el rótulo (x, sen x) de cada punto sin alejarlo de él: cada punto se lee con su x bajo el eje y su altura igual a la del círculo, a la izquierda */
      /* paso 1: el cuarto de círculo de radio 1, su centro O (pivote), el ángulo a con su arco y su flecha, y el radio OA */
      tgEjes(S, OX, OY, OX - 0.25, OX + R + 0.45, OY - 0.2, OY + R + 0.3);
      tgArco(S, OX, OY, R, 0, Math.PI/2*Math.max(0.02, tr(1, 0, 0.45)), C.ink, 2.2);
      tgMarca(S, OX + R, OY, C.ink); tgMarca(S, OX, OY + R, C.ink, 1); T.L('RR', OX + R, OY, 0, 7, 14, {r:4}); T.L('UY', OX, OY + R, -100, -8, 0, {r:4}); T.L('OO', OX, OY, -100, -5, 11, {r:3});
      t = tr(1, 0.35, 0.9);
      if (t > 0){ tgSeg(S, OX, OY, cx(AA*t), cy(AA*t), C.ink, 1.3, 0); tgArco(S, OX, OY, 0.8, 0, AA*t, C.rise, 1.6, true); }
      if (ap(1) > 0.9){ T.L('AL', OX + 0.8, OY, -50, 0, 15); }   /* la letra del ángulo, bajo el arranque de su arco y unida a él por una línea guía corta: dentro del ángulo pasan los otros radios */
      /* paso 3 (se dibuja antes, debajo de lo demás): la gráfica de y = sen x */
      a = tr(3, 0, 0.3);
      if (a > 0){ c.globalAlpha = a; tgEjesG(S, M, 0.5, 0.5, [0.5, 1, 1.5], [0.5, 1]); c.globalAlpha = 1; lmEtq(T, M, 'U1', 1, 0, -50, 0, 13); lmEtq(T, M, 'U15', 1.5, 0, -50, 0, 13); lmEtq(T, M, 'EX', 1.7, 0, -100, 6, 13); lmEtq(T, M, 'EY', 0, 1.05, 0, 7, 2); lmCurva(S, M, Math.sin, 0, 1.7*tr(3, 0.1, 0.7), C.ink, 3); }
      if (ap(3) > 0.7) lmEtq(T, M, 'CU', 1.66, Math.sin(1.66), -100, -6, TGANCHO ? 27 : 19);
      /* pasos 4 y 5: los dos ángulos que se acercan a a (cada uno con su arco, a su propio radio; regla H12) */
      t = tr(4, 0.1, 0.85); xd = XD0 + (XD - XD0)*t;
      if (ap(4) > 0){ angulo(xd, C.alt, 0.9, ['XD', 'SD', 'PD', 'GXD', 'GSD', 'GPD'], -13, true, t >= 1, PD); if (ap(4) >= 1) tgArco(S, OX, OY, R + 0.16, xd + 0.5, xd + 0.1, C.alt, 1.4, true, [4, 3]); }
      t = tr(5, 0.1, 0.85); xi = XI0 + (XI - XI0)*t;
      if (ap(5) > 0){ angulo(xi, C.sec, 2.2, ['XI', 'SI', 'PI', 'GXI', 'GSI', 'GPI'], 0, false, t >= 1, PI_); if (ap(5) >= 1) tgArco(S, OX, OY, R + 0.16, XI + 0.02, AA - 0.13, C.sec, 1.4, true, [4, 3]); }
      /* paso 2: el punto A con sus coordenadas: altura sen a (trazo naranjo, llevada al eje vertical) y abscisa cos a (trazo burdeo en el eje) */
      a = tr(2, 0, 0.5);
      if (a > 0){ tgSeg(S, cx(AA), OY, cx(AA), OY + R*Math.sin(AA)*a, C.rise, 2.4, 0); }
      if (ap(2) > 0.5){ tgSeg(S, cx(AA), cy(AA), OX, cy(AA), mu, 1); T.L('SA', OX, cy(AA), -100, -7, 0); T.L('PA', cx(AA), cy(AA), 0, 9, -9, {r:7}); }
      a = tr(2, 0.5, 1);
      if (a > 0){ tgSeg(S, OX, OY, OX + R*Math.cos(AA)*a, OY, C.tan, 3, 0); }
      if (ap(2) >= 1){ T.L('CA', OX + 0.76*R*Math.cos(AA), OY, -50, 0, 30); }   /* en una segunda fila, con línea guía hasta el trazo burdeo: la primera fila es de las letras de los ángulos */
      if (ap(1) > 0.9){ tgPt(S, cx(AA), cy(AA), C.rise, 3.4); tgPt(S, OX, OY, C.ink, 2.6); }
      /* paso 3: en la gráfica, el punto (π/6, 1/2) con su altura (el mismo trazo naranjo) y sus guías */
      a = tr(3, 0.6, 1);
      if (a > 0){ lmSeg(S, M, AA, 0, AA, 0.5*a, C.rise, 2.4, 0); tgMarca(S, M.gx(AA), M.gy(0), C.rise); lmEtq(T, M, 'TA', AA, 0, -50, 0, 15); }
      if (ap(3) >= 1){ lmSeg(S, M, AA, 0.5, 0, 0.5, mu, 1); lmEtq(T, M, 'G12', 0, 0.5, -100, -7, 0); lmPunto(S, M, AA, 0.5, C.rise, false, 3.4); T.L('GA', M.gx(AA), M.gy(0.5), -100, -10, -16, {r:7}); }   /* por encima de la curva, con línea guía: bajo el punto pasan las alturas de los otros dos */
      /* paso 6: el límite en a; paso 7: la regla general, para el seno y para el coseno */
      a = ap(6);
      if (a > 0.2){ prAnillo(S, TG0, cx(AA), cy(AA), C.rise, 7); prAnillo(S, M, AA, 0.5, C.rise, 7); }
      /* los límites: en pantalla ancha, en la gráfica, abajo a la derecha (bajo la curva); en teléfono, arriba a la derecha del círculo y abajo en la gráfica */
      if (TGANCHO){ if (a > 0.5) lmEtq(T, M, 'LM', 1.76, 0.6, -100); if (ap(7) > 0.4) lmEtq(T, M, 'LS', 1.76, 0.42, -100); if (ap(7) > 0.7) lmEtq(T, M, 'LC', 1.76, 0.24, -100); }
      else { if (a > 0.5) T.L('LM', 5.2, OY + R + 0.6, -100); if (ap(7) > 0.4) T.L('LS', 5.2, OY + R + 0.1, -100); if (ap(7) > 0.7) T.L('LC', 5.2, 1.8, -100); }
      T.fin();
  }
  return {
    world:TGANCHO ? {x0:-1.5, x1:10.9, y0:-0.3, y1:3.95} : {x0:-1.3, x1:5.3, y0:0.3, y1:8.3}, aspect:TGANCHO ? 4.25/12.4 : 8/6.6,
    aria:'Animación en siete pasos con dos figuras: a la izquierda (en teléfono, arriba) un cuarto de círculo y a la derecha (en teléfono, abajo) la gráfica del seno. Muestra que, cuando un ángulo se acerca a otro, la altura de su punto en el círculo se acerca a la del otro. Uno: el primer cuadrante de un círculo de radio 1 con centro O; un arco naranjo con flecha marca el ángulo a igual a pi sextos, y un radio llega al punto A. Dos: un trazo naranjo vertical es la altura de A, seno de a igual a un medio; un trazo burdeo en el eje es su abscisa, coseno de a igual a raíz de 3 partido por 2; el punto A tiene coordenadas raíz de 3 partido por 2 coma un medio. Tres: la gráfica de y igual a seno de x; encima de pi sextos está el punto pi sextos coma un medio, con un trazo naranjo de la misma altura. Cuatro: un ángulo verde, mayor que a, baja hasta 0 coma 72; su punto se desliza por el círculo y por la gráfica, y su altura, seno de x, baja hacia un medio. Cinco: un ángulo azul, menor que a, sube hasta 0 coma 22; su altura sube hacia un medio. Seis: el límite del seno de x cuando x tiende a pi sextos es un medio. Siete: la regla general: el límite del seno de x cuando x tiende a a es el seno de a, y el límite del coseno de x es el coseno de a. Bajo la figura, fuera del dibujo, la frase de cada paso y la cuenta numerada guardan lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw rise"></i> el ángulo \\(a\\), su altura \\(\\operatorname{sen}a\\) y el límite</span><span><i class="sw alt"></i> \\(x\\) mayor que \\(a\\)</span><span><i class="sw sec"></i> \\(x\\) menor que \\(a\\)</span><span><i class="sw tan"></i> la abscisa \\(\\cos a\\)</span>',
    anim:{run:49000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ tgDibuja(S, v, {paso:N, u:1}, 'idea', DIB, PZ); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '\\text{dato: }a=\\dfrac{\\pi}{6}' + Q + '\\text{se reemplaza }\\pi\\approx 3{,}14:' + Q + '\\dfrac{\\pi}{6}\\approx\\dfrac{3{,}14}{6}' + Q + '\\text{se divide y se redondea:}' + Q + '\\dfrac{3{,}14}{6}\\approx 0{,}52' + Q + '\\text{radio del círculo: }r=1' + Q + '\\text{¿a qué se acerca }' + SEN + 'x\\text{?}',
      '\\text{punto: }A=(\\cos a,\\ ' + SEN + 'a)' + Q + '\\text{altura de }A:\\ ' + SEN + '\\dfrac{\\pi}{6}=\\dfrac{1}{2}' + Q + '\\text{en decimal: }\\dfrac{1}{2}=0{,}5' + Q + '\\text{abscisa: }\\cos\\dfrac{\\pi}{6}=\\dfrac{\\sqrt{3}}{2}\\approx 0{,}87' + Q + '\\text{(valores del recuadro del radián)}',
      '\\text{gráfica de }y=' + SEN + 'x:' + Q + '\\text{encima de cada ángulo, su altura}' + Q + '\\text{encima de }\\dfrac{\\pi}{6}\\text{, el punto }\\left(\\dfrac{\\pi}{6},\\ \\dfrac{1}{2}\\right)' + Q + '\\text{su altura es la de }A:\\ 0{,}5',
      '\\text{ángulo mayor (verde), parte en }x=1{,}25' + Q + '\\text{calculadora: }' + SEN + '1{,}25\\approx 0{,}95' + Q + '\\text{distancia a }0{,}5:\\ 0{,}95-0{,}5=0{,}45' + Q + '\\text{baja a }x=0{,}9' + Q + '\\text{calculadora: }' + SEN + '0{,}9\\approx 0{,}78' + Q + '\\text{distancia a }0{,}5:\\ 0{,}78-0{,}5=0{,}28' + Q + '\\text{baja a }x=0{,}72' + Q + '\\text{calculadora: }' + SEN + '0{,}72\\approx 0{,}66' + Q + '\\text{distancia a }0{,}5:\\ 0{,}66-0{,}5=0{,}16',
      '\\text{ángulo menor (azul), parte en }x=0{,}03' + Q + '\\text{calculadora: }' + SEN + '0{,}03\\approx 0{,}03' + Q + '\\text{distancia a }0{,}5:\\ 0{,}5-0{,}03=0{,}47' + Q + '\\text{sube a }x=0{,}12' + Q + '\\text{calculadora: }' + SEN + '0{,}12\\approx 0{,}12' + Q + '\\text{distancia a }0{,}5:\\ 0{,}5-0{,}12=0{,}38' + Q + '\\text{sube a }x=0{,}22' + Q + '\\text{calculadora: }' + SEN + '0{,}22\\approx 0{,}22' + Q + '\\text{distancia a }0{,}5:\\ 0{,}5-0{,}22=0{,}28',
      '\\text{por la derecha: }0{,}95;\\ 0{,}78;\\ 0{,}66' + Q + '\\text{por la izquierda: }0{,}03;\\ 0{,}12;\\ 0{,}22' + Q + '\\text{las dos listas se acercan a }0{,}5' + Q + '\\text{(más cerca de }a\\text{: tabla de abajo)}' + Q + '\\text{se reemplaza }x\\text{ por }\\dfrac{\\pi}{6}:' + Q + '\\lim_{x\\to \\pi/6}' + SEN + 'x=' + SEN + '\\dfrac{\\pi}{6}' + Q + '\\text{valor notable: }' + SEN + '\\dfrac{\\pi}{6}=\\dfrac{1}{2}' + Q + '\\text{(los valores solo lo sugieren)}',
      '\\text{lo mismo en todo ángulo }a:' + Q + '\\lim_{x\\to a}' + SEN + 'x=' + SEN + 'a' + Q + '\\text{las abscisas también se acercan}' + Q + '\\text{a la de }A\\text{ (se ve en el círculo)}' + Q + '\\lim_{x\\to a}\\cos x=\\cos a' + Q + '\\text{se reemplaza }x\\text{ por }a']; return dtPasos(R.slice(0, k)); }
  };
})());

/* Escena 2 (trig-cota): las dos cotas en una figura, con x = 0,9. En el círculo de radio 1: arco AP = x (burdeo), cateto PH = sen x (azul), cateto HA = 1 − cos x (verde) y cuerda PA = c (naranja), hipotenusa del triángulo PHA. Cada cateto ≤ cuerda ≤ arco (por pasos) */
OA.scene('trig-cota', (function(){
  var N = 6, Q = '\\\\&\\qquad ', SEN = '\\operatorname{sen}', XX = 0.9;
  var OX = 0, OY = TGANCHO ? 0.55 : 1.55, R = 2.9, XD = TGANCHO ? 4.6 : 5.2, AD = TGANCHO ? 0 : -100;   /* v003: en pantalla ancha, las dos cadenas van a la derecha del cuarto de círculo, alineadas a la izquierda */
  var PZ = [['OO', 'O', 'O', ''], ['RR', 'r=1', 'r = 1', ''], ['AX', 'x', 'x', ''],
    ['CX', '1-\\cos x', '1 − cos x', 'c-alt'], ['SX', SEN + 'x', 'sen x', 'c-sec'], ['PA', 'A(1,\\ 0)', 'A(1, 0)', ''], ['PP', 'P(\\cos x,\\ ' + SEN + 'x)', 'P(cos x, sen x)', ''], ['PH', 'H', 'H', ''],
    ['AR', '\\text{arco: }x', 'arco: x', 'c-tan'], ['CC', 'c', 'c', 'diff'],
    ['D1', SEN + 'x\\le c\\le x', 'sen x ≤ c ≤ x', 'diff'], ['D2', '1-\\cos x\\le c\\le x', '1 − cos x ≤ c ≤ x', 'diff'],
    ['K3', 'PH=' + SEN + 'x', 'PH = sen x', 'c-sec'], ['K4', 'HA=1-\\cos x', 'HA = 1 − cos x', 'c-alt'], ['K5', 'PH\\le c\\text{ y }HA\\le c', 'PH ≤ c y HA ≤ c', 'diff'], ['K6', 'c\\le x', 'c ≤ x', 'diff'],
    ['N1', '\\text{figura: caso }0\\lt x\\lt 2', 'figura: caso 0 < x < 2', 'diff'], ['N2', '\\text{hoja: para todo }x', 'hoja: para todo x', 'diff']];
  var TXT = [['Un ángulo en el círculo de radio 1: su arco gris', 'con flecha, su radio y los tres puntos.'],
    ['El arco burdeo va de un punto al otro por el', 'borde: mide lo mismo que el ángulo.'],
    ['El trazo azul baja del punto al eje: es la altura,', 'el seno del ángulo. Hay ángulo recto en el pie.'],
    ['El trazo verde, en el eje, va del pie al punto', 'de la derecha: lo que le falta al coseno.'],
    ['La cuerda naranja une los dos puntos en línea', 'recta: es más larga que el azul y que el verde.'],
    ['La cuerda va por dentro del arco: es más corta.', 'Entonces azul y verde no superan al arco.']];
  function DIB(S, v, clave){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = tgEtq(S, PZ, clave), c = S.ctx, mu = C.muted || '#6b6b6b', a, t;
      var Px = OX + R*Math.cos(XX), Py = OY + R*Math.sin(XX), Ax = OX + R;
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function tr(n, lo, hi){ var z = ap(n); return z <= lo ? 0 : (z >= hi ? 1 : (z - lo)/(hi - lo)); }
      /* paso 1: el cuarto de círculo, el ángulo x (arco gris con flecha, pivote O), el radio OP y los puntos A, P y H */
      tgEjes(S, OX, OY, OX - 0.3, OX + R + 0.5, OY - 0.25, OY + R + 0.3);
      tgArco(S, OX, OY, R, 0, Math.PI/2*Math.max(0.02, tr(1, 0, 0.4)), C.ink, 2.2);
      t = tr(1, 0.3, 0.85);
      if (t > 0){ tgSeg(S, OX, OY, OX + R*Math.cos(XX*t), OY + R*Math.sin(XX*t), C.ink, 1.3, 0); tgArco(S, OX, OY, 0.7, 0, XX*t, mu, 1.5, true); }
      T.L('OO', OX, OY, -100, -5, 11, {r:3});
      if (ap(1) > 0.85){ T.L('AX', OX + 0.95*Math.cos(0.28), OY + 0.95*Math.sin(0.28)); T.L('RR', OX + 0.7*R*Math.cos(XX), OY + 0.7*R*Math.sin(XX), -100, -7, -8, {seg:[OX, OY, Px, Py]}); T.L('PP', Px, Py, 0, 9, -7, {r:3.2}); T.L('PA', Ax, OY, 0, 8, -12, {r:3.2}); tgSeg(S, Px, Py, Px, OY, mu, 1); T.L('PH', Px, OY, -100, -3, 12, {r:2.8}); }
      /* paso 2: el arco de A a P (burdeo), de largo x */
      tgArco(S, OX, OY, R, 0, XX*tr(2, 0, 0.7), C.tan, 3.2);
      if (ap(2) > 0.7) T.L('AR', OX + R*Math.cos(0.42), OY + R*Math.sin(0.42), 0, 9, 0);
      /* paso 3: el cateto PH (azul), de largo sen x, y el ángulo recto en H */
      a = tr(3, 0, 0.6);
      if (a > 0) tgSeg(S, Px, Py, Px, Py - (Py - OY)*a, C.sec, 2.6, 0);
      if (ap(3) > 0.6){ T.L('SX', Px, OY + 0.3*(Py - OY), -100, -5, 0, {seg:[Px, Py, Px, OY]});   /* a la izquierda del trazo azul y abajo, donde no pasa el radio */ c.strokeStyle = mu; c.lineWidth = 1; c.setLineDash([]); c.strokeRect(S.X(Px), S.Y(OY) - 8, 8, 8); }
      /* paso 4: el cateto HA (verde), de largo 1 − cos x */
      a = tr(4, 0, 0.6);
      if (a > 0) tgSeg(S, Px, OY, Px + (Ax - Px)*a, OY, C.alt, 3.2, 0);
      if (ap(4) > 0.6) T.L('CX', (Px + Ax)/2, OY, -50, 3, 13, {seg:[Px, OY, Ax, OY]});
      /* paso 5: la cuerda PA (naranja), de largo c: hipotenusa del triángulo PHA */
      a = tr(5, 0, 0.6);
      if (a > 0) tgSeg(S, Px, Py, Px + (Ax - Px)*a, Py + (OY - Py)*a, C.rise, 2.2, 0);
      if (ap(5) > 0.6) T.L('CC', (Px + Ax)/2, (Py + OY)/2, -100, -6, 6, {seg:[Px, Py, Ax, OY]});
      /* puntos, encima de los trazos */
      if (ap(1) > 0.85){ tgPt(S, Px, Py, C.ink, 3.2); tgPt(S, Ax, OY, C.ink, 3.2); tgPt(S, Px, OY, C.ink, 2.8); } tgPt(S, OX, OY, C.ink, 2.6);
      /* paso 6: las dos cadenas */
      /* en teléfono, las cuatro líneas van arriba a la derecha, sobre el cuarto de círculo */
      /* v004: en pantalla ancha, a la derecha se escribe lo obtenido en cada paso, una fila por paso (pasos 3 a 6); en teléfono, solo las cadenas, arriba */
      if (TGANCHO){ if (ap(3) > 0.6) T.L('K3', XD, OY + 3.3, 0); if (ap(4) > 0.6) T.L('K4', XD, OY + 2.9, 0); if (ap(5) > 0.6) T.L('K5', XD, OY + 2.5, 0); if (ap(6) > 0.2) T.L('K6', XD, OY + 2.1, 0); }
      if (ap(6) > 0.3) T.L('D1', XD, TGANCHO ? OY + 1.6 : 6.5, AD);
      if (ap(6) > 0.6) T.L('D2', XD, TGANCHO ? OY + 1.2 : 6.1, AD);
      if (ap(6) > 0.8){ T.L('N1', XD, TGANCHO ? OY + 0.7 : 5.65, AD); T.L('N2', XD, TGANCHO ? OY + 0.3 : 5.25, AD); }   /* la figura es un caso; la hoja demuestra las cotas para todo x (con valor absoluto) */
      T.fin();
  }
  return {
    world:TGANCHO ? {x0:-0.9, x1:7.0, y0:0, y1:4.05} : {x0:-1.3, x1:5.3, y0:0.7, y1:6.85}, aspect:TGANCHO ? 4.05/7.9 : 6.15/6.6,
    aria:'Muestra que, en un ángulo positivo, ni el seno ni lo que le falta al coseno para llegar a 1 superan al ángulo. Animación en seis pasos en el primer cuadrante de un círculo de radio 1 con centro O. Uno: un arco gris con flecha marca el ángulo x; el radio llega al punto P, de coordenadas coseno de x coma seno de x; están marcados el punto A, 1 coma 0, y el pie H de la perpendicular bajada desde P al eje. Dos: el arco burdeo del borde, de A a P, mide x. Tres: el trazo azul de P a H mide seno de x; un cuadradito marca el ángulo recto en H. Cuatro: el trazo verde de H a A mide 1 menos coseno de x. Cinco: la cuerda naranja de P a A mide c; es la hipotenusa del triángulo P H A. Seis: seno de x es menor o igual que c, que es menor o igual que x; y 1 menos coseno de x es menor o igual que c, que es menor o igual que x. Dos notas: la figura muestra el caso de x entre 0 y 2; la hoja demuestra las cotas para todo x. Bajo la figura, fuera del dibujo, la frase de cada paso y la cuenta numerada guardan lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw tan"></i> el arco, de largo \\(x\\)</span><span><i class="sw sec"></i> \\(\\operatorname{sen}x\\)</span><span><i class="sw alt"></i> \\(1-\\cos x\\)</span><span><i class="sw rise"></i> la cuerda, de largo \\(c\\)</span>',
    anim:{run:42000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ tgDibuja(S, v, {paso:N, u:1}, 'cota', DIB, PZ); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + '. ' + TXT[k - 1][0] + ' ' + TXT[k - 1][1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = [
      '\\text{dato: ángulo }x=0{,}9\\text{; radio }r=1' + Q + 'A=(1,\\ 0);\\ \\ P=(\\cos x,\\ ' + SEN + 'x)' + Q + 'H=(\\cos x,\\ 0)\\text{: pie de la altura}' + Q + '\\text{¿}' + SEN + 'x\\le x\\text{ y }1-\\cos x\\le x\\text{?}',
      '\\text{arco: ángulo por radio}' + Q + '\\text{de }A\\text{ a }P:\\ 0{,}9\\cdot 1=0{,}9',
      '\\text{altura de }P:\\ PH=' + SEN + 'x' + Q + SEN + '0{,}9\\approx 0{,}78',
      '\\text{abscisa de }P:\\ \\cos 0{,}9\\approx 0{,}62' + Q + '\\text{de }H\\text{ a }A:\\ HA=1-\\cos x' + Q + '\\text{resta: }1-0{,}62=0{,}38',
      '\\text{Pitágoras en }PHA:' + Q + 'c^{2}=PH^{2}+HA^{2}' + Q + '\\text{cuadrado de }PH:\\ 0{,}78^{2}=0{,}6084' + Q + '\\text{cuadrado de }HA:\\ 0{,}38^{2}=0{,}1444' + Q + '\\text{suma: }0{,}6084+0{,}1444=0{,}7528' + Q + '\\text{raíz cuadrada: }c=\\sqrt{0{,}7528}\\approx 0{,}87' + Q + '\\text{cada cateto, a lo más la cuerda:}' + Q + '0{,}78\\le 0{,}87\\text{ y }0{,}38\\le 0{,}87',
      '\\text{la cuerda, a lo más el arco:}' + Q + '0{,}87\\le 0{,}9' + Q + '\\text{en cadena: }0{,}78\\le 0{,}87\\le 0{,}9' + Q + '\\text{y también: }0{,}38\\le 0{,}87\\le 0{,}9' + Q + '\\text{figura: el caso }0\\lt x\\lt 2' + Q + '\\text{la hoja demuestra, para todo }x:' + Q + '|' + SEN + 'x|\\le |x|' + Q + '|1-\\cos x|\\le |x|' + Q + '\\text{(casos 1 a 4 de la hoja)}']; return dtPasos(R.slice(0, k)); }
  };
})());

/* Escena 3 (trig-vivo, número ↔ figura): el círculo goniométrico completo. Deslizador a (nueve ángulos notables, de 0 a π): sen a en el eje vertical (azul), cos a en el eje horizontal (verde) y tan a como ordenada (altura con signo: negativa en el II cuadrante, con T bajo el eje horizontal) del punto T, donde la recta por O y A corta a la vertical de abscisa 1 (burdeo). Caso límite: a = π/2, no hay punto T y sin límite de la tangente (por pasos) */
OA.scene('trig-vivo', (function(){
  var N = 5, Q = '\\\\&\\qquad ', SEN = '\\operatorname{sen}', PI = Math.PI;
  var CX = TGANCHO ? 3.7 : 1.3, CY = TGANCHO ? 4.4 : 4.5, R = TGANCHO ? 2.2 : 2.0, LV = 1.81*R;   /* v005: en teléfono, círculo más grande (radio 2), para que cada rótulo quepa junto a lo que nombra; LV: media altura de la vertical de abscisa 1 */   /* v003: en pantalla ancha, el círculo al centro de un lienzo apaisado */
  function fr(n, d){ return '\\dfrac{' + n + '}{' + d + '}'; }
  var R2 = '\\sqrt{2}', R3 = '\\sqrt{3}';
  /* v003: nombre de cada operación de las lecturas (pregunta 6: un paso por línea, cada uno nombrado). Cada regla de las cuentas está enunciada en el aviso de rigor de la hoja. Un nombre largo va en dos líneas */
  var NREP = '\\text{se reemplazan seno y coseno:}', NINV = '\\text{se multiplica por la invertida:}', NPROD = '\\text{producto de fracciones:}', SIM = '\\text{se simplifica el }2:', D1 = '\\text{dividir por }1\\text{ no lo cambia:}',
    NAMP = '\\text{se amplifica por }' + '\\sqrt{3}' + ':', NM1 = '\\text{arriba, multiplicar por }1\\text{ no lo cambia:}', NRZ = '\\text{abajo, definición de }' + '\\sqrt{3}' + ':', NQ = '\\text{se reemplazan arriba y abajo:}', NRED = '\\text{se redondea (tangentes notables):}', NSI = '\\text{un número dividido por sí mismo da }1:',
    PN1 = '\\text{positivo dividido por}', PN2 = '\\text{negativo da negativo:}', OP1 = '\\text{un número dividido por}', OP2 = '\\text{su opuesto da }-1:', Z1 = '0\\text{ dividido por un número}', Z2 = '\\text{distinto de }0\\text{ da }0:';
  /* los nueve ángulos: valor, TeX del ángulo, decimal del ángulo, seno, coseno, tangente (TeX exacto) y sus decimales; ref = ángulo del I cuadrante del que es reflejo */
  var AS = [
    {t:0, a:'0', ad:null, s:'0', sd:null, c:'1', cd:null, tn:'0', td:null},
    {t:PI/6, a:fr('\\pi', 6), ad:'0{,}52', s:fr(1, 2), sd:null, c:fr(R3, 2), cd:'0{,}87', tn:fr(R3, 3), td:'0{,}58'},
    {t:PI/4, a:fr('\\pi', 4), ad:'0{,}79', s:fr(R2, 2), sd:'0{,}71', c:fr(R2, 2), cd:'0{,}71', tn:'1', td:null},
    {t:PI/3, a:fr('\\pi', 3), ad:'1{,}05', s:fr(R3, 2), sd:'0{,}87', c:fr(1, 2), cd:null, tn:R3, td:'1{,}73'},
    {t:PI/2, a:fr('\\pi', 2), ad:'1{,}57', s:'1', sd:null, c:'0', cd:null, tn:null, td:null},
    {t:2*PI/3, a:fr('2\\pi', 3), ad:'2{,}09', s:fr(R3, 2), sd:'0{,}87', c:'-' + fr(1, 2), cd:null, tn:'-' + R3, td:'-1{,}73', ref:fr('\\pi', 3), den:3},
    {t:3*PI/4, a:fr('3\\pi', 4), ad:'2{,}36', s:fr(R2, 2), sd:'0{,}71', c:'-' + fr(R2, 2), cd:'-0{,}71', tn:'-1', td:null, ref:fr('\\pi', 4), den:4},
    {t:5*PI/6, a:fr('5\\pi', 6), ad:'2{,}62', s:fr(1, 2), sd:null, c:'-' + fr(R3, 2), cd:'-0{,}87', tn:'-' + fr(R3, 3), td:'-0{,}58', ref:fr('\\pi', 6), den:6},
    {t:PI, a:'\\pi', ad:'3{,}14', s:'0', sd:null, c:'-1', cd:null, tn:'0', td:null}];
  /* v003: la división que da la tangente, en cada ángulo: una operación por línea, cada una con su nombre en la línea de arriba */
  var F6 = '\\dfrac{\\frac{1}{2}}{\\frac{' + R3 + '}{2}}', F4 = '\\dfrac{\\frac{' + R2 + '}{2}}{\\frac{' + R2 + '}{2}}', F3 = '\\dfrac{\\frac{' + R3 + '}{2}}{\\frac{1}{2}}', G3 = '\\dfrac{\\frac{' + R3 + '}{2}}{-\\frac{1}{2}}', G4 = '\\dfrac{\\frac{' + R2 + '}{2}}{-\\frac{' + R2 + '}{2}}', G6 = '\\dfrac{\\frac{1}{2}}{-\\frac{' + R3 + '}{2}}';
  function raci(m){ /* de 1/√3 a √3/3, con el signo m ('' o '-') delante: amplificar, multiplicar por 1 arriba, √3·√3 = 3 abajo */
    return [NAMP, m + fr(1, R3) + '=' + m + fr('1\\cdot' + R3, R3 + '\\cdot' + R3), NM1, '1\\cdot' + R3 + '=' + R3, NRZ, R3 + '\\cdot' + R3 + '=3', NQ, m + fr('1\\cdot' + R3, R3 + '\\cdot' + R3) + '=' + m + fr(R3, 3)]; }
  function inv6(m){ return [NINV, m + F6 + '=' + m + fr(1, 2) + '\\cdot' + fr(2, R3), NPROD, m + fr(1, 2) + '\\cdot' + fr(2, R3) + '=' + m + fr('1\\cdot 2', '2\\cdot' + R3), SIM, m + fr('1\\cdot 2', '2\\cdot' + R3) + '=' + m + fr(1, R3)].concat(raci(m)); }
  function inv3(m){ return [NINV, m + F3 + '=' + m + fr(R3, 2) + '\\cdot' + fr(2, 1), NPROD, m + fr(R3, 2) + '\\cdot' + fr(2, 1) + '=' + m + fr(R3 + '\\cdot 2', '2\\cdot 1'), SIM, m + fr(R3 + '\\cdot 2', '2\\cdot 1') + '=' + m + fr(R3, 1), D1, m + fr(R3, 1) + '=' + m + R3]; }
  var DV = [[NREP, '\\tan 0=\\dfrac{0}{1}', Z1, Z2, '\\dfrac{0}{1}=0'],
    [NREP, '\\tan\\dfrac{\\pi}{6}=' + F6].concat(inv6(''), [NRED, fr(R3, 3) + '\\approx 0{,}58']),
    [NREP, '\\tan\\dfrac{\\pi}{4}=' + F4, NSI, F4 + '=1'],
    [NREP, '\\tan\\dfrac{\\pi}{3}=' + F3].concat(inv3(''), [NRED, R3 + '\\approx 1{,}73']),
    null,
    [NREP, '\\tan\\dfrac{2\\pi}{3}=' + G3, PN1, PN2, G3 + '=-' + F3].concat(inv3('-'), [NRED, '-' + R3 + '\\approx -1{,}73']),
    [NREP, '\\tan\\dfrac{3\\pi}{4}=' + G4, OP1, OP2, G4 + '=-1'],
    [NREP, '\\tan\\dfrac{5\\pi}{6}=' + G6, PN1, PN2, G6 + '=-' + F6].concat(inv6('-'), [NRED, '-' + fr(R3, 3) + '\\approx -0{,}58']),
    [NREP, '\\tan\\pi=\\dfrac{0}{-1}', Z1, Z2, '\\dfrac{0}{-1}=0']];
  AS.forEach(function(A, i){ A.div = DV[i]; });
  /* nombre de cada línea de la cuenta del decimal del ángulo */
  function nomCU(z){ return /\\approx/.test(z) ? '\\text{se redondea:}' : (/^\\dfrac/.test(z) ? '\\text{división:}' : '\\text{producto:}'); }
  /* la cuenta del decimal de cada ángulo, con π ≈ 3,1416 (una operación por línea); el verificador recalcula cada una */
  var CU = [null, ['\\dfrac{3{,}1416}{6}=0{,}5236', '0{,}5236\\approx 0{,}52'], ['\\dfrac{3{,}1416}{4}=0{,}7854', '0{,}7854\\approx 0{,}79'], ['\\dfrac{3{,}1416}{3}=1{,}0472', '1{,}0472\\approx 1{,}05'], ['\\dfrac{3{,}1416}{2}=1{,}5708', '1{,}5708\\approx 1{,}57'],
    ['2\\cdot 3{,}1416=6{,}2832', '\\dfrac{6{,}2832}{3}=2{,}0944', '2{,}0944\\approx 2{,}09'], ['3\\cdot 3{,}1416=9{,}4248', '\\dfrac{9{,}4248}{4}=2{,}3562', '2{,}3562\\approx 2{,}36'], ['5\\cdot 3{,}1416=15{,}708', '\\dfrac{15{,}708}{6}=2{,}618', '2{,}618\\approx 2{,}62'], ['3{,}1416\\approx 3{,}14']];
  function tf(z){ return z.replace(/\\dfrac/g, '\\tfrac'); }                       /* fracción chica, para los rótulos del lienzo */
  function pl(z){ return z.replace(/\\[a-z]?frac\{([^{}]*(?:\{[^{}]*\})?)\}\{(\d)\}/g, '$1/$2').replace(/\\sqrt\{(\d)\}/g, '√$1').replace(/\\pi/g, 'π').replace(/-/g, '−').replace(/\{,\}/g, ','); }   /* texto de respaldo */
  var PZ = [['PA', 'A', 'A', ''], ['PT', 'T', 'T', 'c-tan'], ['RV', '\\text{recta vertical de abscisa }1', 'recta vertical de abscisa 1', ''],
    ['TN', TGANCHO ? '\\text{no hay punto }T' : '\\begin{array}{l}\\text{no hay}\\\\ \\text{punto }T\\end{array}', 'no hay punto T', 'c-tan']   /* v006: en teléfono, en dos renglones (en uno no cabe a la derecha de la vertical) */];
  AS.forEach(function(A, i){
    PZ.push(['Q' + i, '\\text{ángulo elegido: }a=' + tf(A.a), 'ángulo elegido: a = ' + pl(A.a), 'pt']);
    PZ.push(['SA' + i, SEN + 'a=' + tf(A.s), 'sen a = ' + pl(A.s), 'c-sec']);
    PZ.push(['CA' + i, '\\cos a{=}' + tf(A.c).replace(/^-\\tfrac\{/, '\\tfrac{-').replace(/^-/, '{-}'), 'cos a = ' + pl(A.c), 'c-alt']);   /* el signo igual sin aire a los lados y el signo menos en el numerador: así el rótulo cabe bajo el trazo verde, entre el eje vertical y el círculo */
    if (A.tn !== null) PZ.push(['TA' + i, '\\tan a=' + tf(A.tn), 'tan a = ' + pl(A.tn), 'c-tan']); });
  PZ.push(['OO', 'O', 'O', ''], ['RU', 'r=1', 'r = 1', ''], ['AL', 'a', 'a', '']);   /* v004: estos se ubican después del seno, el coseno y la tangente (orden de la lista = orden de ubicación) */
  var TXT = [['El arco gris con flecha marca el ángulo elegido.', 'El radio, de largo 1, llega al punto del círculo.'],
    ['La altura del punto, llevada al eje vertical', '(trazo azul), es el seno: ahí está su límite.'],
    ['La abscisa del punto, en el eje horizontal', '(trazo verde), es el coseno: ahí está su límite.'],
    ['La recta por O y el punto corta a la vertical de', 'la derecha en T. La tangente es la ordenada de T.'],
    ['Los tres límites se calculan reemplazando,', 'salvo la tangente cuando el coseno vale 0.']];
  var TXN = ['La recta por el centro y el punto es vertical:', 'no corta a la otra. No hay tangente ni límite.'];
  /* dónde va cada rótulo en cada uno de los nueve ángulos: [dx, dy] es el corrimiento en píxeles del centro del rótulo respecto de lo que nombra; si sigue [ax, ay, bx, by], es su línea guía. Se eligieron para que ningún rótulo tape un trazo ni se encime con otro (pregunta 18), y se midieron con el lienzo a 298 y a 340 píxeles de ancho */
  var POS = [
    {SA:[-38, -20, -5.6, -5.6, -10.5, -11], CA:[2, 13], TA:[44, -14], PT:[11, 14], PA:[-15, -13], AL:[0, -13], RU:[0, -13], OO:[-13, 14]},
    {SA:[-33, -10], CA:[0, 13], TA:[39, 0], PT:[14, 0], PA:[-5, -29, 0, -5, -1.5, -19.5], AL:[33, -7, 3, -0.5, 24, -4.5], RU:[-17, -33, -1.1, -2.8, -9.4, -24], OO:[-12, 12]},
    {SA:[0, -13], CA:[5, 16], TA:[33, 0], PT:[12, -12], PA:[-1, -20, 0, -5, 0, -10.9], AL:[15, -5], RU:[-10, -10], OO:[-12, 12]},
    {SA:[0, -13], CA:[9, 14], TA:[38, 0], PT:[-12, -12], PA:[-5, -18, 0, -5, 0, -8.9], AL:[11, -8], RU:[-8, -13], OO:[-12, 12]},
    {SA:[31, -10], CA:[-28, -15], TN:[49, 0], PA:[-12, 14], AL:[10, -10], RU:[-11, 0], OO:[12, 16]},
    {SA:[0, -13], CA:[-13, 14], TA:[43, 0], PT:[12, -12], PA:[-6, -13], AL:[10, -10], RU:[-10, 9], OO:[24, 12, 4.3, 1.2, 14, 3.8]},
    {SA:[0, -13], CA:[-8, 16], TA:[38, 0], PT:[12, -12], PA:[-8, -13], AL:[8, -11], RU:[-10, 10], OO:[36, 15, 4.4, 1.1, 26, 6.8]},
    {SA:[-33, -10], CA:[-2, 15], TA:[44, 0], PT:[14, 0], PA:[-14, -5], AL:[9, -11], RU:[12, -9], OO:[13, 24, 1.1, 4.4, 3.9, 14.9]},
    {SA:[40, 16], CA:[0, 11], TA:[44, -14], PT:[-14, -11], PA:[-13, -12], AL:[-10, -10], RU:[0, -12], OO:[-12, 30, -1.1, 7.9, -3, 20.9]}];
  function idx(v){ return Math.max(0, Math.min(8, Math.round(v.pos == null ? 3 : v.pos))); }
  function DIB(S, v, clave){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, T = tgEtq(S, PZ, clave), c = S.ctx, mu = C.muted || '#6b6b6b', i = idx(v), A = AS[i], z = A.t, a, t, w, KP = tgFs(S)/11.5;
      var co = Math.abs(Math.cos(z)) < 1e-9 ? 0 : Math.cos(z), si = Math.abs(Math.sin(z)) < 1e-9 ? 0 : Math.sin(z), Ax = CX + R*co, Ay = CY + R*si, tn = co === 0 ? null : si/co, ii = co < 0;
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
      function tr(n, lo, hi){ var q = ap(n); return q <= lo ? 0 : (q >= hi ? 1 : (q - lo)/(hi - lo)); }
      function pon(id, cl, x, y, col, ob){ var p = (POS[i][cl] || [0, -14]).map(function(z){ return z*KP; }); if (cl === 'TA' || cl === 'TN') T.L(id, x, y, 0, 9, p[1], ob); else T.L(id, x, y, -50, p[0], p[1], ob); }   /* v004: la tangente y «no hay punto T» van con su borde izquierdo a 9 px de la vertical de abscisa 1 */   /* v003: los corrimientos de la tabla se midieron con letra de 11,5 px; crecen con la letra (KP) */   /* un rótulo, en su lugar de la tabla, con su línea guía si la tiene */
      /* paso 1: el círculo de radio 1, su centro O (pivote), el ángulo a con su arco y su flecha, el radio OA y el punto A */
      tgEjes(S, CX, CY, CX - R - 0.45, CX + R + 0.6, CY - R - 0.35, CY + R + 0.45);
      tgArco(S, CX, CY, R, 0, 2*PI*Math.max(0.01, tr(1, 0, 0.45)), C.ink, 2.2);
      [[R, 0, 0], [-R, 0, 0], [0, R, 1], [0, -R, 1]].forEach(function(m){ tgMarca(S, CX + m[0], CY + m[1], C.ink, m[2]); });
      /* paso 4 (debajo de lo demás): la recta vertical de abscisa 1, la recta por O y A, el punto T y el trazo burdeo de la tangente */
      a = tr(4, 0, 0.3);
      if (a > 0){ tgSeg(S, CX + R, CY - LV*a, CX + R, CY + LV*a, mu, 1, 0); }
      if (ap(4) > 0.3) T.L('RV', CX + R, CY - LV, -50, 0, tgFs(S)*0.5 + 10);
      a = tr(4, 0.3, 0.7);
      if (a > 0){ if (tn === null) tgSeg(S, CX, CY - 1.7*R*a, CX, CY + 1.7*R*a, mu, 1.4, [5, 4]); else if (ii) tgSeg(S, Ax, Ay, Ax + (CX + R - Ax)*a, Ay + (CY + R*tn - Ay)*a, mu, 1.4, [5, 4]); else tgSeg(S, CX, CY, CX + R*a, CY + R*tn*a, mu, 1.4, [5, 4]); }
      a = tr(4, 0.7, 1);
      if (a > 0 && tn !== null) tgSeg(S, CX + R, CY, CX + R, CY + R*tn*a, C.tan, 3, 0);
      if (ap(4) >= 1){ if (tn === null) pon('TN', 'TN', CX + R, CY + 1.1, C.tan); else { pon('PT', 'PT', CX + R, CY + R*tn, C.tan, {r:3}); pon('TA' + i, 'TA', CX + R, CY + R*tn/2, C.tan, {seg:[CX + R, CY, CX + R, CY + R*tn]}); } }
      /* el ángulo y el radio */
      t = tr(1, 0.35, 0.9);
      if (t > 0){ tgSeg(S, CX, CY, CX + R*Math.cos(z*t), CY + R*Math.sin(z*t), C.ink, 1.3, 0); tgArco(S, CX, CY, 0.4, 0, z*t, mu, 1.5, true); }
      if (ap(1) > 0.9){ if (i) pon('AL', 'AL', CX + 0.4*Math.cos(z/2), CY + 0.4*Math.sin(z/2)); pon('PA', 'PA', Ax, Ay, null, {r:3}); pon('RU', 'RU', CX + 0.5*R*co, CY + 0.5*R*si, null, {seg:[CX, CY, Ax, Ay]}); }   /* «r = 1» nombra el radio OA entero */
      /* paso 2: el seno: la altura de A llevada al eje vertical (punteada) y el trazo azul en ese eje */
      a = tr(2, 0, 0.5);
      if (a > 0 && co !== 0) tgSeg(S, Ax, Ay, Ax + (CX - Ax)*a, Ay, mu, 1);
      a = tr(2, 0.4, 1);
      if (a > 0){ tgSeg(S, CX, CY, CX, CY + R*si*a, C.sec, 3, 0); if (a >= 1) tgMarca(S, CX, CY + R*si, C.sec, 1); if (si === 0) prAnillo(S, TG0, CX, CY, C.sec, 6); }   /* si el seno vale 0, el trazo azul se reduce a un punto: lo marca un anillo azul en O (pregunta 12) */
      if (ap(2) >= 1) pon('SA' + i, 'SA', CX, si === 0 ? CY : CY + R + 0.45, C.sec, si === 0 ? {r:7} : null);   /* por encima de la punta del eje vertical, que es el eje donde está el trazo azul: junto al trazo, dentro del círculo, el rótulo no cabe sin tapar algo */
      /* paso 3: el coseno: la punteada de A al eje horizontal y el trazo verde en ese eje, desde O */
      a = tr(3, 0, 0.5);
      if (a > 0 && si !== 0) tgSeg(S, Ax, Ay, Ax, Ay + (CY - Ay)*a, mu, 1);
      a = tr(3, 0.4, 1);
      if (a > 0){ tgSeg(S, CX, CY, CX + R*co*a, CY, C.alt, 3, 0); if (a >= 1) tgMarca(S, CX + R*co, CY, C.alt); if (co === 0) prAnillo(S, TG0, CX, CY, C.alt, 6); }   /* si el coseno vale 0, el trazo verde se reduce a un punto: anillo verde en O */
      if (ap(3) >= 1) pon('CA' + i, 'CA', CX + R*co/2, CY, C.alt, {seg:[CX, CY, CX + R*co, CY], r:co === 0 ? 7 : 0});
      /* puntos, encima de los trazos */
      tgPt(S, CX, CY, C.ink, 2.6); pon('OO', 'OO', CX, CY, null, {r:(si === 0 || co === 0) ? 7 : 3});
      if (ap(1) > 0.9) tgPt(S, Ax, Ay, C.ink, 3.2);
      if (ap(4) >= 1 && tn !== null) tgPt(S, CX + R, CY + R*tn, C.tan, 3.2);
      /* pregunta arriba; al final, a su lado, la respuesta */
      /* el ángulo elegido, arriba a la izquierda */
      T.L('Q' + i, TGANCHO ? -1.1 : -1.2, TGANCHO ? 9.0 : 8.6, 0);
      T.fin();
  }
  return {
    world:TGANCHO ? {x0:-1.3, x1:9.1, y0:-0.1, y1:9.3} : {x0:-1.3, x1:5.3, y0:0.3, y1:8.9}, aspect:TGANCHO ? 9.4/10.4 : 8.6/6.6,
    aria:'Muestra que el seno, el coseno y la tangente de un ángulo, vistos en el círculo de radio 1, son los límites en ese ángulo. Arriba a la izquierda está escrito el ángulo elegido. Animación en cinco pasos con un deslizador que elige el ángulo a entre nueve ángulos notables, de 0 a pi. Uno: el círculo de radio 1 con centro O; un arco gris con flecha marca el ángulo a y el radio llega al punto A. Dos: una línea punteada lleva la altura de A hasta el eje vertical; el trazo azul en ese eje mide seno de a, y su valor va escrito por encima de la punta del eje; cuando el seno vale 0, un anillo azul marca el punto O. Tres: otra punteada baja de A al eje horizontal; el trazo verde en ese eje, desde O, marca coseno de a, hacia la izquierda si es negativo; cuando el coseno vale 0, un anillo verde marca el punto O. Cuatro: la recta segmentada que pasa por O y A corta a la recta vertical de abscisa 1 en el punto T; el trazo burdeo va del eje horizontal a T, y tangente de a es la ordenada de T, es decir, su altura con signo. En el segundo cuadrante, en dos pi tercios, tres pi cuartos y cinco pi sextos, el punto T queda por debajo del eje horizontal, su ordenada es negativa y la tangente es negativa. Cuando a es pi medios, la recta por O y A es vertical, no hay punto T y la tangente no está definida. Cinco: la respuesta: los límites del seno, el coseno y la tangente en a son sus valores en a; en pi medios la tangente no tiene límite. Bajo la figura, fuera del dibujo, la frase de cada paso y la cuenta numerada guardan lo obtenido en cada paso, sin borrar lo anterior.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}, {id:'pos', tex:'a', min:0, max:8, step:1, value:3}],
    legend:'<span><i class="sw sec"></i> \\(\\operatorname{sen}a\\): la ordenada de \\(A\\)</span><span><i class="sw alt"></i> \\(\\cos a\\): la abscisa de \\(A\\)</span><span><i class="sw tan"></i> \\(\\tan a\\): la ordenada de \\(T\\)</span>',
    anim:{run:35000, hold:3000, still:1, apply:function(p, v){ var t = Math.min(N - 1e-6, p*N); v.q = p; v.paso = 1 + Math.floor(t); v.u = dtSuave((t - Math.floor(t))*1.4); }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ tgDibuja(S, v, {paso:N, u:1, pos:v.pos}, 'vivo' + idx(v), DIB, PZ); },
    caption:function(v){ var k = Math.round(v.paso || 1), w = k === 4 && AS[idx(v)].tn === null ? TXN : TXT[k - 1]; return 'Paso ' + k + '. ' + w[0] + ' ' + w[1]; },
    readout:function(v){ var k = Math.round(v.paso || 1), i = idx(v), A = AS[i], R, cu = [];
      function ap2(tx, d){ return d === null ? tx : tx + '\\approx ' + d; }
      if (CU[i]) CU[i].forEach(function(z){ cu.push(nomCU(z)); cu.push(z); });
      R = [
        '\\text{dato: }a=' + A.a + (A.ad ? Q + '\\text{en decimal:}\\ ' + A.a + '\\approx ' + A.ad : '') + (CU[i] ? Q + '\\text{la cuenta, con }\\pi\\approx 3{,}1416:' + Q + cu.join(Q) : '') + (A.ref ? Q + '\\text{II cuadrante: }a=\\pi-' + A.ref + Q + '\\text{denominador común:}' + Q + '\\pi-' + A.ref + '=' + fr(A.den + '\\pi', A.den) + '-' + A.ref + Q + '\\text{se restan los numeradores:}' + Q + fr(A.den + '\\pi', A.den) + '-' + A.ref + '=' + A.a + Q + '\\text{reflejo de }' + A.ref + '\\text{ (eje vertical):}' + Q + '\\text{misma ordenada;}' + Q + '\\text{abscisa con el signo cambiado}' : '') + Q + '\\text{punto del círculo de radio }1:' + Q + 'A=(\\cos a,\\ ' + SEN + 'a)' + Q + '\\text{se reemplazan sus valores:}' + Q + 'A=\\left(' + A.c + ',\\ ' + A.s + '\\right)' + Q + '\\text{¿qué límites hay en }a\\text{?}',
        '\\text{ordenada de }A:' + Q + SEN + A.a + '=' + A.s + (A.sd ? Q + '\\text{en decimal (recuadro del radián):}' + Q + A.s + '\\approx ' + A.sd : '') + Q + '\\text{el seno tiene límite siempre:}' + Q + '\\lim_{x\\to a}' + SEN + 'x=' + SEN + 'a' + Q + '\\text{se reemplaza el valor:}' + Q + SEN + 'a=' + A.s,
        '\\text{abscisa de }A:' + Q + '\\cos ' + A.a + '=' + A.c + (A.cd ? Q + '\\text{en decimal (recuadro del radián):}' + Q + A.c + '\\approx ' + A.cd : '') + Q + '\\text{el coseno tiene límite siempre:}' + Q + '\\lim_{x\\to a}\\cos x=\\cos a' + Q + '\\text{se reemplaza el valor:}' + Q + '\\cos a=' + A.c,
        A.tn === null ? '\\text{denominador: }\\cos\\dfrac{\\pi}{2}=0' + Q + '\\text{no se divide por }0:' + Q + '\\text{la tangente no está definida}' + Q + '\\text{recta por }O\\text{ y }A\\text{: vertical}' + Q + '\\text{no hay punto }T' + Q + '\\text{cerca de }\\dfrac{\\pi}{2}\\approx 1{,}57\\text{ (calculadora):}' + Q + '\\text{a la izquierda:}' + Q + '\\tan 1{,}56\\approx 92{,}62' + Q + '\\text{a la derecha:}' + Q + '\\tan 1{,}58\\approx -108{,}65' + Q + '\\text{no se acercan a ningún número}'
          : '\\text{denominador: }\\cos a=' + A.c + Q + '\\text{no es }0\\text{: se puede dividir}' + Q + '\\text{definición de tangente:}' + Q + '\\tan a=\\dfrac{' + SEN + 'a}{\\cos a}' + Q + A.div.join(Q) + Q + '\\text{es la ordenada de }T=(1,\\ \\tan a)' + (A.ref ? Q + '\\text{II cuadrante: }\\tan a\\text{ es negativa;}' + Q + 'T\\text{ queda bajo el eje horizontal}' : ''),
        A.tn === null ? '\\text{límite del seno (paso 2):}' + Q + '\\lim_{x\\to a}' + SEN + 'x=1' + Q + '\\text{límite del coseno (paso 3):}' + Q + '\\lim_{x\\to a}\\cos x=0' + Q + '\\text{arriba, límite }1\\text{; abajo, límite }0' + Q + '\\text{cerca de }\\tfrac{\\pi}{2}\\text{ el coseno no vale }0' + Q + '\\text{(sus ceros están a media vuelta):}' + Q + '\\lim_{x\\to \\pi/2}\\tan x\\text{ no existe}' + Q + '\\text{ahí no se puede reemplazar}'
          : '\\text{propiedad del cociente:}' + Q + '\\lim_{x\\to a}\\tan x=\\tan a' + Q + '\\text{se reemplaza el valor (paso 4):}' + Q + '\\tan a=' + A.tn + Q + '\\text{los tres límites en }a=' + A.a + ':' + Q + SEN + 'a=' + A.s + Q + '\\cos a=' + A.c + Q + '\\tan a=' + A.tn];
      return dtPasos(R.slice(0, k)); }
  };
})());
