/* L28 H02 · ayudantes propios de la hoja (prefijo h2) */
/* reparto del tiempo por pasos: cada paso dura lo que indica DUR (en milisegundos), según las líneas nuevas que hay que leer; la transición de cada paso dura TR y después la figura queda quieta */
function h2Paso(p, DUR, TR){ var n = DUR.length, tot = 0, i, t, k = 0; for (i = 0; i < n; i++) tot += DUR[i]; t = Math.max(0, Math.min(1, p))*tot; while (k < n - 1 && t >= DUR[k]){ t -= DUR[k]; k++; } return {k:k + 1, u:dtSuave(Math.min(1, t/TR))}; }
function h2Suma(DUR){ var s = 0, i; for (i = 0; i < DUR.length; i++) s += DUR[i]; return s; }
/* línea de lectura: la expresión y, debajo, en letra chica, el nombre de la operación (debajo y no al lado, para que la línea no se corte en un teléfono) */
function h2L(nota, expr){ return expr + '\\\\[-3pt]&\\qquad{\\small\\text{' + nota + '}}'; }
/* desarrollo por la primera fila, en cinco pasos: la misma figura sirve con letras (det3-idea) y con números (det3-num) */
function h2Fila(cfg){
  var N = 5, j, DUR = cfg.corte.map(function(c, i){ return 4000 + 2500*(c - (i ? cfg.corte[i - 1] : 0)); }); /* ritmo: cada paso dura 4 s más 2,5 s por cada línea nueva de la lectura */
  var PZ = cfg.ent.map(function(l, i){ return ['M' + i, l, l.replace('-', '−'), '']; }).concat([
    ['Q', cfg.Q[0], cfg.Q[1], 'pt'], ['F', cfg.F[0], cfg.F[1], 'diff'],
    ['N2', cfg.ap[0][0], cfg.ap[0][1], 'diff'], ['N3', cfg.ap[1][0], cfg.ap[1][1], 'diff'], ['N4', cfg.ap[2][0], cfg.ap[2][1], 'diff'],
    ['f1', '\\small\\text{fila }1', 'fila 1', ''], ['f2', '\\small\\text{fila }2', 'fila 2', ''], ['f3', '\\small\\text{fila }3', 'fila 3', ''],
    ['c1', '\\small\\text{col. }1', 'col. 1', ''], ['c2', '\\small\\text{col. }2', 'col. 2', ''], ['c3', '\\small\\text{col. }3', 'col. 3', ''],
    ['PS', '\\small\\text{paso }1\\text{ de }5', 'paso 1 de 5', '']]);
  for (j = 0; j < N; j++) PZ.push(['R' + (j + 1), cfg.reg[j][0], cfg.reg[j][1], j === N - 1 ? 'diff' : '']);
  /* segunda fila del último paso del registro (una operación por fila): solo si la escena la trae */
  if (cfg.reg2) PZ.push(['R6', cfg.reg2[0], cfg.reg2[1], 'diff']);
  /* segundo renglón de la respuesta (cuando no cabe en uno en un teléfono): solo si la escena lo trae */
  if (cfg.F2) PZ.push(['F2', cfg.F2[0], cfg.F2[1], 'diff']);
  var QY = cfg.F2 ? 4.08 : 3.92; /* con respuesta de dos renglones, la pregunta sube un poco para dejarle sitio al segundo */
  function cx(i){ return 0.2 + (i % 3)*0.8; } function cy(i){ return 2.6 - Math.floor(i/3)*0.8; }
  return {
    /* con una segunda fila en el último paso del registro, el lienzo baja medio renglón más para que no se corte en un teléfono */
    world:{x0:-1.3, x1:5.3, y0:cfg.reg2 ? -6.9 : -6.4, y1:5.4}, aspect:(cfg.reg2 ? 12.3 : 11.8)/6.6,
    aria:cfg.aria,
    labels:PZ,
    sliders:[{id:'paso', tex:'\\text{paso}', min:1, max:N, step:1, value:1}],
    legend:'<span><i class="sw rise"></i> entrada de la primera fila que se usa</span><span><i class="sw sec"></i> las cuatro casillas que quedan: su menor</span>',
    anim:{run:h2Suma(DUR), hold:3000, still:1, apply:function(p, v){ var e = h2Paso(p, DUR, 2800); v.q = p; v.paso = e.k; v.u = e.u; }},
    onInput:function(v){ v.q = null; v.u = 1; },
    draw:function(S, v){
      var k = Math.round(v.paso || 1), u = v.u == null ? 1 : v.u, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), L = T.L, F = '"Source Sans 3", system-ui, sans-serif', G = C.muted || '#6b6b6b', i, col = k - 2, s = X(1) - X(0), hw = 0.33;
      /* barras del determinante */
      c.strokeStyle = C.ink; c.lineWidth = 1.5; c.setLineDash([]); c.beginPath(); c.moveTo(X(-0.25), Y(3.02)); c.lineTo(X(-0.25), Y(0.58)); c.moveTo(X(2.25), Y(3.02)); c.lineTo(X(2.25), Y(0.58)); c.stroke();
      /* nombre de cada fila y de cada columna */
      for (i = 0; i < 3; i++){ L('f' + (i + 1), -0.36, cy(3*i), -100); L('c' + (i + 1), cx(i), 3.32); }
      if (k >= 2 && k <= 4){
        /* las cuatro casillas que quedan: el menor */
        for (i = 3; i < 9; i++) if (i % 3 !== col){ c.globalAlpha = 0.24*u; c.fillStyle = C.sec; c.fillRect(X(cx(i) - hw), Y(cy(i) + hw), 2*hw*s, 2*hw*s); c.globalAlpha = 1; }
        /* fila y columna tapadas: las franjas crecen */
        c.globalAlpha = 0.16; c.fillStyle = C.ink; c.fillRect(X(-0.18), Y(cy(0) + 0.3), (2.36*u)*s, 0.6*s); c.fillRect(X(cx(col) - 0.3), Y(cy(0) + 0.3), 0.6*s, (2.2*u)*s); c.globalAlpha = 1;
        /* la entrada que se usa */
        c.strokeStyle = C.rise; c.lineWidth = 2; c.beginPath(); c.arc(X(cx(col)), Y(cy(0)), 13, 0, 6.2832); c.stroke();
      }
      /* las entradas ya usadas quedan marcadas con un círculo fino hasta el final (nada desaparece) */
      for (i = 0; i < Math.min(k - 2, 3); i++) if (k > 4 || i !== col){ c.save(); c.globalAlpha = 0.55; c.strokeStyle = C.rise; c.lineWidth = 1.2; c.beginPath(); c.arc(X(cx(i)), Y(cy(0)), 13, 0, 6.2832); c.stroke(); c.restore(); }
      /* los aportes ya obtenidos no se borran: quedan uno bajo el otro, cada uno con su matriz chica */
      if (k > 2 || (k === 2 && u > 0.45)){ c.font = '600 11.5px ' + F; c.fillStyle = G; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('aportes:', X(2.42), Y(3.32)); }
      for (j = 2; j <= Math.min(k, 4); j++) if (j < k || u > 0.45){ var yj = 2.6 - (j - 2)*0.8, cj = j - 2, rr, cc, q = 0.15;
        /* matriz chica de ese paso: fila y columna tapadas en gris, las cuatro casillas del menor en azul, la entrada usada con borde naranja. Queda hasta el final */
        for (rr = 0; rr < 3; rr++) for (cc = 0; cc < 3; cc++){ c.globalAlpha = (rr === 0 || cc === cj) ? 0.16 : 0.4; c.fillStyle = (rr === 0 || cc === cj) ? C.ink : C.sec; c.fillRect(X(2.42 + cc*q) + 0.5, Y(yj + 1.5*q - rr*q) + 0.5, q*s - 1, q*s - 1); }
        c.globalAlpha = 1; c.strokeStyle = C.rise; c.lineWidth = 1.4; c.strokeRect(X(2.42 + cj*q), Y(yj + 1.5*q), q*s, q*s);
        L('N' + j, 2.98, yj, 0); }
      for (i = 0; i < 9; i++) L('M' + i, cx(i), cy(i));
      L('Q', -1.2, QY, 0); /* la pregunta queda; la respuesta se escribe a su lado */
      dtQue(S, cfg.que[0], cfg.que[1]);
      T.fin(); S.lab('F', X(-1.2) + S.labW('Q') + 8, Y(QY), 0, -50, k === N && u > 0.5);
      if (cfg.F2) S.lab('F2', X(-1.2) + S.labW('Q') + 8 + 34, Y(QY - 0.38), 0, -50, k === N && u > 0.5);
      dtDin(S, PZ, 'PS', '\\small\\text{paso }' + k + '\\text{ de }' + N, 'paso ' + k + ' de ' + N); S.lab('PS', X(5.2), Y(0.3), -100, -50, true);
      oaRegF(S, k, N, -1.2, -0.9, cfg.fila, cfg.FR);
      if (cfg.reg2) S.lab('R6', X(-1.2) + 25, Y(-0.9) + cfg.fila[N - 1] + 38, 0, -50, k === N && u > 0.5);
    },
    caption:function(v){ return 'Cada paso deja su frase y su cuenta en el registro numerado de la figura: nada se borra.'; },
    readout:function(v){ var k = Math.round(v.paso || 1); return dtPasos(cfg.R.slice(0, cfg.corte[k - 1])); }
  };
}
/* L28 H02 · desarrollo por la primera fila, con letras */
OA.scene('det3-idea', h2Fila({
  ent:['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i'],
  Q:['\\det A=\\ ?', 'det A = ?'], F:['\\small\\Longrightarrow\\ \\det A=a(ei-fh)', '⟹ det A = a(ei − fh)'], F2:['\\small{}-\\,b(di-fg)+c(dh-eg)', '− b(di − fg) + c(dh − eg)'],
  ap:[['+\\,a\\begin{vmatrix}e&f\\\\h&i\\end{vmatrix}', '+ a |e f; h i|'], ['-\\,b\\begin{vmatrix}d&f\\\\g&i\\end{vmatrix}', '− b |d f; g i|'], ['+\\,c\\begin{vmatrix}d&e\\\\g&h\\end{vmatrix}', '+ c |d e; g h|']],
  reg:[['\\text{primera fila: }a,\\ b,\\ c', 'primera fila: a, b, c'],
    ['+\\,a\\begin{vmatrix}e&f\\\\h&i\\end{vmatrix}=+\\,a\\,(ei-fh)', '+ a(ei − fh)'],
    ['-\\,b\\begin{vmatrix}d&f\\\\g&i\\end{vmatrix}=-\\,b\\,(di-fg)', '− b(di − fg)'],
    ['+\\,c\\begin{vmatrix}d&e\\\\g&h\\end{vmatrix}=+\\,c\\,(dh-eg)', '+ c(dh − eg)'],
    ['\\det A=a(ei-fh)-b(di-fg)+c(dh-eg)', 'det A = a(ei − fh) − b(di − fg) + c(dh − eg)']],
  FR:['La matriz. Se recorre su primera fila.', 'Primera entrada: se tapan su fila y su columna.', 'Segunda entrada: lo mismo, con signo menos.', 'Tercera entrada: lo mismo, con signo más.', 'Se suman los tres aportes: es el determinante.'],
  fila:[0, 44, 98, 152, 206],
  que:['el desarrollo por la primera fila:', 'cada entrada, con su signo, por su menor.'],
  aria:'Animación en cinco pasos. Uno: una matriz de tres filas y tres columnas, con entradas a, b, c en la fila 1; d, e, f en la fila 2; g, h, i en la fila 3. Cada fila y cada columna lleva su nombre. Dos: se marca la entrada a, se tapan su fila y su columna, y quedan las casillas e, f, h, i, que forman su menor; a la derecha se escribe el aporte, más a por ese menor. Tres: lo mismo con b; quedan d, f, g, i, con signo menos. Cuatro: lo mismo con c; quedan d, e, g, h, con signo más. Cinco: se suman los tres aportes. Bajo la figura, un registro numerado guarda la frase y la expresión de cada paso, una bajo la otra, sin borrar las anteriores.',
  R:[h2L('la matriz', 'A=\\begin{pmatrix}a&b&c\\\\d&e&f\\\\g&h&i\\end{pmatrix}'), '\\text{se busca su determinante, }\\det A',
    '\\text{entrada }a\\text{: se tapan la fila }1\\text{ y la columna }1', h2L('queda su menor', '\\begin{vmatrix}e&f\\\\h&i\\end{vmatrix}=ei-fh'), h2L('aporte, con signo más', '+\\,a\\,(ei-fh)'),
    '\\text{entrada }b\\text{: se tapan la fila }1\\text{ y la columna }2', h2L('queda su menor', '\\begin{vmatrix}d&f\\\\g&i\\end{vmatrix}=di-fg'), h2L('aporte, con signo menos', '-\\,b\\,(di-fg)'),
    '\\text{entrada }c\\text{: se tapan la fila }1\\text{ y la columna }3', h2L('queda su menor', '\\begin{vmatrix}d&e\\\\g&h\\end{vmatrix}=dh-eg'), h2L('aporte, con signo más', '+\\,c\\,(dh-eg)'),
    '\\text{se suman los tres aportes:}', h2L('sumar el opuesto de un número', '\\det A=a(ei-fh)-b(di-fg)+c(dh-eg)') + '\\\\[-3pt]&\\qquad{\\small\\text{es restar ese número}}'],
  corte:[2, 5, 8, 11, 13]
}));
/* L28 H02 · el mismo desarrollo con números: la matriz del encabezado y del ejemplo 1 */
OA.scene('det3-num', h2Fila({
  ent:['1', '2', '3', '0', '4', '5', '1', '0', '6'],
  Q:['\\det A=\\ ?', 'det A = ?'], F:['\\Longrightarrow\\ \\det A=22', '⟹ det A = 22'],
  ap:[['+1\\cdot\\begin{vmatrix}4&5\\\\0&6\\end{vmatrix}', '+1 · |4 5; 0 6|'], ['-2\\cdot\\begin{vmatrix}0&5\\\\1&6\\end{vmatrix}', '−2 · |0 5; 1 6|'], ['+3\\cdot\\begin{vmatrix}0&4\\\\1&0\\end{vmatrix}', '+3 · |0 4; 1 0|']],
  reg:[['\\text{primera fila: }1,\\ 2,\\ 3', 'primera fila: 1, 2, 3'],
    ['+1\\cdot\\begin{vmatrix}4&5\\\\0&6\\end{vmatrix}=+1\\cdot 24=24', '+1 · 24 = 24'],
    ['-2\\cdot\\begin{vmatrix}0&5\\\\1&6\\end{vmatrix}=-2\\cdot(-5)=10', '−2 · (−5) = 10'],
    ['+3\\cdot\\begin{vmatrix}0&4\\\\1&0\\end{vmatrix}=+3\\cdot(-4)=-12', '+3 · (−4) = −12'],
    ['24+10+(-12)=34+(-12)', '24 + 10 + (−12) = 34 + (−12)']],
  reg2:['34+(-12)=22', '34 + (−12) = 22'],
  FR:['La matriz. Se recorre su primera fila.', 'Primera entrada: su menor y su aporte.', 'Segunda entrada: su menor y su aporte.', 'Tercera entrada: su menor y su aporte.', 'Se suman los tres aportes: es el determinante.'],
  fila:[0, 44, 98, 152, 206],
  que:['lo mismo, con números:', 'cada entrada, con su signo, por su menor.'],
  aria:'Animación en cinco pasos, con números. Uno: la matriz de filas 1, 2, 3; 0, 4, 5; 1, 0, 6. Dos: se marca la entrada 1, se tapan su fila y su columna, y quedan 4, 5, 0, 6; ese menor vale 24 y el aporte es más 1 por 24, igual a 24. Tres: con la entrada 2 quedan 0, 5, 1, 6; el menor vale menos 5 y el aporte es menos 2 por menos 5, igual a 10. Cuatro: con la entrada 3 quedan 0, 4, 1, 0; el menor vale menos 4 y el aporte es más 3 por menos 4, igual a menos 12. Cinco: se suman los tres aportes, 24 más 10 menos 12, igual a 22. Bajo la figura, un registro numerado guarda la frase y la cuenta de cada paso, sin borrar las anteriores; la suma del paso cinco queda en dos filas, una operación en cada una: 24 más 10 más menos 12 es 34 más menos 12, y 34 más menos 12 es 22.',
  R:[h2L('la matriz', 'A=\\begin{pmatrix}1&2&3\\\\0&4&5\\\\1&0&6\\end{pmatrix}'), '\\text{se recorre la primera fila: }1,\\ 2,\\ 3',
    '\\text{entrada }1\\text{: se tapan la fila }1\\text{ y la columna }1', h2L('su menor', '\\begin{vmatrix}4&5\\\\0&6\\end{vmatrix}=4\\cdot 6-5\\cdot 0'), h2L('primer producto', '=24-5\\cdot 0'), h2L('segundo producto', '=24-0'), h2L('se resta', '=24'), h2L('aporte, con signo más', '+1\\cdot 24=24'),
    '\\text{entrada }2\\text{: se tapan la fila }1\\text{ y la columna }2', h2L('su menor', '\\begin{vmatrix}0&5\\\\1&6\\end{vmatrix}=0\\cdot 6-5\\cdot 1'), h2L('primer producto', '=0-5\\cdot 1'), h2L('segundo producto', '=0-5'), h2L('se resta', '=-5'), h2L('aporte, con signo menos', '-2\\cdot(-5)=10'),
    '\\text{entrada }3\\text{: se tapan la fila }1\\text{ y la columna }3', h2L('su menor', '\\begin{vmatrix}0&4\\\\1&0\\end{vmatrix}=0\\cdot 0-4\\cdot 1'), h2L('primer producto', '=0-4\\cdot 1'), h2L('segundo producto', '=0-4'), h2L('se resta', '=-4'), h2L('aporte, con signo más', '+3\\cdot(-4)=-12'),
    h2L('se suman los tres aportes', '24+10+(-12)'), h2L('primera suma', '=34+(-12)'), h2L('sumar un negativo es restar', '=34-12'), h2L('se resta', '=22'), '\\det A=22'],
  corte:[2, 8, 14, 20, 25]
}));
/* número ↔ figura: el determinante como volumen (base fija, tercera flecha que sube o baja con h) */
OA.scene('det3-vol', (function(){
  var U = [2, 0, 0], V = [1, 2, 0], VIS = [0.55, -1, 0.32], gi;
  var PZ = [['PU', '\\vec u=(2,0,0)', 'u = (2, 0, 0)', 'c-sec'], ['PV', '\\vec v=(1,2,0)', 'v = (1, 2, 0)', 'diff'], ['PW', '\\vec w', 'w', 'c-tan'],
    ['AX', 'x', 'x', ''], ['AY', 'y', 'y', ''], ['AZ', 'z', 'z', ''], ['AO', 'O', 'O', ''],
    ['BA', '\\text{base: área }4', 'base: área 4', ''], ['CH', 'h', 'h', 'c-tan'], ['AH', '\\small\\begin{array}{c}\\text{altura}\\\\[-3pt]|h|\\end{array}', 'altura |h|', 'c-tan'],
    ['VW', '\\vec w=\\left(\\tfrac12,\\tfrac12,h\\right),\\ \\ h=2{,}00', 'w = (1/2, 1/2, h), h = 2,00', 'c-tan'],
    ['VA', '\\text{altura}=|h|=2{,}00', 'altura = |h| = 2,00', ''],
    ['VV', '\\text{volumen}=4\\cdot 2{,}00=8{,}00', 'volumen = 4 · 2,00 = 8,00', 'pt']];
  for (gi = -2; gi <= 3; gi++) if (gi) PZ.push(['gz' + gi, '' + gi, ('' + gi).replace('-', '−'), '']);
  PZ.push(['SU', '\\small\\text{suelo}', 'suelo', '']);
  /* tercera línea de la franja «Qué muestra»: las tres flechas van como fórmula, no como texto plano */
  PZ.push(['QS', '\\small\\vec u,\\ \\vec v,\\ \\vec w', 'u, v, w', '']);
  for (gi = 1; gi <= 4; gi++) PZ.push(['gx' + gi, '\\scriptstyle ' + gi, '' + gi, '']);
  for (gi = 1; gi <= 2; gi++) PZ.push(['gy' + gi, '\\scriptstyle ' + gi, '' + gi, '']);
  function pr(p){ return [p[0] + 0.55*p[1], p[2] + 0.32*p[1]]; }
  function ad(p, q){ return [p[0] + q[0], p[1] + q[1], p[2] + q[2]]; }
  function re(p, q){ return [p[0] - q[0], p[1] - q[1], p[2] - q[2]]; }
  function pe(p, q){ return p[0]*q[0] + p[1]*q[1] + p[2]*q[2]; }
  function cr(p, q){ return [p[1]*q[2] - p[2]*q[1], p[2]*q[0] - p[0]*q[2], p[0]*q[1] - p[1]*q[0]]; }
  var CARAS = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]];
  return {
    world:{x0:-3.1, x1:5.2, y0:-5.5, y1:5.7}, aspect:11.2/8.3,
    aria:'Arriba, una franja dice qué muestra la figura: el volumen es el valor absoluto del determinante, área de la base por altura, y el signo vale con el orden u, v, w. Un paralelepípedo dibujado en tres dimensiones, con los ejes x, y, z y el origen O. El suelo es un plano gris claro, con su rótulo; los ejes x e y llevan también su escala. Su base, en el suelo, es el paralelogramo de los vectores u igual a (2, 0, 0) y v igual a (1, 2, 0), de área 4. El tercer vector, w igual a (un medio, un medio, h), sube o baja con h. La coordenada h se lee en el eje z, que lleva su escala; a la izquierda, una cota marca la altura del cuerpo, que es el valor absoluto de h. Con h positivo el cuerpo queda sobre el suelo y es burdeo; con h igual a cero se aplasta y no tiene volumen; con h negativo queda bajo el suelo y es verde. Bajo la figura van escritos el valor de h, la altura y el volumen. Bajo el dibujo se calcula el determinante, 4 por h, y el volumen, su valor absoluto. El signo vale con las columnas en el orden u, v, w.',
    labels:PZ,
    sliders:[{id:'h', tex:'h', min:-2, max:2.5, step:0.1, value:2}],
    legend:'<span><i class="sw sec"></i> \\(\\vec u\\)</span><span><i class="sw rise"></i> \\(\\vec v\\)</span><span><i class="sw tan"></i> \\(\\vec w\\) y el cuerpo, con \\(h\\gt 0\\)</span><span><i class="sw alt"></i> el cuerpo, con \\(h\\lt 0\\)</span>',
    /* la reproducción baja de h = 2,5 hasta h = 0 exacto, se detiene ahí (determinante 0) y después sigue hasta h = −2 */
    anim:{run:26000, hold:3000, still:1, apply:function(p, v){ var A = 0.38, B = 0.62; v.q = p; v.h = p < A ? 2.5*(1 - dtSuave(p/A)) : (p <= B ? 0 : -2*dtSuave((p - B)/(1 - B))); }},
    onInput:function(v){ v.q = null; },
    draw:function(S, v){
      var hc = Math.round((v.h == null ? 2 : +v.h)*100), h = hc/100, C = S.C, c = S.ctx, X = S.X, Y = S.Y, T = dtEtq(S, PZ), W = [0.5, 0.5, h], F = '"Source Sans 3", system-ui, sans-serif', G = C.muted || '#6b6b6b', col = h >= 0 ? C.tan : C.alt, t, i, j;
      var n2 = function(z){ return OA.num(z, 2); }, f2 = function(z){ return oaDec(z, 2); }, ah = Math.abs(h), vol = Math.abs(4*hc)/100;
      function Q(p){ return pr(p); }
      function ruta(ps){ c.beginPath(); ps.forEach(function(p, m){ var z = Q(p); if (m) c.lineTo(X(z[0]), Y(z[1])); else c.moveTo(X(z[0]), Y(z[1])); }); c.closePath(); }
      var O = [0, 0, 0], UV = ad(U, V), base = [O, U, UV, V], P = base.concat(base.map(function(p){ return ad(p, W); })), cen = [0, 0, 0], vis = [], ar = {}, w0 = Q([0.5, 0.5, 0]), w1 = Q(W), x0 = X(0), yb = Y(-2.55);
      /* suelo */
      c.globalAlpha = 0.05; c.fillStyle = C.ink; ruta([[-0.6, -1.5, 0], [3.9, -1.5, 0], [3.9, 2.6, 0], [-0.6, 2.6, 0]]); c.fill(); c.globalAlpha = 1;
      t = Q([3.7, 1.9, 0]); S.lab('SU', X(t[0]), Y(t[1]), -50, -50, true);
      /* ejes x, y, z, finos, con punta */
      t = Q([4.97, 0, 0]); dtFlecha(S, -0.5, 0, t[0], t[1], G, 1); t = Q([0, 2.7, 0]); j = Q([0, -0.4, 0]); dtFlecha(S, j[0], j[1], t[0], t[1], G, 1); dtFlecha(S, 0, -2.45, 0, 3.45, G, 1);
      /* escala del eje z: una marca y su número, a la izquierda del eje */
      c.strokeStyle = G; c.lineWidth = 1; c.setLineDash([]);
      for (i = -2; i <= 3; i++) if (i){ c.beginPath(); c.moveTo(x0 - 3, Y(i)); c.lineTo(x0 + 3, Y(i)); c.stroke(); S.lab('gz' + i, x0 - 6, Y(i), -100, -50, true); }
      /* escala del eje x y del eje y: una marca por unidad, con su número */
      for (i = 1; i <= 4; i++){ c.beginPath(); c.moveTo(X(i), Y(0) - 3); c.lineTo(X(i), Y(0) + 3); c.stroke(); S.lab('gx' + i, X(i) + 5, Y(0) + 9, -50, -50, true); }
      for (i = 1; i <= 2; i++){ t = Q([0, i, 0]); c.beginPath(); c.moveTo(X(t[0]) - 3, Y(t[1])); c.lineTo(X(t[0]) + 3, Y(t[1])); c.stroke(); S.lab('gy' + i, X(t[0]) - 8, Y(t[1]) - 5, -50, -50, true); }
      /* la base, en el suelo: paralelogramo de u y v */
      c.globalAlpha = 0.12; c.fillStyle = C.ink; ruta(base); c.fill(); c.globalAlpha = 1;
      if (hc !== 0){
        /* caras: una cara se ve si su normal hacia afuera apunta hacia quien mira; las aristas de las caras que no se ven van de trazos */
        for (i = 0; i < 8; i++) cen = ad(cen, [P[i][0]/8, P[i][1]/8, P[i][2]/8]);
        CARAS.forEach(function(f, fi){ var n = cr(re(P[f[1]], P[f[0]]), re(P[f[3]], P[f[0]])), m = [0, 0, 0]; f.forEach(function(q){ m = ad(m, [P[q][0]/4, P[q][1]/4, P[q][2]/4]); }); if (pe(n, re(m, cen)) < 0) n = [-n[0], -n[1], -n[2]]; vis[fi] = pe(n, VIS) > 1e-9;
          f.forEach(function(a, m2){ var b = f[(m2 + 1) % 4], key = Math.min(a, b) + '-' + Math.max(a, b); if (!ar[key]) ar[key] = [a, b, false]; if (vis[fi]) ar[key][2] = true; }); });
        [false, true].forEach(function(pasada){ CARAS.forEach(function(f, fi){ if (vis[fi] !== pasada) return; var ps = f.map(function(q){ return P[q]; }), ys = ps.map(function(p){ return Y(Q(p)[1]); }), g;
          ruta(ps); c.globalAlpha = pasada ? 0.2 : 0.1; c.fillStyle = col; c.fill(); c.globalAlpha = 1;
          if (pasada){ g = c.createLinearGradient(0, Math.min.apply(null, ys), 0, Math.max.apply(null, ys) + 1); g.addColorStop(0, 'rgba(255,255,255,0.16)'); g.addColorStop(1, 'rgba(0,0,0,0.12)'); c.fillStyle = g; c.fill(); } }); });
        Object.keys(ar).forEach(function(key){ var e = ar[key], a = Q(P[e[0]]), b = Q(P[e[1]]); c.strokeStyle = col; c.lineWidth = e[2] ? 1.3 : 0.9; c.globalAlpha = e[2] ? 1 : 0.7; c.setLineDash(e[2] ? [] : [3, 3]); c.beginPath(); c.moveTo(X(a[0]), Y(a[1])); c.lineTo(X(b[0]), Y(b[1])); c.stroke(); }); c.setLineDash([]); c.globalAlpha = 1;
      } else { c.strokeStyle = C.ink; c.lineWidth = 1; c.setLineDash([4, 3]); ruta(base); c.stroke(); c.setLineDash([]); }
      /* las tres flechas */
      t = Q(U); dtFlecha(S, 0, 0, t[0], t[1], C.sec, 2); t = Q(V); dtFlecha(S, 0, 0, t[0], t[1], C.rise, 2); dtFlecha(S, 0, 0, w1[0], w1[1], C.tan, 2);
      c.fillStyle = C.ink; c.beginPath(); c.arc(X(0), Y(0), 2.4, 0, 6.2832); c.fill();
      /* altura: de la punta de w al suelo, en ángulo recto con el suelo */
      c.strokeStyle = C.tan; c.lineWidth = 1.2; c.setLineDash([3, 3]); c.beginPath(); c.moveTo(X(w0[0]), Y(w0[1])); c.lineTo(X(w1[0]), Y(w1[1])); c.stroke(); c.setLineDash([]);
      c.fillStyle = C.tan; c.beginPath(); c.arc(X(w0[0]), Y(w0[1]), 1.8, 0, 6.2832); c.fill();
      if (ah >= 0.3){ j = h > 0 ? -7 : 7; c.strokeStyle = C.tan; c.lineWidth = 1; c.beginPath(); c.moveTo(X(w0[0]) + 7, Y(w0[1])); c.lineTo(X(w0[0]) + 7, Y(w0[1]) + j); c.lineTo(X(w0[0]), Y(w0[1]) + j); c.stroke(); }
      /* la coordenada h se lee en el eje z: guía desde la punta de w, marca y letra */
      c.strokeStyle = C.tan; c.globalAlpha = 0.75; c.lineWidth = 1; c.setLineDash([3, 4]); c.beginPath(); c.moveTo(X(w1[0]), Y(w1[1])); c.lineTo(x0, Y(h)); c.stroke(); c.setLineDash([]); c.globalAlpha = 1;
      c.fillStyle = C.tan; c.fillRect(x0 - 5, Y(h) - 1.5, 10, 3); S.lab('CH', x0 + (ah < 0.35 ? -12 : 11), ah < 0.35 ? Y(Math.max(h, 0)) - 10 : Y(h) + (h >= 0 ? -10 : 10), -50, -50, true); /* con h apenas negativo la letra queda sobre el nivel del suelo, para no encimarse con la O */
      /* cota de la altura |h|: línea fina con una marca en cada extremo, del nivel del suelo al nivel de la punta de w */
      c.strokeStyle = C.tan; c.lineWidth = 0.7; c.globalAlpha = 0.6; c.setLineDash([1, 3]); c.beginPath(); c.moveTo(x0 - 28, Y(0)); c.lineTo(x0 - 56, Y(0)); c.moveTo(x0 - 28, Y(h)); c.lineTo(x0 - 56, Y(h)); c.stroke(); c.setLineDash([]); c.globalAlpha = 1;
      c.lineWidth = 1.2; c.beginPath(); c.moveTo(x0 - 50, Y(0)); c.lineTo(x0 - 50, Y(h)); c.moveTo(x0 - 54, Y(0)); c.lineTo(x0 - 46, Y(0)); c.moveTo(x0 - 54, Y(h)); c.lineTo(x0 - 46, Y(h)); c.stroke();
      S.lab('AH', x0 - 58, Y(h/2), -100, -50, true);
      /* rótulos fijos: ejes, origen, coordenadas de u y de v, área de la base */
      S.lab('AX', X(4.97) - 3, Y(0) + 12, -50, -50, true); t = Q([0, 2.7, 0]); S.lab('AY', X(t[0]) + 2, Y(t[1]) - 9, -50, -50, true); S.lab('AZ', x0 - 8, Y(3.45), -100, -50, true); S.lab('AO', x0 - 6, Y(0) + 11, -100, -50, true);
      S.lab('PU', X(1.8), Y(0) + 27, -50, -50, true); S.lab('PV', X(2.3), Y(0.64) - 16, 0, -50, true); S.lab('BA', X(2.8), Y(0.3), -50, -50, true);
      /* la letra de w va más allá de su punta, del lado contrario al suelo */
      /* con la flecha casi en el suelo (|h| < 0,35) no cabe entre las flechas u y v ni junto al eje y: va bajo el arranque de la flecha, entre O y la marca 1 del eje x */
      if (ah < 0.35) S.lab('PW', x0 + 19, Y(0) + 14, -50, -50, true);
      else S.lab('PW', X(w1[0]) + (h >= 0 ? -12 : 12), Y(w1[1]) + (h >= 0 ? -22 : 19), -50, -50, true);
      /* valores que cambian, escritos como fórmulas bajo la figura */
      dtDin(S, PZ, 'VW', '\\vec w=\\left(\\tfrac12,\\tfrac12,h\\right),\\ \\ h=' + n2(h), 'w = (1/2, 1/2, h), h = ' + f2(h)); S.lab('VW', X(-3.0), yb + 20, 0, -50, true);
      dtDin(S, PZ, 'VA', '\\text{altura}=|h|=' + (h < 0 ? '\\left|' + n2(h) + '\\right|=' : '') + n2(ah), 'altura = |h| = ' + f2(ah)); S.lab('VA', X(-3.0), yb + 46, 0, -50, true);
      dtDin(S, PZ, 'VV', '\\text{volumen}=4\\cdot ' + n2(ah) + '=' + n2(vol), 'volumen = 4 · ' + f2(ah) + ' = ' + f2(vol)); S.lab('VV', X(-3.0), yb + 68, 0, -50, true);
      t = hc === 0 ? ['Determinante cero: cuerpo aplastado, sin volumen', C.ink] : (h > 0 ? ['Determinante positivo: el cuerpo sobre el suelo', C.tan] : ['Determinante negativo: el cuerpo bajo el suelo', C.alt]);
      c.font = '600 12.5px ' + F; c.fillStyle = t[1]; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(t[0], X(-3.0), yb + 92);
      dtQue(S, 'el volumen es el valor absoluto', 'del determinante: área de la base por altura.');
      /* tercera línea de la franja: el signo vale con las columnas en un orden; las tres letras son un rótulo dibujado como fórmula */
      t = c.canvas.clientWidth ? c.canvas.clientWidth - 16 : 324; c.fillStyle = 'rgba(31,93,134,0.08)'; c.fillRect(8, 50, t, 18); c.fillStyle = C.sec; c.fillRect(8, 50, 3, 18);
      c.font = '600 12px ' + F; c.fillStyle = C.ink; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('El signo vale con el orden', 17, 55); S.lab('QS', 17 + c.measureText('El signo vale con el orden ').width + 2, 55, 0, -50, true);
    },
    caption:function(v){ var hc = Math.round((v.h == null ? 2 : +v.h)*100), h = hc/100, D = 4*hc/100, M = function(t){ return '\\(' + t + '\\)'; }, n2 = function(z){ return OA.num(z, 2); }; return 'Con ' + M('h=' + n2(h)) + ' el determinante vale ' + M(n2(D)) + ' y el cuerpo mide ' + M(n2(Math.abs(D))) + ' unidades cúbicas: área de la base, ' + M('4') + ', por altura, ' + M(n2(Math.abs(h))) + '.'; },
    readout:function(v){ var hc = Math.round((v.h == null ? 2 : +v.h)*100), h = hc/100, D = 4*hc/100, n = function(z){ return OA.num(z, 2); }, p = function(z){ return z < 0 ? '(' + n(z) + ')' : n(z); }, L = h2L;
      return dtPasos([L('datos', '\\vec u=(2,0,0),\\quad \\vec v=(1,2,0)'),
        '\\vec w=\\left(\\tfrac12,\\tfrac12,h\\right),\\quad\\text{con }h=' + n(h),
        L('las tres columnas', '\\begin{vmatrix}2&1&\\frac12\\\\0&2&\\frac12\\\\0&0&h\\end{vmatrix}'),
        L('por la primera fila', '=2\\begin{vmatrix}2&\\frac12\\\\0&h\\end{vmatrix}-1\\begin{vmatrix}0&\\frac12\\\\0&h\\end{vmatrix}\\\\[2pt]&\\qquad\\quad+\\tfrac12\\begin{vmatrix}0&2\\\\0&0\\end{vmatrix}'),
        L('menor de la primera entrada', '\\begin{vmatrix}2&\\frac12\\\\0&h\\end{vmatrix}=2\\cdot h-\\tfrac12\\cdot 0'), L('primer producto', '=2h-\\tfrac12\\cdot 0'), L('segundo producto', '=2h-0'), L('se resta', '=2h'),
        L('menor de la segunda entrada', '\\begin{vmatrix}0&\\frac12\\\\0&h\\end{vmatrix}=0\\cdot h-\\tfrac12\\cdot 0'), L('primer producto', '=0-\\tfrac12\\cdot 0'), L('segundo producto', '=0-0'), L('se resta', '=0'),
        L('menor de la tercera entrada', '\\begin{vmatrix}0&2\\\\0&0\\end{vmatrix}=0\\cdot 0-2\\cdot 0'), L('primer producto', '=0-2\\cdot 0'), L('segundo producto', '=0-0'), L('se resta', '=0'),
        L('se reemplazan los tres menores', '2\\cdot 2h-1\\cdot 0+\\tfrac12\\cdot 0'), L('primer producto', '=4h-1\\cdot 0+\\tfrac12\\cdot 0'), L('segundo producto', '=4h-0+\\tfrac12\\cdot 0'), L('tercer producto', '=4h-0+0'), L('se resta cero', '=4h+0'), L('se suma cero', '=4h'),
        L('se reemplaza la coordenada', '4h=4\\cdot ' + p(h)), L('se multiplica', '=' + n(D)),
        L('volumen, valor absoluto del determinante', '\\left|' + n(D) + '\\right|=' + n(Math.abs(D))),
        L('altura: valor absoluto de la coordenada', '|h|=\\left|' + n(h) + '\\right|'), L(hc < 0 ? 'el número sin su signo menos' : 'el número no es negativo: queda igual', '=' + n(Math.abs(h))),
        L('área de la base por altura', '4\\cdot ' + n(Math.abs(h)) + '=' + n(Math.abs(D)) + '\\ ✓'),
        hc === 0 ? L('vale con las columnas en cualquier orden', '\\text{determinante }0\\text{: el cuerpo no tiene volumen}') : L('con las columnas en el orden }\\vec u,\\ \\vec v,\\ \\vec w\\text{', h > 0 ? '\\text{signo }+\\text{: el cuerpo queda sobre el suelo}' : '\\text{signo }-\\text{: el cuerpo queda bajo el suelo}'),
        /* el signo cambia al cambiar de lugar dos columnas entre sí, no con cualquier reordenamiento (recuadro «Para tener en cuenta») */
        hc === 0 ? L('el opuesto de cero es cero', '\\text{con dos columnas cambiadas de lugar: }0') : L('el signo cambia al cambiar de lugar dos columnas', '\\text{con dos columnas cambiadas de lugar: }' + n(-D))]); }
  };
})());
