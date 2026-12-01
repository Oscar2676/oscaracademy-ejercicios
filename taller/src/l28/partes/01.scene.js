/* L28 H01 · de dónde sale ad − bc: rectángulo que encierra al paralelogramo, menos lo que sobra */
OA.scene('det2-idea', (function(){
  var N = 6, a = 3, cc = 1, b = 1, d = 2, CT = [1, 2, 3, 4, 8, 17], RT = dtRitmo(dtDur(CT));
  var PZ = [['Q', '\\det\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}=\\ ?', 'det = ?', 'pt'], ['F', '\\Longrightarrow\\quad\\det\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}=ad-bc', '⟹ det = ad − bc', 'diff'],
    ['LU', '\\vec u=(a,c)', 'u = (a, c)', 'c-sec'], ['LV', '\\vec v=(b,d)', 'v = (b, d)', 'diff'],
    ['La', 'a', 'a', ''], ['Lb', 'b', 'b', ''], ['Lc', 'c', 'c', ''], ['Ld', 'd', 'd', ''],
    ['B1', 'bc', 'bc', 'c-alt'], ['B2', 'bc', 'bc', 'c-alt'],
    ['T1', '\\tfrac{ac}{2}', 'ac/2', 'c-sec'], ['T2', '\\tfrac{ac}{2}', 'ac/2', 'c-sec'], ['T3', '\\tfrac{bd}{2}', 'bd/2', 'diff'], ['T4', '\\tfrac{bd}{2}', 'bd/2', 'diff'],
    ['AR', 'ad-bc', 'ad − bc', 'c-tan'],
    ['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['EO', 'O', 'O', ''], ['ES', '(a+b,\\ c+d)', '(a + b, c + d)', ''],
    ['R1', 'A=\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix},\\quad \\vec u=(a,c),\\quad \\vec v=(b,d)', 'columnas u y v', ''],
    ['R2', '\\text{Área del paralelogramo}=\\ ?', 'Área = ?', ''],
    ['R3', '\\text{rectángulo: }(a+b)(c+d)', 'rectángulo (a + b)(c + d)', ''],
    ['R4', '\\text{sobran dos rectángulos: }2\\cdot bc', 'menos 2bc', ''],
    ['R5', '\\text{y cuatro triángulos, que suman }ac+bd', 'menos ac + bd', ''],
    ['R6', '\\text{Área}=ad-bc\\quad\\text{(la cuenta, abajo)}', 'Área = ad − bc', 'diff']];
  var TXT = [['Las dos columnas de la matriz se dibujan como flechas', 'que salen del mismo punto.'],
    ['Las dos flechas forman un paralelogramo.', '¿Cuánto mide su área?'],
    ['Se encierra en un rectángulo fácil de medir:', 'su ancho y su alto se leen en las cotas.'],
    ['Entre el rectángulo y el paralelogramo sobran piezas.', 'Primero, dos rectángulos iguales.'],
    ['También sobran cuatro triángulos rectángulos,', 'iguales de dos en dos.'],
    ['Al rectángulo se le quita todo lo que sobra.', 'Queda el área del paralelogramo.']];
  return {
    world:{x0:-1.3, x1:5.3, y0:-7.2, y1:5.75}, aspect:12.95/6.6,
    aria:'Animación en seis pasos, sobre los ejes x e y con origen O. Uno: las columnas de la matriz, u igual a (a, c) y v igual a (b, d), dibujadas como dos flechas desde el origen. Dos: el paralelogramo que forman. Tres: un rectángulo de ancho a más b y alto c más d que lo encierra. Cuatro: entre el rectángulo y el paralelogramo sobran dos rectángulos de área b por c. Cinco: sobran también cuatro triángulos rectángulos, dos de área a por c sobre 2 y dos de área b por d sobre 2. Seis: al área del rectángulo se le resta lo que sobra y queda a por d menos b por c. Bajo la figura, un registro numerado guarda la expresión de cada paso, una bajo la otra, sin borrar las anteriores.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u=(a,c)\\), primera columna</span><span><i class="sw rise"></i> \\(\\vec v=(b,d)\\), segunda columna</span><span><i class="sw tan"></i> paralelogramo</span><span><i class="sw alt"></i> rectángulos que sobran</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), L = T.L, F = '"Source Sans 3", system-ui, sans-serif';
      var W = a + b, H = cc + d, al;
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n */
      function fr(n){ return ap(n); } /* las piezas que sobran no se borran: quedan hasta el final */
      function txt(t, x, y){ c.font = '600 12.5px ' + F; c.fillStyle = C.ink; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(t, X(x), Y(y)); }
      function cota(x0, y0, x1, y1){ c.strokeStyle = C.ink; c.lineWidth = 1; c.beginPath(); c.moveTo(X(x0), Y(y0)); c.lineTo(X(x1), Y(y1)); var h = Math.abs(y1 - y0) < 1e-9; if (h){ c.moveTo(X(x0), Y(y0) - 3); c.lineTo(X(x0), Y(y0) + 3); c.moveTo(X(x1), Y(y1) - 3); c.lineTo(X(x1), Y(y1) + 3); } else { c.moveTo(X(x0) - 3, Y(y0)); c.lineTo(X(x0) + 3, Y(y0)); c.moveTo(X(x1) - 3, Y(y1)); c.lineTo(X(x1) + 3, Y(y1)); } c.stroke(); }
      /* ejes finos */
      S.line(-0.5, 0, W + 0.7, 0, {color:'rgba(0,0,0,0.35)', width:1}); S.line(0, -0.4, 0, H + 0.42, {color:'rgba(0,0,0,0.35)', width:1});
      L('EX', W + 0.82, 0, 0); L('EY', 0.16, H + 0.4); L('EO', -0.16, -0.2);
      /* rectángulo que encierra (paso 3) */
      al = ap(3);
      if (al > 0){ c.strokeStyle = C.ink; c.lineWidth = 1.4; var per = 2*(W + H), g = al*per, P = [[0, 0], [W, 0], [W, H], [0, H], [0, 0]], i, seg, q; c.beginPath(); c.moveTo(X(0), Y(0));
        for (i = 0; i < 4 && g > 0; i++){ seg = (i % 2 === 0) ? W : H; q = Math.min(1, g/seg); c.lineTo(X(P[i][0] + (P[i + 1][0] - P[i][0])*q), Y(P[i][1] + (P[i + 1][1] - P[i][1])*q)); g -= seg; } c.stroke(); c.globalAlpha = 1; }
      /* piezas que sobran: dos rectángulos bc (paso 4) y cuatro triángulos (paso 5) */
      if (ap(4) > 0){ S.poly([[a, 0], [W, 0], [W, cc], [a, cc]], {fill:C.alt, alpha:0.38*fr(4)}); S.poly([[0, d], [b, d], [b, H], [0, H]], {fill:C.alt, alpha:0.38*fr(4)}); if (ap(4) > 0.5){ L('B1', a + b/2, cc/2); L('B2', b/2, d + cc/2); } }
      if (ap(5) > 0){ S.poly([[0, 0], [a, 0], [a, cc]], {fill:C.sec, alpha:0.3*fr(5)}); S.poly([[b, d], [b, H], [W, H]], {fill:C.sec, alpha:0.3*fr(5)});
        S.poly([[a, cc], [W, cc], [W, H]], {fill:C.rise, alpha:0.3*fr(5)}); S.poly([[0, 0], [0, d], [b, d]], {fill:C.rise, alpha:0.3*fr(5)});
        if (ap(5) > 0.5){ L('T1', a*0.68, cc*0.27); L('T2', b + a*0.32, d + cc*0.73); L('T3', a + b*0.68, cc + d*0.3); L('T4', b*0.3, d*0.68); } }
      /* paralelogramo (paso 2) */
      al = ap(2);
      if (al > 0){ S.poly([[0, 0], [a, cc], [W, H], [b, d]], {fill:C.tan, alpha:(k >= 6 ? 0.3 + 0.3*u : 0.3)*al});
        c.strokeStyle = C.tan; c.lineWidth = 1.2; c.setLineDash([4, 3]); c.beginPath(); c.moveTo(X(a), Y(cc)); c.lineTo(X(a + b*al), Y(cc + d*al)); c.moveTo(X(b), Y(d)); c.lineTo(X(b + a*al), Y(d + cc*al)); c.stroke(); c.setLineDash([]); }
      /* cotas a, b, c, d (desde el paso 3) */
      if (ap(3) > 0.6){ cota(0, -0.28, a, -0.28); cota(a, -0.28, W, -0.28); cota(-0.28, 0, -0.28, cc); cota(-0.28, cc, -0.28, H);
        c.fillStyle = C.ink; c.beginPath(); c.arc(X(W), Y(H), 2.2, 0, 6.2832); c.fill(); L('ES', W + 0.05, H + 0.24, -100);
        L('La', a/2, -0.28, -50, 0, 12); L('Lb', a + b/2, -0.28, -50, 0, 12); L('Lc', -0.28, cc/2, -100, -7, 0); L('Ld', -0.28, cc + d/2, -100, -7, 0); }
      /* las dos columnas, como flechas */
      dtFlecha(S, 0, 0, a*(k === 1 ? u : 1), cc*(k === 1 ? u : 1), C.sec, 2); dtFlecha(S, 0, 0, b*(k === 1 ? u : 1), d*(k === 1 ? u : 1), C.rise, 2);
      c.fillStyle = C.ink; c.beginPath(); c.arc(X(0), Y(0), 2.4, 0, 6.2832); c.fill();
      if (k > 1 || u > 0.6){ L('LU', a - 0.3, cc + 0.2, -100); L('LV', b + 0.14, d - 0.06, 0); }
      if (k === 6 && u > 0.5) L('AR', 2.95, 2.0);
      /* pregunta arriba; al final, en el mismo lugar, la respuesta */
      L('Q', -1.2, 4.12, 0); /* la pregunta queda; la respuesta se escribe a su lado */
      c.font = '600 11px ' + F; c.fillStyle = C.muted || '#6b6b6b'; c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillText('paso ' + k + ' de ' + N, X(5.2), Y(-0.55));
      dtQue(S, 'de dónde sale la fórmula: el área de', 'un rectángulo, menos las piezas que sobran.');
      T.fin(); S.lab('F', X(-1.2) + S.labW('Q') + 8, Y(4.12), 0, -50, k === 6 && u > 0.5);
      oaRegF(S, k, N, -1.2, -1.55, [0, 56, 100, 144, 188, 234], ['Las dos columnas, dibujadas como flechas.', 'Las flechas forman un paralelogramo: su área.', 'Se encierra en un rectángulo: ancho por alto.', 'Sobran dos rectángulos iguales (verdes).', 'Sobran cuatro triángulos, iguales de dos en dos.', 'Rectángulo menos lo que sobra: queda el área.']);
    },
    caption:function(v){ return 'Cada paso deja su frase y su cuenta en el registro numerado de la figura: nada se borra.'; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = ['\\vec u=(a,c),\\qquad \\vec v=(b,d)', '\\text{Área del paralelogramo}=\\ ?', '\\text{rectángulo}=(a+b)(c+d)', '\\text{sobran dos rectángulos: }2\\cdot bc', '\\text{sobran cuatro triángulos:}', '\\text{dos azules: }2\\cdot\\dfrac{ac}{2}=ac', '\\text{dos naranjas: }2\\cdot\\dfrac{bd}{2}=bd', '\\text{los cuatro juntos: }ac+bd', '\\text{Área}=(a+b)(c+d)-2bc-(ac+bd)', '\\text{se distribuye: }(a+b)(c+d)=ac+ad+bc+bd', '\\text{Área}=ac+ad+bc+bd-2bc-(ac+bd)', '\\text{se quita el paréntesis: }-(ac+bd)=-ac-bd', '\\text{Área}=ac+ad+bc+bd-2bc-ac-bd', '\\text{se cancelan: }ac-ac=0\\ \\text{ y }\\ bd-bd=0', '\\text{Área}=ad+bc-2bc', '\\text{se juntan: }bc-2bc=-bc', '\\text{Área}=ad-bc']; return dtPasos(R.slice(0, CT[k - 1])); }
  };
})());
/* número ↔ figura: la segunda columna se mueve y el determinante cambia con el área y con el sentido de giro */
OA.scene('det2-vivo', (function(){
  var A0 = 3, C0 = 1;
  var PZ = [['PU', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['PV', '\\vec v', 'v', 'diff'], ['VV', '\\vec v=(b,d)=(1{,}00;\\ 2{,}00)', 'v = (b, d) = (1,00; 2,00)', 'diff'],
    ['VX', 'x', 'x', ''], ['VY', 'y', 'y', ''], ['VO', 'O', 'O', ''],
    ['CB', 'b', 'b', 'diff'], ['CD', 'd', 'd', 'diff'], ['AV', '\\text{área pintada}=5{,}00', 'área pintada = 5,00', 'pt']], gi;
  for (gi = -3; gi <= 5; gi++) PZ.push(['gx' + gi, '' + gi, ('' + gi).replace('-', '−'), '']);
  for (gi = -2; gi <= 3; gi++) PZ.push(['gy' + gi, '' + gi, ('' + gi).replace('-', '−'), '']);
  return {
    world:{x0:-4.6, x1:5.7, y0:-6.6, y1:6.0}, aspect:12.6/10.3,
    aria:'El vector azul u igual a (3, 1) está fijo. El vector naranja v igual a (b, d) gira alrededor del origen. Los dos forman un paralelogramo. Cuando v queda a la izquierda de u, el paralelogramo es burdeo y el determinante es positivo. Cuando v queda sobre la misma recta que u, el paralelogramo se aplasta y el determinante vale cero. Cuando v pasa al otro lado, el paralelogramo es verde y el determinante es negativo. La escala va en un marco: los números de abajo son la x y los de la izquierda son la y. Dos líneas punteadas llevan la punta de v hasta el marco y marcan ahí b y d; sus valores van escritos bajo la figura. Un arco con punta de flecha, junto al origen, muestra el giro más corto de u a v. El área va escrita con su valor. Bajo el dibujo se calcula el determinante, 3 por d menos b por 1, y el área, que es su valor absoluto.',
    labels:PZ,
    sliders:[{id:'b', tex:'b', min:-2.5, max:2.5, step:0.1, value:1}, {id:'d', tex:'d', min:-2.5, max:2.5, step:0.1, value:2}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u=(3,1)\\), fijo</span><span><i class="sw rise"></i> \\(\\vec v=(b,d)\\)</span><span><i class="sw tan"></i> determinante positivo</span><span><i class="sw alt"></i> determinante negativo</span>',
    anim:{run:30000, hold:4000, still:1, apply:function(p, v){
      /* una vuelta completa; en los dos cruces de la recta de u la flecha llega exactamente a (−2,1; −0,7) y a (2,1; 0,7), donde 3·d − b·1 = 0, y se detiene */
      var T0 = 1.1, AU = Math.atan2(C0, A0), s1 = (AU + Math.PI - T0)/6.2832, s2 = (AU + 6.2832 - T0)/6.2832, M = 0.8, H = 0.1, s, w = 0, th, sx, sy, ds = 0.03, t1 = s1*M, t2 = t1 + H + (s2 - s1)*M;
      if (p < t1) s = p/M; else if (p < t1 + H) s = s1; else if (p < t2) s = s1 + (p - t1 - H)/M; else if (p < t2 + H) s = s2; else s = Math.min(1, s2 + (p - t2 - H)/M);
      th = T0 + 6.2832*s; v.q = p; v.b = 2.3*Math.cos(th); v.d = 2.3*Math.sin(th);
      if (Math.abs(s - s1) < ds){ w = dtSuave(1 - Math.abs(s - s1)/ds); sx = -2.1; sy = -0.7; } else if (Math.abs(s - s2) < ds){ w = dtSuave(1 - Math.abs(s - s2)/ds); sx = 2.1; sy = 0.7; }
      if (w > 0){ v.b = v.b + (sx - v.b)*w; v.d = v.d + (sy - v.d)*w; } }},
    onInput:function(v){ v.q = null; },
    draw:function(S, v){
      var b = (Math.round((v.b == null ? 1 : +v.b)*100)/100), d = (Math.round((v.d == null ? 2 : +v.d)*100)/100), C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), D = Math.round((A0*d - b*C0)*100)/100, i, F = '"Source Sans 3", system-ui, sans-serif', col = D > 0 ? C.tan : C.alt, t;
      var n2 = function(z){ return OA.num(z, 2); }, f2 = function(z){ return oaDec(z, 2); }, au = Math.atan2(C0, A0), av = Math.atan2(d, b), dl = av - au, lv = Math.hypot(b, d), j, cx, cy, XL = -3.05, XR = 5.6, YB = -3.3, YT = 3.6, yb, ex, ey, m, su = D > 0 ? 1 : -1;
      /* marco con la escala: las graduaciones van en el borde de abajo y en el borde izquierdo, donde ninguna flecha llega; cada número es una fórmula dibujada */
      c.strokeStyle = 'rgba(120,120,120,0.22)'; c.lineWidth = 1; c.setLineDash([]);
      for (i = -3; i <= 5; i++){ c.beginPath(); c.moveTo(X(i), Y(YB)); c.lineTo(X(i), Y(YT)); c.stroke(); S.lab('gx' + i, X(i), Y(YB) + 10, -50, -50, true); }
      for (i = -2; i <= 3; i++){ c.beginPath(); c.moveTo(X(XL), Y(i)); c.lineTo(X(XR), Y(i)); c.stroke(); S.lab('gy' + i, X(XL) - 5, Y(i), -100, -50, true); }
      S.line(XL, 0, XR, 0, {color:C.ink, width:1}); S.line(0, YB, 0, YT, {color:C.ink, width:1});
      S.lab('VX', X(XR) - 3, Y(0) + 10, -100, -50, true); S.lab('VY', X(0) + 6, Y(YT) - 7, 0, -50, true);
      /* coordenadas de la punta de v: guías punteadas hasta el marco, con una marca y la letra b o d; sus valores, bajo la figura */
      c.strokeStyle = C.rise; c.globalAlpha = 0.75; c.lineWidth = 1; c.setLineDash([3, 4]); c.beginPath(); c.moveTo(X(b), Y(d)); c.lineTo(X(b), Y(YB)); c.moveTo(X(b), Y(d)); c.lineTo(X(XL), Y(d)); c.stroke(); c.setLineDash([]); c.globalAlpha = 1;
      c.fillStyle = C.rise; c.fillRect(X(b) - 1.5, Y(YB) - 5, 3, 10); c.fillRect(X(XL) - 5, Y(d) - 1.5, 10, 3);
      yb = Y(YB); S.lab('CB', X(b), yb + 25, -50, -50, true); S.lab('CD', X(XL) - 30, Y(d), -100, -50, true);
      dtDin(S, PZ, 'VV', '\\vec v=(b,d)=(' + n2(b) + ';\\ ' + n2(d) + ')', 'v = (b, d) = (' + f2(b) + '; ' + f2(d) + ')'); S.lab('VV', X(-4.4), yb + 45, 0, -50, true);
      /* recta de u: sobre ella el determinante vale 0 */
      c.strokeStyle = 'rgba(31,93,134,0.45)'; c.lineWidth = 1; c.setLineDash([4, 4]); c.beginPath(); c.moveTo(X(-3), Y(-1)); c.lineTo(X(5.4), Y(1.8)); /* recta de u */ c.stroke(); c.setLineDash([]);
      if (Math.abs(D) > 1e-9){ S.poly([[0, 0], [A0, C0], [A0 + b, C0 + d], [b, d]], {fill:col, alpha:0.32});
        c.strokeStyle = col; c.lineWidth = 1.2; c.setLineDash([4, 3]); c.beginPath(); c.moveTo(X(A0), Y(C0)); c.lineTo(X(A0 + b), Y(C0 + d)); c.lineTo(X(b), Y(d)); c.stroke(); c.setLineDash([]); }
      dtFlecha(S, 0, 0, A0, C0, C.sec, 2); dtFlecha(S, 0, 0, b, d, C.rise, 2);
      c.fillStyle = C.ink; c.beginPath(); c.arc(X(0), Y(0), 2.4, 0, 6.2832); c.fill();
      /* la letra O va al lado contrario de las dos flechas, para que ninguna la cruce */
      ex = -(Math.cos(au) + (lv > 1e-9 ? b/lv : 0)); ey = -(Math.sin(au) + (lv > 1e-9 ? d/lv : 0)); m = Math.hypot(ex, ey); if (m < 0.35){ ex = Math.sin(au); ey = -Math.cos(au); m = 1; }
      S.lab('VO', X(0) + 14*ex/m, Y(0) - 14*ey/m, -50, -50, true);
      /* giro más corto de u a v: arco con punta de flecha junto al origen */
      if (lv > 0.3 && Math.abs(D) > 1e-9){ while (dl > Math.PI) dl -= 2*Math.PI; while (dl < -Math.PI) dl += 2*Math.PI;
        c.strokeStyle = col; c.lineWidth = 1.4; c.beginPath(); for (j = 0; j <= 40; j++){ cx = X(0) + 26*Math.cos(au + dl*j/40); cy = Y(0) - 26*Math.sin(au + dl*j/40); if (j) c.lineTo(cx, cy); else c.moveTo(cx, cy); } c.stroke();
        var sg = dl > 0 ? 1 : -1, tx = -Math.sin(av)*sg, ty = -Math.cos(av)*sg, nx = Math.cos(av), ny = -Math.sin(av); c.fillStyle = col; c.beginPath(); c.moveTo(cx + tx*5, cy + ty*5); c.lineTo(cx - tx*4 + nx*3.5, cy - ty*4 + ny*3.5); c.lineTo(cx - tx*4 - nx*3.5, cy - ty*4 - ny*3.5); c.closePath(); c.fill(); }
      /* área pintada, con su valor, bajo la figura */
      dtDin(S, PZ, 'AV', '\\text{área pintada}=' + n2(Math.abs(D)), 'área pintada = ' + f2(Math.abs(D))); S.lab('AV', X(-4.4), yb + 64, 0, -50, true);
      /* rótulos de las flechas: cada uno al costado de su flecha, del lado contrario a la otra */
      S.lab('PU', X(A0) + 8, Y(C0) + su*12, 0, -50, true);
      if (lv*(X(1) - X(0)) > 34) S.lab('PV', X(b) - su*14*d/lv, Y(d) - su*14*b/lv, -50, -50, true); else if (lv > 1e-9) S.lab('PV', X(b) - su*24*d/lv + 10*b/lv, Y(d) - su*24*b/lv - 10*d/lv, -50, -50, true); else S.lab('PV', X(0) + 16*Math.sin(au), Y(0) + 16*Math.cos(au), -50, -50, true);
      t = Math.abs(D) < 1e-9 ? [lv > 1e-9 ? 'Determinante cero: flechas alineadas, sin área' : 'Determinante cero: la flecha naranja es un punto', C.ink] : (D > 0 ? ['Determinante positivo: giro antihorario', C.tan] : ['Determinante negativo: giro horario', C.alt]);
      c.font = '600 12.5px ' + F; c.fillStyle = t[1]; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(t[0], X(-4.4), yb + 84);
      dtQue(S, 'el determinante es el área pintada,', 'con signo. Gira la flecha naranja y míralo cambiar.');
    },
    caption:function(v){ var R = function(z){ return Math.round(z*100)/100; }, N = function(z){ return '\\(' + OA.num(R(z), 2) + '\\)'; }, M = function(t){ return '\\(' + t + '\\)'; }, n2 = function(z){ return OA.num(R(z), 2); }, b = R(v.b == null ? 1 : +v.b), d = R(v.d == null ? 2 : +v.d), D = R(R(A0*d) - R(b*C0)); return 'Con ' + M('\\vec v=(' + n2(b) + ';\\ ' + n2(d) + ')') + ' el determinante vale ' + N(D) + ' y el paralelogramo mide ' + N(Math.abs(D)) + ' unidades cuadradas. Sobre la recta punteada, la de ' + M('\\vec u') + ', el determinante es ' + M('0'); },
    readout:function(v){ var b = Math.round((v.b == null ? 1 : +v.b)*100)/100, d = Math.round((v.d == null ? 2 : +v.d)*100)/100, P1 = Math.round(A0*d*100)/100, P2 = Math.round(b*C0*100)/100, D = Math.round((P1 - P2)*100)/100, n = OA.num, p = function(z){ return z < 0 ? '(' + n(z, 2) + ')' : n(z, 2); };
      return dtPasos(['\\vec u=(3,\\,1),\\qquad \\vec v=(b,\\,d)=(' + n(b, 2) + ';\\ ' + n(d, 2) + ')',
        '\\begin{vmatrix}3&b\\\\1&d\\end{vmatrix}=\\begin{vmatrix}3&' + n(b, 2) + '\\\\1&' + n(d, 2) + '\\end{vmatrix}',
        '\\text{diagonal principal: }3\\cdot d=3\\cdot ' + p(d),
        '3\\cdot ' + p(d) + '=' + n(P1, 2) + '\\quad\\text{(se multiplica)}',
        '\\text{otra diagonal: }b\\cdot 1=' + p(b) + '\\cdot 1',
        p(b) + '\\cdot 1=' + n(P2, 2) + '\\quad\\text{(se multiplica)}',
        '\\text{determinante}=' + n(P1, 2) + '-' + p(P2) ,
        n(P1, 2) + '-' + p(P2) + '=' + n(D, 2) + '\\quad\\text{(se resta)}',
        '\\text{área}=\\left|' + n(D, 2) + '\\right|\\quad\\text{(valor absoluto)}',
        '\\left|' + n(D, 2) + '\\right|=' + n(Math.abs(D), 2) + '\\quad\\text{(sin el signo)}',
        '' + (Math.abs(D) < 0.005 ? '\\text{determinante }0:\\ \\vec v\\text{ está sobre la recta de }\\vec u' : (D > 0 ? '\\text{signo }+:\\ \\text{de }\\vec u\\text{ a }\\vec v\\text{, giro antihorario}' : '\\text{signo }-:\\ \\text{de }\\vec u\\text{ a }\\vec v\\text{, giro horario}'))]); }
  };
})());
/* L28 H01 · las dos diagonales dibujadas: producto de la principal menos producto de la otra (con letras y con números) */
OA.scene('det2-diag', (function(){
  var N = 4, CT = [2, 4, 6, 9], RT = dtRitmo(dtDur(CT));
  var PZ = [['Q', '\\begin{vmatrix}3&5\\\\2&4\\end{vmatrix}=\\ ?', 'det = ?', 'pt'], ['F', '=2', '= 2', 'diff'],
    ['ma', 'a', 'a', ''], ['mb', 'b', 'b', ''], ['mc', 'c', 'c', ''], ['md', 'd', 'd', ''],
    ['n3', '3', '3', ''], ['n5', '5', '5', ''], ['n2', '2', '2', ''], ['n4', '4', '4', ''],
    ['PA', 'ad', 'ad', 'c-tan'], ['PB', 'bc', 'bc', 'c-alt'], ['QA', '3\\cdot 4=12', '3·4 = 12', 'c-tan'], ['QB', '5\\cdot 2=10', '5·2 = 10', 'c-alt'],
    ['SA', 'ad-bc', 'ad − bc', 'pt'], ['SB', '12-10=2', '12 − 10 = 2', 'pt'],
    ['R1', '\\begin{vmatrix}a&b\\\\c&d\\end{vmatrix}\\ \\text{ con }\\ a=3,\\ b=5,\\ c=2,\\ d=4', 'a = 3, b = 5, c = 2, d = 4', ''],
    ['R2', '\\text{diagonal principal: }3\\cdot 4=12', 'diagonal principal: 3·4 = 12', 'c-tan'],
    ['R3', '\\text{otra diagonal: }5\\cdot 2=10', 'otra diagonal: 5·2 = 10', 'c-alt'],
    ['R4', '\\text{determinante: }12-10=2', 'determinante: 12 − 10 = 2', 'diff']];
  var TXT = [['Un determinante de dos filas y dos columnas:', 'con letras y con números.'],
    ['Diagonal principal: de arriba a la izquierda', 'a abajo a la derecha. Se multiplica.'],
    ['La otra diagonal: de arriba a la derecha', 'a abajo a la izquierda. Se multiplica.'],
    ['Se resta: diagonal principal menos la otra.', 'El resultado es el determinante.']];
  return {
    world:{x0:0, x1:6.6, y0:-6.0, y1:4.75}, aspect:10.75/6.6,
    aria:'Animación en cuatro pasos. Uno: dos determinantes de dos filas y dos columnas, uno con las letras a, b, c, d y otro con los números 3, 5, 2, 4. Dos: una flecha burdeo recorre la diagonal principal, de a hasta d; debajo queda su producto, a por d; con números, 3 por 4 igual a 12. Tres: una flecha verde recorre la otra diagonal, de b hasta c; debajo queda su producto, b por c; con números, 5 por 2 igual a 10. Cuatro: se resta, a por d menos b por c; con números, 12 menos 10 igual a 2. Bajo la figura, un registro numerado guarda la expresión de cada paso, sin borrar las anteriores.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw tan"></i> diagonal principal: \\(a\\cdot d\\)</span><span><i class="sw alt"></i> otra diagonal: \\(b\\cdot c\\)</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), L = T.L, F = '"Source Sans 3", system-ui, sans-serif', m, g;
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); }
      function txt(t, x, y, al){ c.font = '600 12.5px ' + F; c.fillStyle = C.ink; c.textAlign = al || 'left'; c.textBaseline = 'middle'; c.fillText(t, X(x), Y(y)); }
      function banda(x0, y0, x1, y1, col, g){ if (g <= 0) return; var ex = x0 + (x1 - x0)*g, ey = y0 + (y1 - y0)*g; c.save(); c.globalAlpha = 0.16; c.strokeStyle = col; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(X(x0), Y(y0)); c.lineTo(X(ex), Y(ey)); c.stroke(); c.restore(); dtFlecha(S, x0, y0, ex, ey, col, 1.6); }
      /* las dos tablas, con sus barras (paso 1) */
      g = ap(1);
      [0, 3.4].forEach(function(dx){ c.strokeStyle = C.ink; c.lineWidth = 1.4; c.beginPath(); c.moveTo(X(0.55 + dx), Y(1.3 + 0.95*g)); c.lineTo(X(0.55 + dx), Y(1.3 - 0.95*g)); c.moveTo(X(2.65 + dx), Y(1.3 + 0.95*g)); c.lineTo(X(2.65 + dx), Y(1.3 - 0.95*g)); c.stroke(); });
      if (k > 1 || u > 0.4){ c.font = '600 11.5px ' + F; c.fillStyle = C.muted || '#6b6b6b'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('con letras', X(1.6), Y(2.6)); c.fillText('con números', X(5.0), Y(2.6));
        L('ma', 1.0, 1.9); L('mb', 2.2, 1.9); L('mc', 1.0, 0.7); L('md', 2.2, 0.7); L('n3', 4.4, 1.9); L('n5', 5.6, 1.9); L('n2', 4.4, 0.7); L('n4', 5.6, 0.7); }
      /* diagonal principal (paso 2) y la otra diagonal (paso 3): la flecha recorre la diagonal y deja su producto escrito */
      m = ap(2); banda(0.72, 2.18, 2.5, 0.4, C.tan, m); banda(4.12, 2.18, 5.9, 0.4, C.tan, m); if (m > 0.6){ L('PA', 2.72, 0.1); L('QA', 5.9, -0.02); }
      m = ap(3); banda(2.48, 2.18, 0.7, 0.4, C.alt, m); banda(5.88, 2.18, 4.1, 0.4, C.alt, m); if (m > 0.6){ L('PB', 0.48, 0.1); L('QB', 4.1, -0.02); }
      /* la resta (paso 4) */
      if (ap(4) > 0.4){ L('SA', 1.6, -0.72); L('SB', 5.0, -0.72); }
      L('Q', 0.15, 3.15, 0);
      c.font = '600 11px ' + F; c.fillStyle = C.muted || '#6b6b6b'; c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillText('paso ' + k + ' de ' + N, X(6.5), Y(-1.05));
      dtQue(S, 'cómo se calcula el determinante:', 'una diagonal por vez, y al final la resta.');
      T.fin(); S.lab('F', X(0.15) + S.labW('Q') + 8, Y(3.15), 0, -50, k === N && u > 0.5);
      oaRegF(S, k, N, 0.15, -2.0, [0, 58, 102, 146], ['Un determinante, con letras y con números.', 'Diagonal principal: se multiplica.', 'La otra diagonal: se multiplica.', 'Se resta: diagonal principal menos la otra.']);
    },
    caption:function(v){ return 'Cada paso deja su frase y su cuenta en el registro numerado de la figura: nada se borra.'; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = ['\\text{datos: }a=3,\\quad b=5,\\quad c=2,\\quad d=4', '\\text{fórmula: }\\begin{vmatrix}a&b\\\\c&d\\end{vmatrix}=ad-bc',
      '\\text{diagonal principal: }a\\cdot d=3\\cdot 4\\quad\\text{(se reemplaza)}', '3\\cdot 4=12\\quad\\text{(se multiplica)}', '\\text{otra diagonal: }b\\cdot c=5\\cdot 2\\quad\\text{(se reemplaza)}', '5\\cdot 2=10\\quad\\text{(se multiplica)}', '\\text{se resta: }ad-bc=12-10\\quad\\text{(se reemplaza)}', '12-10=2', '\\begin{vmatrix}3&5\\\\2&4\\end{vmatrix}=2\\quad\\text{(positivo)}']; return dtPasos(R.slice(0, CT[k - 1])); }
  };
})());
/* L28 H01 · base, altura y ángulo del paralelogramo: caso con θ agudo y caso con θ obtuso */
OA.scene('det2-area', (function(){
  var N = 8, ux = 3, uy = 1, LU = Math.sqrt(10), OB = -4.2, CT = [2, 5, 6, 14, 20, 22, 25, 34], RT = dtRitmo(dtDur(CT));
  var PZ = [['Q', '\\text{Área del paralelogramo}=\\ ?', 'Área = ?', 'pt'], ['F', '=|\\vec u|\\,|\\vec v|\\operatorname{sen}\\theta', '= |u||v| sen θ', 'diff'],
    ['aO', 'O', 'O', ''], ['aU', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['aV', '\\vec v=(1,2)', 'v = (1, 2)', 'diff'], ['aT', '\\theta', 'θ', ''], ['aB', '\\text{base }|\\vec u|', 'base |u|', ''], ['aH', 'h', 'h', 'c-tan'], ['aL', '|\\vec v|', '|v|', 'diff'],
    ['a3', '3', '3', 'c-sec'], ['a1', '1', '1', 'c-sec'], ['aF', 'h=|\\vec v|\\operatorname{sen}\\theta', 'h = |v| sen θ', 'c-tan'], ['aA', '\\text{Área}=|\\vec u|\\cdot h=|\\vec u|\\,|\\vec v|\\operatorname{sen}\\theta', 'Área = |u|·h', 'c-tan'],
    ['bO', 'O', 'O', ''], ['bU', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['bV', '\\vec v=(-2,1)', 'v = (−2, 1)', 'diff'], ['bT', '\\theta', 'θ', ''], ['bB', '\\text{base }|\\vec u|', 'base |u|', ''], ['bH', 'h', 'h', 'c-tan'], ['bL', '|\\vec v|', '|v|', 'diff'], ['bS', '180^\\circ-\\theta', '180° − θ', ''],
    ['bF', 'h=|\\vec v|\\operatorname{sen}(180^\\circ-\\theta)=|\\vec v|\\operatorname{sen}\\theta', 'h = |v| sen(180° − θ) = |v| sen θ', 'c-tan'],
    ['R1', '\\vec u=(3,1),\\ \\ \\vec v=(1,2),\\ \\ \\theta=45^\\circ', 'u = (3, 1), v = (1, 2), θ = 45°', ''],
    ['R2', '\\text{base: }|\\vec u|=\\sqrt{10}\\approx 3{,}16\\ \\ \\text{(cuenta abajo)}', 'base: |u| = √10 ≈ 3,16', ''],
    ['R3', 'h\\text{: altura, perpendicular a la base}', 'h: altura, perpendicular a la base', ''],
    ['R4', 'h=|\\vec v|\\operatorname{sen}\\theta\\ \\ \\text{(vale }\\sqrt{2{,}5}\\text{; cuenta abajo)}', 'h = |v| sen θ', ''],
    ['R5', '\\text{Área}=|\\vec u|\\cdot h\\ \\ \\text{(vale }5\\text{; cuenta abajo)}', 'Área = |u|·h', ''],
    ['R6', '\\vec u=(3,1),\\ \\ \\vec v=(-2,1),\\ \\ \\theta=135^\\circ', 'u = (3, 1), v = (−2, 1), θ = 135°', ''],
    ['R7', '\\text{ángulo del triángulo: }180^\\circ-135^\\circ=45^\\circ', 'ángulo del triángulo: 180° − 135° = 45°', ''],
    ['R8', 'h=\\sqrt{2{,}5},\\ \\ \\text{Área}=5\\ \\ \\text{(cuenta abajo)}', 'h = √2,5; Área = 5', 'diff']];
  var TXT = [['Las dos flechas y el ángulo que forman.', 'Aquí el ángulo es agudo.'],
    ['La base es la flecha azul. Avanza tres y sube uno:', 'su largo sale con el teorema de Pitágoras.'],
    ['La altura baja desde la punta de la flecha naranja', 'hasta la base, en ángulo recto.'],
    ['El triángulo naranja es rectángulo: la altura', 'es el cateto opuesto al ángulo.'],
    ['El área del paralelogramo es base por altura.', ''],
    ['Otro caso: ahora el ángulo es obtuso.', 'La base es la misma flecha azul.'],
    ['La altura cae sobre la prolongación de la base.', 'El triángulo queda al otro lado.'],
    ['El seno de los dos ángulos es el mismo:', 'la fórmula del área no cambia.']];
  return {
    world:{x0:-2.9, x1:4.7, y0:-15.8, y1:5.8}, aspect:21.6/7.6,
    aria:'Animación en ocho pasos, con dos figuras. Figura de arriba, ángulo agudo: las flechas u igual a (3, 1) y v igual a (1, 2) salen del origen O y forman el ángulo theta, de 45 grados. La base es el largo de u. La altura h baja desde la punta de v hasta la base, en ángulo recto. El triángulo rectángulo de hipotenusa el largo de v tiene a h como cateto opuesto a theta, por eso h es el largo de v por el seno de theta. El área del paralelogramo es base por altura. Figura de abajo, ángulo obtuso: u igual a (3, 1) y v igual a (menos 2, 1), con theta de 135 grados. La altura cae sobre la prolongación de la base y el triángulo queda al otro lado, con ángulo 180 grados menos theta; como el seno de 180 grados menos theta es igual al seno de theta, la fórmula del área es la misma. Bajo las figuras, un registro numerado guarda la expresión de cada paso, sin borrar las anteriores.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u\\): la base mide \\(|\\vec u|\\)</span><span><i class="sw rise"></i> \\(\\vec v\\): hipotenusa \\(|\\vec v|\\)</span><span><i class="sw tan"></i> altura \\(h\\) y paralelogramo</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), L = T.L, F = '"Source Sans 3", system-ui, sans-serif', G = C.muted || '#6b6b6b';
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); }
      function txt(t, x, y){ c.font = '600 12.5px ' + F; c.fillStyle = C.ink; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(t, X(x), Y(y)); }
      function tit(t, x, y){ c.font = '700 11.5px ' + F; c.fillStyle = G; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(t, X(x), Y(y)); }
      /* una figura: origen (ox, oy), segunda flecha (vx, vy); pa = cuánto ha aparecido cada parte */
      function figura(pre, ox, oy, vx, vy, pa){
        var kk = (ux*vx + uy*vy)/10, px = kk*ux, py = kk*uy, au = Math.atan2(uy, ux), av = Math.atan2(vy, vx), lv = Math.hypot(vx, vy), nx = uy/LU, ny = -ux/LU, d1, e1x, e1y, e2x, e2y, s = 0.17, mid, hh = Math.hypot(vx - px, vy - py), sg = kk < 0 ? -1 : 1;
        if (pa.p > 0){ S.poly([[ox, oy], [ox + ux, oy + uy], [ox + ux + vx, oy + uy + vy], [ox + vx, oy + vy]], {fill:C.tan, alpha:0.2*pa.p});
          c.strokeStyle = C.tan; c.lineWidth = 1.2; c.setLineDash([4, 3]); c.beginPath(); c.moveTo(X(ox + ux), Y(oy + uy)); c.lineTo(X(ox + ux + vx*pa.p), Y(oy + uy + vy*pa.p)); c.moveTo(X(ox + vx), Y(oy + vy)); c.lineTo(X(ox + vx + ux*pa.p), Y(oy + vy + uy*pa.p)); c.stroke(); c.setLineDash([]); }
        if (pa.tr > 0) S.poly([[ox, oy], [ox + px, oy + py], [ox + vx, oy + vy]], {fill:C.rise, alpha:0.3*pa.tr});
        /* prolongación de la base, cuando la altura cae fuera */
        if (kk < 0 && pa.h > 0){ d1 = Math.min(1, pa.h*2.5)*1.3; S.line(ox, oy, ox + px*d1, oy + py*d1, {color:G, width:1, dash:[3, 3]}); }
        /* altura: de la punta de v a la recta de la base */
        if (pa.h > 0){ S.line(ox + vx, oy + vy, ox + vx + (px - vx)*pa.h, oy + vy + (py - vy)*pa.h, {color:C.tan, width:1.6, dash:[4, 3]});
          if (pa.h > 0.9){ d1 = Math.hypot(px, py); e1x = -px/d1; e1y = -py/d1; e2x = (vx - px)/hh; e2y = (vy - py)/hh; c.strokeStyle = C.tan; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(X(ox + px + e1x*s), Y(oy + py + e1y*s)); c.lineTo(X(ox + px + (e1x + e2x)*s), Y(oy + py + (e1y + e2y)*s)); c.lineTo(X(ox + px + e2x*s), Y(oy + py + e2y*s)); c.stroke();
            L(pre + 'H', ox + (vx + px)/2 + sg*0.24*ux/LU, oy + (vy + py)/2 + sg*0.24*uy/LU); } }
        /* base: cota paralela a u, con su largo */
        if (pa.b > 0){ c.strokeStyle = C.ink; c.lineWidth = 1; c.setLineDash([]); c.beginPath(); c.moveTo(X(ox + 0.3*nx), Y(oy + 0.3*ny)); c.lineTo(X(ox + 0.3*nx + ux*pa.b), Y(oy + 0.3*ny + uy*pa.b));
          c.moveTo(X(ox + 0.22*nx), Y(oy + 0.22*ny)); c.lineTo(X(ox + 0.38*nx), Y(oy + 0.38*ny)); if (pa.b > 0.98){ c.moveTo(X(ox + ux + 0.22*nx), Y(oy + uy + 0.22*ny)); c.lineTo(X(ox + ux + 0.38*nx), Y(oy + uy + 0.38*ny)); } c.stroke();
          if (pre === 'a'){ S.line(ox, oy - 0.62, ox + ux*pa.b, oy - 0.62, {color:C.sec, width:1, dash:[2, 3]}); if (pa.b > 0.98) S.line(ox + ux + 0.62, oy, ox + ux + 0.62, oy + uy, {color:C.sec, width:1, dash:[2, 3]});
            S.line(ox, oy, ox, oy - 0.62, {color:G, width:0.6, dash:[1, 3]}); S.line(ox + ux, oy, ox + ux, oy - 0.62, {color:G, width:0.6, dash:[1, 3]}); S.line(ox + ux, oy, ox + ux + 0.62, oy, {color:G, width:0.6, dash:[1, 3]}); S.line(ox + ux, oy + uy, ox + ux + 0.62, oy + uy, {color:G, width:0.6, dash:[1, 3]});
            if (pa.b > 0.6){ L('a3', ox + ux/2, oy - 0.82); L('a1', ox + ux + 0.8, oy + uy/2 - 0.12); } }
          if (pa.b > 0.6) L(pre + 'B', ox + ux/2 + 0.68*nx + 0.15, oy + uy/2 + 0.68*ny); }
        /* las dos flechas y el ángulo entre ellas */
        if (pa.f > 0){ dtFlecha(S, ox, oy, ox + ux*pa.f, oy + uy*pa.f, C.sec, 2); dtFlecha(S, ox, oy, ox + vx*pa.f, oy + vy*pa.f, C.rise, 2);
          c.fillStyle = C.ink; c.beginPath(); c.arc(X(ox), Y(oy), 2.4, 0, 6.2832); c.fill();
          if (pa.f > 0.6){ L(pre + 'O', ox + 0.12, oy - 0.3, 0); L(pre + 'U', ox + ux + 0.1, oy + uy + 0.42, pre === 'a' ? -20 : -45);
            if (pre === 'a') L('aV', ox + vx + 0.1, oy + vy + 0.3, -100); else L('bV', ox + vx - 0.6, oy + vy + 0.55, 0);
            S.arc(ox, oy, 20, au, av, {color:C.ink, width:1.1}); mid = (au + av)/2; L(pre + 'T', ox, oy, -50, 33*Math.cos(mid), -33*Math.sin(mid)); } }
        if (pa.tr > 0.5){ mid = lv; L(pre + 'L', ox + vx/2 - sg*0.36*vy/mid, oy + vy/2 + sg*0.36*vx/mid); }
        /* ángulo del triángulo cuando θ es obtuso: 180° − θ, con su propio arco y una línea guía hasta su rótulo */
        if (kk < 0 && pa.tr > 0.5){ S.arc(ox, oy, 30, av, au + Math.PI, {color:C.rise, width:1.1}); mid = (av + au + Math.PI)/2;
          c.strokeStyle = G; c.lineWidth = 0.8; c.beginPath(); c.moveTo(X(ox) + 30*Math.cos(mid), Y(oy) - 30*Math.sin(mid)); c.lineTo(X(ox - 0.8), Y(oy - 0.7)); c.stroke(); L('bS', ox - 0.8, oy - 0.9); }
      }
      tit('Caso 1: ángulo agudo', -2.8, 3.3);
      figura('a', 0, 0, 1, 2, {f:ap(1), b:ap(2), h:ap(3), tr:ap(4), p:ap(5)});
      if (ap(4) > 0.5) L('aF', -2.8, -1.2, 0); if (ap(5) > 0.5) L('aA', -2.8, -1.65, 0);
      if (ap(6) > 0){ tit('Caso 2: ángulo obtuso', -2.8, -2.2); figura('b', 0, OB, -2, 1, {f:ap(6), b:ap(6), h:ap(7), tr:ap(7), p:ap(8)}); }
      if (ap(8) > 0.5) L('bF', -2.8, OB - 1.55, 0);
      L('Q', -2.8, 4.02, 0);
      c.font = '600 11px ' + F; c.fillStyle = G; c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillText('paso ' + k + ' de ' + N, X(4.6), Y(3.3));
      dtQue(S, 'la base, la altura y el ángulo del', 'paralelogramo, con ángulo agudo y con obtuso.');
      T.fin(); S.lab('F', X(-2.8) + S.labW('Q') + 8, Y(4.02), 0, -50, k === N && u > 0.5);
      oaRegF(S, k, N, -2.8, -6.9, [0, 44, 88, 134, 180, 224, 268, 314], ['Las dos flechas y el ángulo agudo que forman.', 'La base es la flecha azul: su largo, por Pitágoras.', 'La altura baja de la punta naranja a la base.', 'Triángulo rectángulo: la altura es un cateto.', 'El área es base por altura.', 'Otro caso: el ángulo es obtuso; la misma base.', 'La altura cae en la prolongación de la base.', 'Los dos senos son iguales: la misma fórmula.']);
    },
    caption:function(v){ return 'Cada paso deja su frase y su cuenta en el registro numerado de la figura: nada se borra.'; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = ['\\text{datos: }\\vec u=(3,1),\\quad \\vec v=(1,2)', '\\theta=45^\\circ\\ \\text{(calculado en la hoja)}',
      '\\text{base}=|\\vec u|=\\sqrt{3^{2}+1^{2}}\\quad\\text{(Pitágoras)}', '|\\vec u|=\\sqrt{9+1}\\quad\\text{(se calculan los cuadrados)}', '|\\vec u|=\\sqrt{10}\\quad\\text{(se suma)}',
      'h\\text{: de la punta de }\\vec v\\text{ a la base, en ángulo recto}',
      '\\operatorname{sen}\\theta=\\dfrac{\\text{cateto opuesto}}{\\text{hipotenusa}}', '\\operatorname{sen}\\theta=\\dfrac{h}{|\\vec v|}\\quad\\text{(se reemplaza)}', '\\text{se multiplica por }|\\vec v|\\text{: }h=|\\vec v|\\operatorname{sen}\\theta', '|\\vec v|=\\sqrt{5}\\quad\\text{(calculado en la hoja)}', 'h=\\sqrt{5}\\cdot\\operatorname{sen}45^\\circ\\quad\\text{(se reemplaza)}', 'h=\\sqrt{5}\\cdot\\dfrac{1}{\\sqrt{2}}\\quad\\text{(porque }\\operatorname{sen}45^\\circ=\\tfrac{1}{\\sqrt{2}}\\text{)}', 'h=\\sqrt{\\dfrac{5}{2}}\\quad\\text{(cociente de raíces)}', 'h=\\sqrt{2{,}5}\\quad\\text{(se divide: }5:2=2{,}5\\text{)}',
      '\\text{Área}=\\text{base}\\cdot\\text{altura}', '\\text{Área}=|\\vec u|\\cdot h\\quad\\text{(se reemplaza)}', '\\text{Área}=|\\vec u|\\,|\\vec v|\\operatorname{sen}\\theta\\quad\\text{(porque }h=|\\vec v|\\operatorname{sen}\\theta\\text{)}', '\\text{Área}=\\sqrt{10}\\cdot\\sqrt{2{,}5}\\quad\\text{(con números)}', '\\text{Área}=\\sqrt{25}\\quad\\text{(producto de raíces)}', '\\text{Área}=5\\quad\\text{(porque }5\\cdot 5=25\\text{)}',
      '\\text{otro caso: }\\vec u=(3,1),\\quad \\vec v=(-2,1)', '\\theta=135^\\circ\\ \\text{(calculado en la hoja)}',
      '\\text{ángulo del triángulo}=180^\\circ-\\theta', '180^\\circ-\\theta=180^\\circ-135^\\circ\\quad\\text{(se reemplaza)}', '180^\\circ-135^\\circ=45^\\circ\\quad\\text{(se resta)}',
      'h=|\\vec v|\\operatorname{sen}(180^\\circ-\\theta)', 'h=\\sqrt{5}\\cdot\\operatorname{sen}45^\\circ\\quad\\text{(se reemplaza)}', 'h=\\sqrt{5}\\cdot\\dfrac{1}{\\sqrt{2}}\\quad\\text{(valor del seno)}', 'h=\\sqrt{\\dfrac{5}{2}}\\quad\\text{(cociente de raíces)}', 'h=\\sqrt{2{,}5}\\quad\\text{(se divide)}', '\\text{Área}=\\sqrt{10}\\cdot\\sqrt{2{,}5}\\quad\\text{(base por altura)}', '\\text{Área}=\\sqrt{25}\\quad\\text{(producto de raíces)}', '\\text{Área}=5\\quad\\text{(porque }5\\cdot 5=25\\text{)}', '\\text{la misma fórmula: Área}=|\\vec u|\\,|\\vec v|\\operatorname{sen}\\theta']; return dtPasos(R.slice(0, CT[k - 1])); }
  };
})());
/* L28 H01 · los casos especiales de la altura, dibujados: θ = 90°, θ = 0°, θ = 180° y flecha nula */
OA.scene('det2-casos', (function(){
  var N = 4, ux = 3, uy = 1, LU = Math.sqrt(10), OY = [0, -4.3, -7.7, -11.6], CT = [13, 25, 37, 45], RT = dtRitmo(dtDur(CT));
  var PZ = [['Q', '\\text{¿Y en los casos especiales?}', '¿Y en los casos especiales?', 'pt'], ['F', '\\text{Área}=|ad-bc|', 'Área = |ad − bc|', 'diff'],
    ['T1', '\\text{Caso }\\theta=90^\\circ', 'Caso θ = 90°', ''], ['T2', '\\text{Caso }\\theta=0^\\circ', 'Caso θ = 0°', ''], ['T3', '\\text{Caso }\\theta=180^\\circ', 'Caso θ = 180°', ''], ['T4', '\\text{Caso }\\vec v=(0,0)', 'Caso v = (0, 0)', ''],
    ['O1', 'O', 'O', ''], ['O2', 'O', 'O', ''], ['O3', 'O', 'O', ''], ['O4', 'O', 'O', ''],
    ['U1', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['U2', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['U3', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['U4', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'],
    ['V1', '\\vec v=(-1,3)', 'v = (−1, 3)', 'diff'], ['V2', '\\vec v=(6,2)', 'v = (6, 2)', 'diff'], ['V3', '\\vec v=(-3,-1)', 'v = (−3, −1)', 'diff'], ['V4', '\\vec v=(0,0)', 'v = (0, 0)', 'diff'],
    ['A1', '\\theta=90^\\circ', 'θ = 90°', ''], ['A2', '\\theta=0^\\circ', 'θ = 0°', ''], ['A3', '\\theta=180^\\circ', 'θ = 180°', ''],
    ['B1', '\\text{base }|\\vec u|', 'base |u|', ''],
    ['H1', 'h=|\\vec v|', 'h = |v|', 'c-tan'], ['H2', 'h=0', 'h = 0', 'c-tan'], ['H3', 'h=0', 'h = 0', 'c-tan'],
    ['E1', '\\text{Área}=10', 'Área = 10', 'c-tan'], ['E2', '\\text{Área}=0', 'Área = 0', 'c-tan'], ['E3', '\\text{Área}=0', 'Área = 0', 'c-tan'], ['E4', '\\text{Área}=0', 'Área = 0', 'c-tan'],
    ['R1', '\\theta=90^\\circ:\\ \\ h=|\\vec v|,\\ \\ \\text{Área}=10,\\ \\ ad-bc=10', 'θ = 90°: h = |v|, Área = 10, ad − bc = 10', ''],
    ['R2', '\\theta=0^\\circ:\\ \\ h=0,\\ \\ \\text{Área}=0,\\ \\ ad-bc=0', 'θ = 0°: h = 0, Área = 0, ad − bc = 0', ''],
    ['R3', '\\theta=180^\\circ:\\ \\ h=0,\\ \\ \\text{Área}=0,\\ \\ ad-bc=0', 'θ = 180°: h = 0, Área = 0, ad − bc = 0', ''],
    ['R4', '\\vec v=(0,0):\\ \\ \\text{Área}=0,\\ \\ ad-bc=0', 'v = (0, 0): Área = 0, ad − bc = 0', 'diff']];
  return {
    world:{x0:-3.6, x1:6.6, y0:-19.4, y1:7.2}, aspect:26.6/10.2,
    aria:'Animación en cuatro pasos, con cuatro figuras, una bajo la otra. En todas, la flecha azul es u igual a (3, 1) y sale del origen O. Uno: la flecha naranja es v igual a (menos 1, 3); forma con u un ángulo recto, marcado con un cuadradito; la altura es la flecha naranja entera y el paralelogramo es un cuadrado de área 10. Dos: v igual a (6, 2), sobre la misma recta que u y hacia el mismo lado; el ángulo es de 0 grados, la altura es 0 y no hay paralelogramo. Tres: v igual a (menos 3, menos 1), sobre la misma recta y hacia el lado contrario; un arco de media vuelta marca 180 grados; la altura es 0 y no hay paralelogramo. Cuatro: v igual a (0, 0), un punto sobre el origen; no hay ángulo ni paralelogramo. Bajo las figuras, un registro numerado guarda la frase y la expresión de cada paso, sin borrar las anteriores. En los cuatro casos el área es el valor absoluto de a por d menos b por c.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u=(3,1)\\): la base</span><span><i class="sw rise"></i> \\(\\vec v\\), distinta en cada caso</span><span><i class="sw tan"></i> altura \\(h\\) y paralelogramo</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), L = T.L, F = '"Source Sans 3", system-ui, sans-serif', G = C.muted || '#6b6b6b', au = Math.atan2(uy, ux), nx = uy/LU, ny = -ux/LU, e1x = ux/LU, e1y = uy/LU, g, f, oy, s = 0.32;
      function ap(n){ return k > n ? 1 : (k === n ? u : 0); }
      function recta(oy, p, q){ S.line(p*ux, oy + p*uy, q*ux, oy + q*uy, {color:G, width:1, dash:[3, 3]}); }
      function punto(oy){ c.fillStyle = C.ink; c.beginPath(); c.arc(X(0), Y(oy), 2.4, 0, 6.2832); c.fill(); }
      function frase(t, x, y){ c.font = '600 12px ' + F; c.fillStyle = C.ink; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(t, X(x), Y(y)); }
      /* caso 1: θ = 90°; la altura es la flecha naranja entera */
      g = ap(1); oy = OY[0];
      if (g > 0){ f = Math.min(1, g*1.6);
        S.poly([[0, oy], [3, oy + 1], [2, oy + 4], [-1, oy + 3]], {fill:C.tan, alpha:0.2*g});
        c.strokeStyle = C.tan; c.lineWidth = 1.2; c.setLineDash([4, 3]); c.beginPath(); c.moveTo(X(3), Y(oy + 1)); c.lineTo(X(3 - g), Y(oy + 1 + 3*g)); c.moveTo(X(-1), Y(oy + 3)); c.lineTo(X(-1 + 3*g), Y(oy + 3 + g)); c.stroke(); c.setLineDash([]);
        c.strokeStyle = C.ink; c.lineWidth = 1; c.beginPath(); c.moveTo(X(0.3*nx), Y(oy + 0.3*ny)); c.lineTo(X(0.3*nx + ux*f), Y(oy + 0.3*ny + uy*f)); c.moveTo(X(0.2*nx), Y(oy + 0.2*ny)); c.lineTo(X(0.4*nx), Y(oy + 0.4*ny)); if (f > 0.98){ c.moveTo(X(ux + 0.2*nx), Y(oy + uy + 0.2*ny)); c.lineTo(X(ux + 0.4*nx), Y(oy + uy + 0.4*ny)); } c.stroke();
        dtFlecha(S, 0, oy, ux*f, oy + uy*f, C.sec, 2); dtFlecha(S, 0, oy, -1*f, oy + 3*f, C.rise, 2); punto(oy);
        if (g > 0.6){ c.strokeStyle = C.ink; c.lineWidth = 1; c.beginPath(); c.moveTo(X(e1x*s), Y(oy + e1y*s)); c.lineTo(X((e1x - e1y)*s), Y(oy + (e1y + e1x)*s)); c.lineTo(X(-e1y*s), Y(oy + e1x*s)); c.stroke();
          L('T1', -3.5, oy + 4.5, 0); L('O1', -0.3, oy - 0.22); L('U1', 3.2, oy + 1.0, 0); L('V1', -1.15, oy + 3.25, -100); L('A1', 0.75, oy + 1.25); L('B1', 1.75, oy - 0.42); L('H1', -0.72, oy + 1.5, -100); L('E1', 1.25, oy + 2.75); } }
      /* caso 2: θ = 0°; las dos flechas sobre la misma recta, hacia el mismo lado */
      g = ap(2); oy = OY[1];
      if (g > 0){ f = Math.min(1, g*1.6); recta(oy, -0.5*f, 2.15*f); dtFlecha(S, 0, oy, ux*f, oy + uy*f, C.sec, 4.5); dtFlecha(S, 0, oy, 6*f, oy + 2*f, C.rise, 1.6); punto(oy);
        if (g > 0.6){ L('T2', -3.5, oy + 2.75, 0); L('O2', -0.1, oy - 0.42); L('U2', 2.6, oy + 0.1); L('V2', 5.9, oy + 2.55, -100); L('A2', 0.9, oy + 0.95); L('H2', 5.3, oy + 1.05); L('E2', -3.5, oy + 1.3, 0); } }
      /* caso 3: θ = 180°; sobre la misma recta, hacia lados contrarios */
      g = ap(3); oy = OY[2];
      if (g > 0){ f = Math.min(1, g*1.6); recta(oy, -1.15*f, 1.15*f); dtFlecha(S, 0, oy, ux*f, oy + uy*f, C.sec, 2); dtFlecha(S, 0, oy, -3*f, oy - 1*f, C.rise, 2); punto(oy);
        if (g > 0.3) S.arc(0, oy, 20, au, au + Math.PI*Math.min(1, (g - 0.3)/0.5), {color:C.ink, width:1.1});
        if (g > 0.6){ L('T3', -3.5, oy + 2.0, 0); L('O3', 0.25, oy - 0.42); L('U3', 3.2, oy + 1.0, 0); L('V3', -3.5, oy - 1.6, 0); L('A3', -0.45, oy + 1.2); L('H3', 1.9, oy - 0.05); L('E3', -3.5, oy + 0.75, 0); } }
      /* caso 4: flecha nula, dibujada como un punto */
      g = ap(4); oy = OY[3];
      if (g > 0){ f = Math.min(1, g*1.6); dtFlecha(S, 0, oy, ux*f, oy + uy*f, C.sec, 2); punto(oy);
        c.strokeStyle = C.rise; c.lineWidth = 2; c.beginPath(); c.arc(X(0), Y(oy), 6*f, 0, 6.2832); c.stroke();
        if (g > 0.6){ L('T4', -3.5, oy + 1.3, 0); L('O4', 0.3, oy - 0.45); L('U4', 3.2, oy + 1.0, 0); L('V4', -0.35, oy, -100); L('E4', 1.3, oy - 0.45, 0); frase('sin ángulo y sin altura', -3.5, oy - 0.75); } }
      L('Q', -3.5, 5.3, 0);
      c.font = '600 11px ' + F; c.fillStyle = G; c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillText('paso ' + k + ' de ' + N, X(6.5), Y(4.5));
      dtQue(S, 'los casos especiales de la altura:', 'ángulo recto, 0 grados, 180 grados y flecha nula.');
      T.fin(); S.lab('F', X(-3.5) + S.labW('Q') + 8, Y(5.3), 0, -50, k === N && u > 0.5);
      oaRegF(S, k, N, -3.5, -13.8, [0, 46, 92, 138], ['Ángulo recto: la altura es la flecha naranja.', 'Mismo lado: sin altura y sin área.', 'Lados contrarios: sin altura y sin área.', 'Flecha nula: es un punto; sin área.']);
    },
    caption:function(v){ return 'Cada paso deja su frase y su cuenta en el registro numerado de la figura: nada se borra.'; },
    readout:function(v){ var k = Math.round(v.paso || 1), R = ['\\text{datos: }\\vec u=(3,1),\\quad \\vec v=(-1,3)', '\\theta=90^\\circ\\ \\text{(calculado en la hoja)}', 'h=|\\vec v|\\quad\\text{(la altura es la flecha entera)}', 'h=\\sqrt{10}\\quad\\text{(calculado en la hoja)}', '\\text{Área}=|\\vec u|\\cdot h\\quad\\text{(base por altura)}', '\\text{Área}=\\sqrt{10}\\cdot\\sqrt{10}\\quad\\text{(se reemplaza)}', '\\text{Área}=10', 'ad-bc=3\\cdot 3-(-1)\\cdot 1\\quad\\text{(se reemplaza)}', 'ad-bc=9-(-1)\\cdot 1\\quad\\text{(}3\\cdot 3=9\\text{)}', 'ad-bc=9-(-1)\\quad\\text{(}(-1)\\cdot 1=-1\\text{)}', 'ad-bc=9+1\\quad\\text{(restar un negativo es sumar)}', 'ad-bc=10', '|10|=10\\text{: es el área}',
      '\\text{otro caso: }\\vec v=(6,2)=2\\,\\vec u', '\\theta=0^\\circ\\ \\text{(calculado en la hoja)}', 'h=|\\vec v|\\operatorname{sen}0^\\circ', 'h=0\\quad\\text{(porque }\\operatorname{sen}0^\\circ=0\\text{)}', '\\text{Área}=|\\vec u|\\cdot h', '\\text{Área}=\\sqrt{10}\\cdot 0\\quad\\text{(se reemplaza)}', '\\text{Área}=0', 'ad-bc=3\\cdot 2-6\\cdot 1\\quad\\text{(se reemplaza)}', 'ad-bc=6-6\\cdot 1\\quad\\text{(}3\\cdot 2=6\\text{)}', 'ad-bc=6-6\\quad\\text{(}6\\cdot 1=6\\text{)}', 'ad-bc=0', '|0|=0\\text{: es el área}',
      '\\text{otro caso: }\\vec v=(-3,-1)=(-1)\\cdot\\vec u', '\\theta=180^\\circ\\ \\text{(calculado en la hoja)}', 'h=|\\vec v|\\operatorname{sen}180^\\circ', 'h=0\\quad\\text{(porque }\\operatorname{sen}180^\\circ=0\\text{)}', '\\text{Área}=|\\vec u|\\cdot h', '\\text{Área}=\\sqrt{10}\\cdot 0\\quad\\text{(se reemplaza)}', '\\text{Área}=0', 'ad-bc=3\\cdot(-1)-(-3)\\cdot 1\\quad\\text{(se reemplaza)}', 'ad-bc=-3-(-3)\\cdot 1\\quad\\text{(}3\\cdot(-1)=-3\\text{)}', 'ad-bc=-3-(-3)\\quad\\text{(}(-3)\\cdot 1=-3\\text{)}', 'ad-bc=-3+3\\quad\\text{(restar un negativo es sumar)}', 'ad-bc=0\\text{, y }|0|=0\\text{: es el área}',
      '\\text{otro caso: }\\vec v=(0,0)\\text{, un punto}', '\\text{no hay paralelogramo}', '\\text{Área}=0', 'ad-bc=3\\cdot 0-0\\cdot 1\\quad\\text{(se reemplaza)}', 'ad-bc=0-0\\cdot 1\\quad\\text{(}3\\cdot 0=0\\text{)}', 'ad-bc=0-0\\quad\\text{(}0\\cdot 1=0\\text{)}', 'ad-bc=0', '|0|=0\\text{: es el área}']; return dtPasos(R.slice(0, CT[k - 1])); }
  };
})());
