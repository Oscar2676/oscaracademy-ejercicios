/* L28 H01 v011 · ayudantes propios de esta hoja (prefijo h1). Regla H17 (1-dic): el lienzo lleva solo el gráfico, a todo el ancho, con letra de 15 px (13 px en teléfono) y trazos de 3 px; «Qué muestra», la frase de cada paso y la cuenta numerada van fuera del lienzo, debajo. Ubicación de rótulos por medición, adaptada de L30 H11 v006 (tgEtq, tgDibuja) */
var H1ANCHO = typeof window === 'undefined' || !window.innerWidth || window.innerWidth >= 600;
function h1Fs(S){ return S.w >= 600 ? 15 : 13; }
/* flecha de trazo w (3 px) con punta proporcionada */
function h1Flecha(S, x0, y0, x1, y1, col, w){ var c = S.ctx, ax = S.X(x0), ay = S.Y(y0), bx = S.X(x1), by = S.Y(y1), d = Math.hypot(bx - ax, by - ay), ux, uy, L = 13, H = 5.5; if (d < 2) return; ux = (bx - ax)/d; uy = (by - ay)/d; if (d < L + 2){ L = d*0.6; H = L*0.42; }
  c.strokeStyle = col; c.lineWidth = w || 3; c.setLineDash([]); c.lineCap = 'butt'; c.beginPath(); c.moveTo(ax, ay); c.lineTo(bx - ux*(L - 2), by - uy*(L - 2)); c.stroke();
  c.fillStyle = col; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx - ux*L - uy*H, by - uy*L + ux*H); c.lineTo(bx - ux*L + uy*H, by - uy*L - ux*H); c.closePath(); c.fill(); }
/* trazo (dash: arreglo o nada = continuo) y punto, en coordenadas del mundo */
function h1Seg(S, x0, y0, x1, y1, col, w, dash){ var c = S.ctx; c.strokeStyle = col; c.lineWidth = w || 1; c.setLineDash(dash || []); c.beginPath(); c.moveTo(S.X(x0), S.Y(y0)); c.lineTo(S.X(x1), S.Y(y1)); c.stroke(); c.setLineDash([]); }
function h1Pt(S, x, y, col, r){ var c = S.ctx; c.fillStyle = col; c.beginPath(); c.arc(S.X(x), S.Y(y), r || 3, 0, 6.2832); c.fill(); }
/* relleno de una pieza (o banda de resaltado): no es un trazo; al ubicar y al medir los rótulos (H1REC, H1MIDE) no se dibuja, para que el rótulo de una pieza pueda ir encima de ella */
function h1Rel(S, pts, col, alpha){ if (H1REC || (typeof window !== 'undefined' && window.H1MIDE)) return; S.poly(pts, {fill:col, alpha:alpha}); }
/* cota: línea fina con una punta de flecha en cada extremo y una marca corta que cierra cada extremo (regla H4; v011) */
function h1Cota(S, x0, y0, x1, y1, col){ var c = S.ctx, ax = S.X(x0), ay = S.Y(y0), bx = S.X(x1), by = S.Y(y1), d = Math.hypot(bx - ax, by - ay), nx, ny, ux, uy, L = 7, Hh = 2.8; if (d < 1) return; ux = (bx - ax)/d; uy = (by - ay)/d; nx = -uy*4; ny = ux*4; if (d < 2*L + 4){ L = d*0.3; Hh = L*0.4; }
  c.strokeStyle = col || S.C.ink; c.fillStyle = col || S.C.ink; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(ax, ay); c.lineTo(bx, by); c.moveTo(ax - nx, ay - ny); c.lineTo(ax + nx, ay + ny); c.moveTo(bx - nx, by - ny); c.lineTo(bx + nx, by + ny); c.stroke();
  c.beginPath(); c.moveTo(ax, ay); c.lineTo(ax + ux*L - uy*Hh, ay + uy*L + ux*Hh); c.lineTo(ax + ux*L + uy*Hh, ay + uy*L - ux*Hh); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(bx, by); c.lineTo(bx - ux*L - uy*Hh, by - uy*L + ux*Hh); c.lineTo(bx - ux*L + uy*Hh, by - uy*L - ux*Hh); c.closePath(); c.fill(); }
/* ejes finos con punta de flecha */
function h1Ejes(S, xa, xb, ya, yb){ var c = S.ctx, C = S.C, X0 = S.X(xa), X1 = S.X(xb), Y0 = S.Y(ya), Y1 = S.Y(yb), ox = S.X(0), oy = S.Y(0);
  c.strokeStyle = C.ink; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(X0, oy); c.lineTo(X1, oy); c.moveTo(ox, Y0); c.lineTo(ox, Y1); c.stroke();
  c.fillStyle = C.ink; c.beginPath(); c.moveTo(X1 + 6, oy); c.lineTo(X1 - 2, oy - 3.5); c.lineTo(X1 - 2, oy + 3.5); c.closePath(); c.fill(); c.beginPath(); c.moveTo(ox, Y1 - 6); c.lineTo(ox - 3.5, Y1 + 2); c.lineTo(ox + 3.5, Y1 + 2); c.closePath(); c.fill(); }
/* marca corta sobre un eje (v = 1: eje vertical) */
function h1Marca(S, x, y, v){ var c = S.ctx; c.strokeStyle = S.C.ink; c.lineWidth = 1.2; c.setLineDash([]); c.beginPath(); if (v){ c.moveTo(S.X(x) - 4, S.Y(y)); c.lineTo(S.X(x) + 4, S.Y(y)); } else { c.moveTo(S.X(x), S.Y(y) - 4); c.lineTo(S.X(x), S.Y(y) + 4); } c.stroke(); }

/* La cuenta de abajo (fuera del lienzo): un bloque numerado por paso. Primera línea: la frase del paso (no se borra: regla G-2). Después, una operación por línea, con su nombre debajo, en letra chica (cada línea de 28 letras o menos: a 390 px no se corta) */
var H1Q = '\\\\[3pt]&\\qquad ';
function h1Bloque(frase, ops){ var s = frase.map(function(f, i){ return (i ? '\\\\&\\qquad ' : '') + '\\text{' + f + '}'; }).join('');
  (ops || []).forEach(function(o){ s += H1Q + o[0] + (o[1] ? '\\\\[-3pt]&\\qquad{\\small ' + h1Nota(o[1]) + '}' : ''); }); return s; }
/* nota de una línea: texto, con trozos de fórmula entre § y § */
function h1Nota(t){ return t.split('§').map(function(p, i){ return i % 2 ? p : (p ? '\\text{' + p + '}' : ''); }).join(''); }
/* duración de cada paso: 4 s más 2,2 s por cada línea de la cuenta que aparece en ese paso (regla G-7) */
function h1Ritmo(B){ return dtRitmo(B.map(function(b){ return 4000 + 2200*(b.split('\\\\').length); })); }

/* Ubicación de los rótulos por medición (de L30 H11 v005-v006). Cada escena se dibuja primero en su estado final (nada se borra, así que todo lo anterior está ahí) y se mira el lienzo píxel a píxel. Cada rótulo queda a 6 px o más de todo trazo y de todo otro rótulo, y a 12 px o menos de lo que nombra (el punto (x, y) que se le da, o el trazo ob.seg). Si no se puede, va donde su línea guía hasta lo que nombra no cruce ningún trazo ni rótulo (la más corta). La ubicación se guarda y vale para todos los pasos. Los rótulos de NOG (fórmulas y títulos que no nombran un punto) solo cuidan los 6 px */
var H1C = {}, H1REC = null, H1GAP = 6, H1CERCA = 12;
function h1Etq(S, PZ, clave, NOG){ var on = {}, esc = String(clave).split('|')[0];
  if (typeof window !== 'undefined' && !H1REC){ window.H1OBJ = window.H1OBJ || {}; window.H1OBJ[esc] = {}; }   /* para la medición (qa): qué nombra cada rótulo y su guía */
  return { L:function(id, x, y, ax, dx, dy, ob){ var px = S.X(x) + (dx || 0), py = S.Y(y) + (dy || 0), q, sg = ob && ob.seg ? ob.seg.map(function(z, n){ return n % 2 ? S.Y(z) : S.X(z); }) : null,   /* v010: seg puede traer varios trazos seguidos (x0, y0, x1, y1, x0', y0', …) */ ro = ob && ob.r ? ob.r : 0; ax = ax == null ? -50 : ax;
      if (H1REC){ H1REC.push({id:id, px:px, py:py, ax:ax, ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, fijo:!!(ob && ob.fijo)}); return; }
      q = H1C[clave] && H1C[clave][id]; if (q && q.oculto) return;
      if (q){ px += q.dx; py += q.dy; if (q.g) h1GuiaS(S, q.g); }
      if (typeof window !== 'undefined' && window.H1OBJ) window.H1OBJ[esc][id] = {ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, g:q && q.g ? q.g : null, nog:!!NOG[id]};
      on[id] = 1; S.lab(id, px, py, ax, -50, true); },
    fin:function(){ if (H1REC) return; PZ.forEach(function(e){ if (!on[e[0]]) S.lab(e[0], 0, 0, 0, 0, false); }); } }; }
function h1GuiaS(S, g){ var c = S.ctx; if (typeof window !== 'undefined' && window.H1MIDE) return; c.strokeStyle = S.C.muted || '#6b6b6b'; c.lineWidth = 0.9; c.setLineDash([]); c.beginPath(); c.moveTo(g[0], g[1]); c.lineTo(g[2], g[3]); c.stroke(); c.fillStyle = S.C.muted || '#6b6b6b'; c.beginPath(); c.arc(g[0], g[1], 1.8, 0, 6.2832); c.fill(); }   /* v010: la guía lleva un punto en el extremo que apunta a lo nombrado (no se confunde con un signo menos) */
/* v010: cambia el texto de un rótulo (det2-vivo: el determinante escrito dentro del paralelogramo, distinto en cada posición) */
function h1Tex(S, PZ, id, tex, clase){ if (typeof document === 'undefined') return; var cv = S.ctx.canvas, plot = cv.parentNode, labs = plot ? plot.querySelectorAll('.lab') : [], n; for (n = 0; n < PZ.length; n++) if (PZ[n][0] === id) break; var e = labs[n]; if (!e) return; if (clase){ e.classList.remove('c-tan', 'c-alt', 'pt'); e.classList.add(clase); } if (e.dataset.h1 === tex) return; e.dataset.h1 = tex; e.dataset.tex = tex; if (window.MathJax && MathJax.tex2svg) e.replaceChildren(MathJax.tex2svg(tex, {display:false})); else e.textContent = tex; }
function h1DSeg(p, q){ var m = 1e9, k, t, x, y, dx = q[2] - q[0], dy = q[3] - q[1], L2 = dx*dx + dy*dy || 1; for (k = 0; k <= 20; k++){ x = p[0] + (p[2] - p[0])*k/20; y = p[1] + (p[3] - p[1])*k/20; t = Math.max(0, Math.min(1, ((x - q[0])*dx + (y - q[1])*dy)/L2)); m = Math.min(m, Math.hypot(x - q[0] - t*dx, y - q[1] - t*dy)); } return m; }
function h1Cruza(p, q){ function o(ax, ay, bx, by, cx, cy){ return (bx - ax)*(cy - ay) - (by - ay)*(cx - ax); } var d1 = o(q[0], q[1], q[2], q[3], p[0], p[1]), d2 = o(q[0], q[1], q[2], q[3], p[2], p[3]), d3 = o(p[0], p[1], p[2], p[3], q[0], q[1]), d4 = o(p[0], p[1], p[2], p[3], q[2], q[3]); return d1*d2 < 0 && d3*d4 < 0; }
function h1Dibuja(S, v, vf, clave, DIB, PZ, NOG){ var c = S.ctx, cv = c.canvas, plot = cv.parentNode, labs = plot ? plot.querySelectorAll('.lab') : [], firma = 0, i;
  for (i = 0; i < labs.length; i++) firma += labs[i].offsetWidth*7 + labs[i].offsetHeight;
  clave = clave + '|' + Math.round(S.w) + '|' + firma; if (!H1C[clave] && Object.keys(H1C).length > 400) H1C = {};   /* det2-vivo guarda una ubicación por posición de la flecha: se limpia cada tanto */
  if (!H1C[clave] && labs.length === PZ.length && typeof document !== 'undefined'){
    H1REC = []; DIB(S, vf, clave); var req = H1REC; H1REC = null;
    var dpr = cv.width/S.w, W = cv.width, H = cv.height, d = c.getImageData(0, 0, W, H).data, INK = new Uint8Array(W*H), I = new Int32Array((W + 1)*(H + 1)), x, y, j, fila;
    for (y = 0; y < H; y++){ fila = 0; for (x = 0; x < W; x++){ j = (y*W + x)*4; INK[y*W + x] = d[j + 3] > 60 && !(d[j] > 235 && d[j + 1] > 235 && d[j + 2] > 235) && !(d[j] > 200 && Math.abs(d[j] - d[j + 1]) < 6 && Math.abs(d[j + 1] - d[j + 2]) < 6) ? 1 : 0;   /* la cuadrícula gris clara no cuenta como trazo (igual que en la medición) */ fila += INK[y*W + x]; I[(y + 1)*(W + 1) + x + 1] = I[y*(W + 1) + x + 1] + fila; } }
    function tinta(l, t, r, b){ l = Math.max(0, Math.floor(l*dpr)); t = Math.max(0, Math.floor(t*dpr)); r = Math.min(W, Math.ceil(r*dpr)); b = Math.min(H, Math.ceil(b*dpr)); if (r <= l || b <= t) return 0; return I[b*(W + 1) + r] - I[t*(W + 1) + r] - I[b*(W + 1) + l] + I[t*(W + 1) + l]; }
    var idx = {}; PZ.forEach(function(e, n){ idx[e[0]] = n; });
    var puestos = [], guias = [], res = {}, G = H1GAP;
    function caja(q, ox, oy){ var e = labs[idx[q.id]], w = e.offsetWidth, h = e.offsetHeight, l = q.px + ox + q.ax/100*w, t = q.py + oy - h/2; return [l, t, l + w, t + h]; }
    function dcaja(b, x0, y0){ var dx = Math.max(b[0] - x0, 0, x0 - b[2]), dy = Math.max(b[1] - y0, 0, y0 - b[3]); return Math.hypot(dx, dy); }
    function dobj(b, q){ var m = dcaja(b, q.ox, q.oy), k, j; if (q.seg) for (j = 0; j + 3 < q.seg.length; j += 4) for (k = 0; k <= 40; k++) m = Math.min(m, dcaja(b, q.seg[j] + (q.seg[j + 2] - q.seg[j])*k/40, q.seg[j + 1] + (q.seg[j + 3] - q.seg[j + 1])*k/40)); return m - (q.r || 0); }
    function enGuia(b){ for (var n = 0; n < guias.length; n++){ var g = guias[n], k; for (k = 0; k <= 20; k++){ var gx = g[0] + (g[2] - g[0])*k/20, gy = g[1] + (g[3] - g[1])*k/20; if (gx > b[0] - 3 && gx < b[2] + 3 && gy > b[1] - 3 && gy < b[3] + 3) return true; } } return false; }
    function libre(b){ if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return false; if (tinta(b[0] - G - 0.5, b[1] - G - 0.5, b[2] + G + 0.5, b[3] + G + 0.5) > 0) return false;
      for (var n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G && p[0] < b[2] + G && b[1] < p[3] + G && p[1] < b[3] + G) return false; } return !enGuia(b); }
    var HOLG = 1; function guia(b, x0, y0){ var x1 = Math.max(b[0], Math.min(x0, b[2])), y1 = Math.max(b[1], Math.min(y0, b[3])), L = Math.hypot(x1 - x0, y1 - y0), ux, uy, k, gx, gy, n, p, A;
      if (L < 21) return null; ux = (x1 - x0)/L; uy = (y1 - y0)/L; A = [x0 + ux*7, y0 + uy*7];
      for (k = 0; k <= L; k += 0.7){ gx = A[0] + ux*k; gy = A[1] + uy*k; if (k > L - 4) break; var px = Math.round(gx*dpr), py = Math.round(gy*dpr); if (px < 1 || py < 1 || px >= W - 1 || py >= H - 1) return null; if (INK[py*W + px] || (HOLG && (INK[py*W + px - 1] || INK[py*W + px + 1] || INK[(py - 1)*W + px] || INK[(py + 1)*W + px]))) return null;   /* 1 px de holgura a cada lado (si no se puede, sin holgura) */
        for (n = 0; n < puestos.length; n++){ p = puestos[n]; if (gx > p[0] - 2 && gx < p[2] + 2 && gy > p[1] - 2 && gy < p[3] + 2) return null; } }
      var Gq = [A[0], A[1], x1 - ux*4, y1 - uy*4];
      for (n = 0; n < guias.length; n++) if (h1Cruza(Gq, guias[n]) || h1DSeg(Gq, guias[n]) < 10) return null;   /* v011: una guía no cruza otra guía ni pasa a menos de 10 px de ella */
      return Gq; }
    var CAND = []; for (var ry = -90; ry <= 90; ry += 2) for (var rx = -120; rx <= 120; rx += 2) CAND.push([rx, ry]); CAND.sort(function(a, b){ return (a[0]*a[0] + 1.3*a[1]*a[1]) - (b[0]*b[0] + 1.3*b[1]*b[1]); });
    var vistos = {}; req = req.filter(function(q){ if (vistos[q.id] || idx[q.id] == null) return false; vistos[q.id] = 1; return true; });
    req.sort(function(a, b){ return idx[a.id] - idx[b.id]; });
    req.filter(function(q){ return q.fijo; }).forEach(function(q){ puestos.push(caja(q, 0, 0)); res[q.id] = {dx:0, dy:0}; });
    function costo(b){ var n, k = 0; if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return 1e9; k = tinta(b[0] - G, b[1] - G, b[2] + G, b[3] + G)*10; for (n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G && p[0] < b[2] + G && b[1] < p[3] + G && p[1] < b[3] + G) k += 5000; } return k; }
    req.filter(function(q){ return !q.fijo; }).forEach(function(q){ var n, b, o = null, g = null, mejor = 1e18, kk, ng = !!NOG[q.id];
      for (n = 0; n < CAND.length && !o; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (libre(b) && (ng || dobj(b, q) <= H1CERCA - 1)) o = CAND[n]; }
      for (HOLG = 1; HOLG >= 0 && !o && !ng; HOLG--) for (n = 0; n < CAND.length; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (!libre(b)) continue; var gg = guia(b, q.ox, q.oy); if (!gg) continue; kk = Math.hypot(gg[2] - gg[0], gg[3] - gg[1]); if (kk < mejor){ mejor = kk; o = CAND[n]; g = gg; } }
      if (!o){ mejor = 1e18; for (n = 0; n < CAND.length; n++){ kk = costo(caja(q, CAND[n][0], CAND[n][1])) + Math.abs(CAND[n][0]) + Math.abs(CAND[n][1]); if (kk < mejor){ mejor = kk; o = CAND[n]; } } }
      puestos.push(caja(q, o[0], o[1])); if (g) guias.push(g); res[q.id] = {dx:o[0], dy:o[1], g:g}; });
    H1C[clave] = res; c.clearRect(0, 0, S.w, S.h); c.fillStyle = S.C.bg; c.fillRect(0, 0, S.w, S.h); }
  DIB(S, v, clave); }
/* escena genérica de un paralelogramo con números (ejemplo 2 y ejercicio C): ejes con escala, las dos columnas como flechas, la cuarta esquina como suma de las flechas, el paralelogramo y su área = |det| */
function h1Para(cfg){
  var N = 4, u = cfg.u, w = cfg.v, s = [u[0] + w[0], u[1] + w[1]], D = u[0]*w[1] - w[0]*u[1], NOG = {T4:1};
  var PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['EO', 'O', 'O', ''], ['LU', '\\vec u=' + cfg.tu, 'u', 'c-sec'], ['LV', '\\vec v=' + cfg.tv, 'v', 'diff'],
    ['LS', '\\vec u+\\vec v=' + cfg.ts, 'u + v', ''], ['T4', cfg.area[0], cfg.area[1], 'c-tan']];
  var MC = cfg.marco;   /* v010: escala en un marco (como det2-vivo): cuadrícula gris clara, números en el borde de abajo (x) y en el izquierdo (y), todos del mismo lado; las punteadas llevan cada punta hasta el borde */
  if (MC){ MC.xs.forEach(function(i){ PZ.push(['gx' + i, '' + i, ('' + i).replace('-', '−'), '']); }); MC.ys.forEach(function(i){ PZ.push(['gy' + i, '' + i, ('' + i).replace('-', '−'), '']); }); }
  else cfg.marcas.forEach(function(m){ PZ.push(['m' + m[0] + m[1], m[2], m[2].replace('-', '−'), '']); });
  function DIB(S, v, clave){ var k = Math.round(v.paso || 1), uu = v.u == null ? 1 : v.u, C = S.C, T = h1Etq(S, PZ, clave, NOG), c = S.ctx, mu = C.muted || '#6b6b6b', a;
    function ap(n){ return k > n ? 1 : (k === n ? uu : 0); }
    /* paso 1: ejes con escala y la primera flecha, con sus coordenadas llevadas a los ejes */
    if (MC){ c.strokeStyle = 'rgba(120,120,120,0.22)'; c.lineWidth = 1; c.setLineDash([]);
      MC.xs.forEach(function(i){ c.beginPath(); c.moveTo(S.X(i), S.Y(MC.YB)); c.lineTo(S.X(i), S.Y(MC.YT)); c.stroke(); T.L('gx' + i, i, MC.YB, -50, 0, h1Fs(S)*0.5 + 12, {fijo:true}); });
      MC.ys.forEach(function(i){ c.beginPath(); c.moveTo(S.X(MC.XL), S.Y(i)); c.lineTo(S.X(MC.XR), S.Y(i)); c.stroke(); T.L('gy' + i, MC.XL, i, -100, -11, 0, {fijo:true}); }); }
    h1Ejes(S, cfg.ex[0], cfg.ex[1], cfg.ey[0], cfg.ey[1]); T.L('EX', cfg.ex[1], 0, 0, 10, 12); T.L('EY', 0, cfg.ey[1], 0, 10, 4); T.L('EO', 0, 0, -100, -6, 12, {r:3});
    if (!MC) cfg.marcas.forEach(function(m){ var y0 = m[0] === 0; h1Marca(S, m[0], m[1], y0 ? 1 : 0); T.L('m' + m[0] + m[1], m[0], m[1], m[5] != null ? m[5] : (y0 ? -100 : -50), m[3] != null ? m[3] : (y0 ? -12 : 0), m[4] != null ? m[4] : (y0 ? 0 : 21), {r:3, fijo:true}); });   /* m = [x, y, texto, dx, dy, ax]: el número junto a su marca, por defecto a la izquierda del eje y o bajo el eje x */   /* los números de la escala van fijos junto a su marca */
    /* paso 3 (se dibuja debajo): el paralelogramo y las copias de las flechas que llegan a la cuarta esquina */
    a = ap(3); if (a > 0){ h1Rel(S, [[0, 0], u, s, w], C.tan, 0.22*a); h1Seg(S, u[0], u[1], u[0] + w[0]*a, u[1] + w[1]*a, C.rise, 1.6, [6, 4]); h1Seg(S, w[0], w[1], w[0] + u[0]*a, w[1] + u[1]*a, C.sec, 1.6, [6, 4]); }
    if (ap(3) >= 0.9){ h1Pt(S, s[0], s[1], C.ink, 3.4); T.L('LS', s[0], s[1], 0, 10, -10, {r:3.4}); }
    a = ap(1); if (a > 0){ h1Seg(S, u[0], u[1], u[0], MC ? MC.YB : 0, mu, 1, [3, 3]); h1Seg(S, u[0], u[1], MC ? MC.XL : 0, u[1], mu, 1, [3, 3]); h1Flecha(S, 0, 0, u[0]*a, u[1]*a, C.sec, 3); if (a > 0.8) T.L('LU', u[0], u[1], 0, 10, 0, {r:4}); }
    a = ap(2); if (a > 0){ h1Seg(S, w[0], w[1], w[0], MC ? MC.YB : 0, mu, 1, [3, 3]); h1Seg(S, w[0], w[1], MC ? MC.XL : 0, w[1], mu, 1, [3, 3]); h1Flecha(S, 0, 0, w[0]*a, w[1]*a, C.rise, 3); if (a > 0.8) T.L('LV', w[0], w[1], 0, 10, 0, {r:4}); }
    h1Pt(S, 0, 0, C.ink, 3);
    if (ap(4) > 0.5) T.L('T4', cfg.pt4[0], cfg.pt4[1], cfg.pt4[2] == null ? -50 : cfg.pt4[2], 0, 0, cfg.pt4[3] ? {fijo:true} : null);   /* v010: pt4[3] = fijo (el área va dentro del paralelogramo, en el punto dado) */
    T.fin(); }
  var B = cfg.bloques, RT = h1Ritmo(B);
  return {
    world:H1ANCHO ? cfg.wa : cfg.wt, aspect:H1ANCHO ? (cfg.wa.y1 - cfg.wa.y0)/(cfg.wa.x1 - cfg.wa.x0) : (cfg.wt.y1 - cfg.wt.y0)/(cfg.wt.x1 - cfg.wt.x0),
    aria:cfg.aria, labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u\\), primera columna</span><span><i class="sw rise"></i> \\(\\vec v\\), segunda columna</span><span><i class="sw tan"></i> paralelogramo</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ h1Dibuja(S, v, {paso:N, u:1}, cfg.clave, DIB, PZ, NOG); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + ' de ' + N + '. ' + cfg.frases[k - 1]; },
    readout:function(v){ var k = Math.round(v.paso || 1); return dtPasos(B.slice(0, k)); }
  }; }
