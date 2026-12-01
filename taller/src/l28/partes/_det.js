/* utilidades del lote 28 (determinantes) */
function dtSuave(t){ t = Math.max(0, Math.min(1, t)); return t*t*(3 - 2*t); }
function dtFlecha(S, x0, y0, x1, y1, col, w){ var c = S.ctx, ax = S.X(x0), ay = S.Y(y0), bx = S.X(x1), by = S.Y(y1), d = Math.hypot(bx - ax, by - ay), ux, uy; if (d < 2) return; ux = (bx - ax)/d; uy = (by - ay)/d;
  c.strokeStyle = col; c.lineWidth = w || 2; c.setLineDash([]); c.beginPath(); c.moveTo(ax, ay); c.lineTo(bx - ux*6, by - uy*6); c.stroke();
  c.fillStyle = col; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx - ux*9 - uy*4, by - uy*9 + ux*4); c.lineTo(bx - ux*9 + uy*4, by - uy*9 - ux*4); c.closePath(); c.fill(); }
function dtEtq(S, PZ){ var on = {}; return { L:function(id, x, y, ax, dx, dy){ on[id] = 1; S.lab(id, S.X(x) + (dx || 0), S.Y(y) + (dy || 0), ax == null ? -50 : ax, -50, true); }, fin:function(){ PZ.forEach(function(e){ if (!on[e[0]]) S.lab(e[0], 0, 0, 0, 0, false); }); } }; }
/* registro acumulado: la expresión de cada paso queda escrita, numerada, y se acumula hacia abajo */
function oaReg(S, k, n, xw, yw, FILA){ var c = S.ctx, C = S.C, x0 = S.X(xw), y0 = S.Y(yw), i, act;
  c.font = '600 11.5px "Source Sans 3", system-ui, sans-serif'; c.fillStyle = C.muted || '#6b6b6b'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('Paso a paso, lo que se va obteniendo:', x0, y0 - 26);
  for (i = 0; i < n; i++){ if (i >= k){ S.lab('R' + (i + 1), 0, 0, 0, 0, false); continue; } act = i === k - 1;
    c.beginPath(); c.arc(x0 + 9, y0 + FILA[i], 9, 0, 6.2832); c.fillStyle = act ? C.rise : 'rgba(0,0,0,0.08)'; c.fill();
    c.font = '700 11px "Source Sans 3", system-ui, sans-serif'; c.fillStyle = act ? '#fff' : C.ink; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('' + (i + 1), x0 + 9, y0 + FILA[i] + 0.5);
    S.lab('R' + (i + 1), x0 + 25, y0 + FILA[i], 0, -50, true); } }
/* lectura con todos los pasos, uno bajo el otro, en un solo bloque (no se reparte en columnas) */
function dtPasos(ls){ return [['', '\\begin{aligned}' + ls.map(function(l, i){ return '&\\textbf{' + (i + 1) + '.}\\ \\ ' + l; }).join('\\\\[5pt]') + '\\end{aligned}']]; }
/* franja superior «Qué muestra»: toda animación dice, arriba, qué quiere mostrar (ley de Óscar, 22-nov) */
function dtQue(S, l1, l2){ var c = S.ctx, C = S.C, x = S.X(S.world ? S.world.x0 : 0), F = '"Source Sans 3", system-ui, sans-serif', x0 = 8, y0 = 6, w = c.canvas.clientWidth ? c.canvas.clientWidth - 16 : 324, h = l2 ? 44 : 26;
  c.fillStyle = 'rgba(31,93,134,0.08)'; c.fillRect(x0, y0, w, h); c.fillStyle = C.sec; c.fillRect(x0, y0, 3, h);
  c.textAlign = 'left'; c.textBaseline = 'middle'; c.font = '700 12px ' + F; c.fillStyle = C.sec; c.fillText('Qué muestra:', x0 + 9, y0 + 13); var tw = c.measureText('Qué muestra: ').width;
  c.font = '600 12px ' + F; c.fillStyle = C.ink; c.fillText(l1, x0 + 9 + tw, y0 + 13); if (l2) c.fillText(l2, x0 + 9, y0 + 31); }
/* rótulo con valor que cambia: se vuelve a dibujar como fórmula solo cuando su texto cambia (regla E1: ningún número del lienzo como texto plano) */
function dtDin(S, PZ, id, tex, fb){ var i, e = null, ch = S.ctx.canvas.parentNode.children; for (i = 0; i < PZ.length; i++) if (PZ[i][0] === id) e = ch[i + 1]; if (!e || (e.dataset.tex === tex && e.dataset.mj === (OA.mj ? '1' : '0'))) return; e.dataset.tex = tex; e.dataset.fb = fb; e.dataset.mj = OA.mj ? '1' : '0'; if (OA.mj && window.MathJax && MathJax.tex2svg) e.replaceChildren(MathJax.tex2svg(tex, {display:false})); else e.textContent = fb; }
/* registro acumulado con la frase de cada paso: la frase y la expresión de cada paso quedan escritas, numeradas, y ninguna se reemplaza por la siguiente (regla G-2) */
function oaRegF(S, k, n, xw, yw, FILA, FR){ var c = S.ctx, C = S.C, x0 = S.X(xw), y0 = S.Y(yw), i, act, F = '"Source Sans 3", system-ui, sans-serif';
  c.font = '600 11.5px ' + F; c.fillStyle = C.muted || '#6b6b6b'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('Paso a paso: lo que se hace y lo que se obtiene', x0, y0 - 30);
  for (i = 0; i < n; i++){ if (i >= k){ S.lab('R' + (i + 1), 0, 0, 0, 0, false); continue; } act = i === k - 1;
    c.beginPath(); c.arc(x0 + 9, y0 + FILA[i] - 9, 9, 0, 6.2832); c.fillStyle = act ? C.rise : 'rgba(0,0,0,0.08)'; c.fill();
    c.font = '700 11px ' + F; c.fillStyle = act ? '#fff' : C.ink; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('' + (i + 1), x0 + 9, y0 + FILA[i] - 8.5);
    c.font = '600 12px ' + F; c.fillStyle = C.ink; c.textAlign = 'left'; c.fillText(FR[i], x0 + 25, y0 + FILA[i] - 9);
    S.lab('R' + (i + 1), x0 + 25, y0 + FILA[i] + 14, 0, -50, true); } }
/* ritmo según lo que hay que leer (regla G-7): D = duración de cada paso en milisegundos; el movimiento de cada paso dura 2,8 s y después la figura queda quieta hasta el paso siguiente */
function dtRitmo(D){ var T = 0, A = [], i; for (i = 0; i < D.length; i++){ A.push(T); T += D[i]; } return {run:T, apply:function(p, v){ var t = Math.min(T - 1, Math.max(0, p*T)), k = D.length - 1; while (k > 0 && t < A[k]) k--; v.q = p; v.paso = k + 1; v.u = dtSuave((t - A[k])/2800); }}; }
/* duración de cada paso a partir de cuántas líneas de lectura lleva acumuladas: 4 s más 2,5 s por línea nueva */
function dtDur(CORTES){ return CORTES.map(function(c, i){ return 4000 + 2500*(c - (i ? CORTES[i - 1] : 0)); }); }
