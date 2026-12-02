/* L31 H01 · límites de funciones trigonométricas por identidades trigonométricas. Tres escenas con el mismo molde (a1Escena, en _alg1.js): un cociente que en a da 0/0, su numerador y su denominador, la función simplificada por una identidad, y el límite */
var A1Q = '\\\\&\\qquad ', A1S = '\\operatorname{sen}';
function a1J(ls){ return ls.join(A1Q); }

/* Escena 1 (alg-idea): f(x) = sen²x / (1 − cos x) cerca de 0. Identidad pitagórica y diferencia de cuadrados: f(x) = 1 + cos x si x ≠ 0; límite 2 */
OA.scene('alg-idea', a1Escena({
  clave:'idea', a:0, L:2, win:[-3.2, 3.2, -0.35, 2.75], winT:[-2.4, 2.4, -0.35, 2.75], xt:[-3, -2, -1, 1, 2, 3], xtT:[-2, -1, 1, 2], yt:[1, 2],
  fn:function(x){ return Math.sin(x)*Math.sin(x); }, fd:function(x){ return 1 - Math.cos(x); }, fg:function(x){ return 1 + Math.cos(x); },
  xn:-1.57, xd:-2.55, xf:2.45, xg:-1.9, XV:1, pd:[1.5, 0.8, 0.3], pi:[-1.5, -0.8, -0.3], xl:1.75, yl:2.25,
  tex:{fn:'y=' + A1S + '^{2}x', fd:'y=1-\\cos x', z:'\\dfrac{0}{0}', ff:'y=f(x)', hu:'\\text{hueco}',
    vn:'\\approx 0{,}71', vd:'\\approx 0{,}46', vf:'\\tfrac{0{,}71}{0{,}46}\\approx 1{,}54', fg:'y=1+\\cos x', ad:'0{,}3', ai:'-0{,}3', fl:'\\lim_{x\\to 0}f(x)=2'},
  TXT:['La curva azul es el numerador: en el origen vale cero.',
    'La curva verde es el denominador: en el origen también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En el origen no está definido: queda un hueco.',
    'En la vertical, la altura burdeo es la altura azul dividida por la verde.',
    'Con dos identidades se simplifica el factor que vale cero: la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan al origen, uno por cada lado: sus alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en el origen.'],
  R:[a1J(['\\text{numerador: }' + A1S + '^{2}x', '\\text{valor: }' + A1S + '0=0', '\\text{se reemplaza: }' + A1S + '^{2}0=0^{2}', '\\text{cuadrado: }0^{2}=0']),
    a1J(['\\text{denominador: }1-\\cos x', '\\text{valor: }\\cos 0=1', '\\text{se reemplaza: }1-\\cos 0=1-1', '\\text{resta: }1-1=0', '\\text{queda }\\tfrac{0}{0}\\text{: no es un número}']),
    a1J(['f(x)=\\dfrac{' + A1S + '^{2}x}{1-\\cos x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }f(x)\\text{?}']),
    a1J(['\\text{en }x=1\\text{ (calculadora):}', A1S + '1\\approx 0{,}84', '\\text{cuadrado: }0{,}84^{2}\\approx 0{,}71', '\\cos 1\\approx 0{,}54', '\\text{resta: }1-0{,}54=0{,}46', '\\text{división: }\\tfrac{0{,}71}{0{,}46}\\approx 1{,}54', '\\text{suma: }1+0{,}54=1{,}54']),
    a1J(['\\text{pitagórica:}', A1S + '^{2}x=1-\\cos^{2}x', '\\text{diferencia de cuadrados:}', '1-\\cos^{2}x', '=(1-\\cos x)(1+\\cos x)', '\\text{si }x\\ne 0\\text{ cerca de }0:', '1-\\cos x\\ne 0', '\\text{se simplifica }1-\\cos x:', 'f(x)=1+\\cos x\\ \\ (x\\ne 0)']),
    a1J(['\\text{por la derecha (calculadora):}', 'x=1{,}5:\\ \\cos 1{,}5\\approx 0{,}07', '\\text{suma: }1+0{,}07=1{,}07', 'x=0{,}8:\\ \\cos 0{,}8\\approx 0{,}70', '\\text{suma: }1+0{,}70=1{,}70', 'x=0{,}3:\\ \\cos 0{,}3\\approx 0{,}96', '\\text{suma: }1+0{,}96=1{,}96', '\\text{por la izquierda, los mismos:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa:}', '\\lim_{x\\to 0}(1+\\cos x)=1+\\cos 0', '\\text{valor: }\\cos 0=1', '\\text{suma: }1+1=2', '\\text{misma función cerca de }0:', '\\lim_{x\\to 0}f(x)=2'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a seno al cuadrado de x, que vale 0 en el origen. Dos: la curva verde y igual a 1 menos coseno de x, que también vale 0 en el origen: reemplazar x por 0 da cero partido por cero. Tres: la curva burdeo es el cociente f de x, seno al cuadrado de x partido por 1 menos coseno de x; en x igual a 0 tiene un hueco, en el punto 0 coma 2, rotulado hueco. Cuatro: en la vertical x igual a 1, la altura azul es 0 coma 71, la verde 0 coma 46 y la burdeo, su cociente, 1 coma 54. Cinco: la curva naranja segmentada y igual a 1 más coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos de la curva se acercan al origen, uno por la derecha y otro por la izquierda, y sus alturas se acercan a 2. Siete: el límite de f de x cuando x tiende a 0 es 2. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(\\operatorname{sen}^{2}x\\)</span><span><i class="sw alt"></i> denominador \\(1-\\cos x\\)</span><span><i class="sw tan"></i> cociente \\(f(x)\\)</span><span><i class="sw rise"></i> \\(1+\\cos x\\) y el límite</span>'
}));

/* Escena 2 (alg-doble): g(x) = sen 2x / sen x cerca de 0. Ángulo doble: g(x) = 2 cos x si x ≠ 0; límite 2 */
OA.scene('alg-doble', a1Escena({
  clave:'doble', a:0, L:2, win:[-3, 3, -2.25, 2.7], winT:[-2.7, 2.7, -2.25, 2.7], xt:[-2, -1, 1, 2], yt:[-2, -1, 1],
  fn:function(x){ return Math.sin(2*x); }, fd:function(x){ return Math.sin(x); }, fg:function(x){ return 2*Math.cos(x); },
  xn:-0.8, xd:2.2, xf:2.6, xg:-2.6, XV:-2.5, pd:[2.2, 1.2, 0.4], pi:[-2.2, -1.2, -0.4], xl:1.6, yl:2.2,
  tex:{fn:'y=' + A1S + '2x', fd:'y=' + A1S + 'x', z:'\\dfrac{0}{0}', ff:'y=g(x)', hu:'\\text{hueco}',
    vn:'\\approx 0{,}96', vd:'\\approx -0{,}60', vf:'\\tfrac{0{,}96}{-0{,}60}=-1{,}6', fg:'y=2\\cos x', ad:'0{,}4', ai:'-0{,}4', fl:'\\lim_{x\\to 0}g(x)=2'},
  TXT:['La curva azul es el numerador: en el origen vale cero.',
    'La curva verde es el denominador: en el origen también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En el origen no está definido: queda un hueco.',
    'En la vertical, la altura burdeo es la altura azul dividida por la verde.',
    'La fórmula del ángulo doble deja a la vista el factor que vale cero; se simplifica, y la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan al origen, uno por cada lado: sus alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en el origen.'],
  R:[a1J(['\\text{numerador: }' + A1S + '2x', '\\text{se reemplaza: }2\\cdot 0=0', '\\text{valor: }' + A1S + '0=0']),
    a1J(['\\text{denominador: }' + A1S + 'x', '\\text{valor: }' + A1S + '0=0', '\\text{queda }\\tfrac{0}{0}\\text{: no es un número}']),
    a1J(['g(x)=\\dfrac{' + A1S + '2x}{' + A1S + 'x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }g(x)\\text{?}']),
    a1J(['\\text{en }x=-2{,}5\\text{ (calculadora):}', '\\text{producto: }2\\cdot(-2{,}5)=-5', A1S + '(-5)\\approx 0{,}96', A1S + '(-2{,}5)\\approx -0{,}60', '\\text{división: }\\tfrac{0{,}96}{-0{,}60}=-1{,}6', '\\cos(-2{,}5)\\approx -0{,}80', '\\text{producto: }2\\cdot(-0{,}80)=-1{,}60']),
    a1J(['\\text{ángulo doble:}', A1S + '2x=2' + A1S + 'x\\cos x', '\\text{si }x\\ne 0\\text{ cerca de }0:', A1S + 'x\\ne 0', '\\text{se simplifica }' + A1S + 'x:', 'g(x)=2\\cos x\\ \\ (x\\ne 0)']),
    a1J(['\\text{por la derecha (calculadora):}', 'x=2{,}2:\\ \\cos 2{,}2\\approx -0{,}59', '\\text{producto: }2\\cdot(-0{,}59)=-1{,}18', 'x=1{,}2:\\ \\cos 1{,}2\\approx 0{,}36', '\\text{producto: }2\\cdot 0{,}36=0{,}72', 'x=0{,}4:\\ \\cos 0{,}4\\approx 0{,}92', '\\text{producto: }2\\cdot 0{,}92=1{,}84', '\\text{por la izquierda, los mismos:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa:}', '\\lim_{x\\to 0}2\\cos x=2\\cdot\\cos 0', '\\text{valor: }\\cos 0=1', '\\text{producto: }2\\cdot 1=2', '\\text{misma función cerca de }0:', '\\lim_{x\\to 0}g(x)=2'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a seno de 2x, que vale 0 en el origen. Dos: la curva verde y igual a seno de x, que también vale 0 en el origen: reemplazar da cero partido por cero. Tres: la curva burdeo es el cociente g de x, seno de 2x partido por seno de x, con un hueco en el punto 0 coma 2. Cuatro: en la vertical x igual a menos 2 coma 5, la altura azul es 0 coma 96, la verde menos 0 coma 60 y la burdeo, su cociente, menos 1 coma 60. Cinco: la curva naranja segmentada y igual a 2 coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos se acercan al origen, uno por cada lado, y sus alturas se acercan a 2. Siete: el límite de g de x cuando x tiende a 0 es 2. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(\\operatorname{sen}2x\\)</span><span><i class="sw alt"></i> denominador \\(\\operatorname{sen}x\\)</span><span><i class="sw tan"></i> cociente \\(g(x)\\)</span><span><i class="sw rise"></i> \\(2\\cos x\\) y el límite</span>'
}));

/* Escena 3 (alg-conj): h(x) = (1 − cos x) / sen²x cerca de 0. Conjugado 1 + cos x: h(x) = 1/(1 + cos x) si x ≠ 0; límite 1/2 */
OA.scene('alg-conj', a1Escena({
  clave:'conj', a:0, L:0.5, win:[-2.3, 2.3, -0.3, 2.05], winT:[-2.08, 2.08, -0.3, 2.05], xt:[-2, -1, 1, 2], yt:[1, 1.5],
  fn:function(x){ return 1 - Math.cos(x); }, fd:function(x){ return Math.sin(x)*Math.sin(x); }, fg:function(x){ return 1/(1 + Math.cos(x)); },
  xn:1.2, xd:1.57, xf:-0.7, xg:1.9, XV:-2, pd:[1.6, 1.1, 0.4], pi:[-1.6, -1.1, -0.4], xl:-1.2, yl:1.8,
  tex:{fn:'y=1-\\cos x', fd:'y=' + A1S + '^{2}x', z:'\\dfrac{0}{0}', ff:'y=h(x)', hu:'\\text{hueco}',
    vn:'\\approx 1{,}42', vd:'\\approx 0{,}83', vf:'\\tfrac{1{,}42}{0{,}83}\\approx 1{,}71', fg:'y=\\dfrac{1}{1+\\cos x}', ad:'0{,}4', ai:'-0{,}4', fl:'\\lim_{x\\to 0}h(x)=\\tfrac{1}{2}'},
  TXT:['La curva azul es el numerador: en el origen vale cero.',
    'La curva verde es el denominador: en el origen también vale cero. Reemplazar da cero partido por cero.',
    'La curva burdeo es el cociente: azul dividida por verde. En el origen no está definido: queda un hueco.',
    'En la vertical, la altura burdeo es la altura azul dividida por la verde.',
    'Se amplifica por el conjugado, aparece arriba el mismo factor de abajo y se simplifica: la curva naranja segmentada coincide con la burdeo, salvo en el hueco.',
    'Dos puntos del cociente se acercan al origen, uno por cada lado: sus alturas se acercan a la altura del hueco.',
    'El límite es la altura del hueco: el valor de la curva naranja en el origen.'],
  R:[a1J(['\\text{numerador: }1-\\cos x', '\\text{valor: }\\cos 0=1', '\\text{se reemplaza: }1-\\cos 0=1-1', '\\text{resta: }1-1=0']),
    a1J(['\\text{denominador: }' + A1S + '^{2}x', '\\text{valor: }' + A1S + '0=0', '\\text{se reemplaza: }' + A1S + '^{2}0=0^{2}', '\\text{cuadrado: }0^{2}=0', '\\text{queda }\\tfrac{0}{0}\\text{: no es un número}']),
    a1J(['h(x)=\\dfrac{1-\\cos x}{' + A1S + '^{2}x}', '\\text{en }x=0\\text{ no está definida:}', '\\text{la gráfica tiene un hueco}', '\\text{¿a qué se acerca }h(x)\\text{?}']),
    a1J(['\\text{en }x=-2\\text{ (calculadora):}', '\\cos(-2)\\approx -0{,}42', '\\text{resta: }1-(-0{,}42)=1{,}42', A1S + '(-2)\\approx -0{,}91', '\\text{cuadrado: }(-0{,}91)^{2}\\approx 0{,}83', '\\text{división: }\\tfrac{1{,}42}{0{,}83}\\approx 1{,}71']),
    a1J(['\\text{se amplifica por }1+\\cos x', '\\text{arriba: }(1-\\cos x)(1+\\cos x)', '\\text{diferencia de cuadrados:}', '=1-\\cos^{2}x', '\\text{pitagórica: }1-\\cos^{2}x=' + A1S + '^{2}x', '\\text{abajo: }' + A1S + '^{2}x\\,(1+\\cos x)', '\\text{si }x\\ne 0\\text{ cerca de }0:', A1S + '^{2}x\\ne 0', '\\text{se simplifica }' + A1S + '^{2}x:', 'h(x)=\\dfrac{1}{1+\\cos x}\\ \\ (x\\ne 0)']),
    a1J(['\\text{por la derecha (calculadora):}', 'x=1{,}6:\\ \\cos 1{,}6\\approx -0{,}03', '\\text{suma: }1+(-0{,}03)=0{,}97', '\\text{división: }\\tfrac{1}{0{,}97}\\approx 1{,}03', 'x=1{,}1:\\ \\cos 1{,}1\\approx 0{,}45', '\\text{suma: }1+0{,}45=1{,}45', '\\text{división: }\\tfrac{1}{1{,}45}\\approx 0{,}69', 'x=0{,}4:\\ \\cos 0{,}4\\approx 0{,}92', '\\text{suma: }1+0{,}92=1{,}92', '\\text{división: }\\tfrac{1}{1{,}92}\\approx 0{,}52', '\\text{por la izquierda, los mismos:}', '\\cos(-x)=\\cos x\\text{ (reflejo)}']),
    a1J(['\\text{sustitución directa}', '\\text{(el denominador no vale }0\\text{):}', '\\lim_{x\\to 0}\\dfrac{1}{1+\\cos x}=\\dfrac{1}{1+\\cos 0}', '\\text{valor: }\\cos 0=1', '\\text{suma: }1+1=2', '\\text{queda }\\tfrac{1}{2}', '\\text{misma función cerca de }0:', '\\lim_{x\\to 0}h(x)=\\tfrac{1}{2}'])],
  aria:'Animación en siete pasos sobre una gráfica. Uno: la curva azul y igual a 1 menos coseno de x, que vale 0 en el origen. Dos: la curva verde y igual a seno al cuadrado de x, que también vale 0 en el origen: reemplazar da cero partido por cero. Tres: la curva burdeo es el cociente h de x, con un hueco en el punto 0 coma un medio. Cuatro: en la vertical x igual a menos 2, la altura azul es 1 coma 42, la verde 0 coma 83 y la burdeo, su cociente, 1 coma 71. Cinco: la curva naranja segmentada y igual a 1 partido por 1 más coseno de x coincide con la burdeo, salvo en el hueco. Seis: dos puntos se acercan al origen, uno por cada lado, y sus alturas se acercan a un medio. Siete: el límite de h de x cuando x tiende a 0 es un medio. Bajo la figura, la frase de cada paso y la cuenta numerada quedan escritas.',
  legend:'<span><i class="sw sec"></i> numerador \\(1-\\cos x\\)</span><span><i class="sw alt"></i> denominador \\(\\operatorname{sen}^{2}x\\)</span><span><i class="sw tan"></i> cociente \\(h(x)\\)</span><span><i class="sw rise"></i> \\(\\dfrac{1}{1+\\cos x}\\) y el límite</span>'
}));
