/* L31 H01 · límites de funciones trigonométricas por identidades trigonométricas. Tres escenas con el mismo molde (a1Escena, en _alg1.js): un cociente que en a da 0/0, su numerador y su denominador, la función simplificada por una identidad, y el límite.
   v002: condición exacta de cada simplificación (R1), una operación por línea y nada adelantado en las cuentas (R2), «en x igual a cero» en vez de «en el origen» (R2), rótulos de las alturas, de los puntos del paso 6 y del límite junto al hueco, divisiones con \dfrac (R3) */
var A1Q = '\\\\&\\qquad ', A1S = '\\operatorname{sen}';
function a1J(ls){ return ls.join(A1Q); }

/* Escena 1 (alg-idea): f(x) = sen²x / (1 − cos x) cerca de 0. Identidad pitagórica y diferencia de cuadrados: f(x) = 1 + cos x si 0 < |x| < 2π; límite 2 */
OA.scene('alg-idea', a1Escena({
  clave:'idea', a:0, L:2, win:[-3.2, 3.2, -0.35, 2.75], winT:[-2.4, 2.4, -0.35, 2.75], xt:[-3, -2, -1, 1, 2, 3], xtT:[-2, -1, 1, 2], yt:[1, 2],
  fn:function(x){ return Math.sin(x)*Math.sin(x); }, fd:function(x){ return 1 - Math.cos(x); }, fg:function(x){ return 1 + Math.cos(x); },
  xn:-0.8, xd:-2, xf:-0.7, xg:0.7, XV:1, pd:[2, 1, 0.3], pi:[-2, -1, -0.3],
  tex:{fn:'y=' + A1S + '^{2}x', fd:'y=1-\\cos x', z:'\\dfrac{0}{0}', ff:'y=f(x)', hu:'\\text{hueco}',
    vn:'\\approx 0{,}71', vd:'\\approx 0{,}46', vf:'\\dfrac{0{,}71}{0{,}46}\\approx 1{,}54', fg:'y=1+\\cos x', ad:'0{,}3', ai:'-0{,}3', fl:'\\text{límite: }2'},
  TXT:['La curva azul es el numerador: en x igual a cero vale cero.',
    'La curva verde es el denominador: en x igual a cero también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En x igual a cero no está definido: queda un hueco, a la altura dos.',
    'En la vertical de x igual a uno, la altura burdeo es la altura azul dividida por la verde.',
    'Con dos identidades se simplifica el factor que vale cero: la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan a x igual a cero, uno por cada lado: sus alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en x igual a cero.'],
  R:[a1J(['\\text{numerador: }' + A1S + '^{2}x', '\\text{valor: }' + A1S + '0=0', '\\text{se reemplaza: }' + A1S + '^{2}0=0^{2}', '\\text{cuadrado: }0^{2}=0']),
    a1J(['\\text{denominador: }1-\\cos x', '\\text{valor: }\\cos 0=1', '\\text{se reemplaza: }1-\\cos 0=1-1', '\\text{resta: }1-1=0', '\\text{queda }\\dfrac{0}{0}\\text{: no es un número}']),
    a1J(['f(x)=\\dfrac{' + A1S + '^{2}x}{1-\\cos x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }f(x)\\text{?}']),
    a1J(['\\text{en }x=1\\text{ (calculadora):}', A1S + '1\\approx 0{,}84', '\\text{cuadrado: }0{,}84^{2}\\approx 0{,}71', '\\cos 1\\approx 0{,}54', '\\text{resta: }1-0{,}54=0{,}46', '\\text{división: }\\dfrac{0{,}71}{0{,}46}\\approx 1{,}54']),
    a1J(['\\text{pitagórica:}', A1S + '^{2}x=1-\\cos^{2}x', '\\text{diferencia de cuadrados:}', '1-\\cos^{2}x', '=(1-\\cos x)(1+\\cos x)', '\\text{se reemplaza arriba:}', 'f(x)=\\dfrac{(1-\\cos x)(1+\\cos x)}{1-\\cos x}', '\\text{si }0<|x|<2\\pi\\text{:}', '1-\\cos x\\ne 0', '\\text{se simplifica }1-\\cos x\\text{:}', 'f(x)=1+\\cos x', '\\text{si }0<|x|<2\\pi']),
    a1J(['\\text{por la derecha (calculadora):}', 'x=2:\\ \\cos 2\\approx -0{,}42', '\\text{suma: }1+(-0{,}42)=1-0{,}42', '\\text{resta: }1-0{,}42=0{,}58', 'x=1:\\ \\cos 1\\approx 0{,}54', '\\text{suma: }1+0{,}54=1{,}54', '\\text{(la misma altura del paso 4)}', 'x=0{,}3:\\ \\cos 0{,}3\\approx 0{,}96', '\\text{suma: }1+0{,}96=1{,}96', '\\text{por la izquierda, los mismos:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa:}', '\\lim_{x\\to 0}(1+\\cos x)=1+\\cos 0', '\\text{valor: }\\cos 0=1', '\\text{suma: }1+1=2', '\\text{misma función si }0<|x|<2\\pi\\text{:}', '\\lim_{x\\to 0}f(x)=2'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a seno al cuadrado de x, que vale 0 en x igual a 0. Dos: la curva verde y igual a 1 menos coseno de x, que también vale 0 en x igual a 0: reemplazar x por 0 da cero partido por cero. Tres: la curva burdeo es el cociente f de x, seno al cuadrado de x partido por 1 menos coseno de x; en x igual a 0 tiene un hueco, en el punto 0 coma 2, rotulado hueco. Cuatro: en la vertical x igual a 1, la altura azul es 0 coma 71, la verde 0 coma 46 y la burdeo, su cociente, 1 coma 54. Cinco: la curva naranja segmentada y igual a 1 más coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos de la curva se acercan a x igual a 0, uno por la derecha pasando por x igual a 2, 1 y 0 coma 3, con alturas cercanas a 0 coma 58, 1 coma 54 y 1 coma 96, y otro por la izquierda con las mismas alturas; sus alturas se acercan a 2. Siete: un anillo naranjo rodea el hueco, rotulado límite 2. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(\\operatorname{sen}^{2}x\\)</span><span><i class="sw alt"></i> denominador \\(1-\\cos x\\)</span><span><i class="sw tan"></i> cociente \\(f(x)\\)</span><span><i class="sw rise"></i> \\(1+\\cos x\\) y el límite</span>'
}));

/* Escena 2 (alg-doble): g(x) = sen 2x / sen x cerca de 0. Ángulo doble: g(x) = 2 cos x si 0 < |x| < π; límite 2 */
OA.scene('alg-doble', a1Escena({
  clave:'doble', a:0, L:2, HW:6.2, HWT:13.5, xvArr:true, aiArr:true, win:[-3, 3, -2.25, 2.7], winT:[-3.05, 2.35, -2.25, 2.7], xt:[-2, -1, 1, 2], yt:[-2, -1, 1, 2],
  fn:function(x){ return Math.sin(2*x); }, fd:function(x){ return Math.sin(x); }, fg:function(x){ return 2*Math.cos(x); },
  xn:-0.8, xd:2.2, xf:2.6, xg:-2.6, XV:-2.5, pd:[2, 1, 0.5], pi:[-2, -1, -0.5],
  tex:{fn:'y=' + A1S + '2x', fd:'y=' + A1S + 'x', z:'\\dfrac{0}{0}', ff:'y=g(x)', hu:'\\text{hueco}',
    vn:'\\approx 0{,}96', vd:'\\approx -0{,}60', vf:'\\dfrac{0{,}96}{-0{,}60}=-1{,}6', fg:'y=2\\cos x', ad:'x=0{,}5', ai:'x=-0{,}5', xv:'x=-2{,}5', fl:'\\text{límite: }2'},
  TXT:['La curva azul es el numerador: en x igual a cero vale cero.',
    'La curva verde es el denominador: en x igual a cero también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En x igual a cero no está definido: queda un hueco, a la altura dos.',
    'En la vertical de x igual a menos dos coma cinco, la altura burdeo es la altura azul dividida por la verde.',
    'La fórmula del ángulo doble deja a la vista el factor que vale cero; se simplifica, y la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan a x igual a cero, uno por cada lado: sus alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en x igual a cero.'],
  R:[a1J(['\\text{numerador: }' + A1S + '2x', '\\text{se reemplaza: }' + A1S + '(2\\cdot 0)', '\\text{producto: }2\\cdot 0=0', '\\text{queda: }' + A1S + '(2\\cdot 0)=' + A1S + '0', '\\text{valor: }' + A1S + '0=0']),
    a1J(['\\text{denominador: }' + A1S + 'x', '\\text{se reemplaza: }' + A1S + '0', '\\text{valor: }' + A1S + '0=0', '\\text{queda }\\dfrac{0}{0}\\text{: no es un número}']),
    a1J(['g(x)=\\dfrac{' + A1S + '2x}{' + A1S + 'x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }g(x)\\text{?}']),
    a1J(['\\text{en }x=-2{,}5\\text{ (calculadora):}', '\\text{producto: }2\\cdot(-2{,}5)=-5', A1S + '(-5)\\approx 0{,}96', A1S + '(-2{,}5)\\approx -0{,}60', '\\text{división: }\\dfrac{0{,}96}{-0{,}60}=-1{,}6']),
    a1J(['\\text{ángulo doble:}', A1S + '2x=2' + A1S + 'x\\cos x', '\\text{se reemplaza arriba:}', 'g(x)=\\dfrac{2' + A1S + 'x\\cos x}{' + A1S + 'x}', '\\text{si }0<|x|<\\pi\\text{:}', A1S + 'x\\ne 0', '\\text{se simplifica }' + A1S + 'x\\text{:}', 'g(x)=2\\cos x', '\\text{si }0<|x|<\\pi']),
    a1J(['\\text{por la derecha (calculadora):}', 'x=2:\\ \\cos 2\\approx -0{,}42', '\\text{producto: }2\\cdot(-0{,}42)=-0{,}84', 'x=1:\\ \\cos 1\\approx 0{,}54', '\\text{producto: }2\\cdot 0{,}54=1{,}08', 'x=0{,}5:\\ \\cos 0{,}5\\approx 0{,}88', '\\text{producto: }2\\cdot 0{,}88=1{,}76', '\\text{por la izquierda, los mismos:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa:}', '\\lim_{x\\to 0}2\\cos x=2\\cdot\\cos 0', '\\text{valor: }\\cos 0=1', '\\text{producto: }2\\cdot 1=2', '\\text{misma función si }0<|x|<\\pi\\text{:}', '\\lim_{x\\to 0}g(x)=2'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a seno de 2x, que vale 0 en x igual a 0. Dos: la curva verde y igual a seno de x, que también vale 0 en x igual a 0: reemplazar da cero partido por cero. Tres: la curva burdeo es el cociente g de x, seno de 2x partido por seno de x, con un hueco en el punto 0 coma 2. Cuatro: en la vertical x igual a menos 2 coma 5, marcada en el eje, la altura azul es 0 coma 96, la verde menos 0 coma 60 y la burdeo, su cociente, menos 1 coma 6. Cinco: la curva naranja segmentada y igual a 2 coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos se acercan a x igual a 0, uno por cada lado, pasando por x igual a 2, 1 y 0 coma 5, con alturas cercanas a menos 0 coma 84, 1 coma 08 y 1 coma 76; sus alturas se acercan a 2. Siete: un anillo naranjo rodea el hueco, rotulado límite 2. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(\\operatorname{sen}2x\\)</span><span><i class="sw alt"></i> denominador \\(\\operatorname{sen}x\\)</span><span><i class="sw tan"></i> cociente \\(g(x)\\)</span><span><i class="sw rise"></i> \\(2\\cos x\\) y el límite</span>'
}));

/* Escena 3 (alg-conj): h(x) = (1 − cos x) / sen²x cerca de 0. Conjugado 1 + cos x: h(x) = 1/(1 + cos x) si 0 < |x| < π; límite 1/2 */
OA.scene('alg-conj', a1Escena({
  clave:'conj', a:0, L:0.5, win:[-2.3, 2.3, -0.3, 2.05], winT:[-2.6, 2.08, -0.3, 2.05], xt:[-2, -1, 1, 2], yt:[0.5, 1, 1.5], ytx:['0{,}5', null, null],
  fn:function(x){ return 1 - Math.cos(x); }, fd:function(x){ return Math.sin(x)*Math.sin(x); }, fg:function(x){ return 1/(1 + Math.cos(x)); },
  xn:1.2, xd:2, xf:-0.7, xg:1.7, XV:-2, pd:[2, 1, 0.4], pi:[-2, -1, -0.4],
  tex:{fn:'y=1-\\cos x', fd:'y=' + A1S + '^{2}x', z:'\\dfrac{0}{0}', ff:'y=h(x)', hu:'\\text{hueco}',
    vn:'\\approx 1{,}42', vd:'\\approx 0{,}83', vf:'\\dfrac{1{,}42}{0{,}83}\\approx 1{,}71', fg:'y=\\dfrac{1}{1+\\cos x}', ad:'0{,}4', ai:'-0{,}4', fl:'\\text{límite: }\\dfrac{1}{2}'},
  TXT:['La curva azul es el numerador: en x igual a cero vale cero.',
    'La curva verde es el denominador: en x igual a cero también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En x igual a cero no está definido: queda un hueco, a la altura un medio.',
    'En la vertical de x igual a menos dos, la altura burdeo es la altura azul dividida por la verde.',
    'Se amplifica por el conjugado, aparece arriba el mismo factor de abajo y se simplifica: la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan a x igual a cero, uno por cada lado: sus alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en x igual a cero.'],
  R:[a1J(['\\text{numerador: }1-\\cos x', '\\text{valor: }\\cos 0=1', '\\text{se reemplaza: }1-\\cos 0=1-1', '\\text{resta: }1-1=0']),
    a1J(['\\text{denominador: }' + A1S + '^{2}x', '\\text{valor: }' + A1S + '0=0', '\\text{se reemplaza: }' + A1S + '^{2}0=0^{2}', '\\text{cuadrado: }0^{2}=0', '\\text{queda }\\dfrac{0}{0}\\text{: no es un número}']),
    a1J(['h(x)=\\dfrac{1-\\cos x}{' + A1S + '^{2}x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }h(x)\\text{?}']),
    a1J(['\\text{en }x=-2\\text{ (calculadora):}', '\\cos(-2)\\approx -0{,}42', '\\text{se reemplaza: }1-(-0{,}42)', '\\text{menos por menos:}', '1-(-0{,}42)=1+0{,}42', '\\text{suma: }1+0{,}42=1{,}42', A1S + '(-2)\\approx -0{,}91', '\\text{cuadrado: }(-0{,}91)^{2}\\approx 0{,}83', '\\text{división: }\\dfrac{1{,}42}{0{,}83}\\approx 1{,}71']),
    a1J(['\\text{si }|x|<\\pi\\text{: }1+\\cos x\\ne 0', '\\text{se amplifica por }1+\\cos x\\text{:}', 'h(x)=\\dfrac{(1-\\cos x)(1+\\cos x)}{' + A1S + '^{2}x\\,(1+\\cos x)}', '\\text{arriba, diferencia de cuadrados:}', '(1-\\cos x)(1+\\cos x)=1-\\cos^{2}x', '\\text{pitagórica: }1-\\cos^{2}x=' + A1S + '^{2}x', '\\text{queda:}', 'h(x)=\\dfrac{' + A1S + '^{2}x}{' + A1S + '^{2}x\\,(1+\\cos x)}', '\\text{si }0<|x|<\\pi\\text{:}', A1S + '^{2}x\\ne 0', '\\text{se simplifica }' + A1S + '^{2}x\\text{:}', 'h(x)=\\dfrac{1}{1+\\cos x}', '\\text{si }0<|x|<\\pi']),
    a1J(['\\text{por la derecha (calculadora):}', 'x=2:\\ \\cos 2\\approx -0{,}416', '\\text{suma: }1+(-0{,}416)=1-0{,}416', '\\text{resta: }1-0{,}416=0{,}584', '\\text{división: }\\dfrac{1}{0{,}584}\\approx 1{,}71', '\\text{(la altura del paso 4, reflejada)}', 'x=1:\\ \\cos 1\\approx 0{,}54', '\\text{suma: }1+0{,}54=1{,}54', '\\text{división: }\\dfrac{1}{1{,}54}\\approx 0{,}65', 'x=0{,}4:\\ \\cos 0{,}4\\approx 0{,}92', '\\text{suma: }1+0{,}92=1{,}92', '\\text{división: }\\dfrac{1}{1{,}92}\\approx 0{,}52', '\\text{por la izquierda, los mismos:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa}', '\\text{(el denominador no vale }0\\text{):}', '\\lim_{x\\to 0}\\dfrac{1}{1+\\cos x}=\\dfrac{1}{1+\\cos 0}', '\\text{valor: }\\cos 0=1', '\\text{suma: }1+1=2', '\\text{queda }\\dfrac{1}{2}', '\\text{misma función si }0<|x|<\\pi\\text{:}', '\\lim_{x\\to 0}h(x)=\\dfrac{1}{2}'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a 1 menos coseno de x, que vale 0 en x igual a 0. Dos: la curva verde y igual a seno al cuadrado de x, que también vale 0 en x igual a 0: reemplazar da cero partido por cero. Tres: la curva burdeo es el cociente h de x, con un hueco en el punto 0 coma un medio; un medio está marcado en el eje vertical. Cuatro: en la vertical x igual a menos 2, la altura azul es 1 coma 42, la verde 0 coma 83 y la burdeo, su cociente, 1 coma 71. Cinco: la curva naranja segmentada y igual a 1 partido por 1 más coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos se acercan a x igual a 0, uno por cada lado, pasando por x igual a 2, 1 y 0 coma 4, con alturas cercanas a 1 coma 71, 0 coma 65 y 0 coma 52; sus alturas se acercan a un medio. Siete: un anillo naranjo rodea el hueco, rotulado límite un medio. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(1-\\cos x\\)</span><span><i class="sw alt"></i> denominador \\(\\operatorname{sen}^{2}x\\)</span><span><i class="sw tan"></i> cociente \\(h(x)\\)</span><span><i class="sw rise"></i> \\(\\dfrac{1}{1+\\cos x}\\) y el límite</span>'
}));
