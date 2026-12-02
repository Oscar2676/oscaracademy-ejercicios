/* utilidades de L31 H02 (racionalización), prefijo a2. Adaptadas de los ayudantes tg de L30 H11 v006 (APR del 2-dic):
   lienzo solo con el gráfico, a todo el ancho; letra de 15 px (13 px en teléfono); rótulos ubicados por medición */
var A2ANCHO = typeof window === 'undefined' || !window.innerWidth || window.innerWidth >= 600;
var A2M0 = lmMarco(0, 0, 1, 1, 0, 1, 0, 1);   /* marco identidad: coordenadas del mundo */
function a2Fs(S){ return S.w >= 600 ? 15 : 13; }
/* número o palabra corta en el lienzo, en píxeles, con fondo opcional */
function a2Tx(S, t, px, py, col, al, fondo){ var c = S.ctx, fs = a2Fs(S), w; c.font = '600 ' + fs + 'px "Source Sans 3", system-ui, sans-serif'; c.textBaseline = 'middle'; c.textAlign = al || 'center'; if (fondo){ w = c.measureText(t).width; c.globalAlpha = 0.9; c.fillStyle = S.C.bg || '#fff'; c.fillRect((al === 'left' ? px : (al === 'right' ? px - w : px - w/2)) - 3, py - fs*0.5 - 2, w + 6, fs + 4); c.globalAlpha = 1; } c.fillStyle = col || S.C.muted || '#6b6b6b'; c.fillText(t, px, py); }
/* ejes de un marco M con punta de flecha; marcas en las listas mx y my; se numeran las de nx y ny */
function a2Ejes(S, M, mx, my, nx, ny){ var c = S.ctx, C = S.C, fs = a2Fs(S), X0 = S.X(M.gx(M.x0)), X1 = S.X(M.gx(M.x1)), Y0 = S.Y(M.gy(M.y0)), Y1 = S.Y(M.gy(M.y1)), ox = S.X(M.gx(0)), oy = S.Y(M.gy(0));
  c.setLineDash([]); c.strokeStyle = C.ink; c.lineWidth = 1; c.beginPath(); c.moveTo(X0, oy); c.lineTo(X1, oy); c.moveTo(ox, Y0); c.lineTo(ox, Y1); c.stroke();
  c.fillStyle = C.ink; c.beginPath(); c.moveTo(X1 + 5, oy); c.lineTo(X1 - 2, oy - 3); c.lineTo(X1 - 2, oy + 3); c.closePath(); c.fill(); c.beginPath(); c.moveTo(ox, Y1 - 5); c.lineTo(ox - 3, Y1 + 2); c.lineTo(ox + 3, Y1 + 2); c.closePath(); c.fill();
  mx.forEach(function(x){ c.strokeStyle = C.ink; c.beginPath(); c.moveTo(S.X(M.gx(x)), oy - 3); c.lineTo(S.X(M.gx(x)), oy + 3); c.stroke(); if (nx.indexOf(x) >= 0) a2Tx(S, lmT(x, 2), S.X(M.gx(x)), oy + fs*0.5 + 6); });
  my.forEach(function(y){ c.strokeStyle = C.ink; c.beginPath(); c.moveTo(ox - 3, S.Y(M.gy(y))); c.lineTo(ox + 3, S.Y(M.gy(y))); c.stroke(); if (ny.indexOf(y) >= 0) a2Tx(S, lmT(y, 2), ox - 7, S.Y(M.gy(y)), null, 'right'); }); }
/* marca corta sobre el eje horizontal de un marco, en la abscisa x */
function a2MarcaY(S, M, y, col){ var c = S.ctx; c.strokeStyle = col; c.lineWidth = 1.6; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(0)) - 5, S.Y(M.gy(y))); c.lineTo(S.X(M.gx(0)) + 5, S.Y(M.gy(y))); c.stroke(); }
function a2Marca(S, M, x, col){ var c = S.ctx; c.strokeStyle = col; c.lineWidth = 1.6; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(M.gx(x)), S.Y(M.gy(0)) - 5); c.lineTo(S.X(M.gx(x)), S.Y(M.gy(0)) + 5); c.stroke(); }

/* Rótulos ubicados por medición (como tgDibuja de L30 H11): la escena se dibuja primero en su estado final, se mira el lienzo píxel a píxel y cada rótulo
   queda a 6 px o más de todo trazo y de todo otro rótulo, y a 12 px o menos de lo que nombra; si no se puede, lleva una línea guía corta que no cruza nada.
   Los rótulos de la lista nog (fórmulas que no nombran un punto) solo cuidan los 6 px. La ubicación se guarda y vale para todos los pasos */
var A2C = {}, A2REC = null, A2GAP = 6, A2CERCA = 12;
function a2Etq(S, PZ, clave, nog){ var on = {}, esc = String(clave).split('|')[0];
  if (typeof window !== 'undefined' && !A2REC){ window.A2OBJ = window.A2OBJ || {}; window.A2OBJ[esc] = {}; }
  return { L:function(id, x, y, ax, dx, dy, ob){ var px = S.X(x) + (dx || 0), py = S.Y(y) + (dy || 0), q, sg = ob && ob.seg ? [S.X(ob.seg[0]), S.Y(ob.seg[1]), S.X(ob.seg[2]), S.Y(ob.seg[3])] : null, ro = ob && ob.r ? ob.r : 0; ax = ax == null ? -50 : ax;
      if (A2REC){ A2REC.push({id:id, px:px, py:py, ax:ax, ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, fijo:!!(ob && ob.fijo)}); return; }
      q = A2C[clave] && A2C[clave][id];
      if (q){ px += q.dx; py += q.dy; if (q.g) a2GuiaS(S, q.g); }
      if (typeof window !== 'undefined' && window.A2OBJ) window.A2OBJ[esc][id] = {ox:S.X(x), oy:S.Y(y), r:ro, seg:sg, g:(ob && ob.g) || (q && q.g ? q.g : null), nog:!!(nog && nog[id])};
      on[id] = 1; S.lab(id, px, py, ax, -50, true); },
    fin:function(){ if (A2REC) return; PZ.forEach(function(e){ if (!on[e[0]]) S.lab(e[0], 0, 0, 0, 0, false); }); } }; }
function a2GuiaS(S, g){ var c = S.ctx; if (typeof window !== 'undefined' && window.A2MIDE) return; c.strokeStyle = S.C.muted || '#6b6b6b'; c.lineWidth = 0.9; c.setLineDash([]); c.beginPath(); c.moveTo(g[0], g[1]); c.lineTo(g[2], g[3]); c.stroke(); }
function a2Dibuja(S, v, vf, clave, DIB, PZ, nog){ var c = S.ctx, cv = c.canvas, plot = cv.parentNode, labs = plot ? plot.querySelectorAll('.lab') : [], firma = 0, i;
  nog = nog || {};
  for (i = 0; i < labs.length; i++) firma += labs[i].offsetWidth*7 + labs[i].offsetHeight;
  clave = clave + '|' + Math.round(S.w) + '|' + firma;
  if (!A2C[clave] && labs.length === PZ.length && typeof document !== 'undefined'){
    A2REC = []; DIB(S, vf, clave); var req = A2REC; A2REC = null;
    var dpr = cv.width/S.w, W = cv.width, H = cv.height, d = c.getImageData(0, 0, W, H).data, INK = new Uint8Array(W*H), I = new Int32Array((W + 1)*(H + 1)), x, y, j, fila;
    for (y = 0; y < H; y++){ fila = 0; for (x = 0; x < W; x++){ j = (y*W + x)*4; INK[y*W + x] = d[j + 3] > 60 && !(d[j] > 235 && d[j + 1] > 235 && d[j + 2] > 235) ? 1 : 0; fila += INK[y*W + x]; I[(y + 1)*(W + 1) + x + 1] = I[y*(W + 1) + x + 1] + fila; } }
    function tinta(l, t, r, b){ l = Math.max(0, Math.floor(l*dpr)); t = Math.max(0, Math.floor(t*dpr)); r = Math.min(W, Math.ceil(r*dpr)); b = Math.min(H, Math.ceil(b*dpr)); if (r <= l || b <= t) return 0; return I[b*(W + 1) + r] - I[t*(W + 1) + r] - I[b*(W + 1) + l] + I[t*(W + 1) + l]; }
    var idx = {}; PZ.forEach(function(e, n){ idx[e[0]] = n; });
    var puestos = [], guias = [], res = {}, G = A2GAP;
    function caja(q, ox, oy){ var e = labs[idx[q.id]], w = e.offsetWidth, h = e.offsetHeight, l = q.px + ox + q.ax/100*w, t = q.py + oy - h/2; return [l, t, l + w, t + h]; }
    function dcaja(b, x0, y0){ var dx = Math.max(b[0] - x0, 0, x0 - b[2]), dy = Math.max(b[1] - y0, 0, y0 - b[3]); return Math.hypot(dx, dy); }
    function dobj(b, q){ var m = dcaja(b, q.ox, q.oy), k; if (q.seg) for (k = 0; k <= 40; k++) m = Math.min(m, dcaja(b, q.seg[0] + (q.seg[2] - q.seg[0])*k/40, q.seg[1] + (q.seg[3] - q.seg[1])*k/40)); return m - (q.r || 0); }
    function enGuia(b){ for (var n = 0; n < guias.length; n++){ var g = guias[n], k; for (k = 0; k <= 20; k++){ var gx = g[0] + (g[2] - g[0])*k/20, gy = g[1] + (g[3] - g[1])*k/20; if (gx > b[0] - 3 && gx < b[2] + 3 && gy > b[1] - 3 && gy < b[3] + 3) return true; } } return false; }
    function libre(b){ if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return false; if (tinta(b[0] - G - 0.5, b[1] - G - 0.5, b[2] + G + 0.5, b[3] + G + 0.5) > 0) return false;
      for (var n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G && p[0] < b[2] + G && b[1] < p[3] + G && p[1] < b[3] + G) return false; } return !enGuia(b); }
    var OBJ = [];   /* puntos nombrados (sin trazo): un rótulo queda más cerca del suyo que de cualquier otro, y ninguna guía pasa junto a otro */
    function masCerca(b, q){ var d = dobj(b, q), n, o; for (n = 0; n < OBJ.length; n++){ o = OBJ[n]; if (o.id === q.id || Math.hypot(o.ox - q.ox, o.oy - q.oy) < 1) continue; if (dobj(b, o) <= d + 3) return false; } return true; }
    function lejosOtros(b, q){ for (var n = 0; n < OBJ.length; n++){ var o = OBJ[n]; if (o.id === q.id || Math.hypot(o.ox - q.ox, o.oy - q.oy) < 1) continue; if (dobj(b, o) < 8) return false; } return true; }
    function guia(b, x0, y0, r0, q){ var x1 = Math.max(b[0], Math.min(x0, b[2])), y1 = Math.max(b[1], Math.min(y0, b[3])), L = Math.hypot(x1 - x0, y1 - y0), ux, uy, k, gx, gy, n, p, A, B, e0 = Math.max(5, (r0 || 0) + 3);   /* la guía parte fuera de la marca de lo que nombra (punto, anillo) */
      if (L < e0 + 10) return null; ux = (x1 - x0)/L; uy = (y1 - y0)/L; A = [x0 + ux*e0, y0 + uy*e0]; B = [x1 - ux*4, y1 - uy*4];
      for (k = 0; k <= L - e0; k += 0.7){ gx = A[0] + ux*k; gy = A[1] + uy*k; if (k > L - e0 - 4) break; var px = Math.round(gx*dpr), py = Math.round(gy*dpr); if (px < 0 || py < 0 || px >= W || py >= H) return null; if (INK[py*W + px]) return null;
        for (n = 0; n < puestos.length; n++){ p = puestos[n]; if (gx > p[0] - 2 && gx < p[2] + 2 && gy > p[1] - 2 && gy < p[3] + 2) return null; }
        if (q) for (n = 0; n < OBJ.length; n++){ p = OBJ[n]; if (p.id === q.id || Math.hypot(p.ox - q.ox, p.oy - q.oy) < 1) continue; if (Math.hypot(gx - p.ox, gy - p.oy) < Math.min((p.r || 0) + 7, 0.8*Math.hypot(p.ox - q.ox, p.oy - q.oy))) return null; }
        for (n = 0; n < guias.length; n++){ var g2 = guias[n], m2; for (m2 = 0; m2 <= 20; m2++) if (Math.hypot(gx - (g2[0] + (g2[2] - g2[0])*m2/20), gy - (g2[1] + (g2[3] - g2[1])*m2/20)) < 5) return null; } }
      return [A[0], A[1], B[0], B[1]]; }
    var CAND = []; for (var ry = -90; ry <= 90; ry += 2) for (var rx = -120; rx <= 120; rx += 2) CAND.push([rx, ry]); CAND.sort(function(a, b){ return (a[0]*a[0] + 1.3*a[1]*a[1]) - (b[0]*b[0] + 1.3*b[1]*b[1]); });
    var vistos = {}; req = req.filter(function(q){ if (vistos[q.id] || idx[q.id] == null) return false; vistos[q.id] = 1; return true; });
    req.sort(function(a, b){ return idx[a.id] - idx[b.id]; });
    OBJ = req.filter(function(q){ return !nog[q.id] && !q.seg && q.r && !/^E[XY]/.test(q.id); });   /* no cuentan los nombres de los ejes */
    req.filter(function(q){ return q.fijo; }).forEach(function(q){ puestos.push(caja(q, 0, 0)); res[q.id] = {dx:0, dy:0}; });
    function costo(b){ var n, k = 0; if (b[0] < 1 || b[1] < 1 || b[2] > S.w - 1 || b[3] > S.h - 1) return 1e9; k = tinta(b[0] - G, b[1] - G, b[2] + G, b[3] + G)*10; for (n = 0; n < puestos.length; n++){ var p = puestos[n]; if (b[0] < p[2] + G && p[0] < b[2] + G && b[1] < p[3] + G && p[1] < b[3] + G) k += 5000; } return k; }
    req.filter(function(q){ return !q.fijo; }).forEach(function(q){ var n, b, o = null, g = null, mejor = 1e18, kk, ng = !!nog[q.id];
      for (n = 0; n < CAND.length && !o; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (libre(b) && (ng || (dobj(b, q) <= A2CERCA - 1 && masCerca(b, q)))) o = CAND[n]; }
      if (!o && !ng) for (n = 0; n < CAND.length; n++){ b = caja(q, CAND[n][0], CAND[n][1]); if (!libre(b) || !lejosOtros(b, q)) continue; var tx = q.ox, ty = q.oy; if (q.seg){ var cx0 = (b[0] + b[2])/2, cy0 = (b[1] + b[3])/2, mm = 1e9, kq; for (kq = 0; kq <= 20; kq++){ var sx = q.seg[0] + (q.seg[2] - q.seg[0])*kq/20, sy = q.seg[1] + (q.seg[3] - q.seg[1])*kq/20, dd2 = Math.hypot(sx - cx0, sy - cy0); if (dd2 < mm){ mm = dd2; tx = sx; ty = sy; } } }   /* un trazo con nombre: la guía va a su punto más cercano */
        var gg = guia(b, tx, ty, q.r, q); if (!gg) continue; kk = Math.hypot(gg[2] - gg[0], gg[3] - gg[1]); if (kk < mejor){ mejor = kk; o = CAND[n]; g = gg; } }
      if (!o){ mejor = 1e18; for (n = 0; n < CAND.length; n++){ kk = costo(caja(q, CAND[n][0], CAND[n][1])) + Math.abs(CAND[n][0]) + Math.abs(CAND[n][1]); if (kk < mejor){ mejor = kk; o = CAND[n]; } } }
      puestos.push(caja(q, o[0], o[1])); if (g) guias.push(g); res[q.id] = {dx:o[0], dy:o[1], g:g}; });
    A2C[clave] = res; c.clearRect(0, 0, S.w, S.h); c.fillStyle = S.C.bg; c.fillRect(0, 0, S.w, S.h); }
  DIB(S, v, clave); }
/* (v003) alto y ancho, en píxeles, del rótulo id (para ubicarlo a mano junto a lo que nombra) */
function a2Lab(S, PZ, id){ var cv = S.ctx.canvas, plot = cv.parentNode, labs = plot ? plot.querySelectorAll('.lab') : [], n; for (n = 0; n < PZ.length; n++) if (PZ[n][0] === id) return labs[n] || null; return null; }
function a2Alto(S, PZ, id){ var e = a2Lab(S, PZ, id); return e && e.offsetHeight ? e.offsetHeight : a2Fs(S)*3; }
function a2Ancho(S, PZ, id){ var e = a2Lab(S, PZ, id); return e && e.offsetWidth ? e.offsetWidth : a2Fs(S)*6; }
/* lo que ha aparecido del paso n (0 a 1); nada se borra después */
function a2Ap(k, u, n){ return k > n ? 1 : (k === n ? u : 0); }
function a2Tr(k, u, n, lo, hi){ var z = a2Ap(k, u, n); return z <= lo ? 0 : (z >= hi ? 1 : (z - lo)/(hi - lo)); }
