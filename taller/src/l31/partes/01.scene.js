/* L31 H01 · límites de funciones trigonométricas por identidades trigonométricas. Tres escenas con el mismo molde (a1Escena, en _alg1.js): un cociente que en a da 0/0, su numerador y su denominador, la función simplificada por una identidad, y el límite.
   v003: altura de cada punto del paso 6 junto a él; coordenadas del hueco en su rótulo (sin número en el eje, R3-1); pregunta y respuesta juntas bajo el lienzo; «sumar el opuesto es restar»; altura de la función simplificada nombrada (paso 5); la escena del ángulo doble usa d(x) (g es la simplificada en «La regla»).
   v002: condición exacta de cada simplificación (R1), una operación por línea y nada adelantado en las cuentas (R2), «en x igual a cero» en vez de «en el origen» (R2), rótulos de las alturas, de los puntos del paso 6 y del límite junto al hueco, divisiones con \dfrac (R3) */
var A1Q = '\\\\&\\qquad ', A1S = '\\operatorname{sen}';
function a1J(ls){ return ls.join(A1Q); }

/* Escena 1 (alg-idea): f(x) = sen²x / (1 − cos x) cerca de 0. Identidad pitagórica y diferencia de cuadrados: f(x) = 1 + cos x si 0 < |x| < 2π; límite 2 */
OA.scene('alg-idea', a1Escena({
  clave:'idea', tel:{xg:0.7, xf:-1.4}, a:0, L:2, win:[-3.2, 3.2, -0.35, 2.75], winT:[-2.4, 2.4, -0.35, 2.75], xt:[-3, -2, -1, 1, 2, 3], xtT:[-2, -1, 1, 2], yt:[1],
  ht:['\\approx 1{,}54', '\\approx 1{,}88'], preg:'Pregunta: ¿a qué se acerca f de x cuando x tiende a cero?', resp:'f de x se acerca a dos.',
  fn:function(x){ return Math.sin(x)*Math.sin(x); }, fd:function(x){ return 1 - Math.cos(x); }, fg:function(x){ return 1 + Math.cos(x); },
  xn:-0.8, xd:-2, xf:-0.7, xg:1.3, XV:1, pd:[1, 0.5], pi:[-1, -0.5],
  tex:{fn:'y=' + A1S + '^{2}x', fd:'y=1-\\cos x', z:'\\dfrac{0}{0}', ff:'y=f(x)', hu:'\\text{hueco: }(0,\\ 2)',
    vn:'\\approx 0{,}71', vd:'\\approx 0{,}46', vf:'\\dfrac{0{,}71}{0{,}46}\\approx 1{,}54', fg:'y=1+\\cos x', ad:'0{,}5', ai:'-0{,}5', fl:'\\text{límite: }2'},
  TXT:['La curva azul es el numerador: en x igual a cero vale cero.',
    'La curva verde es el denominador: en x igual a cero también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En x igual a cero no está definido: queda un hueco, a la altura dos.',
    'En la vertical de x igual a uno, la altura burdeo es la altura azul dividida por la verde.',
    'Con dos identidades se simplifica el factor que vale cero: la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan a x igual a cero, uno por cada lado; junto a cada punto está su altura, y esas alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en x igual a cero.'],
  R:[a1J(['\\text{numerador: }' + A1S + '^{2}x', '\\text{valor: }' + A1S + '0=0', '\\text{se reemplaza: }' + A1S + '^{2}0=0^{2}', '\\text{cuadrado: }0^{2}=0']),
    a1J(['\\text{denominador: }1-\\cos x', '\\text{valor: }\\cos 0=1', '\\text{se reemplaza: }1-\\cos 0=1-1', '\\text{resta: }1-1=0', '\\text{queda }\\dfrac{0}{0}\\text{: no es un número}']),
    a1J(['f(x)=\\dfrac{' + A1S + '^{2}x}{1-\\cos x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }f(x)\\text{?}']),
    a1J(['\\text{en }x=1\\text{ (calculadora):}', A1S + '1\\approx 0{,}84', '\\text{cuadrado: }0{,}84^{2}\\approx 0{,}71', '\\cos 1\\approx 0{,}54', '\\text{resta: }1-0{,}54=0{,}46', '\\text{división: }\\dfrac{0{,}71}{0{,}46}\\approx 1{,}54']),
    a1J(['\\text{pitagórica:}', A1S + '^{2}x=1-\\cos^{2}x', '\\text{cuadrado: }1=1^{2}', '1-\\cos^{2}x=1^{2}-\\cos^{2}x', '\\text{diferencia de cuadrados:}', '1^{2}-\\cos^{2}x', '=(1-\\cos x)(1+\\cos x)', '\\text{se reemplaza arriba:}', 'f(x)=\\dfrac{(1-\\cos x)(1+\\cos x)}{1-\\cos x}', '\\text{si }0<|x|<2\\pi\\text{:}', '1-\\cos x\\ne 0', '\\text{se simplifica }1-\\cos x\\text{:}', 'f(x)=1+\\cos x', '\\text{si }0<|x|<2\\pi']),
    a1J(['\\text{alturas con }f(x)=1+\\cos x', '\\text{(paso 5; vale si }0<|x|<2\\pi\\text{)}', '\\text{por la derecha (calculadora):}', 'x=1:\\ \\cos 1\\approx 0{,}54', '\\text{suma: }1+0{,}54=1{,}54', '\\text{(la misma altura del paso 4)}', 'x=0{,}5:\\ \\cos 0{,}5\\approx 0{,}88', '\\text{suma: }1+0{,}88=1{,}88', '\\text{por la izquierda, las mismas alturas:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa:}', '\\lim_{x\\to 0}(1+\\cos x)=1+\\cos 0', '\\text{valor: }\\cos 0=1', '\\text{suma: }1+1=2', '\\text{misma función si }0<|x|<2\\pi\\text{:}', '\\lim_{x\\to 0}f(x)=2'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a seno al cuadrado de x, que vale 0 en x igual a 0. Dos: la curva verde y igual a 1 menos coseno de x, que también vale 0 en x igual a 0: reemplazar x por 0 da cero partido por cero. Tres: la curva burdeo es el cociente f de x, seno al cuadrado de x partido por 1 menos coseno de x; en x igual a 0 tiene un hueco, rotulado hueco en el punto 0 coma 2. Cuatro: en la vertical x igual a 1, la altura azul es 0 coma 71, la verde 0 coma 46 y la burdeo, su cociente, 1 coma 54. Cinco: la curva naranja segmentada y igual a 1 más coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos de la curva se acercan a x igual a 0, uno por la derecha que sale de x igual a 1 y se detiene en x igual a 0 coma 5, con alturas cercanas a 1 coma 54 y 1 coma 88, y otro por la izquierda con las mismas alturas; cada punto lleva su altura rotulada; sus alturas se acercan a 2. Siete: un anillo naranjo rodea el hueco, rotulado límite 2. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(\\operatorname{sen}^{2}x\\)</span><span><i class="sw alt"></i> denominador \\(1-\\cos x\\)</span><span><i class="sw tan"></i> cociente \\(f(x)\\)</span><span><i class="sw rise"></i> \\(1+\\cos x\\) y el límite</span>'
}));

/* Escena 2 (alg-doble): g(x) = sen 2x / sen x cerca de 0. Ángulo doble: g(x) = 2 cos x si 0 < |x| < π; límite 2 */
OA.scene('alg-doble', a1Escena({
  clave:'doble', a:0, L:2, HW:6.2, HWT:13.5, xvArr:true, aiArr:true, win:[-3, 3, -2.25, 2.85], winT:[-3.05, 2.35, -2.25, 2.85], xt:[-2, -1, 1, 2], yt:[-2, -1, 1],
  ht:['\\approx 1{,}08', '\\approx 1{,}76'], preg:'Pregunta: ¿a qué se acerca d de x cuando x tiende a cero?', resp:'d de x se acerca a dos.',
  fn:function(x){ return Math.sin(2*x); }, fd:function(x){ return Math.sin(x); }, fg:function(x){ return 2*Math.cos(x); },
  xn:-0.8, xd:2.2, xf:2.6, xg:-2.6, XV:-2.5, pd:[1, 0.5], pi:[-1, -0.5],
  tex:{fn:'y=' + A1S + '2x', fd:'y=' + A1S + 'x', z:'\\dfrac{0}{0}', ff:'y=d(x)', hu:'\\text{hueco: }(0,\\ 2)',
    vn:'\\approx 0{,}96', vd:'\\approx -0{,}60', vf:'\\dfrac{0{,}96}{-0{,}60}=-1{,}6', fg:'y=2\\cos x', ad:'x=0{,}5', ai:'x=-0{,}5', xv:'x=-2{,}5', fl:'\\text{límite: }2'},
  TXT:['La curva azul es el numerador: en x igual a cero vale cero.',
    'La curva verde es el denominador: en x igual a cero también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En x igual a cero no está definido: queda un hueco, a la altura dos.',
    'En la vertical de x igual a menos dos coma cinco, la altura burdeo es la altura azul dividida por la verde.',
    'La fórmula del ángulo doble deja a la vista el factor que vale cero; se simplifica, y la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan a x igual a cero, uno por cada lado; junto a cada punto está su altura, y esas alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en x igual a cero.'],
  R:[a1J(['\\text{numerador: }' + A1S + '2x', '\\text{se reemplaza: }' + A1S + '(2\\cdot 0)', '\\text{producto: }2\\cdot 0=0', '\\text{queda: }' + A1S + '(2\\cdot 0)=' + A1S + '0', '\\text{valor: }' + A1S + '0=0']),
    a1J(['\\text{denominador: }' + A1S + 'x', '\\text{se reemplaza: }' + A1S + '0', '\\text{valor: }' + A1S + '0=0', '\\text{queda }\\dfrac{0}{0}\\text{: no es un número}']),
    a1J(['d(x)=\\dfrac{' + A1S + '2x}{' + A1S + 'x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }d(x)\\text{?}']),
    a1J(['\\text{en }x=-2{,}5\\text{ (calculadora):}', '\\text{producto: }2\\cdot(-2{,}5)=-5', A1S + '(-5)\\approx 0{,}96', A1S + '(-2{,}5)\\approx -0{,}60', '\\text{división: }\\dfrac{0{,}96}{-0{,}60}=-1{,}6']),
    a1J(['\\text{ángulo doble:}', A1S + '2x=2' + A1S + 'x\\cos x', '\\text{se reemplaza arriba:}', 'd(x)=\\dfrac{2' + A1S + 'x\\cos x}{' + A1S + 'x}', '\\text{si }0<|x|<\\pi\\text{:}', A1S + 'x\\ne 0', '\\text{se simplifica }' + A1S + 'x\\text{:}', 'd(x)=2\\cos x', '\\text{si }0<|x|<\\pi']),
    a1J(['\\text{alturas con }d(x)=2\\cos x', '\\text{(paso 5; vale si }0<|x|<\\pi\\text{)}', '\\text{por la derecha (calculadora):}', 'x=1:\\ \\cos 1\\approx 0{,}54', '\\text{producto: }2\\cdot 0{,}54=1{,}08', 'x=0{,}5:\\ \\cos 0{,}5\\approx 0{,}88', '\\text{producto: }2\\cdot 0{,}88=1{,}76', '\\text{por la izquierda, las mismas alturas:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa:}', '\\lim_{x\\to 0}2\\cos x=2\\cdot\\cos 0', '\\text{valor: }\\cos 0=1', '\\text{producto: }2\\cdot 1=2', '\\text{misma función si }0<|x|<\\pi\\text{:}', '\\lim_{x\\to 0}d(x)=2'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a seno de 2x, que vale 0 en x igual a 0. Dos: la curva verde y igual a seno de x, que también vale 0 en x igual a 0: reemplazar da cero partido por cero. Tres: la curva burdeo es el cociente d de x, seno de 2x partido por seno de x, con un hueco, rotulado hueco en el punto 0 coma 2. Cuatro: en la vertical x igual a menos 2 coma 5, marcada en el eje, la altura azul es 0 coma 96, la verde menos 0 coma 60 y la burdeo, su cociente, menos 1 coma 6. Cinco: la curva naranja segmentada y igual a 2 coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos se acercan a x igual a 0, uno por cada lado, saliendo de x igual a 1 y menos 1 y deteniéndose en 0 coma 5 y menos 0 coma 5, con alturas cercanas a 1 coma 08 y 1 coma 76, rotuladas junto a cada punto; sus alturas se acercan a 2. Siete: un anillo naranjo rodea el hueco, rotulado límite 2. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(\\operatorname{sen}2x\\)</span><span><i class="sw alt"></i> denominador \\(\\operatorname{sen}x\\)</span><span><i class="sw tan"></i> cociente \\(d(x)\\)</span><span><i class="sw rise"></i> \\(2\\cos x\\) y el límite</span>'
}));

/* Escena 3 (alg-conj): h(x) = (1 − cos x) / sen²x cerca de 0. Conjugado 1 + cos x: h(x) = 1/(1 + cos x) si 0 < |x| < π; límite 1/2 */
OA.scene('alg-conj', a1Escena({
  clave:'conj', tel:{xn:1.0, xd:-1.2, xf:-0.9}, huT:'\\text{hueco}', a:0, L:0.5, HW:6.6, HWT:13.5, win:[-2.3, 2.3, -0.3, 2.05], winT:[-2.6, 2.08, -0.3, 2.05], xt:[-2, -1, 1, 2], yt:[1, 1.5],
  ht:['\\approx 1{,}71', '\\approx 0{,}59'], preg:'Pregunta: ¿a qué se acerca h de x cuando x tiende a cero?', resp:'h de x se acerca a un medio.',
  fn:function(x){ return 1 - Math.cos(x); }, fd:function(x){ return Math.sin(x)*Math.sin(x); }, fg:function(x){ return 1/(1 + Math.cos(x)); },
  xn:1.2, xd:2, xf:-0.7, xg:1.7, XV:-2, pd:[2, 0.8], pi:[-2, -0.8],
  tex:{fn:'y=1-\\cos x', fd:'y=' + A1S + '^{2}x', z:'\\dfrac{0}{0}', ff:'y=h(x)', hu:'\\begin{array}{c}\\text{hueco:}\\\\ (0,\\ 1/2)\\end{array}',
    vn:'\\approx 1{,}42', vd:'\\approx 0{,}83', vf:'\\dfrac{1{,}42}{0{,}83}\\approx 1{,}71', fg:'y=\\dfrac{1}{1+\\cos x}', ad:'0{,}8', ai:'-0{,}8', fl:'\\begin{array}{c}\\text{límite:}\\\\ 1/2\\end{array}'},
  TXT:['La curva azul es el numerador: en x igual a cero vale cero.',
    'La curva verde es el denominador: en x igual a cero también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En x igual a cero no está definido: queda un hueco, a la altura un medio.',
    'En la vertical de x igual a menos dos, la altura burdeo es la altura azul dividida por la verde.',
    'Se amplifica por el conjugado, aparece arriba el mismo factor de abajo y se simplifica: la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan a x igual a cero, uno por cada lado; junto a cada punto está su altura, y esas alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en x igual a cero.'],
  R:[a1J(['\\text{numerador: }1-\\cos x', '\\text{valor: }\\cos 0=1', '\\text{se reemplaza: }1-\\cos 0=1-1', '\\text{resta: }1-1=0']),
    a1J(['\\text{denominador: }' + A1S + '^{2}x', '\\text{valor: }' + A1S + '0=0', '\\text{se reemplaza: }' + A1S + '^{2}0=0^{2}', '\\text{cuadrado: }0^{2}=0', '\\text{queda }\\dfrac{0}{0}\\text{: no es un número}']),
    a1J(['h(x)=\\dfrac{1-\\cos x}{' + A1S + '^{2}x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }h(x)\\text{?}']),
    a1J(['\\text{en }x=-2\\text{ (calculadora):}', '\\cos(-2)\\approx -0{,}42', '\\text{se reemplaza: }1-(-0{,}42)', '\\text{menos por menos:}', '1-(-0{,}42)=1+0{,}42', '\\text{suma: }1+0{,}42=1{,}42', A1S + '(-2)\\approx -0{,}91', '\\text{cuadrado: }(-0{,}91)^{2}\\approx 0{,}83', '\\text{división: }\\dfrac{1{,}42}{0{,}83}\\approx 1{,}71']),
    a1J(['\\text{si }|x|<\\pi\\text{: }1+\\cos x\\ne 0', '\\text{se amplifica por }1+\\cos x\\text{:}', 'h(x)=\\dfrac{(1-\\cos x)(1+\\cos x)}{' + A1S + '^{2}x\\,(1+\\cos x)}', '\\text{arriba, diferencia de cuadrados:}', '(1-\\cos x)(1+\\cos x)=1^{2}-\\cos^{2}x', '\\text{cuadrado: }1^{2}=1', '\\text{pitagórica: }1-\\cos^{2}x=' + A1S + '^{2}x', '\\text{queda:}', 'h(x)=\\dfrac{' + A1S + '^{2}x}{' + A1S + '^{2}x\\,(1+\\cos x)}', '\\text{si }0<|x|<\\pi\\text{:}', A1S + '^{2}x\\ne 0', '\\text{se simplifica }' + A1S + '^{2}x\\text{:}', 'h(x)=\\dfrac{1}{1+\\cos x}', '\\text{si }0<|x|<\\pi']),
    a1J(['\\text{alturas con }h(x)=\\dfrac{1}{1+\\cos x}', '\\text{(paso 5; vale si }0<|x|<\\pi\\text{)}', '\\text{por la derecha:}', 'x=2:\\ \\cos 2=\\cos(-2)\\text{ (reflejo)}', '\\text{misma altura que en }x=-2\\text{:}', 'h(2)=h(-2)\\approx 1{,}71\\text{ (paso 4)}', 'x=0{,}8:\\ \\cos 0{,}8\\approx 0{,}70', '\\text{(calculadora)}', '\\text{suma: }1+0{,}70=1{,}70', '\\text{división: }\\dfrac{1}{1{,}70}\\approx 0{,}59', '\\text{por la izquierda, las mismas alturas:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa}', '\\text{(el denominador no vale }0\\text{):}', '\\lim_{x\\to 0}\\dfrac{1}{1+\\cos x}=\\dfrac{1}{1+\\cos 0}', '\\text{valor: }\\cos 0=1', '\\text{suma: }1+1=2', '\\text{queda }\\dfrac{1}{2}', '\\text{misma función si }0<|x|<\\pi\\text{:}', '\\lim_{x\\to 0}h(x)=\\dfrac{1}{2}'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a 1 menos coseno de x, que vale 0 en x igual a 0. Dos: la curva verde y igual a seno al cuadrado de x, que también vale 0 en x igual a 0: reemplazar da cero partido por cero. Tres: la curva burdeo es el cociente h de x, con un hueco, rotulado hueco en el punto 0 coma un medio. Cuatro: en la vertical x igual a menos 2, la altura azul es 1 coma 42, la verde 0 coma 83 y la burdeo, su cociente, 1 coma 71. Cinco: la curva naranja segmentada y igual a 1 partido por 1 más coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos se acercan a x igual a 0, uno por cada lado, saliendo de x igual a 2 y menos 2 y deteniéndose en 0 coma 8 y menos 0 coma 8, con alturas cercanas a 1 coma 71 y 0 coma 59, rotuladas junto a cada punto (la de menos 2 es la del paso 4); sus alturas se acercan a un medio. Siete: un anillo naranjo rodea el hueco, rotulado límite un medio. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(1-\\cos x\\)</span><span><i class="sw alt"></i> denominador \\(\\operatorname{sen}^{2}x\\)</span><span><i class="sw tan"></i> cociente \\(h(x)\\)</span><span><i class="sw rise"></i> \\(\\dfrac{1}{1+\\cos x}\\) y el límite</span>'
}));
