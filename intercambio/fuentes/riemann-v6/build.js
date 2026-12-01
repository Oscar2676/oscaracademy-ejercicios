const pptxgen = require("pptxgenjs");
const SK = "/root/.claude/skills/synced/18ee1d86-8caa-4f95-b902-97c73e67be60_17eede12-ea23-4920-bc7d-8751b47a0916/pptx";
const { applyTheme } = require(SK + "/scripts/apply_theme.js");
const M = require("./manifest.json");
const THEME = { name: "Pizarra Riemann", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1:"1B2B28", lt1:"FFFFFF", dk2:"1F3B36", lt2:"EEF3F1", accent1:"F2B93B", accent2:"2E7D6B",
            accent3:"E4572E", accent4:"7FB7A4", accent5:"5B6E6A", accent6:"C9D6D2", hlink:"2E7D6B", folHlink:"5B6E6A" } };
(async () => {
const pres = new pptxgen(); pres.layout = "LAYOUT_16x9";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "La integral de Riemann"; pres.author = "Oscar";
const C = pres.SchemeColor;
const img = n => "img/" + n + ".png";

pres.defineSlideMaster({ title: "PORTADA", background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.55, w: 6.2, h: 1.5, fontSize: 44, bold: true, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.2, w: 6.0, h: 0.9, fontSize: 18, color: C.accent4, align: "left", valign: "top", margin: 0 }, text: "" } },
  ] });
pres.defineSlideMaster({ title: "CONTENIDO", background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.8, fontSize: 36, bold: true, color: C.text2, align: "left", valign: "middle", margin: 0 }, text: "" } },
  ],
  slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.25, fontSize: 10, color: C.accent5, align: "right" } });
pres.defineSlideMaster({ title: "CIERRE", background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.45, w: 8.8, h: 0.8, fontSize: 36, bold: true, color: C.background1, align: "left", valign: "middle", margin: 0 }, text: "" } },
  ] });

let uid = 0; const A = (c, o = 0, kind = "fade", gap = 0) => `an_${c}_${o}_${kind}_${gap}_${uid++}`;
const T = (s, text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, color: C.text1, fontSize: 15, valign: "top" }, o));
const BOX = { riemann_sum:[3.6,0.75], lower:[3.6,0.68], upper:[3.6,0.68], criterion:[4.0,0.45], sandwich:[4.2,0.4], ex1:[3.6,0.6], ex2:[3.55,0.8], ex3:[3.55,0.65], ex4:[3.6,0.6], p_lin:[4.0,0.75], p_add:[3.9,0.75], p_mon:[3.9,0.75], p_abs:[3.9,0.8], ftc1:[4.2,0.6], ftc2:[4.2,0.6], a_vol:[3.2,0.7], a_work:[3.2,0.7], a_mean:[3.2,0.75] };
const fx = (s, k, x, y, sc0, name, alt, center) => { const [w, h] = M.f[k]; const bx = Array.isArray(sc0) ? sc0 : BOX[k]; const sc = Math.min(bx[0] / w, bx[1] / h); const W = w * sc, H = h * sc;
  s.addImage({ path: img("f_" + k), x: center ? x - W / 2 : x, y: y - H / 2, w: W, h: H, objectName: name || ("formula_" + k), altText: alt || "Fórmula" }); };
const badge = (s, x, y, d, txt, o = {}) => s.addText(txt, { shape: pres.ShapeType.ellipse, x, y, w: d, h: d, fill: { color: o.fill || C.accent1 }, color: o.color || C.text2, bold: true, fontSize: o.fs || 16, fontFace: "Cambria", align: "center", valign: "middle", margin: 0, objectName: o.name || "badge" });
const card = (s, x, y, w, h, name) => s.addShape(pres.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.08, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: name || "card" });
const add = (sec, title, master = "CONTENIDO") => { const s = pres.addSlide({ masterName: master, sectionTitle: sec }); s.addText(title, { placeholder: "title" }); return s; };

// 1 Portada
pres.addSection({ title: "Introducción" });
let s = add("Introducción", "La integral de Riemann", "PORTADA");
s.addText("Del área bajo la curva al teorema fundamental del cálculo", { placeholder: "body" });
s.addText("∫", { isTextBox: true, x: 6.9, y: 0.4, w: 2.8, h: 4.8, fontSize: 300, fontFace: "Cambria", color: C.accent1, align: "center", valign: "middle", margin: 0, objectName: "glifo_integral" });
s.addNotes("Portada. Recorrido: problema del área, sumas de Riemann, definición, propiedades, teorema fundamental y temas afines.");

// 2 Problema
s = add("Introducción", "El problema del área");
T(s, "Con lados rectos basta la geometría elemental. Bajo una curva, no.", { x: 0.5, y: 1.35, w: 4.3, h: 0.9, fontSize: 18, bold: true, color: C.text2 });
[["1", "Aproximar", "Cubrir la región con figuras simples, como hacía Arquímedes"],
 ["2", "Refinar", "Usar rectángulos cada vez más angostos"],
 ["3", "Pasar al límite", "Riemann (1854) convierte esa idea en una definición rigurosa"]].forEach((r, i) => {
  const y = 2.45 + i * 0.9; badge(s, 0.5, y, 0.5, r[0]);
  T(s, [{ text: r[1], options: { bold: true, breakLine: true } }, { text: r[2], options: { color: C.accent5, fontSize: 14 } }], { x: 1.2, y: y - 0.05, w: 3.6, h: 0.75 }); });
s.addImage({ path: img("fig_area"), x: 5.1, y: 1.35, w: 4.4, h: 3.4, objectName: "fig_area", altText: "Curva y = f(x) con la región entre a y b sombreada" });
s.addNotes("Motivación: no hay fórmula elemental para el área bajo una curva; la estrategia es aproximar, refinar y tomar el límite.");

// 3 Particiones
pres.addSection({ title: "Construcción" });
s = add("Construcción", "Particiones y sumas de Riemann");
s.addImage({ path: img("fig_partition"), x: 0.5, y: 1.3, w: 4.6, h: 3.5, objectName: "fig_particion", altText: "Rectángulos sobre una partición de [a, b]; uno destacado con base Δx y altura f(c)" });
[["1", "Partir el intervalo", "Dividir [a, b] en n subintervalos"],
 ["2", "Elegir un punto", "Un punto de muestra en cada subintervalo"],
 ["3", "Sumar rectángulos", "Base por altura, uno por subintervalo"]].forEach((r, i) => {
  const y = 1.4 + i * 0.8; badge(s, 5.5, y, 0.5, r[0]);
  T(s, [{ text: r[1], options: { bold: true, breakLine: true } }, { text: r[2], options: { color: C.accent5, fontSize: 14 } }], { x: 6.2, y: y - 0.05, w: 3.3, h: 0.7 }); });
card(s, 5.5, 3.85, 4.0, 0.95); fx(s, "riemann_sum", 7.5, 4.325, 0.85, null, "S(f,P) igual a la suma de f(c_i) por delta x_i", true);
s.addNotes("Una suma de Riemann depende de la partición P y de los puntos de muestra c_i.");

// 4 Animación
s = add("Construcción", "Refinar la partición");
[4, 8, 16, 32, 64].forEach(n => s.addImage({ path: img("riemann_" + n), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: "anim_n" + n, altText: `Suma de Riemann de x² en [0, 2] con ${n} rectángulos` }));
const fmt = v => v.toFixed(3).replace(".", ",");
const hd = t => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: "center" } });
const rows = [[hd("n"), hd("Suma Sₙ"), hd("Error")]].concat([4, 8, 16, 32, 64].map(n => [String(n), fmt(M.sums[n]), fmt(M.sums[n] - 8 / 3)].map(t => ({ text: t, options: { align: "center" } }))));
s.addTable(rows, { x: 6.3, y: 1.3, w: 3.2, colW: [0.8, 1.3, 1.1], rowH: 0.36, fontSize: 14, color: C.text1, border: { type: "solid", pt: 0.75, color: THEME.colors.accent6 }, valign: "middle", objectName: "tabla_sumas" });
T(s, [{ text: "Valor exacto: ", options: {} }, { text: "8/3 ≈ 2,667", options: { bold: true, color: C.accent3 } }], { x: 6.3, y: 3.65, w: 3.2, h: 0.35, fontSize: 16 });
T(s, "Al duplicar n, el error baja cerca de la mitad.", { x: 6.3, y: 4.05, w: 3.2, h: 0.55, fontSize: 14, color: C.accent5 });
s.addNotes("ANIMACIÓN: un clic inicia la secuencia n = 4, 8, 16, 32, 64. Sumas por extremo derecho de f(x) = x² en [0, 2].");

// 5 m_i y M_i
s = add("Construcción", "Ínfimo y supremo en un tramo");
s.addImage({ path: img("fig_mM"), x: 0.5, y: 1.3, w: 5.0, h: 3.5, objectName: "fig_mM", altText: "En el tramo de x_{i-1} a x_i se marcan en el eje vertical el valor más bajo m_i, el valor f(c_i) y el más alto M_i" });
const sub = (b, col) => [{ text: b, options: { bold: true, color: col } }, { text: "i", options: { bold: true, color: col, subscript: true } }];
[[sub("m", C.accent2), "el valor más bajo de f en el tramo", C.accent2],
 [[{ text: "f(c", options: { bold: true } }, { text: "i", options: { bold: true, subscript: true } }, { text: ")", options: { bold: true } }], "el valor en el punto elegido", C.accent1],
 [sub("M", C.accent3), "el valor más alto de f en el tramo", C.accent3]].forEach((r, i) => {
  const y = 1.4 + i * 0.62; s.addShape(pres.ShapeType.ellipse, { x: 5.8, y: y + 0.08, w: 0.22, h: 0.22, fill: { color: r[2] }, line: { color: r[2] }, objectName: "punto" });
  T(s, r[0].concat([{ text: ":  " + r[1], options: { color: C.text1 } }]), { x: 6.15, y, w: 3.35, h: 0.4, valign: "middle" }); });
T(s, "Por eso, en cada tramo:", { x: 5.8, y: 3.3, w: 3.7, h: 0.3, fontSize: 14, color: C.accent5 });
card(s, 5.8, 3.65, 3.7, 1.15); fx(s, "mfM", 7.65, 3.98, [3.3, 0.36], null, "m_i menor o igual que f(c_i) menor o igual que M_i", true);
fx(s, "mfM_dx", 7.65, 4.47, [3.45, 0.36], null, "Lo mismo multiplicado por la base delta x_i: tres rectángulos", true);
s.addNotes("Mirar el eje vertical: en el tramo destacado f nunca baja de m_i ni sube de M_i, y f(c_i) queda entre ambos. Al multiplicar por la base Δx_i se obtienen tres rectángulos: el bajo, el del punto elegido y el alto.");


// 5 (añadido): rectángulos sobre el tramo
[["m", "Rectángulo de área m_i por delta x_i"], ["c", "Rectángulo de área f(c_i) por delta x_i"], ["M", "Rectángulo de área M_i por delta x_i"]].forEach((r, i) =>
  s.addImage({ path: img("mM_rect_" + r[0]), x: 0.5, y: 1.3, w: 5.0, h: 3.5, objectName: A(i + 1), altText: r[1] }));

// N Tres rectángulos
s = add("Construcción", "Tres rectángulos, un mismo tramo");
[["m", 0.5], ["c", 3.55], ["M", 6.6]].forEach((r, i) => s.addImage({ path: img("zoom_" + r[0]), x: r[1], y: 1.3, w: 2.9, h: 2.6, objectName: i === 0 ? "zoom_m" : A(i), altText: "Rectángulo del tramo con altura " + r[0] }));
card(s, 0.5, 4.1, 9, 0.85, A(3, 0, "fade", -1)); fx(s, "mfM_dx", 5, 4.525, [6.5, 0.5], A(3, 1), "m_i por delta x_i menor o igual que f(c_i) por delta x_i menor o igual que M_i por delta x_i", true);
s.addNotes("ANIMACIÓN (3 clics). Mismo tramo, misma base Δx_i = 0,88; solo cambia la altura: la más baja m_i, la del punto elegido f(c_i) y la más alta M_i. Base por altura da el área de cada rectángulo: 1,56 ≤ 1,90 ≤ 2,25. En la diapositiva anterior, tres clics dibujan estos mismos rectángulos sobre la curva completa.");

// 6 Tres sumas
s = add("Construcción", "Tres sumas, un mismo orden");
const fm = v => v.toFixed(2).replace(".", ",");
[["L", "sumL", 0.5], ["S", "sumS", 3.55], ["U", "sumU", 6.6]].forEach(r => {
  s.addImage({ path: img("panel_" + r[0]), x: r[2], y: 1.3, w: 2.9, h: 2.6, objectName: "anim_panel_" + r[0], altText: "Rectángulos de la suma " + r[0] });
  fx(s, r[1], r[2] + 1.45, 4.2, [2.6, 0.5], "anim_formula_" + r[0], "Fórmula de " + r[0], true); });
s.addText([{ text: "L = " + fm(M.lsu[0]), options: { color: C.accent4, bold: true } }, { text: "   ≤   " }, { text: "S = " + fm(M.lsu[1]), options: { color: C.accent1, bold: true } }, { text: "   ≤   " }, { text: "U = " + fm(M.lsu[2]), options: { color: "F6A45C", bold: true } }],
  { shape: pres.ShapeType.roundRect, rectRadius: 0.08, x: 0.5, y: 4.55, w: 9, h: 0.5, fill: { color: C.text2 }, color: C.background1, fontSize: 18, fontFace: "Cambria", align: "center", valign: "middle", margin: 0, objectName: "anim_orden" });
s.addNotes("ANIMACIÓN (4 clics): 1) suma inferior con alturas m_i; 2) suma superior con alturas M_i; 3) suma de Riemann con alturas f(c_i), que queda entre ambas; 4) el orden con los valores numéricos. Misma curva y misma partición en los tres dibujos.");


// N Partición
s = add("Construcción", "¿Qué es una partición P?");
["El intervalo de a hasta b", "Partición regular con estacas x_0 a x_5", "Partición con tramos distintos; el más ancho destacado", "Partición más fina, con más estacas"].forEach((alt, i) =>
  s.addImage({ path: img("part_" + i), x: 0.5, y: 1.3 + i * 0.93, w: 9, h: 0.9, objectName: i === 0 ? "part_0" : A(i), altText: alt }));
s.addNotes("ANIMACIÓN (3 clics). Una partición es simplemente una lista de cortes: como clavar estacas para dividir un potrero en tramos. No hace falta que los tramos sean iguales. La norma ‖P‖ es el largo del tramo más ancho: si ‖P‖ es chica, TODOS los tramos son angostos. Afinar la partición es agregar estacas.");


// N De dónde sale U - L
s = add("Construcción", "¿De dónde sale U − L?");
s.addImage({ path: img("ul_boxes"), x: 0.5, y: 1.3, w: 4.6, h: 3.5, objectName: "fig_ul", altText: "Cinco tramos; sobre cada uno una cajita naranja con su área: 0,14; 0,41; 0,30; 0,30 y 0,69" });
const hd5 = t => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: "center" } });
const f2 = v => v.toFixed(2).replace(".", ",");
s.addTable([["tramo", "bajo", "alto", "resta", "área"].map(hd5)]
  .concat(M.ul.map((r, i) => [String(i + 1), f2(r[0]), f2(r[1]), f2(r[2]), f2(r[3])].map((t, j) => ({ text: t, options: { align: "center", bold: j === 4, color: j === 4 ? C.accent3 : C.text1 } }))))
  .concat([[{ text: "Suma de las cinco cajitas:  U − L", options: { colspan: 4, bold: true, align: "right" } }, { text: "1,84", options: { bold: true, align: "center", color: C.accent3 } }]]),
  { x: 5.4, y: 1.3, w: 4.1, colW: [0.8, 0.8, 0.8, 0.85, 0.85], rowH: 0.32, fontSize: 14, color: C.text1, border: { type: "solid", pt: 0.75, color: THEME.colors.accent6 }, valign: "middle", objectName: "tabla_ul" });
T(s, "Cada cajita: (alto − bajo) × ancho del tramo (0,88).", { x: 5.4, y: 3.65, w: 4.1, h: 0.35, fontSize: 14, color: C.accent5 });
card(s, 5.4, 4.15, 4.1, 0.85, A(1, 0, "fade", -1)); fx(s, "diff", 7.45, 4.575, [3.8, 0.62], A(1, 1), "U menos L es la suma de (M_i menos m_i) por delta x_i", true);
s.addNotes("ANIMACIÓN (1 clic muestra la fórmula). U − L no es un número caído del cielo: en cada tramo, la suma superior usa el valor más alto M_i y la inferior el más bajo m_i. La diferencia entre los dos rectángulos es la cajita naranja: alto (M_i − m_i), ancho Δx_i. Ejemplo tramo 5: (2,56 − 1,78) × 0,88 = 0,69. Sumando las cinco cajitas: 0,14 + 0,41 + 0,30 + 0,30 + 0,69 = 1,84. Eso es U − L para la partición de 5 tramos.");

// 7 Criterio epsilon
s = add("Construcción", "El criterio ε, a la vista");
[5, 10, 20, 40].forEach(n => s.addImage({ path: img("eps_" + n), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: "anim_eps" + n, altText: `Con ${n} tramos, la franja naranja U menos L` }));
T(s, [{ text: "La franja naranja es U − L: ", options: { bold: true, color: C.accent3 } }, { text: "la suma de las cajitas. La barra las muestra apiladas. Tope: ε = 0,5." }], { x: 6.2, y: 1.3, w: 3.3, h: 0.75, fontSize: 14 });
const hd2 = t => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: "center" } });
const erows = [[hd2("n"), hd2("‖P‖"), hd2("U − L"), hd2("< ε")]].concat([5, 10, 20, 40].map(n => { const e = M.eps[n]; const ok = e[3] < 0.5;
  return [String(n), fm(e[0]), fm(e[3])].map(t => ({ text: t, options: { align: "center" } })).concat([{ text: ok ? "sí" : "no", options: { align: "center", bold: true, color: ok ? C.accent2 : C.accent3 } }]); }));
s.addTable(erows, { x: 6.2, y: 2.15, w: 3.3, colW: [0.6, 0.9, 1.0, 0.8], rowH: 0.34, fontSize: 14, color: C.text1, border: { type: "solid", pt: 0.75, color: THEME.colors.accent6 }, valign: "middle", objectName: "tabla_eps" });
card(s, 6.2, 4.0, 3.3, 0.9); fx(s, "criterion", 7.85, 4.45, [3.1, 0.5], null, "Para todo épsilon existe P con U menos L menor que épsilon", true);
s.addNotes("ANIMACIÓN: un clic recorre n = 5, 10, 20, 40. La franja naranja es exactamente U − L. Para ε = 0,5 sirve la partición de 20 tramos (‖P‖ = 0,22). Si alguien pide un ε más chico, se afina más: siempre existe una P que sirve. Eso es lo que dice el criterio.");



// N Criterio símbolo por símbolo
s = add("Construcción", "El criterio, símbolo por símbolo");
s.addImage({ path: img("crit_map"), x: 0.5, y: 1.3, w: 4.9, h: 3.6, objectName: "fig_mapa", altText: "Gráfico con cinco marcas numeradas: 1 el tope épsilon, 2 los cortes de la partición, 3 el área verde L, 4 el borde superior U, 5 la franja naranja" });
[["q_all", "cualquier tope que alguien fije", C.text1], ["q_ex", "una forma de cortar: las estacas", C.text1], ["q_L", "área verde: rectángulos bajos", C.accent2], ["q_U", "verde + naranja: rectángulos altos", C.accent3], ["q_lt", "la franja naranja cabe bajo el tope", "C2571A"]].forEach((r, i) => {
  const y = 1.35 + i * 0.72; badge(s, 5.6, y + 0.06, 0.42, String(i + 1), { fill: r[2], color: C.background1, fs: 14, name: A(i + 1, 0, "fade", -1) });
  fx(s, r[0], 6.15, y + 0.27, [1.35, 0.4], A(i + 1, 1, "fade", -1), r[1]);
  T(s, r[1], { x: 7.6, y, w: 1.9, h: 0.55, fontSize: 14, valign: "middle", objectName: A(i + 1, 2) }); });
s.addNotes("ANIMACIÓN (5 clics). Cada símbolo de la fórmula tiene su número en el dibujo. 1: ε es el tope, la raya punteada de la barra. 2: P es la partición, las estacas sobre el eje. 3: L(f,P) es el área verde, los rectángulos bajos. 4: U(f,P) es verde más naranja, los rectángulos altos. 5: U − L es la franja naranja, que apilada en la barra debe quedar bajo el tope. La fórmula completa se lee: para cualquier tope ε, existe una forma de cortar P tal que la franja naranja cabe bajo el tope.");

// N Desafío epsilon
s = add("Construcción", "Para todo ε existe una P");
[0, 1, 2].forEach(i => s.addImage({ path: img("chal_" + i), x: 0.5 + i * 3.05, y: 1.3, w: 2.9, h: 2.7, objectName: i === 0 ? "chal_0" : A(i), altText: `Desafío ε = ${M.chal[i][0]}: basta una partición de ${M.chal[i][1]} tramos` }));
s.addText("Tú eliges el tope ε, por chico que sea. Yo agrego estacas hasta que las cajitas naranjas, apiladas en la barra, queden bajo la raya punteada. Siempre se puede: eso dice la fórmula.",
  { shape: pres.ShapeType.roundRect, rectRadius: 0.08, x: 0.5, y: 4.2, w: 9, h: 0.8, fill: { color: C.background2 }, color: C.text1, fontSize: 15, align: "left", valign: "middle", margin: 12, objectName: A(3) });
s.addNotes("ANIMACIÓN (3 clics): un juego de desafío y respuesta. ε es la marca punteada: el máximo de franja naranja que se tolera. La barra naranja de la derecha es toda la franja U − L junta. Desafío ε = 1: responde la partición de 10 tramos. ε = 0,5: 20 tramos. ε = 0,25: 40 tramos. 'Para todo ε > 0 existe P' significa que este juego siempre lo gana quien afina la partición.");

// 8 Límite
pres.addSection({ title: "Teoría" });
s = add("Teoría", "De las sumas al límite");
s.addImage({ path: img("fig_squeeze"), x: 0.5, y: 1.3, w: 4.6, h: 2.7, objectName: "fig_limite", altText: "Al achicar la norma de P, U baja y L sube hacia el mismo valor, con S siempre entre ambas" });
[["1", "‖P‖ es el ancho del tramo más grande"], ["2", "Si ‖P‖ → 0, la franja U − L desaparece"], ["3", "S queda atrapada entre L y U: las tres llegan al mismo número"]].forEach((r, i) => {
  const y = 1.4 + i * 0.85; badge(s, 5.4, y, 0.5, r[0]); T(s, r[1], { x: 6.1, y: y - 0.05, w: 3.4, h: 0.6, valign: "middle" }); });
s.addShape(pres.ShapeType.roundRect, { x: 0.5, y: 4.15, w: 9, h: 0.9, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: "anim_banda" });
{ const [w, h] = M.f["definition_w"]; const sc = Math.min(6.5 / w, 0.72 / h); s.addImage({ path: img("f_definition_w"), x: 5 - w * sc / 2, y: 4.6 - h * sc / 2, w: w * sc, h: h * sc, objectName: "anim_definicion", altText: "La integral de a a b de f es el límite de las sumas de Riemann cuando la norma de P tiende a cero" }); }
s.addNotes("ANIMACIÓN: un clic muestra la definición. El gráfico usa los mismos números de la diapositiva anterior: U baja, L sube y S queda entre ambas. Ese número común es, por definición, la integral.");


// N Anatomía de la fórmula
s = add("Teoría", "Leer la fórmula, pieza por pieza");
s.addImage({ path: img("fig_partition"), x: 0.5, y: 1.3, w: 4.6, h: 3.5, objectName: "fig_particion_2", altText: "Rectángulo destacado con base delta x_i y altura f(c_i)" });
[["c_dx", "la base de un rectángulo"], ["c_f", "su altura"], ["c_prod", "base por altura: su área"], ["c_sum", "sumar los n rectángulos"], ["c_lim", "tramos cada vez más angostos"], ["c_int", "el número al que llegan las sumas"]].forEach((r, i) => {
  const y = 1.35 + i * 0.6; fx(s, r[0], 5.4, y + 0.25, [1.45, 0.56], A(i + 1, 0, "fade", -1), r[1]);
  T(s, r[1], { x: 7.0, y, w: 2.5, h: 0.5, valign: "middle", objectName: A(i + 1, 1) }); });
s.addNotes("ANIMACIÓN (6 clics): la fórmula se lee de adentro hacia afuera. Δx_i es la base y f(c_i) la altura del rectángulo destacado; su producto es un área. Σ junta las áreas de todos los rectángulos. El límite con ‖P‖ → 0 pide afinar la partición sin parar. La integral es el número al que se acercan esas sumas.");

// N Límite en movimiento
s = add("Teoría", "El límite en movimiento");
M.lim.forEach((r, i) => s.addImage({ path: img("lim_" + r[0]), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: i === 0 ? "lim_0" : A(1, i, "fade", 1100), altText: `Con ${r[0]} tramos, la norma es ${r[1].toFixed(2)} y la suma ${r[2].toFixed(2)}` }));
const hd3 = t => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: "center" } });
s.addTable([[hd3("n"), hd3("‖P‖"), hd3("S"), hd3("falta")]].concat(M.lim.map(r => [String(r[0]), r[1].toFixed(2), r[2].toFixed(3), r[3].toFixed(3)].map(t => ({ text: t.replace(".", ","), options: { align: "center" } })))),
  { x: 6.2, y: 1.3, w: 3.3, colW: [0.55, 0.85, 0.95, 0.95], rowH: 0.34, fontSize: 14, color: C.text1, border: { type: "solid", pt: 0.75, color: THEME.colors.accent6 }, valign: "middle", objectName: "tabla_limite" });
s.addImage({ path: img("lim_inf"), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: A(1, 9, "fade", 1100), altText: "Área lisa bajo la curva con una tirita de alto f(x) y ancho dx: la suma llegó a la integral" });
T(s, [{ text: "‖P‖: ", options: { bold: true, color: C.accent3 } }, { text: "ancho del tramo más ancho (rojo). " }, { text: "S: ", options: { bold: true, color: C.accent3 } }, { text: "suma de las áreas de los rectángulos. " }, { text: "Falta: ", options: { bold: true } }, { text: "lo que le falta a S para llegar a la integral." }], { x: 6.2, y: 3.42, w: 3.3, h: 0.95, fontSize: 14 });
card(s, 6.2, 4.45, 3.3, 0.55); fx(s, "c_int", 7.85, 4.725, [3.0, 0.42], null, "Integral de a a b de f(x) dx", true);
s.addNotes("ANIMACIÓN (1 clic): la partición se afina 4, 8, 16, 32, 64 tramos. En rojo el tramo más ancho, que es ‖P‖. Abajo, el punto rojo S camina hacia la marca de la integral. 'Falta' es la distancia entre S y la integral. Eso es exactamente lo que dice lim ‖P‖→0 de Σ f(c_i)Δx_i.");

// 9 Integrabilidad
s = add("Teoría", "¿Cuándo existe la integral?");
[["Continuas", "Toda función continua en [a, b] es integrable"],
 ["Monótonas", "Integrables aunque tengan infinitos saltos"],
 ["Casi continuas", "Acotadas, con discontinuidades de medida nula (Lebesgue)"],
 ["Contraejemplo: Dirichlet", "1 en racionales y 0 en irracionales: U − L = b − a siempre"]].forEach((r, i) => {
  const x = 0.5 + (i % 2) * 4.6, y = 1.4 + Math.floor(i / 2) * 1.75; card(s, x, y, 4.4, 1.5);
  badge(s, x + 0.25, y + 0.45, 0.6, i < 3 ? "✓" : "✗", i < 3 ? { fill: C.accent2, color: C.background1, fs: 18 } : { fill: C.accent3, color: C.background1, fs: 18 });
  T(s, [{ text: r[0], options: { bold: true, fontSize: 17, breakLine: true } }, { text: r[1], options: { color: C.accent5, fontSize: 14 } }], { x: x + 1.1, y: y + 0.2, w: 3.1, h: 1.1, valign: "middle" }); });
s.addNotes("La franja U − L se puede hacer tan chica como se quiera para funciones continuas, monótonas o con pocas discontinuidades. En la función de Dirichlet la franja nunca se achica: no es integrable Riemann.");


// N Dirichlet
s = add("Teoría", "El contraejemplo de Dirichlet");
[4, 8, 16].forEach((n, i) => s.addImage({ path: img("dir_" + n), x: 0.5, y: 1.3, w: 4.9, h: 3.5, objectName: i === 0 ? "dir_0" : A(1, i, "fade", 1100), altText: `Función de Dirichlet con ${n} tramos: la franja U menos L siempre vale 1` }));
T(s, [{ text: "D(x) = 1", options: { bold: true, color: C.accent2 } }, { text: "  si x es racional (una fracción)", options: { breakLine: true } }, { text: "D(x) = 0", options: { bold: true, color: C.accent3 } }, { text: "  si x es irracional (como √2)" }], { x: 5.7, y: 1.35, w: 3.8, h: 0.7 });
[["1", "En cualquier tramo, por angosto que sea, hay fracciones y hay irracionales"], ["2", "Por eso siempre el más bajo es 0 y el más alto es 1"], ["3", "L = 0 y U = 1: la franja nunca se achica"]].forEach((r, i) => {
  const y = 2.15 + i * 0.72; badge(s, 5.7, y + 0.05, 0.45, r[0], { fs: 14 }); T(s, r[1], { x: 6.3, y, w: 3.2, h: 0.6, fontSize: 14, valign: "middle" }); });
s.addText("No hay un número común: no es integrable según Riemann", { shape: pres.ShapeType.roundRect, rectRadius: 0.08, x: 5.7, y: 4.35, w: 3.8, h: 0.65, fill: { color: C.accent3 }, color: C.background1, bold: true, fontSize: 14, align: "center", valign: "middle", margin: 4, objectName: A(2) });
s.addNotes("ANIMACIÓN (1 clic afina 4, 8, 16 tramos; segundo clic, la conclusión). Dirichlet inventó una función que salta sin parar: vale 1 en las fracciones y 0 en los demás números. Como fracciones e irracionales están mezclados en todas partes, en cada tramo el mínimo es 0 y el máximo es 1. Entonces L = 0 y U = 1 (el largo del intervalo), para cualquier partición. Con ε = 0,5 nadie gana el juego: no existe la integral de Riemann. Esto ya es la demostración.");

// 7 Ejemplo
s = add("Teoría", "Un ejemplo completo");
[["1", "Partición regular", "ex1", 0.8], ["2", "Suma de Riemann", "ex2", 0.72], ["3", "Suma de cuadrados", "ex3", 0.75], ["4", "Límite", "ex4", 0.8]].forEach((r, i) => {
  const y = 1.4 + i * 0.9; badge(s, 0.5, y, 0.5, r[0]);
  T(s, r[1], { x: 1.2, y, w: 1.9, h: 0.5, bold: true, valign: "middle" });
  fx(s, r[2], 3.2, y + 0.25, r[3]); });
s.addShape(pres.ShapeType.roundRect, { x: 7.0, y: 1.4, w: 2.5, h: 3.2, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: "tarjeta_resultado" });
{ const [w, h] = M.f["exint_w"]; const sc = 0.75 / h; s.addImage({ path: img("f_exint_w"), x: 8.25 - w * sc / 2, y: 2.05 - h * sc / 2, w: w * sc, h: h * sc, objectName: "formula_integral", altText: "Integral de 0 a 2 de x al cuadrado" }); }
s.addText("8/3", { isTextBox: true, x: 7.0, y: 2.6, w: 2.5, h: 1.1, fontSize: 60, bold: true, fontFace: "Cambria", color: C.accent1, align: "center", valign: "middle", margin: 0, objectName: "resultado" });
s.addText("≈ 2,667", { isTextBox: true, x: 7.0, y: 3.75, w: 2.5, h: 0.4, fontSize: 16, color: C.accent4, align: "center", margin: 0 });
s.addNotes("Mismo ejemplo de la animación, ahora resuelto con la definición. Se usa la fórmula de la suma de cuadrados n(n+1)(2n+1)/6.");


// N Paso 1
s = add("Teoría", "Paso 1: repartir en partes iguales");
[2, 4, 8].forEach((n, i) => s.addImage({ path: img("p1_" + n), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: i === 0 ? "p1_0" : A(i), altText: `Intervalo de 0 a 2 dividido en ${n} tramos iguales` }));
T(s, [{ text: "El largo total es 2", options: { bold: true, breakLine: true } }, { text: "Se reparte en n tramos iguales, como cortar una tabla de 2 metros en n pedazos", options: { color: C.accent5, fontSize: 14 } }], { x: 6.2, y: 1.35, w: 3.3, h: 1.1 });
card(s, 6.2, 2.6, 3.3, 0.9); fx(s, "ex1", 7.85, 3.05, [3.0, 0.6], null, "Delta x igual a 2 sobre n; x_i igual a 2 i sobre n", true);
T(s, [{ text: "¿Dónde queda el corte número i?", options: { bold: true, breakLine: true } }, { text: "A i pasos de largo Δx desde el 0", options: { color: C.accent5, fontSize: 14 } }], { x: 6.2, y: 3.7, w: 3.3, h: 0.8 });
s.addNotes("ANIMACIÓN (2 clics): n = 2, 4, 8. Cada tramo mide Δx = 2/n. El corte número i está en x_i = i·Δx = 2i/n. Con n = 4: 0,5; 1; 1,5; 2.");

// N Paso 2
s = add("Teoría", "Paso 2: armar la suma");
s.addImage({ path: img("p2"), x: 0.5, y: 1.3, w: 4.6, h: 3.5, objectName: "fig_p2", altText: "Cuatro rectángulos de base 0,5 y alturas 0,25; 1; 2,25 y 4" });
[["Un rectángulo: altura por base", "s2a"], ["Se multiplica", "s2b"], ["Se suman los n; 8/n³ no depende de i y sale de la suma", "s2c"]].forEach((r, i) => {
  const y = 1.3 + i * 1.2; T(s, r[0], { x: 5.4, y, w: 4.1, h: 0.4, fontSize: 14, bold: true, color: C.accent2, valign: "middle", objectName: A(i + 1, 0, "fade", -1) });
  fx(s, r[1], 5.4, y + 0.75, [4.1, 0.62], A(i + 1, 1), r[0]); });
s.addNotes("ANIMACIÓN (3 clics). La altura de cada rectángulo es f(x_i) = (2i/n)² y la base es 2/n. Al multiplicar queda (8/n³)·i². Al sumar todos, el factor 8/n³ es el mismo en cada término, por eso sale fuera de la suma. Comprobación con n = 4: 3,75.");

// N Paso 3a
s = add("Teoría", "Paso 3: la suma de cuadrados");
s.addImage({ path: img("squares"), x: 0.5, y: 1.85, w: 4.6, h: 2.2, objectName: "fig_cuadrados", altText: "Cuadrados de lado 1, 2, 3 y 4 con sus sumas acumuladas 1, 5, 14 y 30, que coinciden con la fórmula" });
card(s, 5.4, 1.3, 4.1, 0.95); fx(s, "sq", 7.45, 1.775, [3.8, 0.62], null, "1 al cuadrado más 2 al cuadrado hasta n al cuadrado es n por n más 1 por 2n más 1 sobre 6", true);
T(s, "Con 1, 2, 3 y 4 cuadrados la fórmula acierta. ¿Y siempre?", { x: 5.4, y: 2.4, w: 4.1, h: 0.5, fontSize: 14 });
T(s, "Efecto dominó (inducción)", { x: 5.4, y: 3.0, w: 4.1, h: 0.3, bold: true, color: C.accent2, objectName: A(1, 0, "fade", -1) });
fx(s, "ind", 5.4, 3.7, [4.1, 0.6], A(1, 1, "fade", -1), "Sumando el cuadrado siguiente se obtiene la misma fórmula con n más 1");
T(s, "Si sirve para n, al agregar el cuadrado siguiente sale la misma fórmula con n + 1. Como sirve para 1, sirve para todos.", { x: 5.4, y: 4.1, w: 4.1, h: 0.8, fontSize: 14, color: C.accent5, objectName: A(1, 2) });
s.addNotes("ANIMACIÓN (1 clic). Primero se comprueba contando cuadraditos: 1, 5, 14, 30. Después la inducción: si la fórmula vale para n, sumando (n+1)² y sacando factor común (n+1) queda (n+1)(n+2)(2n+3)/6, que es la misma fórmula escrita para n+1. Como fichas de dominó: cae la primera y cada una bota a la siguiente.");

// N Paso 3b
s = add("Teoría", "Paso 3: reemplazar y ordenar");
[["s3a", "Se reemplaza la suma de cuadrados por su fórmula"], ["s3b", "8/6 = 4/3, y n³ = n·n·n: una n debajo de cada factor"], ["s3c", "n/n = 1;  (n+1)/n = 1 + 1/n;  (2n+1)/n = 2 + 1/n"]].forEach((r, i) => {
  const y = 1.3 + i * 0.95; fx(s, r[0], 0.5, y + 0.4, [4.5, 0.7], A(i + 1, 0, "fade", -1), r[1]);
  T(s, r[1], { x: 5.4, y, w: 4.1, h: 0.8, fontSize: 14, color: C.accent5, valign: "middle", objectName: A(i + 1, 1) }); });
s.addText([{ text: "Prueba con n = 4:  ", options: { bold: true } }, { text: "(4/3) · 1,25 · 2,25 = 3,75, igual que los cuatro rectángulos" }],
  { shape: pres.ShapeType.roundRect, rectRadius: 0.08, x: 0.5, y: 4.25, w: 9, h: 0.65, fill: { color: C.accent1 }, color: C.text2, fontSize: 15, align: "center", valign: "middle", margin: 6, objectName: A(4) });
s.addNotes("ANIMACIÓN (4 clics). Solo se ordena la fracción: 8/6 se simplifica a 4/3 y el n³ del denominador se reparte, una n para cada uno de los tres factores n, (n+1) y (2n+1). La comprobación con n = 4 da 3,75, lo mismo que se obtuvo sumando rectángulos.");

// N Paso 4
s = add("Teoría", "Paso 4: el límite");
s.addImage({ path: img("p4"), x: 0.5, y: 1.3, w: 4.6, h: 3.5, objectName: "fig_p4", altText: "Los valores de S_n bajan y se pegan a 8/3 cuando n crece" });
const hd4 = t => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, align: "center" } });
s.addTable([[hd4("n"), hd4("1/n"), hd4("Sₙ")], ["10", "0,1", "3,080"], ["100", "0,01", "2,707"], ["1000", "0,001", "2,671"]].map((r, i) => i ? r.map(t => ({ text: t, options: { align: "center" } })) : r),
  { x: 5.4, y: 1.3, w: 4.1, colW: [1.2, 1.4, 1.5], rowH: 0.34, fontSize: 14, color: C.text1, border: { type: "solid", pt: 0.75, color: THEME.colors.accent6 }, valign: "middle", objectName: "tabla_p4" });
T(s, "Cuando n crece sin parar, 1/n se hace nada:", { x: 5.4, y: 2.85, w: 4.1, h: 0.35, fontSize: 14, objectName: A(1, 0, "fade", -1) });
fx(s, "l1", 7.45, 3.5, [2.0, 0.55], A(1, 1), "1 sobre n tiende a 0", true);
s.addShape(pres.ShapeType.roundRect, { x: 5.4, y: 3.95, w: 4.1, h: 0.9, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: A(2, 0, "fade", -1) });
{ const [w, h] = M.f["l2_w"]; const sc = Math.min(3.8 / w, 0.62 / h); s.addImage({ path: img("f_l2_w"), x: 7.45 - w * sc / 2, y: 4.4 - h * sc / 2, w: w * sc, h: h * sc, objectName: A(2, 1), altText: "S_n tiende a 4/3 por 1 por 2, que es 8/3" }); }
s.addNotes("ANIMACIÓN (2 clics). Repartir 1 entre cada vez más gente: a cada uno le toca casi nada. Por eso 1/n → 0, y los paréntesis quedan en 1 y 2. Resultado: (4/3)·1·2 = 8/3. El gráfico muestra las sumas bajando hasta pegarse a 8/3.");

// 8 Propiedades
s = add("Teoría", "Propiedades esenciales");
[["Linealidad", "p_lin", 0.62], ["Aditividad del intervalo", "p_add", 0.72], ["Monotonía", "p_mon", 0.72], ["Valor absoluto", "p_abs", 0.72]].forEach((r, i) => {
  const x = 0.5 + (i % 2) * 4.6, y = 1.35 + Math.floor(i / 2) * 1.8; card(s, x, y, 4.4, 1.6);
  T(s, r[0], { x: x + 0.25, y: y + 0.15, w: 3.9, h: 0.35, bold: true, fontSize: 16, color: C.accent2 });
  fx(s, r[1], x + 2.2, y + 1.0, r[2], null, r[0], true); });
s.addNotes("Las cuatro propiedades se deducen directamente de las sumas de Riemann.");

// 9 TFC
pres.addSection({ title: "Teorema fundamental y más allá" });
s = add("Teorema fundamental y más allá", "El teorema fundamental");
s.addImage({ path: img("ftc_base"), x: 0.4, y: 1.4, w: 4.6, h: 3.22, objectName: "ftc_base", altText: "Gráfica de y = f(t) con a y x marcados" });
s.addImage({ path: img("ftc_area"), x: 0.4, y: 1.4, w: 4.6, h: 3.22, objectName: "anim_ftc_area", altText: "Área acumulada F(x) entre a y x" });
T(s, "Primera parte", { x: 5.3, y: 1.4, w: 4.2, h: 0.3, bold: true, color: C.accent2 });
fx(s, "ftc1", 5.3, 2.05, 0.6, null, "Si F(x) es la integral de a a x de f, entonces F'(x) = f(x)");
T(s, "Segunda parte (regla de Barrow)", { x: 5.3, y: 2.65, w: 4.2, h: 0.3, bold: true, color: C.accent2 });
fx(s, "ftc2", 5.3, 3.3, 0.68, null, "Integral de a a b de f igual a F(b) menos F(a)");
s.addText("Derivar e integrar son operaciones inversas", { shape: pres.ShapeType.roundRect, rectRadius: 0.08, x: 5.3, y: 3.95, w: 4.2, h: 0.67, fill: { color: C.accent1 }, color: C.text2, bold: true, fontSize: 15, align: "center", valign: "middle", margin: 8, objectName: "anim_ftc_mensaje" });
s.addNotes("ANIMACIÓN: un clic hace crecer el área acumulada de izquierda a derecha y luego aparece el mensaje clave. Hipótesis: f continua en [a, b].");

// 10 Temas afines
s = add("Teorema fundamental y más allá", "Temas afines");
[["∞", "Integrales impropias", "Intervalos infinitos o funciones no acotadas, como límite de integrales propias"],
 ["≈", "Integración numérica", "Trapecio y Simpson: sumas mejoradas para calcular con datos"],
 ["dα", "Riemann–Stieltjes", "Integra respecto de otra función; base de la probabilidad"],
 ["μ", "Integral de Lebesgue", "Integra más funciones y se lleva mejor con los límites"]].forEach((r, i) => {
  const x = 0.5 + i * 2.3; card(s, x, 1.35, 2.1, 3.4); badge(s, x + 0.7, 1.6, 0.7, r[0], { fs: 20 });
  T(s, r[1], { x: x + 0.15, y: 2.5, w: 1.8, h: 0.6, bold: true, align: "center", valign: "middle" });
  T(s, r[2], { x: x + 0.15, y: 3.15, w: 1.8, h: 1.5, fontSize: 14, color: C.accent5, align: "left" }); });
s.addNotes("Cuatro extensiones naturales para profundizar según el nivel del curso.");


// N Lebesgue
s = add("Teorema fundamental y más allá", "La integral de Lebesgue, en simple");
s.addImage({ path: img("leb_R"), x: 0.5, y: 1.3, w: 4.4, h: 2.5, objectName: "leb_R", altText: "Riemann: franjas verticales al cortar el eje x" });
s.addImage({ path: img("leb_L"), x: 5.1, y: 1.3, w: 4.4, h: 2.5, objectName: A(1, 0, "fade", -1), altText: "Lebesgue: capas horizontales al cortar el eje y" });
T(s, "Corta el suelo en tramos y levanta un rectángulo en cada uno.", { x: 0.5, y: 3.85, w: 4.4, h: 0.5, fontSize: 14 });
T(s, "Corta la altura en niveles y mide cuánto suelo hay en cada nivel.", { x: 5.1, y: 3.85, w: 4.4, h: 0.5, fontSize: 14, objectName: A(1, 1) });
s.addText([{ text: "Contar plata: ", options: { bold: true } }, { text: "Riemann suma los billetes en el orden en que salen; Lebesgue los junta por valor y cuenta cuántos hay de cada uno. Así logra integrar funciones rebeldes: la de Dirichlet vale 0." }],
  { shape: pres.ShapeType.roundRect, rectRadius: 0.08, x: 0.5, y: 4.42, w: 9, h: 0.72, fill: { color: C.background2 }, color: C.text1, fontSize: 14, align: "left", valign: "middle", margin: 10, objectName: A(2) });
s.addNotes("ANIMACIÓN (2 clics). Las dos integrales dan el mismo número cuando la de Riemann existe. La diferencia es cómo se corta: Riemann corta el eje x; Lebesgue corta el eje y y mide el tamaño del conjunto donde la función alcanza cada nivel. En la función de Dirichlet, las fracciones 'no ocupan lugar' (medida cero), por eso su integral de Lebesgue es 0.");

// 11 Aplicaciones
s = add("Teorema fundamental y más allá", "Aplicaciones");
[["Volumen de revolución", "Discos de radio f(x) apilados a lo largo del eje", "a_vol"],
 ["Trabajo de una fuerza variable", "Fuerza por desplazamiento, tramo a tramo", "a_work"],
 ["Valor medio", "La altura del rectángulo de igual área", "a_mean"]].forEach((r, i) => {
  const y = 1.35 + i * 1.2; card(s, 0.5, y, 9, 1.05); badge(s, 0.75, y + 0.275, 0.5, "∫");
  T(s, [{ text: r[0], options: { bold: true, fontSize: 16, breakLine: true } }, { text: r[1], options: { color: C.accent5, fontSize: 14 } }], { x: 1.5, y: y + 0.17, w: 4.3, h: 0.75 });
  fx(s, r[2], 7.6, y + 0.525, 0.68, null, r[0], true); });
s.addNotes("En todos los casos la receta es la misma: trocear, aproximar, sumar y pasar al límite.");


// N Volumen
const rrow = (s, y, title, desc, fk, alt) => { T(s, [{ text: title, options: { bold: true, breakLine: true } }, { text: desc, options: { color: C.accent5, fontSize: 14 } }], { x: 6.2, y, w: 3.3, h: 0.55 });
  fx(s, fk, 7.85, y + 0.88, [3.2, 0.58], null, alt, true); };
s = add("Teorema fundamental y más allá", "Volumen: una pila de discos");
["La región bajo la curva", "Un disco de radio f(c_i) y grosor delta x", "Sólido aproximado con 6 discos", "Sólido aproximado con 20 discos", "Sólido de revolución liso"].forEach((alt, i) =>
  s.addImage({ path: img("vol_" + i), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: i === 0 ? "vol_0" : A(i), altText: alt }));
rrow(s, 1.3, "Una rodaja", "Área del círculo por grosor", "v_disk", "pi por f(c_i) al cuadrado por delta x");
rrow(s, 2.5, "Se apilan las rodajas", "Como rodajas de un queso", "v_sum", "V aproximadamente la suma de los discos");
rrow(s, 3.7, "Rodajas cada vez más finas", "La suma se vuelve integral", "a_vol", "V igual a pi por la integral de f al cuadrado");
s.addNotes("ANIMACIÓN (4 clics): la región gira alrededor del eje x; una rodaja es un disco de radio f(c_i) y grosor Δx, con volumen π·radio²·grosor; 6 discos; 20 discos; el sólido liso. Los volúmenes aproximados 20,46 y 20,41 se pegan al valor exacto 20,41.");

// N Arandelas
s = add("Teorema fundamental y más allá", "Volumen entre dos curvas");
s.addImage({ path: img("wash_0"), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: "wash_0", altText: "Región entre las curvas f y g con una tirita vertical" });
s.addImage({ path: img("wash_1"), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: A(1), altText: "Sólido hueco formado por arandelas" });
T(s, [{ text: "Al girar queda un tubo curvo", options: { bold: true, breakLine: true } }, { text: "Hueco por dentro, como una cañería que se ensancha", options: { color: C.accent5, fontSize: 14 } }], { x: 6.2, y: 1.35, w: 3.3, h: 0.9 });
T(s, [{ text: "Cada rodaja es una arandela", options: { bold: true, breakLine: true } }, { text: "Disco grande (radio f) menos disco chico (radio g)", options: { color: C.accent5, fontSize: 14 } }], { x: 6.2, y: 2.45, w: 3.3, h: 0.9 });
card(s, 6.2, 3.65, 3.3, 1.0); fx(s, "v_wash", 7.85, 4.15, [3.1, 0.6], null, "V igual a pi por la integral de f al cuadrado menos g al cuadrado", true);
s.addNotes("ANIMACIÓN (1 clic): la región entre f (arriba) y g (abajo) gira alrededor del eje x. Cada tirita vertical forma una arandela: área π·f² menos π·g², por el grosor. Sumando arandelas infinitamente finas: V = π∫(f² − g²)dx.");

// N Trabajo
s = add("Teorema fundamental y más allá", "Trabajo de una fuerza que cambia");
["Fuerza constante: el trabajo es un rectángulo F por d", "Fuerza variable con 4 tramos", "Fuerza variable con 16 tramos", "El trabajo es el área bajo la curva de fuerza"].forEach((alt, i) =>
  s.addImage({ path: img("work_" + i), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: i === 0 ? "work_0" : A(i), altText: alt }));
rrow(s, 1.3, "Si la fuerza no cambia", "Fuerza por distancia", "w_const", "W igual a F por d");
rrow(s, 2.5, "Si cambia, por tramitos", "En cada uno casi no cambia", "w_sum", "W aproximadamente la suma de F(c_i) por delta x");
rrow(s, 3.7, "Tramitos cada vez más cortos", "La suma se vuelve integral", "a_work", "W igual a la integral de F(x) dx");
s.addNotes("ANIMACIÓN (3 clics). Empujar una carretilla por un camino con subidas y bajadas: la fuerza cambia según el tramo. Con fuerza pareja, trabajo = fuerza × distancia (un rectángulo). Si la fuerza cambia, se parte el camino en tramitos donde casi no cambia, se calcula el trabajo de cada uno y se suma. Con tramitos infinitamente cortos: W = ∫F(x)dx, el área bajo la curva de fuerza.");

// N Valor medio
s = add("Teorema fundamental y más allá", "Valor medio: emparejar el terreno");
["Área bajo la curva", "Los tramos sobre el promedio rellenan los que están por debajo", "Rectángulo de altura promedio con la misma área"].forEach((alt, i) =>
  s.addImage({ path: img("mean_" + i), x: 0.5, y: 1.3, w: 5.4, h: 3.6, objectName: i === 0 ? "mean_0" : A(i), altText: alt }));
T(s, [{ text: "La misma tierra, pero pareja", options: { bold: true, breakLine: true } }, { text: "Se sacan los cerros y se rellenan las hondonadas: queda un rectángulo con la misma área", options: { color: C.accent5, fontSize: 14 } }], { x: 6.2, y: 1.35, w: 3.3, h: 1.15 });
card(s, 6.2, 2.65, 3.3, 0.85); fx(s, "mean_eq", 7.85, 3.075, [3.1, 0.5], null, "Altura promedio por base igual a la integral", true);
T(s, "Despejando la altura:", { x: 6.2, y: 3.65, w: 3.3, h: 0.3, fontSize: 14, color: C.accent5 });
fx(s, "a_mean", 7.85, 4.4, [3.2, 0.7], null, "f barra igual a la integral dividida por b menos a", true);
s.addNotes("ANIMACIÓN (2 clics). El valor medio es la altura a la que queda el terreno si se empareja: la tierra de los cerros (rojo) rellena las hondonadas (rayado). El rectángulo final tiene la misma área que había bajo la curva: altura × base = integral. Por eso la altura media es la integral dividida por el largo (b − a): 8,40 / 4,4 = 1,91.");

// 12 Cierre
s = add("Teorema fundamental y más allá", "Ideas clave", "CIERRE");
[["1", "La integral es un límite de sumas", "Rectángulos cada vez más finos bajo la curva"],
 ["2", "Existe para funciones “casi continuas”", "Continuas, monótonas y mucho más"],
 ["3", "Se calcula con primitivas", "El teorema fundamental une derivada e integral"]].forEach((r, i) => {
  const y = 1.6 + i * 1.15; badge(s, 0.6, y, 0.6, r[0], { fs: 20 });
  s.addText([{ text: r[1], options: { bold: true, fontSize: 20, color: C.background1, breakLine: true } }, { text: r[2], options: { fontSize: 15, color: C.accent4 } }], { isTextBox: true, x: 1.5, y: y - 0.1, w: 6.2, h: 0.85, margin: 0, valign: "top" }); });
s.addText("∫", { isTextBox: true, x: 7.6, y: 1.2, w: 2, h: 3.8, fontSize: 220, fontFace: "Cambria", color: C.accent1, align: "center", valign: "middle", margin: 0, objectName: "glifo_integral" });
s.addNotes("Cierre con las tres ideas que el estudiante debe llevarse.");

await pres.writeFile({ fileName: "base.pptx" });
await applyTheme("base.pptx", THEME);
})();
