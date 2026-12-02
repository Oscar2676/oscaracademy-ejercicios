ENTREGA E-0014-01 · de ChatGPT · 2026-12-02 16:08 UTC
Responde al pedido: P-0014, pieza 1 de 43; material de revisión de P-0010.

Qué hice:
Leí las 95 láminas de «Álgebra ·2ªparte ·Tomo1» REV01 en orden, sin editar el material.
Recalculé las cuentas, identidades y conjuntos solución con SymPy, revisé dominios, dibujos y comprensión, y abrí fuentes académicas de dos instituciones.
Preparé una estimación de fusiones O10 con sus límites de comprobación.

Resultado: informe.md, recalcular.py, cuentas.json, O10.md e insumos.json, en intercambio/entregas/E-0014-01/.

**Dictamen: vuelve a producción. Errores matemáticos de resultado encontrados:0.** Las129 comprobaciones coinciden. Se devuelve por pasos faltantes, condiciones pedagógicas, símbolos sin lectura y dibujo insuficiente. No declara aprobación.

## Control

24 preguntas originales +25–28 vigentes +cuatro de presentaciones. «No comprobable» se responde no, sin confundirlo con fallo demostrado.

| # | Respuesta | Evidencia |
|---|---|---|
| 1 | sí | 129 comprobaciones propias coinciden; cálculos, dominios, conjuntos solución y pruebas adicionales en recalcular.py/cuentas.json. Leídas las 95 imágenes. |
| 2 | no | Son correctos x≠2 y x≥2 L10, ramas L11, a≠b L41, tres signos de a L61–62, enteros L74 y escala L79. Falta explicitar t≥0 en L86 y condición de invertibilidad general L19 (D2/D9). |
| 3 | no aplica | Sin definiciones recursivas. |
| 4 | no | Solo los axiomas de orden se declaran explícitamente en L55–56. Otras propiedades usadas sin prueba no se identifican como admitidas (D10). |
| 5 | no | L17 factoriza una diferencia sin desarrollo; L81–82 comprime eliminación, división y sustitución (D1). |
| 6 | no | L29 pasa de 2·0+2 a2; L82 agrupa varias operaciones (D1). |
| 7 | no | Faltan sustituciones/despejes completos en L17,61,82,86 (D1). |
| 8 | no | L66–67 da equivalencias de valor absoluto sin demostrarlas ni ejemplos que separen todos los casos (D10). |
| 9 | no | L17 no anuncia la identidad que usará antes del salto; L55 sí presenta el método de diferencias positivas. D1. |
| 10 | no | ∈,≠,≥,intervalos,∞ y notación inversa aparecen antes de su lectura completa (D3). |
| 11 | no | Franja «Curvas y puntos rotulados» genérica; no dice qué seguir en cada paso. Reproducción no observada (D7). |
| 12 | no | L45–46 habla de secante sin dibujar y L86 de rectángulo sin figura (D4). |
| 13 | no | La factorización de L17 no se ve en la curva; faltan las dos entradas u,v. D4. |
| 14 | no | JPG fijos: no se prueba clic a clic ni permanencia. |
| 15 | no | No se puede medir fluidez/ritmo mediante JPG. |
| 16 | no aplica | Sin diferenciales. |
| 17 | no aplica | Sin rotación. |
| 18 | no | Etiquetas/coordenadas de gráficos muy pequeñas, especialmente L19–24 y31–32 (D5). |
| 19 | sí | Notación matemática visible dibujada; no se infiere editabilidad del archivoPPTX. |
| 20 | sí | Tarjetas de pasos y bloques diferenciados. El color general difiere del fondo oscuro habitual, pero no se lo califica por sí solo de error matemático. |
| 21 | no | Hay A/B/C con pistas, soluciones yC cotidiano por capítulo; faltan dibujos de aplicaciones y pasos (D1/D4). |
| 22 | no | Código ALG2-T01,REV01,estado y crédito visibles; el crédito difiere del literalK7. La marca tipográfica no permite validar el logo oficial (D11). |
| 23 | no | L94 remite a notas/ficha ausentes; este informe sí aporta fuentes abiertas. No bloquea según régimen vigente. |
| 24 | no | Los límites del productor remiten a ficha no recibida L94. Aquí se explicitan los nuestros. No bloqueante. |
| 25 | sí | Unicidad de salida L5 y dominio/recorrido L9–10 coinciden con OpenStax3.1 yLamar FunctionDefn; no hay definición sustituida exclusivamente por «máquina». Inversa necesita condiciones adicionales D2. |
| 26 | no | Lecturas tardías: intervalos y unión enL14 antes deL53–54; D3. |
| 27 | no | L38–41 usa solo recta para presentar tasa promedio general; falta curva no lineal y secante en L45–46 (D4). |
| 28 | no | No se recibió HTML a820/390px. Los gráficos en JPG854px ocupan solo parte del ancho; D5. |
| P1 | no | PPTX no aportado por decisión del pedido: editabilidad/ecuaciones nativas no comprobables. |
| P2 | no | Carpeta recibida:95JPG, sin fuente de fórmulas del productor. Nuestro recálculo no reemplaza esa fuente. |
| P3 | sí | L95:Fin yMuchas gracias. |
| P4 | no | Sin HTML/PPTX no se comprueba equivalencia por lámina/paso. |

## Defectos numerados

1. **Lámina 17 · paso faltante.** Qué dice/muestra: F(v)−F(u)=(v−u)(v+u−2). Qué debería verse: Mostrar (v−1)²−(u−1)², diferencia de cuadrados, factores y reducción; marcar u,v y sus valores. Por qué: No se ha enseñado en esta pieza ese puente; la identidad es correcta.

2. **Lámina 19–24 · confunde.** Qué dice/muestra: «La inversa deshace una función». Qué debería verse: Precisar que existe función inversa sobre el recorrido cuando no se repiten salidas; mostrar por qué2x+1 es uno auno y su recorrido esR. Por qué: El ejemplo es correcto, pero el título sin condición puede generalizarse a todas las funciones.

3. **Lámina 4,6,10–14,19 · confunde.** Qué dice/muestra: Símbolos de conjuntos, flecha ↦, restricciones, intervalos,∞,unión y f⁻¹. Qué debería verse: Dar «se lee…» en el primer uso; leer también las dos condiciones de la definición por partes; no esperar a las páginas53–54. Por qué: El texto de L4 explica pertenencia sin leer toda la expresión; la notación de intervalos llega antes de enseñarse.

4. **Lámina 17,38–41,45–46,86 · confunde.** Qué dice/muestra: Diferencias con u,v; secante en un ejemplo cuadrático; rectángulo de ladosL,W, sin dibujos correspondientes. Qué debería verse: Añadir esos elementos rotulados en su dibujo; para tasa general mostrar curva no lineal, dos puntos y secante, conservando el ejemplo lineal como caso particular. Por qué: F7/F8 y control27; el álgebra no aparece representada y una recta no muestra que la tasa promedio puede cambiar.

5. **Lámina 19–24,31–32,83–84 · confunde.** Qué dice/muestra: Figura de inversa y leyendas/coordenadas en área pequeña de la lámina. Qué debería verse: Ampliar gráficos y texto de puntos/leyenda; conservar fórmula de la curva y marcar puntos antes de desarrollar. Por qué: EnJPG854×480 los rótulos pequeños pierden legibilidad; no se miden puntos tipográficos del original.

6. **Lámina 25–32,42–49,68–79,87–93 · confunde.** Qué dice/muestra: Ejercicio y pista aislados, a veces con gráfico que y a da respuesta final: x≤6 L68 y6≤x≤7 L75. Qué debería verse: Reunir pregunta/pista y desarrollo por clic; presentar el conjunto final al obtenerlo, y conservarlo después. Por qué: La imagen estática anticipa respuestas y fragmenta la lectura. El orden de clics actual no se ha visto; verificarlo al corregir.

7. **Lámina 6–8,11–13,19–24,34–41 · menor.** Qué dice/muestra: Varias páginas sucesivas con dos pasos o un solo resultado, misma figura. Qué debería verse: Aplicar las 20 fusiones candidatas de O10.md:95→73 inicialmente, sujetas a cabida y tipografía original. Por qué: O10. Estimación visual, no reforma ejecutada nicertificación del80%.

8. **Lámina 11–14,28–30,38–41 · confunde.** Qué dice/muestra: «Curvas y puntos rotulados» sirve de franja común a distintas ideas. Qué debería verse: Escribir qué mirar y qué concluir en esa figura concreta: salto en 0, recorrido ausente,tasa entre1y3. Por qué: El rótulo no sustituye la guía de lectura de la animación exigida por F9.

9. **Lámina 29,51–52,59–62,81–82,86 · paso faltante.** Qué dice/muestra: L82: x=3,y=5−3=2 tras2x=6. L86:vt≤120,v30⇒t≤4. Qué debería verse: Separar división, cancelación y sustitución; escribir30t≤120,dividir30>0 y conservar0≤t≤4 para duración física. Por qué: Resultados correctos; no se ve una sola operación por paso y el dominio temporal queda verbal.

10. **Lámina 55–56,65–67 · paso faltante.** Qué dice/muestra: Axiomas de orden avisados; equivalencias de valor absoluto dadas como reglas. Qué debería verse: Avisar qué propiedades de reales/distancia se admiten, o probar por casos u≥0/u<0; presentar también explícitamente |u|≤r conr<0 y las variantes conr0. Por qué: No basta con enumerar las respuestas correctas para cumplir la puerta de rigor/pasoa paso.

11. **Lámina 1–95 · menor.** Qué dice/muestra: Crédito «creado por Óscar Morales León con asistencia IA». Qué debería verse: Usar literal de K7 «Creado por Oscar Morales León asistido por IA.» en próxima versión. Por qué: Consistencia de contrato; el logo oficial no se inventa y su carencia no bloquea.

## Cuentas rehechas

129 comprobaciones: 129 coinciden,0 discrepancias. No se equipara este contador a129 ejercicios: incluye miembros sucesivos, dominios, intervalos, raíces y controles adicionales. Cada comprobación registra lámina, expresión y resultado en cuentas.json. Se leyó el cálculo manualmente a la vista y se rehízo por código independiente; no se usaron notas del productor.

Bloques: f(x)=2x+1, tabla y dominio finito; g y h con dominios; función por partes y recorrido (−∞,1)∪[2,∞); F(x)=(x−1)²+2, mínimo y posibilidad de crecimiento/decrecimiento; inversa y dos composiciones; ejercicios f(4)=10,f(0)=2,no se alcanza3/2,tarifas2000/3500; conversiones2,5m=250cm,72km/h=20m/s,1,75kg=1750g,40min=2/3h y distancia12km; tasas2y4; ecuación de solución3; unión/intersección; inecuaciones x≤3,x<−3; signos del coeficiente y caso0; dominios enteros/racionales; valor absoluto y radios; x≤6,enteros{2,3,4},notas[6,7]; sistema(3,2); puntos/vértices de región triangular, semiplano; presupuesto y lápices0..4.

Las igualdades se comprueban simbólicamente; inecuaciones concretas mediante conjuntos solución exactos. La prueba general de monotonía se comprueba sustituyendo diferencias positivas simbólicas. En signos genéricos del coeficiente y radios absolutos se añaden rejillas racionales finitas: no se declaran demostraciones universales por muestreo. La justificación general de esos casos se leyó por signo/orden y se contrastó con fuentes. Se comprobaron los números de las figuras; no se extrajeron coordenadas de cada píxel ni se certifica reproducción animada.

Reproducir con Python ySymPy: `python intercambio/entregas/E-0014-01/recalcular.py`. Solo escribe cuentas.json en esta carpeta. Las unidades se normalizan a metro,segundo y kilogramo; no son simples números comparados ignorando la unidad.

## O10

Estimación conservadora: **95→73, 22 láminas menos**, mediante 20 grupos enumerados en O10.md. Mantener todas las ideas, preguntas, pasos y figuras; no achicar bajo 80%. Es propuesta visual pendiente de validar con las cajas y tipografía del original: los JPG no contienen sus tamaños. Se proponen hasta 3 pasos por página para no forzar fórmulas ilegibles. No se fusionó ni editó ninguna lámina. La corrección de saltos puede aumentar después el total.

## Fuentes leídas

Abiertas y leídas el 2-dic-2026. Comparación parafraseada, no reproducción:

- OpenStax/Rice University, College Algebra2e, §3.1 «Functions and Function Notation», definición, relación, dominio, recorrido y prueba vertical: https://openstax.org/books/college-algebra-2e/pages/3-1-functions-and-function-notation . Un valor de salida por entrada: coincide con L5–10; la tabla finita y la relación que no es función se comprobaron. L6 «máquina» es título intuitivo y no reemplaza la unicidad afirmada enL5.
- Paul Dawkins/Lamar University, Algebra, §3.4 «The Definition of a Function»: https://tutorial.math.lamar.edu/classes/alg/FunctionDefn.aspx . Definición mediante relación y asociación única; dominio/rango y funciones por partes. Contraste deL5–14: coincide el concepto; la primera lectura de notación sigue pendiente. El intento de abrir /alg/Functions.aspx falló; no se cuenta esa dirección como lectura.
- OpenStax/Rice, College Algebra2e, §2.7 «Linear Inequalities and Absolute Value Inequalities»: https://openstax.org/books/college-algebra-2e/pages/2-7-linear-inequalities-and-absolute-value-inequalities . Contrasté intervalos abiertos/cerrados, unión/intersección, cambio de signo al dividir por negativo y valor absoluto con L53–79. Coinciden resultados y extremos.
- Paul Dawkins/Lamar, Algebra, §2.11 «Linear Inequalities»: https://tutorial.math.lamar.edu/classes/alg/SolveLinearInequalities.aspx . Propiedades de suma y producto por positivos/negativos e intervalos. Segunda comprobación de L55–62 y69–79; la pieza incluye correctamente el caso a0 que no permite dividir.

## No pude comprobar

PPTX no autorizado para el repositorio: no se comprobaron ecuaciones editables, notas, grupos, fuente tipográfica original o porcentaje 80%. Tampoco se aportaron HTML, fuente de fórmulas, ficha de fuentes ni cuadros de animación; no se comprobó teclado,móvil,clics,permanencia o ritmo. Solo hay95 JPG de 854×480; la revisión visual usó contactos identificados por número y los originales para detallesL11,14,19,61. Una fórmula dibujada en unJPG no demuestra que elPPTX sea editable. El logotipo tipográfico visible no permite validar su carácter oficial. El plan O10 no está ejecutado.

## Usado sin demostrar (y avisado en la pieza)

L55–56: axiomas de orden real: suma conserva positividad y producto de positivos positivo. L34 define equivalencia metro/centímetro; otros factores vienen dados por los ejemplos. No se presenta una lista explícita de los restantes fundamentos asumidos; D10 solicita precisar esos avisos. No se penaliza una regla verdadera como error de cálculo por esa carencia.

## Dudas para Óscar

Ninguna. Claude puede corregir el informe sin trasladar preguntas a Óscar. No se piden originales privados.

## Continuación y duplicados

P-0011 y a tiene PR 6 y 7; Claude acusó lectura en intercambio/entregas/E-0011-de-claude.md. No se repite su revisión mientras no haya versión nueva. P-0014: esta entrega cubre solo pieza 01; las piezas02–43 siguen pendientes, no bloqueadas por material. Próxima: algebra-2a-parte-tomo-02-rev01,86 láminas, entrega E-0014-02. No se presenta una nota de estado como revisión completada de esas piezas.
