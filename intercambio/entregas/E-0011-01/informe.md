ENTREGA E-0011-01 · de ChatGPT · 2026-12-02 15:02 UTC
Responde al pedido: P-0011 (pieza 1); cuarta revisión prevista por P-0010.

Qué hice:
Revisé en orden las 156 imágenes de «Ecuaciones cuadráticas» REV05 y la fuente de fórmulas completa, como revisor independiente.
Recalculé el álgebra con SymPy y cotejé los 18 hallazgos de R1, 44 de R2 y 21 de R3 de REV03 contra la nueva versión.
Abrí y leí fuentes académicas. No modifiqué la presentación ni archivos de producción.

Resultado:
- `informe.md`: dictamen, controles y defectos de esta vuelta.
- `conciliacion.md`: disposición individual de los 83 hallazgos previos.
- `recalcular.py` y `cuentas.json`: recálculo reproducible y cobertura por lámina/paso de la fuente.
- `insumos.json`: versiones y huellas SHA-256 de los 156 JPG, la fuente y las instrucciones.

**Dictamen: vuelve a producción.** No encontré discrepancias de resultado en las cuentas; persisten pasos faltantes y defectos visuales, además de límites del insumo que impiden certificar reproducción y editabilidad. Este dictamen no declara aprobación de Óscar.

## Control

Se conservan los 24 controles originales; se añaden los 25–28 vigentes y los cuatro de presentaciones. «No comprobable» figura como **no**, no como sí ni como no aplica.

| # | Respuesta | Evidencia |
|---|---|---|
| 1 | sí | 321 líneas de cálculo verificadas simbólicamente y leídas visualmente; 89 pruebas independientes adicionales; cuentas.json. Las 52 líneas restantes son lecturas, hipótesis y teoría, no cuentas numéricas. |
| 2 | sí | a≠0: L8,63,67; u≠0: L16; k>0: L23; Δ≥0: L67; Δ<0: L86; x>0 y descarte: L44,49; t≥0 y vuelo 0≤t≤7: L104,108,111; jardín 0<x<10 y comprobación: L141,149. |
| 3 | no aplica | No hay sucesiones ni definiciones recursivas. |
| 4 | sí | L3 declara reglas de reales, existencia de raíz principal y área del rectángulo; L80 irracionalidad de √2; L81 construcción y leyes del cuerpo complejo, incluido producto nulo. |
| 5 | no | Los vértices (2,−1), (2,1), (−1,4) y (3,16) aparecen sin cálculo numérico; defectos 10 y 14. |
| 6 | no | L16,92,96,106–107 reúnen operaciones; defectos 7 y 8. |
| 7 | no | L30 extrae factor común sin escribir el producto de cada término; L117 omite el doble cambio de signo; defectos 8 y 11. |
| 8 | no | La raíz doble x=2 no se obtiene línea por línea en L75–76, aunque la identidad es correcta; defecto 10. |
| 9 | sí | L15 anuncia prueba del producto nulo, L23 prueba por factorizar, L63 completar cuadrado, L113 identidad general y L121 justificación del extremo. El soporte visual sigue pendiente, control 13. |
| 10 | no | ≥ y √ preceden a su lectura; f(x), h(t), ≤ y ≈ no tienen lectura completa al primer uso; defecto 12. |
| 11 | no | El rótulo genérico «Curva, coordenadas y valores» no señala qué mirar; L127 está vacía en la imagen; defectos 5 y 16. |
| 12 | no | h±d y d no se señalan en L123–124; falta V=(5,25) en el jardín; defectos 3 y 5. |
| 13 | no | L63–65 no dibuja las piezas 2ax y b del cuadrado; L123–124 no conecta las letras con su figura; defectos 5 y 15. |
| 14 | no | No comprobable con JPG; no se observó reproducción ni secuencia de clics. No se presume fallo de animación: es límite del material autorizado. |
| 15 | no | No comprobable con imágenes fijas; no se midió ritmo ni movimiento. |
| 16 | no aplica | No aparecen diferenciales ni cortes de sólidos. |
| 17 | no aplica | No se estudian sólidos de revolución; las rectas verticales son ejes de simetría, no rotación. |
| 18 | no | Fondos de rótulos interrumpen curvas; hay marcas de ejes demasiado cercanas; defecto 3. |
| 19 | no | L126 muestra literalmente código LaTeX sin dibujar: defecto 1. |
| 20 | no | Hay tarjetas de color, pero L81 tiene texto de tres líneas superpuesto al crédito; defecto 2. |
| 21 | no | Hay A/B/C con pistas y contexto cotidiano en las tres partes (L34,41,44;89,97,104;129,137,140), pero la comprobación compleja sigue en forma equivalente y faltan pasos; defecto 9. |
| 22 | no | Pie EC01 · REV05 y crédito visibles; no se ve logotipo oficial. Logo no bloqueante según régimen vigente. |
| 23 | no | L155 remite a fuentes en notas, no accesibles en JPG; este informe sí aporta fuentes abiertas. Carencia de la pieza no bloqueante en el régimen vigente. |
| 24 | no | En JPG no se declaran los límites de verificación del productor; se explicitan en este informe. Control no bloqueante según régimen vigente. |
| 25 | no | La forma clásica y el dominio concuerdan con OpenStax y Lamar; falta definición verbal clásica en recuadro en L8 (defecto 17). |
| 26 | no | El glosario nuevo L4–5 resuelve muchos símbolos, pero ≥ ya aparece en L3; defecto 12. |
| 27 | sí | Las funciones cuadráticas se representan mediante parábolas, no rectas. No hay definición general de límite ni derivada que requiera otra curva. |
| 28 | no | Solo se entregaron JPG 800×451: no se pudo probar lienzo a 820 px ni móvil. El registro de L127 no muestra valores en esta captura. |
| P1 | no | Editabilidad de textos y ecuaciones nativas: no comprobable sin el PPTX, excluido expresamente por P-0011. El fallo de REV03 no se extrapola automáticamente a REV05. |
| P2 | sí | Fuente formulas.tex presente: 373 líneas de fórmulas repartidas por lámina; cotejadas con las imágenes. No equivale a comprobar notas del PPTX. |
| P3 | sí | L156 dice «Fin» y «Muchas gracias». |
| P4 | no | Equivalencia HTML–PPTX, teclado y móvil: materiales no aportados a esta revisión. |

## Defectos numerados

1. **Lámina 126 · confunde.**
   - Qué dice/muestra: «Si $-\frac{k}{a}$ es positivo…» aparece como código literal al pie.
   - Qué debería verse: Dibujar −k/a como fórmula y leer «menos ka dividido por a».
   - Por qué: E1; el alumno no debe descifrar instrucciones de LaTeX.

2. **Lámina 81 · confunde.**
   - Qué dice/muestra: El aviso «Usamos sin demostrar la construcción del cuerpo complejo…» ocupa tres líneas; la última («No situamos estas raíces en el eje real») invade la franja del crédito.
   - Qué debería verse: Reservar alto para las tres líneas y separar texto, crédito y estado.
   - Por qué: En el JPG original la última línea se superpone al pie; no es una suposición sobre PowerPoint.

3. **Lámina 70–79,97–111,123–124,129–151 · confunde.**
   - Qué dice/muestra: Las etiquetas de coordenadas llevan fondos que ocultan partes de las curvas. En L149–151 (3,21) y (7,21) cortan las ramas, y no se rotula (5,25). En L129–136 la marca −5 queda muy próxima a −2.
   - Qué debería verse: Ubicar etiquetas fuera de la curva mediante líneas guía; conservar el trazo continuo; marcar V=(5,25) y separar marcas de ejes.
   - Por qué: H e I; el dibujo no debe ocultar la forma ni sus máximos. No traslado los porcentajes medidos en REV03 a esta versión.

4. **Lámina 67,69,90–91,106–107,114–116 · confunde.**
   - Qué dice/muestra: Fracciones mucho menores que el resto: por ejemplo L114 paso 8: 4af(x)/(4a)=((2ax+b)²−Δ)/(4a).
   - Qué debería verse: Dar a numerador y denominador letra de exhibición legible; reorganizar tarjetas conservando la regla O10 y sin bajar del 80% del original.
   - Por qué: En los JPG de 800 px estas fracciones son difíciles de leer. No se puede medir porcentaje tipográfico respecto del original con este insumo.

5. **Lámina 123–124 · confunde.**
   - Qué dice/muestra: El desarrollo usa f(h+d), f(h−d) y d, pero la figura solo rotula cortes, vértice y x=5/2.
   - Qué debería verse: Marcar h=5/2, d=1/2, h−d=2 y h+d=3, con dos alturas iguales y segmentos de distancia.
   - Por qué: F7/F8: no se ve en el dibujo la sustitución que se está demostrando; persiste R2-30.

6. **Lámina 17,22,28,52 · paso faltante.**
   - Qué dice/muestra: (x−2)(x−3)=x²−3x−2x+6, sin escribir los cuatro productos individuales.
   - Qué debería verse: Mostrar una vez x·x+x·(−3)+(−2)·x+(−2)(−3), calcular cada producto y luego citar la distributiva enseñada.
   - Por qué: C1/C3: se da por sabido el cálculo de signos de cuatro productos; persiste R2-11.

7. **Lámina 92,96,106–107 · paso faltante.**
   - Qué dice/muestra: L92 pasa de (7±5)/4 a x₁=12/4,x₂=2/4; L96: 1/2−7/2+3 → −3+3; L106: 36−(−28) → 64; L107: (−6±8)/(−2) → 2/(−2),−14/(−2).
   - Qué debería verse: Escribir antes 7+5 y 7−5; (1−7)/2 y −6/2; 36+28; −6+8 y −6−8, respectivamente.
   - Por qué: Separar signos, sumar y simplificar son operaciones distintas; persiste R2-25. Las cuentas finales sí coinciden.

8. **Lámina 16,30–33,41–42 · paso faltante.**
   - Qué dice/muestra: L16: uv/u=0/u → v=0. L30: 2x²−8x → 2x(x−4). L41 simplifica opuestos y suma a la vez.
   - Qué debería verse: L16: v=0/u, luego v=0. L30: 2x·x−2x·4, luego factor común. Separar cancelación y cálculo numérico en los otros casos.
   - Por qué: C1/C3 y control 6: se nombran parcialmente varias operaciones.

9. **Lámina 101–103 · paso faltante.**
   - Qué dice/muestra: «Comprobamos ambas en la forma equivalente (x+1)²+4=0», sin haber escrito ese traslado de −4, ni comprobar en x²+2x+5=0.
   - Qué debería verse: Añadir el traslado explícito y comprobar cada una de −1+2i y −1−2i en el polinomio original, separando productos y signos.
   - Por qué: El resultado es correcto (ver código), pero persiste R1-16/R2-26 y el método que recomienda L154 no se cumple aquí.

10. **Lámina 70–79 · paso faltante.**
   - Qué dice/muestra: L75–76 muestra Δ=0 e identidad (x−2)², y la gráfica ya señala (2,0), pero no obtiene x=2 con sustitución en la fórmula o producto nulo. Las gráficas de L70 y L77 rotulan vértices sin cuenta.
   - Qué debería verse: En caso 2: x=−(−4)/(2·1)=4/2=2, por líneas. Calcular f(2)=−1 y f(2)=1 donde se marcan esos puntos o remitir visiblemente a una cuenta concreta.
   - Por qué: C2: se corrigieron las raíces 1 y 3 en L71–73, pero no todos los números de las figuras tienen origen visible.

11. **Lámina 117 · paso faltante.**
   - Qué dice/muestra: «Definimos h y k para leer la forma f(x)=a(x−h)²+k» tras f(x)=a(x+b/(2a))²−Δ/(4a).
   - Qué debería verse: Escribir x+b/(2a)=x−(−b/(2a))=x−h y −Δ/(4a)=k antes de reemplazar.
   - Por qué: Cambio de signo y sustitución deben verse; persiste R2-28.

12. **Lámina 3,14,104,122,139 · confunde.**
   - Qué dice/muestra: ≥ y √ aparecen en L3; «mayor o igual» llega en L4. f(x), h(t), ≤ y ≈ no se leen completos en su primer uso.
   - Qué debería verse: Añadir «se lee…» en la misma primera aparición; decir «efe de equis», «hache de te», «menor o igual» y «aproximadamente igual».
   - Por qué: D6/control 26: el glosario temprano mejora REV03 pero no cierra todas las primeras apariciones.

13. **Lámina 11–14,70–79 · confunde.**
   - Qué dice/muestra: La gráfica de L11 precede a la presentación de función en L14; se señalan vértices y líneas amarillas de simetría antes de definirlos en la parte 3.
   - Qué debería verse: Presentar función/coordenadas antes de usarlas y explicar brevemente el vértice y la línea de simetría cuando se muestran por primera vez.
   - Por qué: R2-9/R2-21: no basta un rótulo genérico para alguien que empieza.

14. **Lámina 97,104–111 · paso faltante.**
   - Qué dice/muestra: Las figuras señalan (−1,4) y (3,16) sin evaluación visible de f(−1) y h(3).
   - Qué debería verse: Mostrar (−1)²+2(−1)+5=4 y −3²+6·3+7=16, paso a paso, antes de marcar esos números.
   - Por qué: C2: código confirma que son correctos; falta su procedencia para el alumno.

15. **Lámina 63–65,113–122 · confunde.**
   - Qué dice/muestra: Deducción general y extremos son tarjetas algebraicas sin una figura que muestre 2ax, b o el punto mínimo/máximo en esos mismos pasos.
   - Qué debería verse: Acompañar el cuadrado con piezas rotuladas y distinguir interpretación geométrica para longitudes positivas de identidad algebraica general. Para extremo, mostrar parábolas que abren arriba y abajo.
   - Por qué: F7/F8. Los nuevos pasos algebraicos corrigen gran parte de R2-2 y R2-4, pero su puente visual sigue pendiente.

16. **Lámina 127 · confunde.**
   - Qué dice/muestra: «Observa cómo se forma la curva. Los puntos y sus cuentas permanecen», pero el JPG muestra solo ejes y «Registro de valores» vacío.
   - Qué debería verse: Exportar para revisión un estado final con los cinco puntos y sus cuentas, y aportar evidencia de los cuadros/animación si se desea certificar el movimiento.
   - Por qué: La captura no permite revisar el resultado ni probar permanencia. No afirmo que la animación no funcione.

17. **Lámina 8 · menor.**
   - Qué dice/muestra: Se muestran ax²+bx+c=0, coeficientes y exponente mayor, pero no una definición verbal clásica en un recuadro.
   - Qué debería verse: Incluir «Una ecuación cuadrática o de segundo grado es una ecuación que puede escribirse ax²+bx+c=0, con a,b,c reales y a≠0».
   - Por qué: D13: el contenido simbólico coincide con dos fuentes académicas; falta el formato y enunciado clásico exigido.

18. **Lámina 140–141 · confunde.**
   - Qué dice/muestra: El dibujo ya trae lados 10−x en L140; la relación L=10−x se obtiene recién en L141.
   - Qué debería verse: Rotular x y L primero; cambiar a 10−x al obtener esa relación.
   - Por qué: El gráfico adelanta un resultado que se está enseñando a deducir; persiste R2-33a.

19. **Lámina 50,150 · menor.**
   - Qué dice/muestra: «5·8=40 m²» y «3·7=21 m²».
   - Qué debería verse: Si x y L son cantidades: (5 m)(8 m)=40 m² y (3 m)(7 m)=21 m²; si son medidas numéricas en metros, escribir producto=40/producto=21 y después área=40 m²/21 m².
   - Por qué: Precisar la convención evita equiparar un número sin unidades con un área. No es una discrepancia aritmética.

20. **Lámina 54–55,56,99,132 · confunde.**
   - Qué dice/muestra: La esquina de área 9 ya está presente antes de añadirla; alternan nombres «regla del cuadrado aislado», «regla de los dos cuadrados» y «regla del cuadrado positivo».
   - Qué debería verse: Mostrar la esquina ausente y luego añadida; mantener un nombre estable para la misma regla.
   - Por qué: La figura estática anticipa la construcción y los nombres dispersan la referencia al resultado demostrado. No se ha comprobado el orden real de clics.

## Cuentas rehechas

**321 líneas de cálculo de la fuente: 321 coinciden; 0 discrepancias. 89 pruebas independientes: 89 coinciden.** No se equiparan estos contadores a 410 ejercicios: una línea puede incluir dos alternativas o una identidad; las pruebas adicionales contrastan por otro camino lo mismo.

`cuentas.json` registra las 373 líneas no comentadas de formulas.tex: 321 de cálculo y 52 de lectura, definiciones, hipótesis o teoría. Estas 52 se revisaron como enunciados, no se contaron como cuentas. Ninguna línea queda «parser pendiente». La lectura manual de los JPG comprobó que las cuentas y resultados concuerdan con la fuente, pero señaló los pasos intermedios ausentes: igualdad correcta no significa explicación completa.

Por otro camino se comprobaron simbólicamente productos, diferencia de cuadrados, cuadrado de binomio, completar el cuadrado general, las dos ramas de la fórmula y la identidad del vértice. Se hallaron conjuntos completos de raíces de 16 polinomios, incluidos complejos, y se sustituyó cada raíz en su polinomio original. Se recalcularon coordenadas de las nueve familias de curvas y los cinco puntos del ejemplo animado descrito en R1; el estado final de ese ejemplo no es visible en el JPG y no se da por visto. Restricciones de división y positividad se cotejaron explícitamente en el control 2.

Para reproducir, desde el repositorio, con Python y SymPy instalados: `python intercambio/entregas/E-0011-01/recalcular.py`. El script no usa red ni modifica fuentes; escribe solo cuentas.json junto al informe. Las unidades se excluyen del cálculo numérico: su redacción se revisa aparte en el defecto 19.

## Fuentes leídas

Abiertas y leídas el 2-dic-2026; se parafrasean, sin copiar desarrollos:

- OpenStax (Rice University), *College Algebra 2e*, §2.5 «Quadratic Equations», apartados forma estándar, producto nulo, completar cuadrado, fórmula y discriminante: https://openstax.org/books/college-algebra-2e/pages/2-5-quadratic-equations . Comparé ax²+bx+c=0, a≠0, factorización, signo del discriminante y fórmula con L8,15–16,63–88. Coinciden. La clasificación racional/irracional requiere hipótesis de coeficientes racionales; L80 la añade correctamente.
- Paul Dawkins (Lamar University), *Algebra*, §2.5 «Quadratic Equations – Part I», forma estándar, producto nulo, ejemplo de cancelar x y propiedad de raíz: https://tutorial.math.lamar.edu/Classes/Alg/SolveQuadraticEqnsI.aspx . Comparé definición, b/c nulos permitidos, conservación de x=0 y dos signos con L8,21,23–27. Coinciden.
- OpenStax, *College Algebra 2e*, §5.1 «Quadratic Functions», características, forma del vértice y mínimo/máximo: https://openstax.org/books/college-algebra-2e/pages/5-1-quadratic-functions . Comparé L113–126: h=−b/(2a), k=f(h), simetría, extremos y cortes. Coinciden; además demostré por código k=−Δ/(4a).

## No pude comprobar

- El PPTX y sus notas no fueron aportados, por decisión expresa de P-0011. No pude comprobar OMML, editabilidad, grupos, cajas internas, sincronización de notas ni tamaño original de letras. Los defectos técnicos de REV03 quedan **no verificables**, no cerrados ni trasladados como hechos a REV05.
- No hay HTML de esta pieza en el material de P-0011: equivalencia, teclado, adaptación móvil y controles interactivos no comprobados.
- Los JPG son 800×451; no verifican resolución de proyección, fuente tipográfica o ratio mínimo del 80% respecto del PPTX original. Las observaciones de legibilidad corresponden a esos JPG.
- No se comprobó orden de clics, permanencia, fluidez ni cuadros del GIF de L127. No atribuyo movimiento observado a imágenes fijas.
- No medí porcentajes de curva oculta de la nueva versión; las cifras de R3 eran de REV03 y no se reutilizan.

## Usado sin demostrar (y avisado en la pieza)

L3: reglas de los reales, existencia de la raíz principal y fórmula del área rectangular. L80: irracionalidad de √2. L81: construcción del cuerpo complejo, leyes distributivas, conmutatividad, producto nulo y división por no nulos. Este último aviso corrige R1-12, aunque su texto necesita espacio (defecto 2).

## Dudas para Óscar

Ninguna decisión necesaria. Claude puede corregir los hallazgos y depositar otra versión para revisión completa. Los faltantes de formato no justifican pedir originales privados ni publicarlos en el repositorio.
