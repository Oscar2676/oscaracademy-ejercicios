/* L28 H01 v011 · regla H17 (1-dic): cada lienzo lleva solo el gráfico, a todo el ancho, con letra de 15 px (13 px en teléfono) y flechas de 3 px. «Qué muestra», la frase de cada paso y la cuenta numerada van fuera del lienzo, debajo. Los rótulos se ubican por medición (_h01.js) */
/* Escena 1 (det2-idea): de dónde sale ad − bc: el rectángulo que encierra al paralelogramo, menos lo que sobra. Medidas del recuadro «De dónde sale la fórmula»: a = 3, b = 1, c = 1, d = 2 */
OA.scene('det2-idea', (function(){
  var N = 6, a = 3, cc = 1, b = 1, d = 2, W = a + b, H = cc + d;
  var PZ = [['EX', 'x', 'x', ''], ['EY', 'y', 'y', ''], ['EO', 'O', 'O', ''],
    ['La', 'a=3', 'a = 3', ''], ['Lb', 'b=1', 'b = 1', ''], ['Lc', 'c=1', 'c = 1', ''], ['Ld', 'd=2', 'd = 2', ''], ['ES', '(a+b,\\ c+d)', '(a + b, c + d)', ''],
    ['B1', 'bc', 'bc', 'c-alt'], ['B2', 'bc', 'bc', 'c-alt'],
    ['T1', '\\dfrac{ac}{2}', 'ac/2', 'c-sec'], ['T2', '\\dfrac{ac}{2}', 'ac/2', 'c-sec'], ['T3', '\\dfrac{bd}{2}', 'bd/2', 'diff'], ['T4', '\\dfrac{bd}{2}', 'bd/2', 'diff'],   /* v011: fracciones con \\dfrac también en el teléfono (13 px arriba y abajo) */
    ['AR', H1ANCHO ? '\\text{Área}=ad-bc=5' : 'ad-bc=5', 'Área = ad − bc = 5', 'c-tan'], ['LU', H1ANCHO ? '\\vec u=(a,c)' : '\\vec u', 'u = (a, c)', 'c-sec'], ['LV', H1ANCHO ? '\\vec v=(b,d)' : '\\vec v', 'v = (b, d)', 'diff'],   /* v011: en el teléfono, solo el nombre de la flecha junto a su punta (las coordenadas están en la leyenda y en la cuenta) */
    ['K3', '(a+b)(c+d)=12', '(a + b)(c + d) = 12', '']];   /* v011: el área del rectángulo, escrita sobre su lado de arriba; el área del paralelogramo, dentro de él (sin lista de resultados en el lienzo: H17) */
  var NOG = {AR:1};
  var FR = ['Las dos columnas de la matriz se dibujan como flechas que salen del origen.', 'Las dos flechas forman un paralelogramo. ¿Cuánto mide su área?', 'Un rectángulo encierra al paralelogramo: su ancho y su alto se leen en las cotas.', 'Entre el rectángulo y el paralelogramo sobran dos rectángulos verdes iguales.', 'También sobran cuatro triángulos, iguales de dos en dos.', 'Al rectángulo se le quita todo lo que sobra: queda el área del paralelogramo.'];
  var B = [h1Bloque(['Las columnas, como flechas'], [['\\vec u=(a,c)', 'primera columna'], ['\\vec u=(3,1)', 'se reemplaza §a=3§ y §c=1§'], ['\\vec v=(b,d)', 'segunda columna'], ['\\vec v=(1,2)', 'se reemplaza §b=1§ y §d=2§']]),
    h1Bloque(['Forman un paralelogramo'], [['\\text{Área}=\\ ?', 'es lo que se busca']]),
    h1Bloque(['Un rectángulo lo encierra'], [['\\text{ancho}=a+b', 'cota de abajo'], ['=3+1', 'se reemplaza'], ['=4', 'se suma'], ['\\text{alto}=c+d', 'cota de la izquierda'], ['=1+2', 'se reemplaza'], ['=3', 'se suma'], ['\\text{rectángulo}=(a+b)(c+d)', 'ancho por alto'], ['=4\\cdot 3', 'se reemplaza'], ['=12', 'se multiplica']]),
    h1Bloque(['Sobran dos rectángulos'], [['\\text{cada uno}=bc', 'ancho §b§, alto §c§'], ['=1\\cdot 1', 'se reemplaza'], ['=1', 'se multiplica'], ['\\text{los dos}=2\\cdot bc', 'son iguales'], ['=2\\cdot 1', 'se reemplaza'], ['=2', 'se multiplica']]),
    h1Bloque(['Sobran cuatro triángulos'], [['\\text{azul}=\\dfrac{ac}{2}', 'base §a§, altura §c§'], ['\\text{dos azules}=2\\cdot\\dfrac{ac}{2}', 'son iguales'], ['=ac', 'se simplifica el §2§'], ['=3\\cdot 1', 'se reemplaza'], ['=3', 'se multiplica'],
      ['\\text{naranjo}=\\dfrac{bd}{2}', 'base §b§, altura §d§'], ['\\text{dos naranjos}=2\\cdot\\dfrac{bd}{2}', 'son iguales'], ['=bd', 'se simplifica el §2§'], ['=1\\cdot 2', 'se reemplaza'], ['=2', 'se multiplica'],
      ['\\text{los cuatro}=ac+bd', 'se suman'], ['=3+2', 'se reemplaza'], ['=5', 'se suma']]),
    h1Bloque(['Rectángulo menos lo que sobra'], [['\\text{Área}=(a+b)(c+d)', 'el rectángulo,'], ['\\quad-2bc-(ac+bd)', 'menos lo que sobra'],
      ['(a+b)(c+d)', 'el rectángulo'], ['=a(c+d)+b(c+d)', 'se distribuye §(c+d)§'], ['=ac+ad+b(c+d)', 'se distribuye §a§'], ['=ac+ad+bc+bd', 'se distribuye §b§'],
      ['\\text{Área}=ac+ad+bc+bd', 'se reemplaza el rectángulo'], ['\\quad-2bc-(ac+bd)', ''], ['=ac+ad+bc+bd', 'se quita el paréntesis:'], ['\\quad-2bc-ac-bd', 'cambia el signo de cada sumando'],
      ['=ad+bc+bd-2bc-bd', 'se cancela: §ac-ac=0§'], ['=ad+bc-2bc', 'se cancela: §bd-bd=0§'], ['=ad+1\\cdot bc-2\\cdot bc', '§bc§ es §1\\cdot bc§'], ['=ad+(1-2)\\,bc', 'distribuir al revés: sale §bc§'], ['=ad+(-1)\\,bc', 'se resta: §1-2=-1§'], ['=ad-bc', 'por §-1§: el opuesto'],
      ['ad-bc=3\\cdot 2-1\\cdot 1', 'con números: se reemplaza'], ['=6-1\\cdot 1', '§3\\cdot 2=6§'], ['=6-1', '§1\\cdot 1=1§'], ['=5', 'se resta'],
      ['12-2=10', 'comprobación: menos verdes'], ['10-5=5', 'menos triángulos ✓']])];
  function DIB(S, v, clave){
    var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, T = h1Etq(S, PZ, clave, NOG), L = T.L, al, i;
    function ap(n){ return k > n ? 1 : (k === n ? u : 0); } /* cuánto ha aparecido lo del paso n; nada se borra después */
    /* ejes */
    h1Ejes(S, -0.6, W + (H1ANCHO ? 0.7 : 0.45), -0.6, H + 0.55); L('EX', W + (H1ANCHO ? 0.7 : 0.45) + 6/(S.X(1) - S.X(0)), 0, 0, 8, 0, {fijo:true}); L('EY', 0, H + 0.55, 0, 10, 6, {fijo:true}); L('EO', 0, 0, -100, -6, 12, {r:3});   /* v011: x e y fijos junto a la punta de su eje, sin guía (R3-8) */
    /* piezas que sobran: dos rectángulos bc (paso 4) y cuatro triángulos (paso 5) */
    if (ap(4) > 0){ h1Rel(S, [[a, 0], [W, 0], [W, cc], [a, cc]], C.alt, 0.38*ap(4)); h1Rel(S, [[0, d], [b, d], [b, H], [0, H]], C.alt, 0.38*ap(4)); if (ap(4) > 0.5){ L('B1', a + b/2, cc/2, -50, 0, 0, {r:8}); L('B2', b/2, d + cc/2, -50, 0, 0, {r:8}); } }
    if (ap(5) > 0){ h1Rel(S, [[0, 0], [a, 0], [a, cc]], C.sec, 0.3*ap(5)); h1Rel(S, [[b, d], [b, H], [W, H]], C.sec, 0.3*ap(5)); h1Rel(S, [[a, cc], [W, cc], [W, H]], C.rise, 0.3*ap(5)); h1Rel(S, [[0, 0], [0, d], [b, d]], C.rise, 0.3*ap(5));
      if (ap(5) > 0.5){ L('T1', a*0.78, cc*0.3, -50, 0, 0, {r:6}); L('T2', b + a*0.25, d + cc*0.72, -50, 0, 0, {r:6}); L('T3', a + b*0.7, cc + d*0.3, -50, 0, 0, {r:6}); L('T4', b*0.3, d*0.875, -50, 0, 0, {r:6}); } }
    /* paralelogramo (paso 2): se resalta en el paso 6 */
    al = ap(2);
    if (al > 0){ h1Rel(S, [[0, 0], [a, cc], [W, H], [b, d]], C.tan, (k >= 6 ? 0.25 + 0.3*u : 0.25)*al); h1Seg(S, a, cc, a + b*al, cc + d*al, C.tan, 2, [5, 3]); h1Seg(S, b, d, b + a*al, d + cc*al, C.tan, 2, [5, 3]); }
    /* rectángulo que encierra (paso 3), con sus cotas */
    al = ap(3);
    if (al > 0){ c.strokeStyle = C.ink; c.lineWidth = 1.4; c.setLineDash([]); var per = 2*(W + H), g = al*per, P = [[0, 0], [W, 0], [W, H], [0, H], [0, 0]], seg, q; c.beginPath(); c.moveTo(S.X(0), S.Y(0));
      for (i = 0; i < 4 && g > 0; i++){ seg = (i % 2 === 0) ? W : H; q = Math.min(1, g/seg); c.lineTo(S.X(P[i][0] + (P[i + 1][0] - P[i][0])*q), S.Y(P[i][1] + (P[i + 1][1] - P[i][1])*q)); g -= seg; } c.stroke(); }
    if (ap(3) > 0.6){ h1Cota(S, 0, -0.35, a, -0.35); h1Cota(S, a, -0.35, W, -0.35); h1Cota(S, -0.35, 0, -0.35, cc); h1Cota(S, -0.35, cc, -0.35, H);
      h1Pt(S, W, H, C.ink, 3); L('ES', W, H, H1ANCHO ? 0 : -100, H1ANCHO ? 8 : -4, H1ANCHO ? -14 : -30, {r:3});
      L('La', a/2, -0.35, -50, 0, 14, {seg:[0, -0.35, a, -0.35]}); L('Lb', a + b/2, -0.35, -50, 0, 14, {seg:[a, -0.35, W, -0.35]}); L('Lc', -0.35, cc/2, -100, -8, 0, {seg:[-0.35, 0, -0.35, cc]}); L('Ld', -0.35, cc + d/2, -100, -8, 0, {seg:[-0.35, cc, -0.35, H]}); }
    /* las dos columnas, como flechas (paso 1) */
    h1Flecha(S, 0, 0, a*ap(1), cc*ap(1), C.sec, 3); h1Flecha(S, 0, 0, b*ap(1), d*ap(1), C.rise, 3); h1Pt(S, 0, 0, C.ink, 3);
    if (ap(1) > 0.8){ L('LU', a, cc, 0, 8, -10, {r:4}); L('LV', b, d, -100, -8, -10, {r:4}); }
    if (ap(6) > 0.5) L('AR', W/2, H/2, -50, 0, 0);
    /* lo que se obtiene en cada paso, escrito en la figura */
    if (ap(3) > 0.8) L('K3', H1ANCHO ? W/2 : 1.75, H, -50, 0, -15, {seg:[0, H, W, H]});
    T.fin(); }
  var RT = h1Ritmo(B);
  return {
    world:H1ANCHO ? {x0:-1.45, x1:6.0, y0:-1.0, y1:3.95} : {x0:-1.3, x1:5.0, y0:-1.05, y1:4.35}, aspect:H1ANCHO ? 4.95/7.45 : 5.4/6.3,
    aria:'Animación en seis pasos, sobre los ejes x e y con origen O. Uno: las columnas de la matriz, u igual a (a, c) y v igual a (b, d), dibujadas como dos flechas desde el origen, con a igual a 3, b igual a 1, c igual a 1 y d igual a 2. Dos: el paralelogramo que forman. Tres: un rectángulo de ancho a más b y alto c más d que lo encierra, con sus cotas. Cuatro: entre el rectángulo y el paralelogramo sobran dos rectángulos verdes de área b por c. Cinco: sobran también cuatro triángulos, dos azules de área a por c partido por 2 y dos naranjos de área b por d partido por 2. Seis: al área del rectángulo se le resta lo que sobra y queda a por d menos b por c, que con estos números es 5. Sobre el lado de arriba del rectángulo queda escrita su área, 12, y dentro del paralelogramo, su área, 5; bajo el dibujo, fuera de él, la frase de cada paso y la cuenta numerada.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u=(a,c)\\), primera columna</span><span><i class="sw rise"></i> \\(\\vec v=(b,d)\\), segunda columna</span><span><i class="sw tan"></i> paralelogramo</span><span><i class="sw alt"></i> rectángulos que sobran</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ h1Dibuja(S, v, {paso:N, u:1}, 'idea', DIB, PZ, NOG); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + ' de ' + N + '. ' + FR[k - 1]; },
    readout:function(v){ var k = Math.round(v.paso || 1); return dtPasos(B.slice(0, k)); }
  };
})());

/* Escena 2 (det2-diag): las dos diagonales dibujadas, con letras y con números (a = 3, b = 5, c = 2, d = 4) */
OA.scene('det2-diag', (function(){
  var N = 4, OF = H1ANCHO ? 4.2 : 4.6, OY = 0, DD = H1ANCHO ? 0.45 : 0.56, SP = H1ANCHO ? 1.2 : 1.6;   /* SP: distancia entre entradas (en el teléfono, más separadas, para que las flechas no rocen las letras) */   /* v011: las dos tablas, una al lado de la otra también en el teléfono, con entradas grandes: el dibujo llena el lienzo (R3-17) */
  var PZ = [['TL', '\\text{con letras}', 'con letras', ''], ['TN', '\\text{con números}', 'con números', ''],
    ['ma', 'a', 'a', 'h1n'], ['mb', 'b', 'b', 'h1n'], ['mc', 'c', 'c', 'h1n'], ['md', 'd', 'd', 'h1n'],
    ['n3', '3', '3', 'h1n'], ['n5', '5', '5', 'h1n'], ['n2', '2', '2', 'h1n'], ['n4', '4', '4', 'h1n'],
    ['PA', 'ad', 'ad', 'c-tan'], ['PB', 'bc', 'bc', 'c-alt'], ['QA', '3\\cdot 4=12', '3·4 = 12', 'c-tan'], ['QB', '5\\cdot 2=10', '5·2 = 10', 'c-alt'],
    ['SA', 'ad-bc', 'ad − bc', 'pt'], ['SB', '12-10=2', '12 − 10 = 2', 'pt']];
  var NOG = {TL:1, TN:1, SA:1, SB:1};
  var FR = ['Un determinante de dos filas y dos columnas, dos veces: en la tabla «con letras» y en la tabla «con números».', 'Diagonal principal (burdeo): de arriba a la izquierda a abajo a la derecha. Se multiplica.', 'La otra diagonal (verde): de arriba a la derecha a abajo a la izquierda. Se multiplica.', 'Se resta: el producto de la diagonal principal menos el de la otra. Es el determinante.'];
  var B = [h1Bloque(['Datos y fórmula'], [['a=3,\\ \\ b=5', 'primera fila'], ['c=2,\\ \\ d=4', 'segunda fila'], ['\\begin{vmatrix}a&b\\\\c&d\\end{vmatrix}=ad-bc', 'la fórmula']]),
    h1Bloque(['Diagonal principal'], [['ad=3\\cdot 4', 'se reemplaza §a=3§ y §d=4§'], ['=12', 'se multiplica']]),
    h1Bloque(['La otra diagonal'], [['bc=5\\cdot 2', 'se reemplaza §b=5§ y §c=2§'], ['=10', 'se multiplica']]),
    h1Bloque(['Se resta'], [['ad-bc=12-10', 'se reemplazan los productos'], ['=2', 'se resta'], ['\\begin{vmatrix}3&5\\\\2&4\\end{vmatrix}=2', 'el determinante']])];
  function cx(t, j){ return t*OF + 1.0 + SP*j; } function cy(i, t){ return 1.9 - SP*i - (t || 0)*OY; }
  function DIB(S, v, clave){
    var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, T = h1Etq(S, PZ, clave, NOG), L = T.L, g, m;
    function ap(n){ return k > n ? 1 : (k === n ? u : 0); }
    /* flecha de una diagonal, corrida DD hacia un costado para no pasar sobre las letras */
    function diag(t, x0, y0, x1, y1, col, gg){ if (gg <= 0) return; var dx = x1 - x0, dy = y1 - y0, l = Math.hypot(dx, dy), nx = dy/l*DD*(dx > 0 ? 1 : -1), ny = -dx/l*DD*(dx > 0 ? 1 : -1), ex = x0 + dx*gg, ey = y0 + dy*gg;
      h1Flecha(S, x0 + nx, y0 + ny, ex + nx, ey + ny, col, 3); }
    /* las dos tablas, con sus barras (paso 1) */
    g = ap(1);
    [0, 1].forEach(function(t){ var xl = t*OF + 0.3, xr = t*OF + 1.7 + SP, ym = 1.9 - SP/2 - t*OY, hb = 0.4 + SP/2; h1Seg(S, xl, ym + hb*g, xl, ym - hb*g, C.ink, 1.6); h1Seg(S, xr, ym + hb*g, xr, ym - hb*g, C.ink, 1.6); });
    if (ap(1) > 0.4){ L('TL', 1.0 + SP/2, 2.75, -50); L('TN', OF + 1.0 + SP/2, 2.75 - OY, -50);
      [['ma', 0, 0, 0], ['mb', 0, 0, 1], ['mc', 0, 1, 0], ['md', 0, 1, 1], ['n3', 1, 0, 0], ['n5', 1, 0, 1], ['n2', 1, 1, 0], ['n4', 1, 1, 1]].forEach(function(e){ L(e[0], cx(e[1], e[3]), cy(e[2], e[1]), -50, 0, 0, {fijo:true}); }); }
    /* diagonal principal (paso 2) y la otra diagonal (paso 3): la flecha recorre la diagonal y deja su producto escrito */
    var Q = DD/Math.SQRT2;   /* corrimiento de cada flecha: la principal hacia abajo a la izquierda, la otra hacia abajo a la derecha */
    m = ap(2); [0, 1].forEach(function(t){ diag(t, cx(t, 0) - 0.1, cy(0, t) + 0.1, cx(t, 1) + 0.1, cy(1, t) - 0.1, C.tan, m); }); if (m > 0.6){ L('PA', cx(0, 1) + 0.1 - Q, cy(1, 0) - 0.1 - Q, 0, 6, 10, {r:3}); L('QA', cx(1, 1) + 0.1 - Q, cy(1, 1) - 0.1 - Q, 0, 6, 10, {r:3}); }
    m = ap(3); [0, 1].forEach(function(t){ diag(t, cx(t, 1) + 0.1, cy(0, t) + 0.1, cx(t, 0) - 0.1, cy(1, t) - 0.1, C.alt, m); }); if (m > 0.6){ L('PB', cx(0, 0) - 0.1 + Q, cy(1, 0) - 0.1 - Q, -100, -6, 10, {r:3}); L('QB', cx(1, 0) - 0.1 + Q, cy(1, 1) - 0.1 - Q, -100, -6, 10, {r:3}); }
    /* la resta (paso 4) */
    if (ap(4) > 0.4){ L('SA', 1.0 + SP/2, H1ANCHO ? -0.6 : -1.0, -50); L('SB', OF + 1.0 + SP/2, (H1ANCHO ? -0.6 : -1.0) - OY, -50); }
    T.fin(); }
  var RT = h1Ritmo(B);
  return {
    world:H1ANCHO ? {x0:-0.45, x1:7.65, y0:-0.95, y1:3.15} : {x0:-0.35, x1:8.65, y0:-1.45, y1:3.15}, aspect:H1ANCHO ? 4.1/8.1 : 4.6/9.0,
    aria:'Animación en cuatro pasos. Uno: dos determinantes de dos filas y dos columnas, uno con las letras a, b, c, d y otro con los números 3, 5, 2, 4. Dos: una flecha burdeo recorre la diagonal principal, de a hasta d; junto a ella queda su producto, a por d; con números, 3 por 4 igual a 12. Tres: una flecha verde recorre la otra diagonal, de b hasta c; junto a ella queda su producto, b por c; con números, 5 por 2 igual a 10. Cuatro: se resta, a por d menos b por c; con números, 12 menos 10 igual a 2. Bajo el dibujo, fuera de él, la frase de cada paso y la cuenta numerada.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw tan"></i> diagonal principal: \\(a\\cdot d\\)</span><span><i class="sw alt"></i> otra diagonal: \\(b\\cdot c\\)</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ h1Dibuja(S, v, {paso:N, u:1}, 'diag', DIB, PZ, NOG); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + ' de ' + N + '. ' + FR[k - 1]; },
    readout:function(v){ var k = Math.round(v.paso || 1); return dtPasos(B.slice(0, k)); }
  };
})());

/* Escenas 3 y 4 (det2-area y det2-obtuso), v011: base, altura y ángulo del paralelogramo; cada caso en su propia animación (θ agudo y θ obtuso), para que cada dibujo ocupe su lienzo entero (R3-17). Cotas con punta de flecha y líneas de referencia hasta sus extremos (H4). La figura la dibuja h1AreaFig */
var H1U = [3, 1], H1LU = Math.sqrt(10);
/* una figura: origen (0, 0), u = (3, 1), segunda flecha (vx, vy); pa = cuánto ha aparecido cada parte: f flechas y ángulo, b base, h altura, tr triángulo y su cateto, p paralelogramo */
function h1AreaFig(S, L, pre, vx, vy, pa){
  var C = S.C, c = S.ctx, G = C.muted || '#6b6b6b', ux = H1U[0], uy = H1U[1], LU = H1LU, ag = pre === 'a';
  var kk = (ux*vx + uy*vy)/10, px = kk*ux, py = kk*uy, au = Math.atan2(uy, ux), av = Math.atan2(vy, vx), nx = uy/LU, ny = -ux/LU, d1, e1x, e1y, e2x, e2y, s = 0.2, mid, hh = Math.hypot(vx - px, vy - py), sg = kk < 0 ? -1 : 1, rr = S.X(1) - S.X(0);
  var OB = ag ? (H1ANCHO ? 1.15 : 1.35) : 0.65, OC = ag ? 0.5 : 0.65, EX = 0.14;   /* separación de la cota de la base (OB) y de la del cateto (OC), y cuánto pasan las líneas de referencia más allá de la cota (EX) */
  /* paso del paralelogramo (se dibuja debajo) */
  if (pa.p > 0){ h1Rel(S, [[0, 0], [ux, uy], [ux + vx, uy + vy], [vx, vy]], C.tan, 0.2*pa.p); h1Seg(S, ux, uy, ux + vx*pa.p, uy + vy*pa.p, C.tan, 1.6, [5, 3]); h1Seg(S, vx, vy, vx + ux*pa.p, vy + uy*pa.p, C.tan, 1.6, [5, 3]); }
  if (pa.tr > 0) h1Rel(S, [[0, 0], [px, py], [vx, vy]], C.rise, 0.3*pa.tr);
  /* prolongación de la base, cuando la altura cae fuera */
  if (kk < 0 && pa.h > 0){ d1 = Math.min(1, pa.h*2.5)*1.3; h1Seg(S, 0, 0, px*d1, py*d1, G, 1, [3, 3]); }
  /* altura: de la punta de v a la recta de la base, con la marca del ángulo recto */
  if (pa.h > 0){ h1Seg(S, vx, vy, vx + (px - vx)*pa.h, vy + (py - vy)*pa.h, C.tan, 2.2, [5, 3]);
    if (pa.h > 0.9){ d1 = Math.hypot(px, py); e1x = -px/d1; e1y = -py/d1;   /* v011: la marca del ángulo recto, hacia el origen (dentro del triángulo) */ e2x = (vx - px)/hh; e2y = (vy - py)/hh; c.strokeStyle = C.tan; c.lineWidth = 1.2; c.setLineDash([]); c.beginPath(); c.moveTo(S.X(px + e1x*s), S.Y(py + e1y*s)); c.lineTo(S.X(px + (e1x + e2x)*s), S.Y(py + (e1y + e2y)*s)); c.lineTo(S.X(px + e2x*s), S.Y(py + e2y*s)); c.stroke();
      L(pre + 'H', (vx + px)/2, (vy + py)/2, -50, 0, 0, {seg:[vx, vy, px, py]}); } }
  /* base: cota paralela a u, con líneas de referencia desde O y desde la punta de u hasta sus extremos */
  if (pa.b > 0){ if (ag || H1ANCHO) h1Seg(S, 0, 0, (OB + EX)*nx*pa.b, (OB + EX)*ny*pa.b, G, 0.8);   /* en el teléfono, con θ obtuso, las dos cotas empiezan junto a O, sin línea desde O: deja sitio a la letra O */ h1Seg(S, ux, uy, ux + (OB + EX)*nx*pa.b, uy + (OB + EX)*ny*pa.b, G, 0.8);
    if (pa.b > 0.5) h1Cota(S, OB*nx, OB*ny, OB*nx + ux*Math.min(1, (pa.b - 0.5)*2), OB*ny + uy*Math.min(1, (pa.b - 0.5)*2));
    if (ag){ h1Cota(S, 0, -1.75, ux*pa.b, -1.75, C.sec); if (pa.b > 0.98) h1Cota(S, ux + 0.75, 0, ux + 0.75, uy, C.sec);   /* los catetos 3 y 1 de Pitágoras */
      h1Seg(S, 0, 0, 0, -1.75, G, 0.7, [1, 3]); h1Seg(S, ux, 0, ux, -1.75, G, 0.7, [1, 3]); h1Seg(S, ux, 0, ux + 0.75, 0, G, 0.7, [1, 3]); h1Seg(S, ux, uy, ux + 0.75, uy, G, 0.7, [1, 3]);
      if (pa.b > 0.6){ L('a3', ux/2, -1.75, -50, 0, 14, {seg:[0, -1.75, ux, -1.75]}); L('a1', ux + 0.75, uy/2, 0, 8, 0, {seg:[ux + 0.75, 0, ux + 0.75, uy]}); } }
    if (pa.b > 0.9) L(pre + 'B', OB*nx + ux*0.62, OB*ny + uy*0.62, -50, 8, 12, {seg:[OB*nx, OB*ny, OB*nx + ux, OB*ny + uy]}); }
  /* el otro cateto, del origen al pie de la altura, con su cota naranja: con θ agudo, sobre la base (|v| cos θ); con θ obtuso, sobre la prolongación (|v| cos(180° − θ)) */
  if (pa.tr > 0){ h1Seg(S, px, py, px + (OC + EX)*nx*pa.tr, py + (OC + EX)*ny*pa.tr, G, 0.8); 
    if (pa.tr > 0.5) h1Cota(S, OC*nx, OC*ny, OC*nx + px*Math.min(1, (pa.tr - 0.5)*2), OC*ny + py*Math.min(1, (pa.tr - 0.5)*2), C.rise);
    if (pa.tr > 0.9 && ag && !H1ANCHO) L('aC', (OC + 0.45)*nx + px/2, (OC + 0.45)*ny + py/2, -50, -4, 0, {fijo:true}); else if (pa.tr > 0.9) L(pre + 'C', OC*nx + px/2, OC*ny + py/2, -50, 0, 14, {seg:[OC*nx, OC*ny, OC*nx + px, OC*ny + py]}); }
  /* las dos flechas y el ángulo entre ellas */
  if (pa.f > 0){ h1Flecha(S, 0, 0, ux*pa.f, uy*pa.f, C.sec, 3); h1Flecha(S, 0, 0, vx*pa.f, vy*pa.f, C.rise, 3); h1Pt(S, 0, 0, C.ink, 3);
    if (pa.f > 0.6){ if (ag) L('aO', 0, 0, -50, -14, 12, {r:3}); else if (H1ANCHO) L('bO', 0, 0, -50, -9, 19, {r:3}); else L('bO', 0, 0, -50, 15, 18, {r:3, fijo:true});   /* v011: con θ obtuso, O abajo a la izquierda del punto, lejos de la prolongación (R3-4) */
    L(pre + 'U', ux, uy, ag ? 0 : (H1ANCHO ? -50 : -100), ag ? 8 : (H1ANCHO ? 0 : 4), ag ? -6 : -14, {r:4}); L(pre + 'V', vx, vy, ag ? 0 : (H1ANCHO ? -50 : 0), ag ? 8 : (H1ANCHO ? 0 : -4), ag ? -8 : -14, {r:4});
      S.arc(0, 0, 26, au, av, {color:C.ink, width:1.3}); mid = (au + av)/2; L(pre + 'T', 0, 0, -50, 46*Math.cos(mid), -46*Math.sin(mid), {r:38}); } }
  if (pa.tr > 0.5) L(pre + 'L', vx/2, vy/2, -50, 0, 0, {seg:[0, 0, vx, vy]});
  /* ángulo del triángulo cuando θ es obtuso: 180° − θ, con su propio arco */
  if (kk < 0 && pa.tr > 0.5){ S.arc(0, 0, H1ANCHO ? 36 : 52, av, au + Math.PI, {color:C.rise, width:1.3}); mid = (av + au + Math.PI)/2; if (H1ANCHO) L('bS', 36/rr*Math.cos(mid), 36/rr*Math.sin(mid), -100, -6, 6); else L('bS', 80/rr*Math.cos(mid), 80/rr*Math.sin(mid), -50, -3, 0, {fijo:true}); }   /* v011: en el teléfono, dentro del triángulo, junto a su arco */
}
var H1RAIZ = [['=\\sqrt{5}\\cdot\\dfrac{1}{\\sqrt{2}}', 'valor del seno (sin demostrar)'], ['=\\dfrac{\\sqrt{5}}{\\sqrt{2}}', 'se multiplica: §\\sqrt{5}\\cdot 1=\\sqrt{5}§'], ['=\\sqrt{\\dfrac{5}{2}}', 'cociente de raíces'], ['=\\sqrt{2{,}5}', 'se divide: §5:2=2{,}5§']];
var H1AREA = [['=\\sqrt{10}\\cdot\\sqrt{2{,}5}', 'se reemplazan los largos'], ['=\\sqrt{10\\cdot 2{,}5}', 'producto de raíces'], ['=\\sqrt{25}', 'se multiplica'], ['=5', 'porque §5\\cdot 5=25§']];
function h1AreaEsc(cfg){
  var N = cfg.N, PZ = cfg.PZ, NOG = cfg.NOG, B = cfg.B, RT = h1Ritmo(B);
  function DIB(S, v, clave){ var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, T = h1Etq(S, PZ, clave, NOG);
    function ap(n){ return k > n ? 1 : (k === n ? u : 0); }
    cfg.dib(S, T.L, ap); T.fin(); }
  return {
    world:H1ANCHO ? cfg.wa : cfg.wt, aspect:H1ANCHO ? (cfg.wa.y1 - cfg.wa.y0)/(cfg.wa.x1 - cfg.wa.x0) : (cfg.wt.y1 - cfg.wt.y0)/(cfg.wt.x1 - cfg.wt.x0),
    aria:cfg.aria, labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:cfg.legend,
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ if (cfg.htex) h1Tex(S, PZ, cfg.htex[0], Math.round(v.paso || 1) >= cfg.htex[1] ? cfg.htex[2] : 'h', 'c-tan'); h1Dibuja(S, v, {paso:N, u:1}, cfg.clave, DIB, PZ, NOG); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + ' de ' + N + '. ' + cfg.FR[k - 1]; },
    readout:function(v){ var k = Math.round(v.paso || 1); return dtPasos(B.slice(0, k)); }
  }; }
OA.scene('det2-area', h1AreaEsc({N:5, clave:'area',
  PZ:[['aO', 'O', 'O', ''], ['aH', 'h', 'h', 'c-tan'], ['aU', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['aV', '\\vec v=(1,2)', 'v = (1, 2)', 'diff'], ['aT', '\\theta', 'θ', ''], ['aB', '\\text{base }|\\vec u|', 'base |u|', ''], ['aL', '|\\vec v|', '|v|', 'diff'],
    ['a3', '3', '3', 'c-sec'], ['a1', '1', '1', 'c-sec'], ['aC', '|\\vec v|\\cos\\theta', '|v| cos θ', 'diff'], ['aA', '\\text{Área}=|\\vec u|\\cdot h', 'Área = |u|·h', 'c-tan']],
  NOG:{aA:1},
  FR:['Las dos flechas y el ángulo que forman. Aquí el ángulo es agudo (menor que \\(90^\\circ\\)).', 'La base es la flecha azul. Avanza \\(3\\) y sube \\(1\\): su largo sale con el teorema de Pitágoras.', 'La altura baja desde la punta de la flecha naranja hasta la base, en ángulo recto.', 'El triángulo naranjo es rectángulo: la altura es el cateto opuesto al ángulo; el otro cateto está sobre la base.', 'El área del paralelogramo es base por altura.'],
  B:[h1Bloque(['Dos flechas y su ángulo'], [['\\vec u=(3,1)', 'la primera columna'], ['\\vec v=(1,2)', 'la segunda columna'], ['\\theta=45^\\circ', 'sale de §\\cos\\theta=\\tfrac{1}{\\sqrt{2}}§ (abajo)']]),
    h1Bloque(['La base: la flecha azul'], [['|\\vec u|^{2}=3^{2}+1^{2}', 'Pitágoras'], ['=9+1^{2}', '§3\\cdot 3=9§'], ['=9+1', '§1\\cdot 1=1§'], ['=10', 'se suma'], ['|\\vec u|=\\sqrt{10}', 'raíz cuadrada']]),
    h1Bloque(['La altura, en ángulo recto'], [['h', 'de la punta de §\\vec v§ a la base']]),
    h1Bloque(['Triángulo rectángulo'], [['\\operatorname{sen}\\theta=\\dfrac{h}{|\\vec v|}', 'opuesto partido por hipotenusa'], ['|\\vec v|\\operatorname{sen}\\theta=\\dfrac{h}{|\\vec v|}\\cdot|\\vec v|', 'se multiplica por §|\\vec v|§'], ['|\\vec v|\\operatorname{sen}\\theta=h', 'se simplifica §|\\vec v|§'],
      ['|\\vec v|^{2}=1^{2}+2^{2}', 'Pitágoras: avanza §1§, sube §2§'], ['=1+2^{2}', '§1\\cdot 1=1§'], ['=1+4', '§2\\cdot 2=4§'], ['=5', 'se suma'], ['|\\vec v|=\\sqrt{5}', 'raíz cuadrada'], ['h=\\sqrt{5}\\cdot\\operatorname{sen}45^\\circ', 'se reemplaza §|\\vec v|§ y §\\theta§']].concat(H1RAIZ)),
    h1Bloque(['Área: base por altura'], [['\\text{Área}=|\\vec u|\\cdot h', 'base por altura'], ['=|\\vec u|\\,|\\vec v|\\operatorname{sen}\\theta', 'se reemplaza §h§']].concat(H1AREA))],
  wa:{x0:-1.05, x1:5.25, y0:-2.35, y1:3.3}, wt:{x0:-1.05, x1:5.25, y0:-2.4, y1:3.3},
  htex:['aH', 4, 'h=|\\vec v|\\operatorname{sen}\\theta'],   /* v011: desde el paso 4, el rótulo de la altura es su fórmula (un solo rótulo, junto a la altura) */
  dib:function(S, L, ap){ h1AreaFig(S, L, 'a', 1, 2, {f:ap(1), b:ap(2), h:ap(3), tr:ap(4), p:ap(5)});
 if (ap(5) > 0.5) L('aA', H1ANCHO ? 2.55 : 2.4, H1ANCHO ? 2.0 : 1.88, -50, 0, 0, {fijo:true}); },   /* v011: el área, dentro del paralelogramo */
  aria:'Animación en cinco pasos, con ángulo agudo. Las flechas u igual a (3, 1) y v igual a (1, 2) salen del origen O y forman el ángulo theta, de 45 grados. La base es el largo de u: una cota con punta de flecha en cada extremo, con líneas grises desde O y desde la punta de u; y los catetos 3 y 1 de u, marcados con cotas azules para Pitágoras. La altura h baja desde la punta de v hasta la base, en ángulo recto. El triángulo rectángulo de hipotenusa el largo de v tiene a h como cateto opuesto a theta, por eso h es el largo de v por el seno de theta; el otro cateto, sobre la base, lleva una cota naranja y mide el largo de v por el coseno de theta. El área del paralelogramo, base por altura, queda escrita dentro. Bajo el dibujo, fuera de él, la frase de cada paso y la cuenta numerada.',
  legend:'<span><i class="sw sec"></i> \\(\\vec u\\): la base mide \\(|\\vec u|\\)</span><span><i class="sw rise"></i> \\(\\vec v\\): hipotenusa \\(|\\vec v|\\)</span><span><i class="sw tan"></i> altura \\(h\\) y paralelogramo</span>'}));
OA.scene('det2-obtuso', h1AreaEsc({N:3, clave:'obtuso',
  PZ:[['bO', 'O', 'O', ''], ['bH', 'h', 'h', 'c-tan'], ['bU', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['bV', '\\vec v=(-2,1)', 'v = (−2, 1)', 'diff'], ['bT', '\\theta', 'θ', ''], ['bB', '\\text{base }|\\vec u|', 'base |u|', ''], ['bL', '|\\vec v|', '|v|', 'diff'], ['bS', H1ANCHO ? '180^\\circ-\\theta' : '\\begin{array}{c}180^\\circ\\\\-\\theta\\end{array}', '180° − θ', ''],
    ['bC', '|\\vec v|\\cos(180^\\circ-\\theta)', '|v| cos(180° − θ)', 'diff'], ['bA', '\\text{Área}=|\\vec u|\\cdot h', 'Área = |u|·h', 'c-tan'], ['bF', 'h=|\\vec v|\\operatorname{sen}(180^\\circ-\\theta)', 'h = |v| sen(180° − θ)', 'c-tan']],
  NOG:{bA:1, bF:1},   /* bF: en el teléfono, la fórmula de la altura va escrita aparte, abajo a la derecha (en pantalla ancha va en el rótulo de la altura) */
  FR:['Otro caso: ahora el ángulo es obtuso (mayor que \\(90^\\circ\\)). La base es la misma flecha azul.', 'La altura cae sobre la prolongación de la base. El triángulo queda al otro lado; su ángulo y \\(\\theta\\) forman media vuelta, así que mide \\(180^\\circ-\\theta\\).', 'El seno de los dos ángulos es el mismo: la fórmula del área no cambia.'],
  B:[h1Bloque(['Otro caso: ángulo obtuso'], [['\\vec u=(3,1)', 'la misma base'], ['|\\vec u|=\\sqrt{10}', 'como en el caso agudo'], ['\\vec v=(-2,1)', 'otra segunda columna'], ['|\\vec v|^{2}=(-2)^{2}+1^{2}', 'Pitágoras'], ['=4+1^{2}', '§(-2)\\cdot(-2)=4§'], ['=4+1', '§1\\cdot 1=1§'], ['=5', 'se suma'], ['|\\vec v|=\\sqrt{5}', 'raíz cuadrada'], ['\\theta=135^\\circ', 'sale de §\\cos\\theta=-\\tfrac{1}{\\sqrt{2}}§ (abajo)']]),
    h1Bloque(['La altura cae afuera'], [['\\text{ángulo}=180^\\circ-\\theta', 'con §\\theta§ forma media vuelta'], ['=180^\\circ-135^\\circ', 'se reemplaza'], ['=45^\\circ', 'se resta'], ['h=|\\vec v|\\operatorname{sen}(180^\\circ-\\theta)', 'cateto opuesto']]),
    h1Bloque(['Los dos senos son iguales'], [['\\operatorname{sen}(180^\\circ-\\theta)=\\operatorname{sen}\\theta', 'se usa sin demostrar'], ['h=|\\vec v|\\operatorname{sen}\\theta', 'se reemplaza'], ['h=\\sqrt{5}\\cdot\\operatorname{sen}135^\\circ', 'se reemplaza §|\\vec v|§ y §\\theta§'], ['=\\sqrt{5}\\cdot\\operatorname{sen}45^\\circ', '§\\operatorname{sen}(180^\\circ-\\theta)=\\operatorname{sen}\\theta§']].concat(H1RAIZ, [['\\text{Área}=|\\vec u|\\cdot h', 'base por altura']], H1AREA, [['\\text{Área}=|\\vec u|\\,|\\vec v|\\operatorname{sen}\\theta', 'la misma fórmula']]))],
  wa:{x0:-3.65, x1:3.6, y0:-1.85, y1:2.6}, wt:{x0:-2.25, x1:3.3, y0:-2.15, y1:2.7},
  htex:H1ANCHO && ['bH', 3, '\\begin{array}{l}h=|\\vec v|\\cdot{}\\\\ \\ \\operatorname{sen}(180^\\circ-\\theta)\\end{array}'],
  dib:function(S, L, ap){ h1AreaFig(S, L, 'b', -2, 1, {f:ap(1), b:ap(1), h:ap(2), tr:ap(2), p:ap(3)});
    if (ap(3) > 0.5 && !H1ANCHO) L('bF', 2.05, -1.75, -50, 0, 0, {fijo:true}); if (ap(3) > 0.5) L('bA', H1ANCHO ? 1.35 : 1.25, H1ANCHO ? 1.1 : 1.02, -50, 0, 0, {fijo:true}); },
  aria:'Animación en tres pasos, con ángulo obtuso. Las flechas u igual a (3, 1) y v igual a (menos 2, 1) salen del origen O y forman el ángulo theta, de 135 grados; la cota de la base, con líneas grises hasta sus extremos, mide el largo de u. La altura h cae sobre la prolongación de la base, una línea gris punteada, y el triángulo rectángulo queda al otro lado del origen, con ángulo 180 grados menos theta; una cota naranja mide su cateto sobre la prolongación, el largo de v por el coseno de 180 grados menos theta. Como el seno de 180 grados menos theta es igual al seno de theta, la fórmula del área es la misma; el área, base por altura, queda escrita dentro del paralelogramo. Bajo el dibujo, fuera de él, la frase de cada paso y la cuenta numerada.',
  legend:'<span><i class="sw sec"></i> \\(\\vec u\\): la base mide \\(|\\vec u|\\)</span><span><i class="sw rise"></i> \\(\\vec v\\): hipotenusa \\(|\\vec v|\\)</span><span><i class="sw tan"></i> altura \\(h\\) y paralelogramo</span>'}));

/* Escena 5 (det2-casos): los casos especiales de la altura: θ = 90°, θ = 0°, θ = 180° y flecha nula */
OA.scene('det2-casos', (function(){
  var N = 4, ux = 3, uy = 1, LU = Math.sqrt(10);
  var O = H1ANCHO ? [[3.4, 0], [10.0, 1.3], [3.7, -3.4], [11.6, -3.2]] : [[1.5, 0], [1.6, -3.8], [3.7, -7.2], [0.9, -11.0]];   /* origen de cada figura: rejilla de 2 por 2 (pantalla ancha) o una bajo la otra (teléfono) */
  var TY = [4.65, 2.75, 1.75, 1.75], TX = H1ANCHO ? [-0.05, 8.6, -0.05, 8.6] : [-0.25, -0.25, -0.25, -0.25];
  var PZ = [['T1', '\\text{Caso }\\theta=90^\\circ', 'Caso θ = 90°', ''], ['T2', '\\text{Caso }\\theta=0^\\circ', 'Caso θ = 0°', ''], ['T3', '\\text{Caso }\\theta=180^\\circ', 'Caso θ = 180°', ''], ['T4', '\\text{Caso }\\vec v=(0,0)', 'Caso v = (0, 0)', ''],
    ['O1', 'O', 'O', ''], ['O2', 'O', 'O', ''], ['O3', 'O', 'O', ''], ['O4', 'O', 'O', ''],
    ['U1', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['U2', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['U3', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['U4', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'],
    ['V1', '\\vec v=(-1,3)', 'v = (−1, 3)', 'diff'], ['V2', '\\vec v=(6,2)', 'v = (6, 2)', 'diff'], ['V3', '\\vec v=(-3,-1)', 'v = (−3, −1)', 'diff'], ['V4', '\\vec v=(0,0)', 'v = (0, 0)', 'diff'],
    ['A1', '\\theta=90^\\circ', 'θ = 90°', ''], ['A2', '\\theta=0^\\circ', 'θ = 0°', ''], ['A3', '\\theta=180^\\circ', 'θ = 180°', ''],
    ['B1', '\\text{base }|\\vec u|', 'base |u|', ''],
    ['H1', 'h=|\\vec v|', 'h = |v|', 'c-tan'], ['H2', 'h=0', 'h = 0', 'c-tan'], ['H3', 'h=0', 'h = 0', 'c-tan'],
    ['E1', '\\text{Área}=10', 'Área = 10', 'c-tan'], ['E2', '\\text{Área}=0', 'Área = 0', 'c-tan'], ['E3', '\\text{Área}=0', 'Área = 0', 'c-tan'], ['E4', '\\text{Área}=0\\text{: sin ángulo y sin altura}', 'Área = 0: sin ángulo y sin altura', 'c-tan']];
  var NOG = {T1:1, T2:1, T3:1, T4:1, E2:1, E3:1, E4:1};
  var FR = ['Ángulo recto: la altura es la flecha naranja entera; el paralelogramo es un cuadrado.', 'Mismo lado (\\(\\theta=0^\\circ\\)): la punta naranja está sobre la recta de la base; sin altura y sin área.', 'Lados contrarios (\\(\\theta=180^\\circ\\)): otra vez sin altura y sin área.', 'Flecha nula: la flecha naranja es un punto; no hay ángulo ni área.'];
  var B = [h1Bloque(['Ángulo recto'], [['\\vec u\\cdot\\vec v=3\\cdot(-1)+1\\cdot 3', 'producto punto'], ['=-3+1\\cdot 3', '§3\\cdot(-1)=-3§'], ['=-3+3', '§1\\cdot 3=3§'], ['=0', 'se suma'], ['|\\vec v|=\\sqrt{10}', 'calculado arriba, en la hoja'],
      ['\\cos\\theta=\\dfrac{\\vec u\\cdot\\vec v}{|\\vec u||\\vec v|}', 'despejado arriba, en la hoja'], ['=\\dfrac{0}{\\sqrt{10}\\cdot\\sqrt{10}}', 'se reemplaza'], ['=0', '§0§ dividido por un número §\\ne 0§'], ['\\theta=90^\\circ', 'el ángulo con coseno §0§'],
      ['h=|\\vec v|', 'la altura es la flecha entera'], ['=\\sqrt{10}', 'se reemplaza'], ['\\text{Área}=|\\vec u|\\cdot h', 'base por altura'], ['=\\sqrt{10}\\cdot\\sqrt{10}', 'se reemplaza'], ['=10', '§\\sqrt{10}§ por sí misma'],
      ['ad-bc=3\\cdot 3-(-1)\\cdot 1', 'se reemplaza'], ['=9-(-1)\\cdot 1', '§3\\cdot 3=9§'], ['=9-(-1)', '§(-1)\\cdot 1=-1§'], ['=9+1', 'restar un negativo'], ['=10', 'se suma'], ['|10|=10', 'es el área ✓']]),
    h1Bloque(['Mismo lado'], [['\\vec v=(6,2)', 'la segunda columna'], ['=(2\\cdot 3,\\ 2\\cdot 1)', 'porque §2\\cdot 3=6§ y §2\\cdot 1=2§'], ['=2\\,\\vec u', 'cada coordenada de §\\vec u§ por §2§'], ['|\\vec v|=\\sqrt{40}', 'calculado arriba, en la hoja'], ['\\theta=0^\\circ', 'arriba: §\\cos\\theta=1§'],
      ['h=|\\vec v|\\operatorname{sen}0^\\circ', 'fórmula de la altura'], ['=\\sqrt{40}\\cdot\\operatorname{sen}0^\\circ', 'se reemplaza §|\\vec v|§'], ['=\\sqrt{40}\\cdot 0', '§\\operatorname{sen}0^\\circ=0§ (sin demostrar)'], ['=0', 'por cero da cero'],
      ['\\text{Área}=|\\vec u|\\cdot h', 'base por altura'], ['=\\sqrt{10}\\cdot 0', 'se reemplaza'], ['=0', 'por cero da cero'], ['ad-bc=3\\cdot 2-6\\cdot 1', 'se reemplaza'], ['=6-6\\cdot 1', '§3\\cdot 2=6§'], ['=6-6', '§6\\cdot 1=6§'], ['=0', 'se resta'], ['|0|=0', 'es el área ✓']]),
    h1Bloque(['Lados contrarios'], [['\\vec v=(-3,-1)', 'la segunda columna'], ['=((-1)\\cdot 3,\\ (-1)\\cdot 1)', 'porque §(-1)\\cdot 3=-3§, y así'], ['=(-1)\\cdot\\vec u', 'cada coordenada por §-1§'], ['|\\vec v|=\\sqrt{10}', 'calculado arriba, en la hoja'], ['\\theta=180^\\circ', 'arriba: §\\cos\\theta=-1§'],
      ['h=|\\vec v|\\operatorname{sen}180^\\circ', 'fórmula de la altura'], ['=\\sqrt{10}\\cdot\\operatorname{sen}180^\\circ', 'se reemplaza §|\\vec v|§'], ['=\\sqrt{10}\\cdot 0', '§\\operatorname{sen}180^\\circ=0§ (sin demostrar)'], ['=0', 'por cero da cero'],
      ['\\text{Área}=|\\vec u|\\cdot h', 'base por altura'], ['=\\sqrt{10}\\cdot 0', 'se reemplaza'], ['=0', 'por cero da cero'], ['ad-bc=3\\cdot(-1)-(-3)\\cdot 1', 'se reemplaza'], ['=-3-(-3)\\cdot 1', '§3\\cdot(-1)=-3§'], ['=-3-(-3)', '§(-3)\\cdot 1=-3§'], ['=-3+3', 'restar un negativo'], ['=0', 'se suma'], ['|0|=0', 'es el área ✓']]),
    h1Bloque(['Flecha nula'], [['\\vec v=(0,0)', 'un punto'], ['\\text{Área}=0', 'no hay paralelogramo'], ['ad-bc=3\\cdot 0-0\\cdot 1', 'se reemplaza'], ['=0-0\\cdot 1', '§3\\cdot 0=0§'], ['=0-0', '§0\\cdot 1=0§'], ['=0', 'se resta'], ['|0|=0', 'es el área ✓'], ['\\text{Área}=|ad-bc|', 'en los cuatro casos']])];
  function DIB(S, v, clave){
    var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, T = h1Etq(S, PZ, clave, NOG), L = T.L, G = C.muted || '#6b6b6b', au = Math.atan2(uy, ux), nx = uy/LU, ny = -ux/LU, e1x = ux/LU, e1y = uy/LU, g, f, ox, oy, s = 0.32;
    function ap(n){ return k > n ? 1 : (k === n ? u : 0); }
    function recta(p, q){ h1Seg(S, ox + p*ux, oy + p*uy, ox + q*ux, oy + q*uy, G, 1, [3, 3]); }
    /* caso 1: θ = 90°; la altura es la flecha naranja entera */
    g = ap(1); ox = O[0][0]; oy = O[0][1];
    if (g > 0){ f = Math.min(1, g*1.6);
      h1Rel(S, [[ox, oy], [ox + 3, oy + 1], [ox + 2, oy + 4], [ox - 1, oy + 3]], C.tan, 0.2*g); h1Seg(S, ox + 3, oy + 1, ox + 3 - g, oy + 1 + 3*g, C.tan, 1.6, [5, 3]); h1Seg(S, ox - 1, oy + 3, ox - 1 + 3*g, oy + 3 + g, C.tan, 1.6, [5, 3]);
      h1Seg(S, ox, oy, ox + 0.5*nx*f, oy + 0.5*ny*f, G, 0.8); h1Seg(S, ox + ux, oy + uy, ox + ux + 0.5*nx*f, oy + uy + 0.5*ny*f, G, 0.8); if (f > 0.5) h1Cota(S, ox + 0.38*nx, oy + 0.38*ny, ox + 0.38*nx + ux*Math.min(1, (f - 0.5)*2), oy + 0.38*ny + uy*Math.min(1, (f - 0.5)*2));   /* v011: líneas de referencia hasta los extremos de la cota */
      h1Flecha(S, ox, oy, ox + ux*f, oy + uy*f, C.sec, 3); h1Flecha(S, ox, oy, ox - f, oy + 3*f, C.rise, 3); h1Pt(S, ox, oy, C.ink, 3);
      if (g > 0.6){ c.strokeStyle = C.ink; c.lineWidth = 1.2; c.beginPath(); c.moveTo(S.X(ox + e1x*s), S.Y(oy + e1y*s)); c.lineTo(S.X(ox + (e1x - e1y)*s), S.Y(oy + (e1y + e1x)*s)); c.lineTo(S.X(ox - e1y*s), S.Y(oy + e1x*s)); c.stroke();
        L('T1', ox + TX[0] - O[0][0], oy + TY[0], 0); L('O1', ox, oy, -100, -6, 12, {r:3}); L('U1', ox + 3, oy + 1, 0, 8, 0, {r:4}); L('V1', ox - 1, oy + 3, -100, -8, 0, {r:4}); L('A1', ox + (e1x - e1y)*s, oy + (e1y + e1x)*s, 0, 6, -6, {r:2});
        L('B1', ox + 0.38*nx + ux*0.55, oy + 0.38*ny + uy*0.55, -50, 6, 12, {seg:[ox + 0.38*nx, oy + 0.38*ny, ox + 0.38*nx + ux, oy + 0.38*ny + uy]}); L('H1', ox - 0.5, oy + 1.5, -100, -8, 0, {seg:[ox, oy, ox - 1, oy + 3]}); L('E1', ox + 1, oy + 2, -50); } }
    /* caso 2: θ = 0°; las dos flechas sobre la misma recta, hacia el mismo lado */
    g = ap(2); ox = O[1][0]; oy = O[1][1];
    if (g > 0){ f = Math.min(1, g*1.6); recta(-0.5*f, 2.15*f); h1Flecha(S, ox, oy, ox + 6*f, oy + 2*f, C.rise, 2); h1Flecha(S, ox, oy, ox + ux*f, oy + uy*f, C.sec, 5); h1Pt(S, ox, oy, C.ink, 3);
      if (g > 0.6){ L('T2', TX[1], oy + TY[1], 0); L('O2', ox, oy, -50, 0, 14, {r:3}); L('U2', ox + 1.5, oy + 0.5, -50, 0, 16, {seg:[ox, oy, ox + 3, oy + 1]}); L('V2', ox + 6, oy + 2, -100, -8, -10, {r:4}); L('A2', ox, oy, 0, 10, -14, {r:3}); L('H2', ox + 6, oy + 2, -50, 0, 18, {r:4}); L('E2', TX[1], oy + TY[1] - 0.6, 0); } }
    /* caso 3: θ = 180°; sobre la misma recta, hacia lados contrarios, con el arco de media vuelta */
    g = ap(3); ox = O[2][0]; oy = O[2][1];
    if (g > 0){ f = Math.min(1, g*1.6); recta(-1.15*f, 1.15*f); h1Flecha(S, ox, oy, ox + ux*f, oy + uy*f, C.sec, 3); h1Flecha(S, ox, oy, ox - 3*f, oy - f, C.rise, 3); h1Pt(S, ox, oy, C.ink, 3);
      if (g > 0.3) S.arc(ox, oy, 22, au, au + Math.PI*Math.min(1, (g - 0.3)/0.5), {color:C.ink, width:1.3});
      if (g > 0.6){ L('T3', TX[2], oy + TY[2], 0); L('O3', ox, oy, -50, 0, 14, {r:3}); L('U3', ox + 3, oy + 1, 0, 8, 0, {r:4}); L('V3', ox - 3, oy - 1, -100, -8, 0, {r:4}); L('A3', ox - 0.3, oy + 0.55, -50, 0, 0); L('H3', ox - 3, oy - 1, -50, 0, -18, {r:4}); L('E3', TX[2], oy + TY[2] - 0.6, 0); } }
    /* caso 4: flecha nula, dibujada como un punto (círculo naranja) sobre el origen */
    g = ap(4); ox = O[3][0]; oy = O[3][1];
    if (g > 0){ f = Math.min(1, g*1.6); h1Flecha(S, ox, oy, ox + ux*f, oy + uy*f, C.sec, 3); h1Pt(S, ox, oy, C.ink, 3);
      c.strokeStyle = C.rise; c.lineWidth = 2.4; c.setLineDash([]); c.beginPath(); c.arc(S.X(ox), S.Y(oy), 7*f, 0, 6.2832); c.stroke();
      if (g > 0.6){ L('T4', TX[3], oy + TY[3], 0); L('O4', ox, oy, -50, 0, 18, {r:7}); L('U4', ox + 3, oy + 1, 0, 8, 0, {r:4}); L('V4', ox, oy, -100, -14, 0, {r:7}); L('E4', TX[3], oy + TY[3] - 0.6, 0); } }
    T.fin(); }
  var RT = h1Ritmo(B);
  return {
    world:H1ANCHO ? {x0:-0.3, x1:17.0, y0:-5.2, y1:5.45} : {x0:-0.4, x1:8.3, y0:-11.95, y1:5.45}, aspect:H1ANCHO ? 10.65/17.3 : 17.4/8.7,
    aria:'Animación en cuatro pasos, con cuatro figuras. En todas, la flecha azul es u igual a (3, 1) y sale del origen O. Uno: la flecha naranja es v igual a (menos 1, 3); forma con u un ángulo recto, marcado con un cuadradito; la altura es la flecha naranja entera y el paralelogramo es un cuadrado de área 10. Dos: v igual a (6, 2), sobre la misma recta que u y hacia el mismo lado; el ángulo es de 0 grados, la altura es 0 y no hay paralelogramo. Tres: v igual a (menos 3, menos 1), sobre la misma recta y hacia el lado contrario; un arco de media vuelta marca 180 grados; la altura es 0 y no hay paralelogramo. Cuatro: v igual a (0, 0), un punto sobre el origen; no hay ángulo ni paralelogramo. En los cuatro casos el área es el valor absoluto de a por d menos b por c. Bajo el dibujo, fuera de él, la frase de cada paso y la cuenta numerada.',
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u=(3,1)\\): la base</span><span><i class="sw rise"></i> \\(\\vec v\\), distinta en cada caso</span><span><i class="sw tan"></i> altura \\(h\\) y paralelogramo</span>',
    anim:{run:RT.run, hold:3000, still:1, apply:RT.apply},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){ h1Dibuja(S, v, {paso:N, u:1}, 'casos', DIB, PZ, NOG); },
    caption:function(v){ var k = Math.round(v.paso || 1); return 'Paso ' + k + ' de ' + N + '. ' + FR[k - 1]; },
    readout:function(v){ var k = Math.round(v.paso || 1); return dtPasos(B.slice(0, k)); }
  };
})());

/* Escena 6 (det2-vivo), número ↔ figura: la segunda columna se mueve y el determinante cambia con el área y con el sentido de giro */
OA.scene('det2-vivo', (function(){
  var A0 = 3, C0 = 1, XL = -3.3, XR = 6.3, YB = -3.3, YT = 3.7;
  var PZ = [['CB', 'b', 'b', 'diff'], ['CD', 'd', 'd', 'diff'], ['DT', '\\det A=5{,}00', 'det A = 5,00', 'c-tan'], ['PU', '\\vec u=(3,1)', 'u = (3, 1)', 'c-sec'], ['PV', '\\vec v', 'v', 'diff'], ['VX', 'x', 'x', ''], ['VY', 'y', 'y', ''], ['VO', 'O', 'O', ''], ['RU', '\\text{recta de }\\vec u', 'recta de u', 'c-sec']], gi;
  for (gi = -3; gi <= 6; gi++) PZ.push(['gx' + gi, '' + gi, ('' + gi).replace('-', '−'), '']);
  for (gi = -3; gi <= 3; gi++) PZ.push(['gy' + gi, '' + gi, ('' + gi).replace('-', '−'), '']);
  /* el dibujo: escala, ejes, punteadas de las coordenadas, paralelogramo, flechas y giro. Los rótulos que se mueven (O, u, v, b, d) se ubican por medición para cada posición de v (h1Dibuja); los números de la escala van fijos junto a su marca */
  function DIBV(S, v, clave){
    var b = v.b, d = v.d, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = h1Etq(S, PZ, clave, {}), D = Math.round((A0*d - b*C0)*100)/100, i, col = D > 0 ? C.tan : C.alt, fs = h1Fs(S);
    var au = Math.atan2(C0, A0), av = Math.atan2(d, b), dl = av - au, lv = Math.hypot(b, d), j, cx, cy, ex, ey, su = D > 0 ? 1 : -1;
    /* marco con la escala: las graduaciones van en el borde de abajo y en el borde izquierdo, donde ninguna flecha llega; cada número es una fórmula dibujada */
    c.strokeStyle = 'rgba(120,120,120,0.22)'; c.lineWidth = 1; c.setLineDash([]);
    for (i = -3; i <= 6; i++){ c.beginPath(); c.moveTo(X(i), Y(YB)); c.lineTo(X(i), Y(YT)); c.stroke(); T.L('gx' + i, i, YB, -50, 0, fs*0.5 + 12, {fijo:true}); }
    for (i = -3; i <= 3; i++){ c.beginPath(); c.moveTo(X(XL), Y(i)); c.lineTo(X(XR), Y(i)); c.stroke(); T.L('gy' + i, XL, i, -100, -11, 0, {fijo:true}); }
    S.line(XL, 0, XR, 0, {color:C.ink, width:1}); S.line(0, YB, 0, YT, {color:C.ink, width:1});
    T.L('VX', XR, 0, -100, -4, 20); T.L('VY', 0, YT, 0, 10, -4);
    /* coordenadas de la punta de v: guías punteadas hasta el marco, con una marca hacia adentro y la letra b o d */
    c.strokeStyle = C.rise; c.globalAlpha = 0.75; c.lineWidth = 1; c.setLineDash([3, 4]); c.beginPath(); c.moveTo(X(b), Y(d)); c.lineTo(X(b), Y(YB)); c.moveTo(X(b), Y(d)); c.lineTo(X(XL), Y(d)); c.stroke(); c.setLineDash([]); c.globalAlpha = 1;
    c.fillStyle = C.rise; c.fillRect(X(b) - 1.5, Y(YB) - 9, 3, 9); c.fillRect(X(XL), Y(d) - 1.5, 9, 3);
    T.L('CB', b, YB, 0, 8, -16, {r:4}); T.L('CD', XL, d, 0, 10, -14, {r:4});
    /* recta de u: sobre ella el determinante vale 0 */
    c.strokeStyle = 'rgba(31,93,134,0.45)'; c.lineWidth = 1; c.setLineDash([4, 4]); c.beginPath(); c.moveTo(X(-3.3), Y(-1.1)); c.lineTo(X(6.3), Y(2.1)); c.stroke(); c.setLineDash([]);
    if (b > 1 && Math.abs(A0*d - b*C0) < 2.5) T.L('RU', -2.2, -0.73, -50, 0, -14, {seg:[-3.3, -1.1, 6.3, 2.1]}); else T.L('RU', 5.1, 1.7, -50, 0, 0, {seg:[-3.3, -1.1, 6.3, 2.1]});   /* v011: si v queda cerca del extremo derecho de la recta, el nombre va en el izquierdo */   /* v010: la recta lleva su nombre */
    if (Math.abs(D) > 1e-9){ h1Rel(S, [[0, 0], [A0, C0], [A0 + b, C0 + d], [b, d]], col, 0.32);
      c.strokeStyle = col; c.lineWidth = 1.6; c.setLineDash([5, 3]); c.beginPath(); c.moveTo(X(A0), Y(C0)); c.lineTo(X(A0 + b), Y(C0 + d)); c.lineTo(X(b), Y(d)); c.stroke(); c.setLineDash([]); }
    h1Flecha(S, 0, 0, A0, C0, C.sec, 3); h1Flecha(S, 0, 0, b, d, C.rise, 3); h1Pt(S, 0, 0, C.ink, 3);
    /* la letra O, en el cuadrante contrario a las dos flechas */
    ex = -(Math.cos(au) + (lv > 1e-9 ? b/lv : 0)); ey = -(Math.sin(au) + (lv > 1e-9 ? d/lv : 0));
    T.L('VO', 0, 0, -50, ex < 0 ? -16 : 16, ey < 0 ? 16 : -16, {r:3});
    /* giro más corto de u a v: arco con punta de flecha junto al origen */
    if (lv > 0.3 && Math.abs(D) > 1e-9){ while (dl > Math.PI) dl -= 2*Math.PI; while (dl < -Math.PI) dl += 2*Math.PI;
      c.strokeStyle = col; c.lineWidth = 1.6; c.beginPath(); for (j = 0; j <= 40; j++){ cx = X(0) + 28*Math.cos(au + dl*j/40); cy = Y(0) - 28*Math.sin(au + dl*j/40); if (j) c.lineTo(cx, cy); else c.moveTo(cx, cy); } c.stroke();
      var sg = dl > 0 ? 1 : -1, tx = -Math.sin(av)*sg, ty = -Math.cos(av)*sg, nx = Math.cos(av), ny = -Math.sin(av); c.fillStyle = col; c.beginPath(); c.moveTo(cx + tx*6, cy + ty*6); c.lineTo(cx - tx*4 + nx*4, cy - ty*4 + ny*4); c.lineTo(cx - tx*4 - nx*4, cy - ty*4 - ny*4); c.closePath(); c.fill(); }
    /* rótulos de las flechas: junto a su punta, del lado contrario a la otra */
    T.L('PU', A0, C0, 0, 10, su*12, {r:4});
    T.L('DT', (A0 + b)/2, (C0 + d)/2, -50, 0, 0, {seg:[0, 0, A0 + b, C0 + d, 0, 0, A0, C0, A0, C0, A0 + b, C0 + d, A0 + b, C0 + d, b, d, b, d, 0, 0]});   /* dentro del paralelogramo o junto a uno de sus lados */   /* v010: el determinante, escrito sobre el paralelogramo (H14) */
    if (lv > 1e-9) T.L('PV', b, d, -50, -su*18*d/lv, -su*18*b/lv, {r:4}); else T.L('PV', 0, 0, -50, 14*Math.sin(au), 14*Math.cos(au), {r:8});
    T.fin(); }
  function L2(nota, expr){ return expr + '\\\\[-3pt]&\\qquad{\\small ' + h1Nota(nota) + '}'; }
  return {
    world:{x0:-4.7, x1:6.75, y0:-4.35, y1:4.15}, aspect:8.5/11.45,
    aria:'El vector azul u igual a (3, 1) está fijo. El vector naranja v igual a (b, d) gira alrededor del origen. Los dos forman un paralelogramo. Cuando v queda a la izquierda de u, el paralelogramo es burdeo y el determinante es positivo. Cuando v queda sobre la misma recta que u, el paralelogramo se aplasta y el determinante vale cero. Cuando v pasa al otro lado, el paralelogramo es verde y el determinante es negativo. Sobre la recta punteada de u está escrito «recta de u», y dentro del paralelogramo, el determinante de la matriz A de columnas u y v. La escala va en un marco: los números de abajo son la x y los de la izquierda son la y. Dos líneas punteadas llevan la punta de v hasta el marco y marcan ahí b y d. Un arco con punta de flecha, junto al origen, muestra el giro más corto de u a v. Bajo el dibujo, fuera de él, se escriben los valores de b y d, el determinante, 3 por d menos b por 1, y el área, que es su valor absoluto.',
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
    draw:function(S, v){ var b = Math.round((v.b == null ? 1 : +v.b)*100)/100, d = Math.round((v.d == null ? 2 : +v.d)*100)/100, w = {b:b, d:d}, D = Math.round((Math.round(A0*d*100)/100 - Math.round(b*C0*100)/100)*100)/100;
      h1Tex(S, PZ, 'DT', '\\det A=' + OA.num(D, 2), Math.abs(D) < 0.005 ? 'pt' : (D > 0 ? 'c-tan' : 'c-alt')); h1Dibuja(S, w, w, 'vivo|' + b + ',' + d, DIBV, PZ, {}); },
    caption:function(v){ var R = function(z){ return Math.round(z*100)/100; }, n2 = function(z){ return OA.num(R(z), 2); }, nb = function(z){ return R(z) < 0 ? '{' + n2(z) + '}' : n2(z); }, M = function(t){ return '\\(' + t + '\\)'; }, b = R(v.b == null ? 1 : +v.b), d = R(v.d == null ? 2 : +v.d), D = R(R(A0*d) - R(b*C0));
      var cl = Math.abs(D) < 0.005 ? (Math.hypot(b, d) > 1e-9 ? 'Determinante cero: las flechas quedan sobre la misma recta y no encierran área.' : 'Determinante cero: la flecha naranja es un punto.') : (D > 0 ? 'Determinante positivo: de ' + M('\\vec u') + ' a ' + M('\\vec v') + ' por el camino corto se gira en sentido antihorario (paralelogramo burdeo).' : 'Determinante negativo: de ' + M('\\vec u') + ' a ' + M('\\vec v') + ' por el camino corto se gira en sentido horario (paralelogramo verde).');
      return 'Con ' + M('\\vec v=(b,d)=(' + nb(b) + ';\\ ' + nb(d) + ')') + ' el determinante vale ' + M(n2(D)) + ' y el área pintada mide ' + M(n2(Math.abs(D))) + ' unidades cuadradas. ' + cl; },
    readout:function(v){ var b = Math.round((v.b == null ? 1 : +v.b)*100)/100, d = Math.round((v.d == null ? 2 : +v.d)*100)/100, P1 = Math.round(A0*d*100)/100, P2 = Math.round(b*C0*100)/100, D = Math.round((P1 - P2)*100)/100, n = OA.num, p = function(z){ return z < 0 ? '(' + n(z, 2) + ')' : n(z, 2); };
      var R = [L2('fija', '\\vec u=(3,1)'), L2('la que se mueve', '\\vec v=(b,d)'), L2('se leen en el marco', '=(' + (b < 0 ? '{' + n(b, 2) + '}' : n(b, 2)) + ';\\ ' + (d < 0 ? '{' + n(d, 2) + '}' : n(d, 2)) + ')'), L2('la fórmula, con §a=3§ y §c=1§', '\\begin{vmatrix}3&b\\\\1&d\\end{vmatrix}=3\\cdot d-b\\cdot 1'),
        L2('se reemplaza §d§', '3\\cdot d=3\\cdot ' + p(d)), L2('se multiplica', '=' + n(P1, 2)), L2('se reemplaza §b§', 'b\\cdot 1=' + p(b) + '\\cdot 1'), L2('se multiplica', '=' + n(P2, 2)),
        L2('se reemplazan los productos', '\\begin{vmatrix}3&b\\\\1&d\\end{vmatrix}=' + n(P1, 2) + '-' + p(P2))];
      if (P2 < 0) R.push(L2('restar un negativo es sumar su opuesto', '=' + n(P1, 2) + '+' + n(-P2, 2)));
      R.push(L2(P2 < 0 ? 'se suma' : 'se resta', '=' + n(D, 2)), L2('valor absoluto', '\\text{área}=\\left|' + n(D, 2) + '\\right|'), L2('sin el signo', '=' + n(Math.abs(D), 2)),
        Math.abs(D) < 0.005 ? L2('sobre la recta de §\\vec u§', '\\text{determinante }0') : (D > 0 ? L2('de §\\vec u§ a §\\vec v§: antihorario', '\\text{signo }+') : L2('de §\\vec u§ a §\\vec v§: horario', '\\text{signo }-')));
      return dtPasos(R); }
  };
})());

/* Escena 7 (det2-ej2): el paralelogramo del ejemplo 2, columnas (−2, 4) y (3, −1) */
OA.scene('det2-ej2', h1Para({clave:'ej2', u:[-2, 4], v:[3, -1], tu:'(-2,4)', tv:'(3,-1)', ts:'(1,3)', area:['\\text{Área}=10', 'Área = 10'], pt4:[0.95, 0.7, -50, 1],
  marco:{xs:[-2, -1, 0, 1, 2, 3, 4], ys:[-1, 0, 1, 2, 3, 4], XL:-2.6, XR:4.5, YB:-1.6, YT:4.7},
  ex:[-2.6, 4.5], ey:[-1.6, 4.7], wa:{x0:-4.6, x1:6.4, y0:-2.3, y1:5.2}, wt:{x0:-3.7, x1:4.9, y0:-2.5, y1:5.2},
  aria:'Animación en cuatro pasos sobre los ejes x e y con origen O y escala. Uno: la primera columna, u igual a (menos 2, 4), como flecha azul; retrocede 2 y sube 4, y dos punteadas llevan su punta a la escala del borde. Dos: la segunda columna, v igual a (3, menos 1), como flecha naranja; avanza 3 y baja 1. Tres: desde la punta de cada flecha sale una copia punteada de la otra; las dos llegan a la cuarta esquina, u más v igual a (1, 3), y se pinta el paralelogramo. Cuatro: dentro del paralelogramo se escribe su área, el valor absoluto del determinante, 10. Bajo el dibujo, fuera de él, la frase de cada paso y la cuenta numerada.',
  frases:['La primera columna, \\((-2,4)\\), como flecha que sale del origen.', 'La segunda columna, \\((3,-1)\\), como otra flecha.', 'Desde la punta de cada flecha se copia la otra: las dos copias llegan a la cuarta esquina, \\(\\vec u+\\vec v\\).', 'El área del paralelogramo es el valor absoluto del determinante.'],
  bloques:[h1Bloque(['La primera columna'], [['\\vec u=(-2,4)', 'retrocede §2§ y sube §4§']]), h1Bloque(['La segunda columna'], [['\\vec v=(3,-1)', 'avanza §3§ y baja §1§']]),
    h1Bloque(['La cuarta esquina'], [['\\vec u+\\vec v=(-2+3,\\ 4+(-1))', 'coordenada a coordenada'], ['=(1,\\ 4+(-1))', '§-2+3=1§'], ['=(1,\\ 3)', '§4+(-1)=3§']]),
    h1Bloque(['El área: valor absoluto'], [['\\begin{vmatrix}-2&3\\\\4&-1\\end{vmatrix}=(-2)\\cdot(-1)-3\\cdot 4', 'diagonal principal menos la otra'], ['=2-3\\cdot 4', 'negativo por negativo'], ['=2-12', '§3\\cdot 4=12§'], ['=-10', 'se resta'], ['\\text{Área}=\\left|-10\\right|', 'valor absoluto'], ['=10', 'sin el signo']])]}));

/* Escena 8 (det2-terreno): el terreno del ejercicio C, medidas en metros */
OA.scene('det2-terreno', h1Para({clave:'terreno', u:[30, 10], v:[10, 40], tu:'(30,10)', tv:'(10,40)', ts:'(40,50)', area:H1ANCHO ? ['\\text{Área}=1100\\ \\text{m}^{2}', 'Área = 1100 m²'] : ['\\begin{array}{c}\\text{Área}=\\\\1100\\ \\text{m}^{2}\\end{array}', 'Área = 1100 m²'], pt4:[22, 28],
  marcas:[[10, 0, '10'], [20, 0, '20'], [30, 0, '30'], [40, 0, '40'], [0, 10, '10'], [0, 20, '20'], [0, 30, '30'], [0, 40, '40'], [0, 50, '50']],
  ex:[-4, 56], ey:[-4, 60], wa:{x0:-13, x1:63, y0:-9, y1:63}, wt:{x0:-12, x1:63, y0:-9, y1:63},
  aria:'Animación en cuatro pasos sobre un plano con medidas en metros, con origen O y escala de 10 en 10. Uno: el lado que va de (0, 0) a (30, 10), como flecha azul u. Dos: el lado que va de (0, 0) a (10, 40), como flecha naranja v. Tres: desde la punta de cada flecha sale una copia punteada de la otra; las dos llegan a la cuarta esquina, u más v igual a (40, 50), que es la del enunciado; se pinta el terreno. Cuatro: su área es el valor absoluto del determinante, 1100 metros cuadrados. Bajo el dibujo, fuera de él, la frase de cada paso y la cuenta numerada.',
  frases:['El lado que va de \\((0,0)\\) a \\((30,10)\\), como flecha.', 'El lado que va de \\((0,0)\\) a \\((10,40)\\), como otra flecha.', 'Desde la punta de cada flecha se copia la otra: las dos copias llegan a la cuarta esquina, \\(\\vec u+\\vec v=(40,50)\\), la del enunciado.', 'El área del terreno es el valor absoluto del determinante, en metros cuadrados.'],
  bloques:[h1Bloque(['El primer lado'], [['\\vec u=(30,10)', 'de §(0,0)§ a §(30,10)§']]), h1Bloque(['El segundo lado'], [['\\vec v=(10,40)', 'de §(0,0)§ a §(10,40)§']]),
    h1Bloque(['La cuarta esquina'], [['\\vec u+\\vec v=(30+10,\\ 10+40)', 'coordenada a coordenada'], ['=(40,\\ 10+40)', '§30+10=40§'], ['=(40,\\ 50)', '§10+40=50§: la del enunciado ✓']]),
    h1Bloque(['El área: valor absoluto'], [['\\begin{vmatrix}30&10\\\\10&40\\end{vmatrix}=30\\cdot 40-10\\cdot 10', 'diagonal principal menos la otra'], ['=1200-10\\cdot 10', '§30\\cdot 40=1200§'], ['=1200-100', '§10\\cdot 10=100§'], ['=1100', 'se resta'], ['\\text{Área}=|1100|', 'valor absoluto'], ['=1100\\ \\text{m}^{2}', 'metro por metro: §\\text{m}^{2}§']])]}));
