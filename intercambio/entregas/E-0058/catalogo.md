ENTREGA E-0058 · de ChatGPT · 2026-12-04 17:16 UTC
Responde al pedido: P-0058

Qué hice:
Clasifiqué los hallazgos de los 43 informes E-0014, las 10 fichas E-0002 y E-0001:54 piezas.
Separé errores matemáticos, recurrencias y verificaciones técnicas pendientes, con trazabilidad al informe y a su commit.
Ordené los tipos por frecuencia de piezas × gravedad y propuse comprobaciones previas; no cambié piezas ni el prompt maestro.

Resultado:
`catalogo.md`, `catalogo.json` (un objeto por tipo, mismos datos), `evidencias.json` (hallazgos y fuentes completas) y `validar.py` (recuento reproducible).

**Dictamen: catálogo entregado para revisión de Claude y redacción de v3 por Óscar/Claude. No acredita que las piezas hayan sido corregidas, pasen la puerta o estén aprobadas.**

## Todos los errores matemáticos registrados en las 43 presentaciones

**28 afirmaciones distintas en 9 presentaciones**, incluidas formulaciones falsas por hipótesis omitidas. Las repeticiones de la misma afirmación en un resumen se agrupan. L35/38 de Estadística es una sola falla repetida; los tres casos de normal se distinguen por sus parámetros. «Pendiente» significa sin corrección recibida/verificada, no que se haya inspeccionado el taller privado.

| ID | Pieza | Lámina(s) | Hallazgo y criterio de cierre | Estado | Evidencia |
|---|---|---|---|---|---|
| M-001 | E-0014-02 | 70 | −10 y10 se describen con magnitudes diferentes. → Magnitudes iguales a10; signos opuestos. | pendiente | [E-0014-02:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L54) |
| M-002 | E-0014-08 | 39–41 | Cualquier h≠0 para g:[−3,3] en0. → Exigir h∈[−3,3]\{0}; no evaluar g(4). | pendiente | [E-0014-08:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L54) |
| M-003 | E-0014-24 | 15–16 | Dos sumandos para (AB)12 y(BA)12 tras definición general. → Anunciar caso2×2 o usar suma completa y tamaños compatibles; E13E32=E12 en3×3. | pendiente | [E-0014-24:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L54) |
| M-004 | E-0014-26 | 8 | 8/3=2,667. → 8/3≈2,667. | pendiente | [E-0014-26:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L58) |
| M-005 | E-0014-26 | 7–8 | Filas0,042+0,292+0,792+1,542 con total2,667. → Las cifras impresas suman2,668; separar columna exacta y aproximaciones. | pendiente | [E-0014-26:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L58) |
| M-006 | E-0014-26 | 12 | 3,083×0,5=1,542. → Producto visible1,5415≈1,542; exacto37/24. | pendiente | [E-0014-26:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L58) |
| M-007 | E-0014-26 | 11/21 | f(c_i)Δx llamado área de rectángulo para f arbitraria. → Contribución con signo; área geométrica solo si f≥0. Para f=−1, integral−1 y área1. | pendiente | [E-0014-26:2](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L60) |
| M-008 | E-0014-35 | 35/38 | X=número de caras0,1,2 con abscisas1,2,3. → Barras en0,1,2; distinguir conteos1,2,1 de probabilidades1/4,1/2,1/4. | pendiente | [E-0014-35:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L58) |
| M-009 | E-0014-35 | 40 | Poissonλ2 con abscisas1…6 y alturas14,27,… sin escala adecuada. → Soporte0…5 para las seis barras citadas; probabilidades o porcentajes rotulados y cola indicada. | pendiente | [E-0014-35:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L58) |
| M-010 | E-0014-35 | 42 | Uniforme[0,10], densidad0,1, dibujada como cinco barras en1…5 de altura1. → Rectángulo0…10 de altura0,1; área1 y región2…5 de área0,3. | pendiente | [E-0014-35:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L58) |
| M-011 | E-0014-35 | 45 | Bin(100;0,5), media50, figura centrada en4. → Caso centrado en50,σ5,corte55,5; cualquier esquema debe declararse y acompañar al caso numérico. | pendiente | [E-0014-35:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L58) |
| M-012 | E-0014-36 | 21 | Normalμ0,σ1, marcador central a la derecha de5. → Centro enμ=0; eje graduado común coherente. | pendiente | [E-0014-36:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L58) |
| M-013 | E-0014-36 | 22 | Normalμ2,σ1, marcador central a la derecha de5. → Centro enμ=2; eje graduado común coherente. | pendiente | [E-0014-36:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L58) |
| M-014 | E-0014-36 | 23 | Normalμ2,σ1,7, marcador central a la derecha de5. → Centro enμ=2; eje graduado común coherente. | pendiente | [E-0014-36:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L58) |
| M-015 | E-0014-39 | 29 | y=±(b/a)√(x²−a²) pasa por = a ±(b/a)x. → Separar aproximación de ordenadas y ecuaciones exactas de las asíntotas; demostrar diferencia→0. | pendiente | [E-0014-39:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L22) |
| M-016 | E-0014-39 | 17–18 | tanθ=\|A\|/\|B\| y cosθ positivo para inclinación usual sin restricción. → Ángulo agudo explícito o valores absolutos y casos; en135° tanθ=−1. | pendiente | [E-0014-39:2](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L23) |
| M-017 | E-0014-40 | 4 | Valor exacto:8/3=2,667. → Conservar8/3 exacto; decimal con≈. | pendiente | [E-0014-40:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L22) |
| M-018 | E-0014-40 | 8 | Todo refinamiento achica estrictamente la norma. → La norma no aumenta; subdividir solo uno de dos intervalos máximos puede dejarla igual. | pendiente | [E-0014-40:2](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L23) |
| M-019 | E-0014-40 | 24 | Monotonía de integral sin orden de extremos ni integrabilidad. → f≤g integrables y a≤b; con1→0,f0,g1 se invierte la comparación. | pendiente | [E-0014-40:3](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L24) |
| M-020 | E-0014-40 | 24 | Desigualdad de valor absoluto sin orden de extremos. → a≤b para \|∫f\|≤∫\|f\|; con1→0,f1 resulta1≤−1, falso. | pendiente | [E-0014-40:3](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L24) |
| M-021 | E-0014-40 | 25 | TFC: F′=f sin continuidad junto al enunciado. → Declarar continuidad (y primitiva en la segunda parte); escalón en1/2 da acumulación sin derivada allí. | pendiente | [E-0014-40:3](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L24) |
| M-022 | E-0014-43 | 6/11/15/18/20 | ln2=0,693 → Usar≈para el decimal, conservando expresión exacta. El decimal a tres lugares sí es correcto. | pendiente | [E-0014-43:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L21) |
| M-023 | E-0014-43 | 10/11/15/20 | ln3=1,099 → Usar≈para el decimal, conservando expresión exacta. El decimal a tres lugares sí es correcto. | pendiente | [E-0014-43:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L21) |
| M-024 | E-0014-43 | 3/11/15/20 | ln6=1,792 → Usar≈para el decimal, conservando expresión exacta. El decimal a tres lugares sí es correcto. | pendiente | [E-0014-43:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L21) |
| M-025 | E-0014-43 | 18/20 | ln8=2,079 → Usar≈para el decimal, conservando expresión exacta. El decimal a tres lugares sí es correcto. | pendiente | [E-0014-43:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L21) |
| M-026 | E-0014-43 | 20 | ln(1/2)=−0,693 → Usar≈para el decimal, conservando expresión exacta. El decimal a tres lugares sí es correcto. | pendiente | [E-0014-43:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L21) |
| M-027 | E-0014-43 | 10 | 77/60=1,283 → Usar≈para el decimal, conservando expresión exacta. El decimal a tres lugares sí es correcto. | pendiente | [E-0014-43:1](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L21) |
| M-028 | E-0014-35 | 20 | Porcentajes95/99,7 de la regla normal sin señalar también su carácter aproximado. → Usar≈también para95/99,7%; no son probabilidades exactas de dos/tres desviaciones. | pendiente | [E-0014-35:5](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L75) |

Las discrepancias por precisión oculta de Riemann L6/L9 y Logaritmos L10 se catalogan como trazabilidad (D correspondiente), conforme a los informes; no se convierten en errores del cálculo interno. Tampoco son errores las cuentas correctas que solo necesitan pasos, las hipótesis bien declaradas ni una imagen permitida por O11. Los otros 34 informes E-0014 no registran errores matemáticos; eso no constituye una garantía nueva sobre originales o estados no vistos.

## Cómo se cuentan y ordenan los defectos

Corte: 2026-12-04 17:16 UTC; main `53963d641bb86bd3f1846946d02649a8cb2c38c3`;43 ramas E-0014 y 11 fichas de main. Se contrastaron las 50 ramas de entrega y50 PR abiertos: no había otra E-0058 ni acuse suyo.

Unidad: una incidencia es un par **hallazgo documental/tipo**. Se clasificaron 382 registros y se apartaron 9 observaciones que exigen verificar clics/notas/estado histórico, sin defecto probado. Si un párrafo señala símbolos en diez láminas cuenta una incidencia; no se inventan diez fallos ni se cuentan los 32 controles como32 defectos. Si un hallazgo comprende dos tipos, aparece una vez en cada tipo; la suma entre tipos no es el número de hallazgos únicos. En las hojas HTML se usan sección/escena en vez de lámina.

La frecuencia total es por tanto un **mínimo de incidencias documentadas**, reproducible desde evidencias.json; el número exacto de apariciones por lámina/clic no se puede recuperar de estos informes agregados. No se presenta ese mínimo como un censo completo de las piezas. Gravedad: error matemático4, paso faltante3, confunde2, menor1. Puntuación = piezas distintas × peso; desempate por piezas, incidencias y código interno. Se conservan también tipos de una sola pieza, señalados como aislados.

Los TOP10 son prioridad dentro de este método, no una medición de minutos de Óscar; cualquier error matemático debe resolverse antes de entregar una pieza aunque su frecuencia sea baja.

## Catálogo ordenado

| Prioridad | Código | Defecto | Piezas /54 | Incidencias mínimas | Gravedad | Puntuación |
|---|---|---|---:|---:|---|---:|
| TOP10 | D-001 | Operaciones y comprobaciones comprimidas | 52 | 54 | paso faltante | 156 |
| TOP10 | D-002 | Cantidades nombradas sin correspondencia en la figura | 53 | 54 | confunde | 106 |
| TOP10 | D-003 | Dominios, casos o condiciones incompletos | 35 | 41 | paso faltante | 105 |
| TOP10 | D-004 | Fundamento no demostrado ni admitido con precisión | 34 | 39 | paso faltante | 102 |
| TOP10 | D-005 | Símbolos o términos sin lectura en su primer uso | 44 | 44 | confunde | 88 |
| TOP10 | D-006 | Gráficos y rótulos pequeños o mal distribuidos | 41 | 42 | confunde | 82 |
| TOP10 | D-007 | Guía visual genérica o incompleta | 27 | 27 | confunde | 54 |
| TOP10 | D-008 | Práctica A/B/C incompleta o ausente | 18 | 18 | paso faltante | 54 |
| TOP10 | D-009 | Giro, pivote o cotas técnicas incompletos | 22 | 22 | confunde | 44 |
| TOP10 | D-010 | Crédito distinto del literal o ausente en parte de la pieza | 40 | 40 | menor | 40 |
| — | D-011 | Matemática auxiliar como texto lineal | 19 | 19 | confunde | 38 |
| — | D-012 | Tolerancia numérica cambia un caso matemático exacto | 9 | 9 | error matemático | 36 |
| — | D-013 | Secuencia contigua fragmentada entre láminas | 34 | 34 | menor | 34 |
| — | D-014 | Recurrencia sin primeros términos u origen explícitos | 9 | 9 | paso faltante | 27 |
| — | D-015 | Afirmación general falsa fuera de hipótesis omitidas | 6 | 7 | error matemático | 24 |
| — | D-016 | Aproximación escrita como igualdad exacta | 5 | 5 | error matemático | 20 |
| — | D-017 | Ficha accesible de fuentes y límites incompleta | 18 | 28 | menor | 18 |
| — | D-018 | Definición clásica insuficiente o sustituida por intuición | 6 | 7 | paso faltante | 18 |
| — | D-019 | Diferencial sin representación completa en eje y región | 6 | 6 | confunde | 12 |
| — | D-020 | Logotipo oficial ausente en la hoja inspeccionada | 11 | 11 | menor | 11 |
| — | D-021 | Código, versión o estado visibles incompletos | 11 | 11 | menor | 11 |
| — | D-022 | Cierre sin Fin y Muchas gracias | 9 | 9 | menor | 9 |
| — | D-023 | Bloques extensos sin panel por idea | 4 | 4 | confunde | 8 |
| — | D-024 | Datos, modelo o error numérico sin interpretación suficiente | 4 | 4 | confunde | 8 |
| — | D-025 | Gráfico incompatible con soporte, centro o escala | 2 | 2 | error matemático | 8 |
| — | D-026 | Interpretación de signos o magnitudes contradice la cuenta | 2 | 2 | error matemático | 8 |
| — | D-027 | Cuenta visible irreproducible por precisión oculta | 3 | 3 | confunde | 6 |
| — | D-028 | Figura recortada en la exportación revisada | 1 | 1 | confunde | 2 |
| — | D-029 | Registro anuncia destino antes de llegar el objeto | 1 | 1 | confunde | 2 |

### D-001 · Operaciones y comprobaciones comprimidas

**TOP10** · recurrente. 52 piezas; 54 incidencias mínimas. Gravedad: paso faltante (peso3); puntuación156.

Reglas: C1, C2, C3, C4, C6, L3; controles: 5, 6, 7, 8, 21.

Ejemplos:
- [E-0014-01 · Lámina 17](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L54) (E-0014-01:1).
- [E-0014-02 · Láminas13,16–17,23,27,30,34,43–49,59–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L60) (E-0014-02:4).
- [E-0014-03 · Láminas9–18,33–38,41,46–49,54–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L56) (E-0014-03:2).

**Verificación antes de Óscar:** Código: exigir identificador, operación nombrada y expresiones anterior/siguiente en cada paso; comprobar equivalencia simbólica bajo dominio. Criterio humano: confirmar que cada transición hace una sola operación y que la comprobación se desarrolla, no se anuncia.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:1 · Lámina 17](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L54).
- [E-0014-01:9 · Lámina 29,51–52,59–62,81–82,86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L70).
- [E-0014-02:4 · Láminas13,16–17,23,27,30,34,43–49,59–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L60).
- [E-0014-03:2 · Láminas9–18,33–38,41,46–49,54–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L56).
- [E-0014-04:1 · Láminas5,7–8,16–20,28,35,37,42–43,51–52,71–74,79–80](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L54).
- [E-0014-05:1 · Láminas22–28,31–32,38–57,61,64,67](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L54).
- [E-0014-06:1 · Láminas6,10–11,16,23,27,30,32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L54).
- [E-0014-07:1 · Láminas35,44–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L54).
- [E-0014-08:2 · Láminas13,23,29–36,42–43,53,79](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L56).
- [E-0014-09:1 · Láminas27–31,36](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md#L54).
- [E-0014-10:1 · Láminas35,43–44,61,64–65,85](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L54).
- [E-0014-11:2 · Láminas15,19,40–43,76–80](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L56).
- [E-0014-13:2 · Lámina 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L56).
- [E-0014-14:1 · Láminas27–28,65–68,74–75](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L54).
- [E-0014-16:4 · L6,38,42–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L60).
- [E-0014-17:3 · L15,20,26](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md#L58).
- [E-0014-18:3 · L54](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L58).
- [E-0014-19:2 · L7–10,16–17,23–28,32–34,46–49,51,60–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L56).
- [E-0014-20:2 · L4–14,19–22,24–34,40–54,60–66,71–88](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L56).
- [E-0014-21:2 · L14,20–21,23–26,29–32,34,39–40,43–45,49,54,56–57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L56).
- [E-0014-22:2 · L12,16–18,21–34,36,38,43–53,59–61,63–69,71,76,82–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L56).
- [E-0014-23:2 · L6,9–12,17–23,25–36,45–46,49–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L56).
- [E-0014-24:3 · L9–14,19,24–28,32–33,40–45,53–54,58–68,74,79–94](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L58).
- [E-0014-25:2 · L3,10,12,19,21,30–32,38,50–59,61–69,74–78,84–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L56).
- [E-0014-26:4 · L3,8–12,14–15,18–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L64).
- [E-0014-27:2 · L3,5,7,9–11,13,15,17,19–20,22,24–26,28,30–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L62).
- [E-0014-28:2 · L6–7,10–19,22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L62).
- [E-0014-29:1 · L3/4/8/9/17/20/21/27/36](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L58).
- [E-0014-30:1 · L3/5/8–10/13–16/21/25/30–31/34/37–42](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md#L58).
- [E-0014-31:1 · L8–16/25–27/29–33/35–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L58).
- [E-0014-32:1 · L12–19/21/24–27/31–38/40/41/45–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md#L58).
- [E-0014-33:1 · L4–8/11–20/25–30/32–38/40–47/49–56](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L58).
- [E-0014-34:1 · L9/21/22/29/31/33/36/42/49/56/69/77/90](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/59f4944eba43949da11cf2beadf4b7021f5a9ad8/intercambio/entregas/E-0014-34/informe.md#L58).
- [E-0014-35:4 · L8–16/28–45/47–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L72).
- [E-0014-36:4 · L1–3/6–8/9–11/13–15/19–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L69).
- [E-0014-37:1 · L35, L44, L55–56, L77–78, L83–87, L109–113](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L23).
- [E-0014-37:3 · L67–69 y L95–106](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L25).
- [E-0014-38:6 · L159–160 y secuencias equivalentes](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md#L28).
- [E-0014-39:5 · L3–5,L11,L18,L20,L22,L24–25,L27–29](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L26).
- [E-0014-40:8 · L18–23,L24–25,L28–32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L29).
- [E-0014-41:2 · L9,L15,L18–20,L24,L26,L31–34](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L22).
- [E-0014-42:2 · L8,L12,L16–19,L24–32,L35–37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L22).
- [E-0014-43:4 · L7–9,L12–17,L19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L24).
- [E-0002-H01:3 · HTML · «El determinante y el área», primer ejemplo: una línea calcula cuadrados, suma y producto. Ejemplo 4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L25).
- [E-0002-H02:3 · HTML · Encabezado: cada menor, producto y aporte se calculan en la misma línea. Ejemplo 4, de x−2=0 o x+1=0](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L25).
- [E-0002-H03:2 · HTML · En E1, «Bajan» reúne tres productos y una suma en un paso. En E4 se factoriza y se igualan factores ](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L23).
- [E-0002-H04:3 · HTML · E1 y A: la operación de filas se describe con vectores, pero falta una cadena con el determinante or](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L25).
- [E-0002-H05:3 · HTML · E2 agrupa los tres productos de Sarrus y la suma en cada renglón. En «Lo que se gana» solo el interc](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L25).
- [E-0002-H06:3 · HTML · E1 calcula dos entradas del producto en el mismo paso. C reúne los tres determinantes en un solo pár](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L25).
- [E-0002-H07:2 · HTML · E2 agrupa las dos entradas de cada fila. B y C escriben series de sustituciones por fila sin una ope](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L23).
- [E-0002-H08:3 · HTML · E1 y A resuelven x e y en un mismo paso. En B la cancelación de y se resume «del mismo modo», sin es](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L25).
- [E-0002-H10:3 · HTML · E1 y ejercicio A agrupan multiplicaciones y resta en una cadena. E3 desarrolla simultáneamente vario](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L25).
- [E-0002-H11:3 · HTML · E2 pasa de (4·3)/2 a 6 sin renglón del producto. B no comprueba por sustitución los cuatro valores c](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L25).
- [E-0001:pasos · HTML · encabezado, demostración y ejemplos](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L41).

### D-002 · Cantidades nombradas sin correspondencia en la figura

**TOP10** · recurrente. 53 piezas; 54 incidencias mínimas. Gravedad: confunde (peso2); puntuación106.

Reglas: F7, F8, H6, H14; controles: 12, 13, 18.

Ejemplos:
- [E-0014-01 · Lámina 17,38–41,45–46,86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L60) (E-0014-01:4).
- [E-0014-02 · Láminas30–34,54–60,76–77](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L62) (E-0014-02:5).
- [E-0014-03 · Láminas29–31,35–38,40–44,51–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L62) (E-0014-03:5).

**Verificación antes de Óscar:** Código: cruzar identificadores de cantidades del paso con objetos visibles rotulados en su figura. Capturas: señalar cada objeto, punto, intervalo y resultado en el estado que lo usa; comprobar números y unidades. Criterio humano: el dibujo debe explicar esa cuenta, sin usar un caso particular como prueba general.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:4 · Lámina 17,38–41,45–46,86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L60).
- [E-0014-02:5 · Láminas30–34,54–60,76–77](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L62).
- [E-0014-03:5 · Láminas29–31,35–38,40–44,51–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L62).
- [E-0014-04:3 · Láminas14,21–23,45–80](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L58).
- [E-0014-05:5 · Láminas4,15–17,44–48,65–68](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L62).
- [E-0014-06:4 · Láminas15–20,22–35](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L60).
- [E-0014-07:4 · Láminas13,22–27,30–35,53,56](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L60).
- [E-0014-08:4 · Láminas23,28–36,39–45,65–67,77–79](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L60).
- [E-0014-09:3 · Láminas8–24,27–31,33–36](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md#L58).
- [E-0014-10:3 · Gráficas L4–12,29–33,45–50,71–76 y pruebas/modelo L17–22,54–68,86–88](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L58).
- [E-0014-11:4 · Figuras de términos/sumas y láminas44–47,57–63,82–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L60).
- [E-0014-12:3 · Láminas22–26,30–35](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L58).
- [E-0014-13:4 · Láminas 4–5,9–10,25–60,64–66,72–78,79–89](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L60).
- [E-0014-14:3 · Láminas5–10,14–22,25–62,64–75](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L58).
- [E-0014-15:3 · Láminas28–29,31–39,42–57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L58).
- [E-0014-16:2 · L4–11,12,20–22,30–38,42–52](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L56).
- [E-0014-17:2 · L4–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md#L56).
- [E-0014-18:2 · L5–19,27–49,53–57,59–70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L56).
- [E-0014-19:3 · L4–19,23–28,38–58,60–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L64).
- [E-0014-20:3 · L3–88](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L64).
- [E-0014-21:3 · L6–14,17,22–40,44–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L64).
- [E-0014-22:3 · L11–13,14–30,35–87](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L66).
- [E-0014-23:3 · L5–23,25–36,47–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L65).
- [E-0014-24:4 · L4–45,49–74,76–94](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L67).
- [E-0014-25:3 · L11,20,50–69,74–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L66).
- [E-0014-26:5 · L7–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L72).
- [E-0014-27:4 · L4,10,18,29 y conceptos sin dibujo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L69).
- [E-0014-28:4 · L3–5,8,11–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L71).
- [E-0014-29:2 · L3–9,12–16,18–29,36–49](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L61).
- [E-0014-30:2 · L1–44, especialmente12–19/24–28/30–35/36–42](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md#L63).
- [E-0014-31:2 · L3–6/9–17/25–45, especialmente L3/9–11/31–33/42–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L63).
- [E-0014-32:2 · L3–51, especialmente L6–14/19/27/31–35/39](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md#L63).
- [E-0014-33:2 · L2/5–8/15–23/31–56, especialmente L7/8/38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L64).
- [E-0014-34:2 · L8–11/18–42/57–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/59f4944eba43949da11cf2beadf4b7021f5a9ad8/intercambio/entregas/E-0014-34/informe.md#L62).
- [E-0014-35:2 · L2–7/12–25/26–32/37/39/44/46–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L62).
- [E-0014-36:2 · L1–3/6–8/9–11/12–20/21–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L61).
- [E-0014-37:4 · L3–7, L39–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L26).
- [E-0014-37:5 · L50–58, L60–66, L71–115](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L27).
- [E-0014-38:3 · L80–82,L103–114,L125–130](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md#L25).
- [E-0014-40:9 · L3–15,L19–23,L25,L29–32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L30).
- [E-0014-41:3 · L2–34](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L23).
- [E-0014-42:4 · L5,L7,L10–16,L20–26,L30,L32–33,L35,L37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L24).
- [E-0014-43:6 · L3–4,L6,L8,L10–11,L15,L18](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L26).
- [E-0002-H01:2 · HTML · En «El determinante y el área» no hay figura con θ, base, altura y triángulo rectángulo. Para θ obtu](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L23).
- [E-0002-H02:2 · HTML · En la segunda escena PH solo se dibuja si \|h\|>0,35: se pierde la cota antes de llegar a cero. Faltan](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L23).
- [E-0002-H03:1 · HTML · Solo hay sarrus-idea con letras. No existe una segunda escena numérica vinculada a los seis producto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L21).
- [E-0002-H04:2 · HTML · Faltan base y altura que expliquen la conservación del área al cizallar. Las mini-figuras no bastan ](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L23).
- [E-0002-H05:2 · HTML · Faltan coordenadas junto a las puntas de los dos paralelogramos y diagonales completas con sus signo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L23).
- [E-0002-H06:2 · HTML · Faltan flechas de factor por \|det B\| y por \|det A\|, y coordenadas de las puntas, para vincular multi](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L23).
- [E-0002-H07:1 · HTML · Se nombra la diagonal secundaria en el texto y la lectura, pero no se dibuja en ninguna de las dos e](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L21).
- [E-0002-H08:2 · HTML · Faltan nombres x e y en los ejes. El desplazamiento de columnas tiene trayectorias pero no se certif](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L23).
- [E-0002-H10:2 · HTML · La cota de área del paralelogramo se escribe con fillText, no MathJax. Ejes sin nombres y coordenada](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L23).
- [E-0002-H11:2 · HTML · Faltan radio y semiejes con cotas y rótulos. El punto (0,k) tiene coordenadas con fillText. No se ro](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L23).
- [E-0001:rotulos · HTML · las dos figuras](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L40).

### D-003 · Dominios, casos o condiciones incompletos

**TOP10** · recurrente. 35 piezas; 41 incidencias mínimas. Gravedad: paso faltante (peso3); puntuación105.

Reglas: B2, D9, D10; controles: 2, 8.

Ejemplos:
- [E-0014-01 · Lámina 19–24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L56) (E-0014-01:2).
- [E-0014-02 · Láminas61,73–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L56) (E-0014-02:2).
- [E-0014-13 · Lámina 21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L54) (E-0014-13:1).

**Verificación antes de Óscar:** Código: declarar dominios y comprobar denominadores, raíces, índices y exclusiones antes de cada transformación; generar casos frontera y contraejemplos. Criterio humano: verificar cuantificadores y condiciones de teoremas, también en resúmenes y leyendas.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:2 · Lámina 19–24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L56).
- [E-0014-01:9 · Lámina 29,51–52,59–62,81–82,86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L70).
- [E-0014-01:10 · Lámina 55–56,65–67](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L72).
- [E-0014-02:2 · Láminas61,73–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L56).
- [E-0014-13:1 · Lámina 21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L54).
- [E-0014-13:6 · Láminas 96–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L64).
- [E-0014-14:5 · Láminas37–38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L62).
- [E-0014-17:1 · L21,32–36,43,51](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md#L54).
- [E-0014-18:1 · L36–38,51–52,58–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L54).
- [E-0014-19:1 · L5–12,16–17,26–28,39–49,55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L54).
- [E-0014-20:1 · L4,6–7,24–28,50,55,65,87](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L54).
- [E-0014-21:1 · L4,15–19,22–24,27–32,44–50](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L54).
- [E-0014-22:1 · L4,16,27–34,45–46,59–61,71–87](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L54).
- [E-0014-23:1 · L4–9,13–24,25–43,47–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L54).
- [E-0014-24:2 · L4–5,16–33,47–66,78–86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L56).
- [E-0014-25:1 · L3,32,37–39,49,59,66–69,72,80–96](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L54).
- [E-0014-26:2 · L7–17,20–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L60).
- [E-0014-27:1 · L2–9,12–16,18,21,23–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L58).
- [E-0014-28:1 · L6,9,11–19,22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L58).
- [E-0014-35:3 · L16/21/24/35–45/47–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L68).
- [E-0014-36:3 · L9–11/13–15/19–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L66).
- [E-0014-38:5 · L89–90 y L91–92](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md#L27).
- [E-0014-39:3 · L6–9,L12–18 y L31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L24).
- [E-0014-39:4 · L19–28](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L25).
- [E-0014-40:5 · L5–13,L16–17](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L26).
- [E-0014-40:8 · L18–23,L24–25,L28–32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L29).
- [E-0014-41:2 · L9,L15,L18–20,L24,L26,L31–34](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L22).
- [E-0014-42:1 · L6,L18,L21–23,L28–31,L36–38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L21).
- [E-0014-43:4 · L7–9,L12–17,L19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L24).
- [E-0014-43:6 · L3–4,L6,L8,L10–11,L15,L18](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L26).
- [E-0002-H01:4 · HTML · No se declara que las entradas y parámetros son reales; el caso del vector nulo sí está resuelto en ](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L27).
- [E-0002-H02:4 · HTML · La altura h se llama «largo» incluso cuando h<0. Diferenciar coordenada vertical h y altura geométri](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L27).
- [E-0002-H03:3 · HTML · El alcance solo 3×3 está correctamente declarado. Falta declarar x y k reales en los problemas param](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L25).
- [E-0002-H04:4 · HTML · No se declara el dominio real de entradas, k y t ni n entero positivo en det(kA). Además, a prima se](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L27).
- [E-0002-H05:4 · HTML · Se exige matriz cuadrada. Para la comparación de áreas faltan dominios reales de las entradas y del ](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L27).
- [E-0002-H06:4 · HTML · La condición cuadradas del mismo orden está bien. La introducción describe solo dos productos por en](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L27).
- [E-0002-H07:3 · HTML · i y j recorren de 1 a n. Falta decir expresamente que n es entero positivo y las entradas de los eje](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L25).
- [E-0002-H08:4 · HTML · Δ≠0 y k≠±1 están bien justificados antes de dividir. Falta declarar dominio real de incógnitas y par](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L27).
- [E-0002-H10:4 · HTML · Solo matrices cuadradas: correcto. «La regla usa dos diagonales completas» no justifica el dominio g](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L27).
- [E-0002-H11:4 · HTML · La regla universal «cualquier figura» necesita alcance: regiones con área definida y finita y transf](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L27).
- [E-0001:casos · HTML · demostración, línea238; ejercicioC](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L31).

### D-004 · Fundamento no demostrado ni admitido con precisión

**TOP10** · recurrente. 34 piezas; 39 incidencias mínimas. Gravedad: paso faltante (peso3); puntuación102.

Reglas: B3, D1, D2, D3, M3; controles: 4, 8, 9, 24.

Ejemplos:
- [E-0014-01 · Lámina 55–56,65–67](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L72) (E-0014-01:10).
- [E-0014-02 · Láminas11–19,40–48,71–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L70) (E-0014-02:9).
- [E-0014-03 · Lámina50](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L58) (E-0014-03:3).

**Verificación antes de Óscar:** Código: cada propiedad usada enlaza a demostración o aviso visible de uso sin demostrar y a sus hipótesis. Criterio humano: revisar dependencia lógica, constantes, reversibilidad y que la prueba anunciada cubra todos los casos; muestrear ejemplos no demuestra un teorema.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:10 · Lámina 55–56,65–67](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L72).
- [E-0014-02:9 · Láminas11–19,40–48,71–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L70).
- [E-0014-03:3 · Lámina50](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L58).
- [E-0014-04:2 · Láminas47–50,54–64](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L56).
- [E-0014-05:2 · Láminas8,44–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L56).
- [E-0014-05:3 · Láminas6–7](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L58).
- [E-0014-06:2 · Láminas6–9](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L56).
- [E-0014-07:2 · Láminas21,42,53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L56).
- [E-0014-09:1 · Láminas27–31,36](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md#L54).
- [E-0014-10:1 · Láminas35,43–44,61,64–65,85](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L54).
- [E-0014-11:1 · Láminas16–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L54).
- [E-0014-14:1 · Láminas27–28,65–68,74–75](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L54).
- [E-0014-15:1 · Láminas30,34–35,40](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L54).
- [E-0014-16:4 · L6,38,42–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L60).
- [E-0014-19:2 · L7–10,16–17,23–28,32–34,46–49,51,60–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L56).
- [E-0014-19:4 · L58](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L66).
- [E-0014-20:2 · L4–14,19–22,24–34,40–54,60–66,71–88](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L56).
- [E-0014-22:2 · L12,16–18,21–34,36,38,43–53,59–61,63–69,71,76,82–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L56).
- [E-0014-23:2 · L6,9–12,17–23,25–36,45–46,49–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L56).
- [E-0014-24:3 · L9–14,19,24–28,32–33,40–45,53–54,58–68,74,79–94](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L58).
- [E-0014-25:1 · L3,32,37–39,49,59,66–69,72,80–96](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L54).
- [E-0014-25:2 · L3,10,12,19,21,30–32,38,50–59,61–69,74–78,84–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L56).
- [E-0014-26:4 · L3,8–12,14–15,18–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L64).
- [E-0014-27:2 · L3,5,7,9–11,13,15,17,19–20,22,24–26,28,30–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L62).
- [E-0014-28:2 · L6–7,10–19,22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L62).
- [E-0014-35:4 · L8–16/28–45/47–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L72).
- [E-0014-36:3 · L9–11/13–15/19–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L66).
- [E-0014-37:2 · L60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L24).
- [E-0014-39:1 · L29, pasos 3→4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L22).
- [E-0014-39:4 · L19–28](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L25).
- [E-0014-39:8 · Conjunto, especialmente L30–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L29).
- [E-0014-40:6 · L13,L15,L16,L25–27](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L27).
- [E-0014-41:1 · L3–4,L9–12,L15–18 y conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L21).
- [E-0014-42:2 · L8,L12,L16–19,L24–32,L35–37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L22).
- [E-0014-43:3 · L4–5,L7,L14,L16–17,L19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L23).
- [E-0002-H01:control4 · HTML · control 4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L38).
- [E-0002-H04:control4 · HTML · control 4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L38).
- [E-0002-H10:control4 · HTML · control 4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L38).
- [E-0001:casos · HTML · demostración, línea238; ejercicioC](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L31).

### D-005 · Símbolos o términos sin lectura en su primer uso

**TOP10** · recurrente. 44 piezas; 44 incidencias mínimas. Gravedad: confunde (peso2); puntuación88.

Reglas: A4, D6; controles: 10, 26.

Ejemplos:
- [E-0014-01 · Lámina 4,6,10–14,19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L58) (E-0014-01:3).
- [E-0014-02 · Láminas6,18,21,35,42,45,49,54,62,71,73](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L58) (E-0014-02:3).
- [E-0014-03 · Láminas4,16,40,50,57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L60) (E-0014-03:4).

**Verificación antes de Óscar:** Código: inventario ordenado de símbolos y términos por pieza; primera aparición debe enlazar a lectura completa anterior o contigua. Criterio humano: leer la expresión entera, incluyendo índices y cuantificadores; un glosario tardío no basta.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:3 · Lámina 4,6,10–14,19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L58).
- [E-0014-02:3 · Láminas6,18,21,35,42,45,49,54,62,71,73](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L58).
- [E-0014-03:4 · Láminas4,16,40,50,57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L60).
- [E-0014-04:4 · Láminas7,11–12,22,33–36,47,51,54,56](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L60).
- [E-0014-05:4 · Láminas19–20,37–38,44–49,58](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L60).
- [E-0014-06:3 · Láminas4–8,13–14,18,26,35](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L58).
- [E-0014-07:3 · Láminas25,36](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L58).
- [E-0014-08:3 · Láminas4,8–9,13,25–26,39–43](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L58).
- [E-0014-09:2 · Láminas8,13,25–28,32–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md#L56).
- [E-0014-10:2 · Láminas4,16–17,52,60,86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L56).
- [E-0014-11:3 · Láminas6,14–15,35,44,56,67](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L58).
- [E-0014-12:2 · Láminas10,12–13,26](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L56).
- [E-0014-13:3 · Láminas 6,8,21,24,26,37,58 y siguientes](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L58).
- [E-0014-14:2 · Láminas5,7,11,14,21,25,29,40–41,64–66](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L56).
- [E-0014-15:2 · Láminas5,31,40,42](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L56).
- [E-0014-16:1 · L4,6,8,10,20,30](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L54).
- [E-0014-17:1 · L21,32–36,43,51](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md#L54).
- [E-0014-18:1 · L36–38,51–52,58–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L54).
- [E-0014-19:1 · L5–12,16–17,26–28,39–49,55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L54).
- [E-0014-20:1 · L4,6–7,24–28,50,55,65,87](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L54).
- [E-0014-21:1 · L4,15–19,22–24,27–32,44–50](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L54).
- [E-0014-22:1 · L4,16,27–34,45–46,59–61,71–87](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L54).
- [E-0014-23:1 · L4–9,13–24,25–43,47–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L54).
- [E-0014-24:2 · L4–5,16–33,47–66,78–86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L56).
- [E-0014-25:1 · L3,32,37–39,49,59,66–69,72,80–96](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L54).
- [E-0014-26:3 · L2–3,6–17](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L62).
- [E-0014-27:3 · L2–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L67).
- [E-0014-28:3 · L1–22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L69).
- [E-0014-29:3 · L1,3–4,6–10,17,26,36–38,45–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L64).
- [E-0014-30:3 · L2–46](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md#L66).
- [E-0014-31:3 · L1–50](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L68).
- [E-0014-32:3 · L2–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md#L67).
- [E-0014-33:3 · L13/17/22/32/38/49/53/55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L69).
- [E-0014-34:3 · L3/12/15/16/24/27/43/54/73–76/101](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/59f4944eba43949da11cf2beadf4b7021f5a9ad8/intercambio/entregas/E-0014-34/informe.md#L66).
- [E-0014-35:5 · L8/12–16/19–25/28–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L75).
- [E-0014-36:5 · L5–8/9–11/13–15/19–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L71).
- [E-0014-37:7 · L21, L34, L49, L55, L61, L72, L75–115](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L29).
- [E-0014-38:2 · L3,L5,L7–9,L28–29,L35–39,L56–59,L103–105,L115,L135–136](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md#L24).
- [E-0014-39:6 · L2–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L27).
- [E-0014-40:10 · L10–14 y conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L31).
- [E-0014-41:1 · L3–4,L9–12,L15–18 y conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L21).
- [E-0014-42:3 · L3–4 y primer uso de fórmulas](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L23).
- [E-0014-43:5 · L2–5 y conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L25).
- [E-0001:rotulos · HTML · las dos figuras](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L40).

### D-006 · Gráficos y rótulos pequeños o mal distribuidos

**TOP10** · recurrente. 41 piezas; 42 incidencias mínimas. Gravedad: confunde (peso2); puntuación82.

Reglas: H17; controles: 18, 28.

Ejemplos:
- [E-0014-01 · Lámina 19–24,31–32,83–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L62) (E-0014-01:5).
- [E-0014-02 · Láminas4–5,11,49,56–60,63–64,70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L64) (E-0014-02:6).
- [E-0014-03 · Láminas4–8,12–15,27–31,35–38,40,43–45,51–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L64) (E-0014-03:6).

**Verificación antes de Óscar:** Código sobre HTML: medir ancho del gráfico ≥700 px en ventana820, todo el ancho útil en390; letra15/13 px, curva3 px y registro debajo. Capturas completas de cada estado a820/390: comprobar legibilidad sin ampliar manualmente. El JPG no certifica la tipografía del PPTX.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:5 · Lámina 19–24,31–32,83–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L62).
- [E-0014-02:6 · Láminas4–5,11,49,56–60,63–64,70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L64).
- [E-0014-03:6 · Láminas4–8,12–15,27–31,35–38,40,43–45,51–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L64).
- [E-0014-04:5 · Láminas4,9–10,25–32,41–43](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L62).
- [E-0014-05:6 · Láminas4,20,29–34,44–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L64).
- [E-0014-06:5 · Láminas4–11,12–14](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L62).
- [E-0014-07:5 · Láminas8–21,28–29,36–38,41–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L62).
- [E-0014-08:5 · Láminas4–79 con figura](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L62).
- [E-0014-09:4 · Lámina25 y secuencias con figura](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md#L60).
- [E-0014-10:4 · Figuras y lámina76](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L60).
- [E-0014-11:5 · Figuras y lámina75](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L62).
- [E-0014-12:4 · Láminas5–9,13,16–29](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L60).
- [E-0014-13:5 · Láminas 6–8,11–21,62–63,70–71,90–95](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L62).
- [E-0014-14:4 · Láminas5–9,11–15,23–24,36 y secuencias nuevas de D3](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L60).
- [E-0014-15:4 · Láminas4–5,7–27,31–39,43–54](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L60).
- [E-0014-16:3 · L12–19,23–29,39–41 y nuevas figuras](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L58).
- [E-0014-18:2 · L5–19,27–49,53–57,59–70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L56).
- [E-0014-19:3 · L4–19,23–28,38–58,60–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L64).
- [E-0014-21:3 · L6–14,17,22–40,44–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L64).
- [E-0014-22:3 · L11–13,14–30,35–87](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L66).
- [E-0014-23:3 · L5–23,25–36,47–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L65).
- [E-0014-24:4 · L4–45,49–74,76–94](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L67).
- [E-0014-25:3 · L11,20,50–69,74–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L66).
- [E-0014-26:5 · L7–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L72).
- [E-0014-27:4 · L4,10,18,29 y conceptos sin dibujo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L69).
- [E-0014-28:4 · L3–5,8,11–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L71).
- [E-0014-28:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L77).
- [E-0014-29:2 · L3–9,12–16,18–29,36–49](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L61).
- [E-0014-30:2 · L1–44, especialmente12–19/24–28/30–35/36–42](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md#L63).
- [E-0014-31:2 · L3–6/9–17/25–45, especialmente L3/9–11/31–33/42–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L63).
- [E-0014-32:2 · L3–51, especialmente L6–14/19/27/31–35/39](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md#L63).
- [E-0014-33:2 · L2/5–8/15–23/31–56, especialmente L7/8/38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L64).
- [E-0014-34:2 · L8–11/18–42/57–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/59f4944eba43949da11cf2beadf4b7021f5a9ad8/intercambio/entregas/E-0014-34/informe.md#L62).
- [E-0014-35:2 · L2–7/12–25/26–32/37/39/44/46–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L62).
- [E-0014-36:2 · L1–3/6–8/9–11/12–20/21–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L61).
- [E-0014-37:8 · L9–12, L22–30, L50–115](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L30).
- [E-0014-38:1 · L8,L16,L34–37,L51–67,L83,L86–98,L137–152,entre otras](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md#L23).
- [E-0014-39:7 · L7,L15–19,L21,L23,L26,L30](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L28).
- [E-0014-40:10 · L10–14 y conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L31).
- [E-0014-41:3 · L2–34](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L23).
- [E-0014-42:4 · L5,L7,L10–16,L20–26,L30,L32–33,L35,L37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L24).
- [E-0014-43:6 · L3–4,L6,L8,L10–11,L15,L18](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L26).

### D-007 · Guía visual genérica o incompleta

**TOP10** · recurrente. 27 piezas; 27 incidencias mínimas. Gravedad: confunde (peso2); puntuación54.

Reglas: F9; controles: 11.

Ejemplos:
- [E-0014-01 · Lámina 11–14,28–30,38–41](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L68) (E-0014-01:8).
- [E-0014-02 · Láminas4–5,49,56–60,63–64,70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L66) (E-0014-02:7).
- [E-0014-03 · Láminas4–8,12–15,27–31,35–38,40,43–45,51–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L64) (E-0014-03:6).

**Verificación antes de Óscar:** Código: exigir Qué muestra, Cómo leer y lectura por figura. Capturas y criterio humano: seguir el orden indicado y verificar qué se mira primero, qué cambia y qué se concluye; no aceptar un encabezado genérico como evidencia.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:8 · Lámina 11–14,28–30,38–41](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L68).
- [E-0014-02:7 · Láminas4–5,49,56–60,63–64,70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L66).
- [E-0014-03:6 · Láminas4–8,12–15,27–31,35–38,40,43–45,51–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L64).
- [E-0014-04:5 · Láminas4,9–10,25–32,41–43](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L62).
- [E-0014-05:6 · Láminas4,20,29–34,44–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L64).
- [E-0014-06:5 · Láminas4–11,12–14](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L62).
- [E-0014-07:5 · Láminas8–21,28–29,36–38,41–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L62).
- [E-0014-08:5 · Láminas4–79 con figura](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L62).
- [E-0014-10:4 · Figuras y lámina76](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L60).
- [E-0014-11:5 · Figuras y lámina75](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L62).
- [E-0014-12:4 · Láminas5–9,13,16–29](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L60).
- [E-0014-13:5 · Láminas 6–8,11–21,62–63,70–71,90–95](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L62).
- [E-0014-14:4 · Láminas5–9,11–15,23–24,36 y secuencias nuevas de D3](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L60).
- [E-0014-15:4 · Láminas4–5,7–27,31–39,43–54](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L60).
- [E-0014-16:3 · L12–19,23–29,39–41 y nuevas figuras](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L58).
- [E-0014-17:2 · L4–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md#L56).
- [E-0014-18:2 · L5–19,27–49,53–57,59–70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L56).
- [E-0014-19:3 · L4–19,23–28,38–58,60–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L64).
- [E-0014-20:3 · L3–88](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L64).
- [E-0014-21:3 · L6–14,17,22–40,44–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L64).
- [E-0014-22:3 · L11–13,14–30,35–87](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L66).
- [E-0014-23:3 · L5–23,25–36,47–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L65).
- [E-0014-24:4 · L4–45,49–74,76–94](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L67).
- [E-0014-35:2 · L2–7/12–25/26–32/37/39/44/46–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L62).
- [E-0014-36:2 · L1–3/6–8/9–11/12–20/21–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L61).
- [E-0014-41:3 · L2–34](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L23).
- [E-0014-43:6 · L3–4,L6,L8,L10–11,L15,L18](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L26).

### D-008 · Práctica A/B/C incompleta o ausente

**TOP10** · recurrente. 18 piezas; 18 incidencias mínimas. Gravedad: paso faltante (peso3); puntuación54.

Reglas: L1, L3; controles: 21.

Ejemplos:
- [E-0014-25 · L1–99,especialmente47–69](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L68) (E-0014-25:4).
- [E-0014-26 · L18–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L74) (E-0014-26:6).
- [E-0014-27 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L72) (E-0014-27:5).

**Verificación antes de Óscar:** Código: por tema exigir tres ejercicios distintos, enunciado, pista y solución por pasos; identificar C cotidiano. Criterio humano: comprobar que la pista permite intentar, que C tiene contexto/datos/unidades y que los ejemplos resueltos no se cuentan como práctica adicional.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-25:4 · L1–99,especialmente47–69](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L68).
- [E-0014-26:6 · L18–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L74).
- [E-0014-27:5 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L72).
- [E-0014-28:5 · L1–23 y21–22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L73).
- [E-0014-29:4 · L1–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L66).
- [E-0014-30:4 · L1–46](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md#L68).
- [E-0014-31:4 · L1–50](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L70).
- [E-0014-32:4 · L1–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md#L69).
- [E-0014-33:4 · L1–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L71).
- [E-0014-34:4 · L1–103](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/59f4944eba43949da11cf2beadf4b7021f5a9ad8/intercambio/entregas/E-0014-34/informe.md#L68).
- [E-0014-35:6 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L77).
- [E-0014-36:6 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L73).
- [E-0014-37:9 · L46–47 y conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L31).
- [E-0014-39:8 · Conjunto, especialmente L30–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L29).
- [E-0014-40:11 · Conjunto y L33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L32).
- [E-0014-41:4 · Conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L24).
- [E-0014-42:5 · Conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L25).
- [E-0014-43:7 · Conjunto,L1,L21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L27).

### D-009 · Giro, pivote o cotas técnicas incompletos

**TOP10** · recurrente. 22 piezas; 22 incidencias mínimas. Gravedad: confunde (peso2); puntuación44.

Reglas: H3, H5, H6, H8, H11, H12; controles: 17, 18.

Ejemplos:
- [E-0014-08 · Láminas23,28–36,39–45,65–67,77–79](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L60) (E-0014-08:4).
- [E-0014-13 · Láminas 6–8,11–21,62–63,70–71,90–95](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L62) (E-0014-13:5).
- [E-0014-15 · Láminas28–29,31–39,42–57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L58) (E-0014-15:3).

**Verificación antes de Óscar:** Capturas: pivote, eje real con trazo largo y punto, rótulo, flecha curva, ángulos sobre sus arcos y radios/cotas junto a lo que miden; verificar ambos estados del giro y conservación de objetos. No marcar eje ausente cuando el informe confirma que existe.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-08:4 · Láminas23,28–36,39–45,65–67,77–79](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L60).
- [E-0014-13:5 · Láminas 6–8,11–21,62–63,70–71,90–95](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L62).
- [E-0014-15:3 · Láminas28–29,31–39,42–57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L58).
- [E-0014-16:2 · L4–11,12,20–22,30–38,42–52](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L56).
- [E-0014-18:2 · L5–19,27–49,53–57,59–70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L56).
- [E-0014-26:5 · L7–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L72).
- [E-0014-28:4 · L3–5,8,11–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L71).
- [E-0014-31:2 · L3–6/9–17/25–45, especialmente L3/9–11/31–33/42–45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L63).
- [E-0014-38:4 · L60–67,L71–78](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md#L26).
- [E-0014-39:7 · L7,L15–19,L21,L23,L26,L30](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L28).
- [E-0014-40:9 · L3–15,L19–23,L25,L29–32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L30).
- [E-0014-41:3 · L2–34](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L23).
- [E-0014-42:4 · L5,L7,L10–16,L20–26,L30,L32–33,L35,L37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md#L24).
- [E-0002-H01:2 · HTML · En «El determinante y el área» no hay figura con θ, base, altura y triángulo rectángulo. Para θ obtu](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L23).
- [E-0002-H02:2 · HTML · En la segunda escena PH solo se dibuja si \|h\|>0,35: se pierde la cota antes de llegar a cero. Faltan](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L23).
- [E-0002-H04:2 · HTML · Faltan base y altura que expliquen la conservación del área al cizallar. Las mini-figuras no bastan ](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L23).
- [E-0002-H05:2 · HTML · Faltan coordenadas junto a las puntas de los dos paralelogramos y diagonales completas con sus signo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L23).
- [E-0002-H06:2 · HTML · Faltan flechas de factor por \|det B\| y por \|det A\|, y coordenadas de las puntas, para vincular multi](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L23).
- [E-0002-H08:2 · HTML · Faltan nombres x e y en los ejes. El desplazamiento de columnas tiene trayectorias pero no se certif](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L23).
- [E-0002-H10:2 · HTML · La cota de área del paralelogramo se escribe con fillText, no MathJax. Ejes sin nombres y coordenada](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L23).
- [E-0002-H11:2 · HTML · Faltan radio y semiejes con cotas y rótulos. El punto (0,k) tiene coordenadas con fillText. No se ro](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L23).
- [E-0001:rotulos · HTML · las dos figuras](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L40).

### D-010 · Crédito distinto del literal o ausente en parte de la pieza

**TOP10** · recurrente. 40 piezas; 40 incidencias mínimas. Gravedad: menor (peso1); puntuación40.

Reglas: K7; controles: 22.

Ejemplos:
- [E-0014-01 · Lámina 1–95](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L74) (E-0014-01:11).
- [E-0014-02 · Láminas1–86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L74) (E-0014-02:11).
- [E-0014-03 · Láminas1–65](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L70) (E-0014-03:9).

**Verificación antes de Óscar:** Código: comparar literalmente «Creado por Oscar Morales León asistido por IA.» en pie y bajo animaciones, incluida portada/cierre donde se señaló ausencia. Capturas: verificar visibilidad; no confundir ausencia de punto final con error matemático.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:11 · Lámina 1–95](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L74).
- [E-0014-02:11 · Láminas1–86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L74).
- [E-0014-03:9 · Láminas1–65](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L70).
- [E-0014-04:9 · Láminas1–82](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L70).
- [E-0014-05:9 · Láminas1–70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L70).
- [E-0014-06:8 · Láminas1–38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L68).
- [E-0014-07:8 · Láminas1–58](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L68).
- [E-0014-08:7 · Láminas1–81](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L66).
- [E-0014-09:6 · Láminas1–38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md#L64).
- [E-0014-10:6 · Láminas1–90](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L64).
- [E-0014-11:7 · Láminas1–86](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L66).
- [E-0014-12:6 · Láminas1–37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L64).
- [E-0014-13:8 · Láminas 1–99](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L68).
- [E-0014-14:7 · Láminas1–77](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L66).
- [E-0014-15:6 · Láminas1–59](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L64).
- [E-0014-16:6 · L1–54](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L64).
- [E-0014-17:5 · L1–57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md#L62).
- [E-0014-18:5 · L1–73](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L62).
- [E-0014-19:6 · L1–76](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L70).
- [E-0014-20:5 · L1–90](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L68).
- [E-0014-21:5 · L1–62](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L68).
- [E-0014-22:5 · L1–89](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L70).
- [E-0014-23:5 · L1–65](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L69).
- [E-0014-24:6 · L1–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L71).
- [E-0014-25:6 · L1–99](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L72).
- [E-0014-26:7 · L1–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L76).
- [E-0014-27:7 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L76).
- [E-0014-28:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L77).
- [E-0014-29:6 · L1–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L70).
- [E-0014-30:6 · L1–46](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md#L72).
- [E-0014-31:6 · L1–50](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L74).
- [E-0014-32:6 · L1–53](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md#L73).
- [E-0014-33:6 · L1–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L75).
- [E-0014-35:7 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L79).
- [E-0014-36:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L75).
- [E-0014-37:10 · L1–118 y L118](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L32).
- [E-0014-38:7 · L1–168](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md#L29).
- [E-0014-40:11 · Conjunto y L33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L32).
- [E-0014-41:5 · Conjunto,L36–37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L25).
- [E-0014-43:7 · Conjunto,L1,L21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L27).

### D-011 · Matemática auxiliar como texto lineal

recurrente. 19 piezas; 19 incidencias mínimas. Gravedad: confunde (peso2); puntuación38.

Reglas: E1, I3; controles: 19.

Ejemplos:
- [E-0014-26 · L7–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L72) (E-0014-26:5).
- [E-0014-27 · L2–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L67) (E-0014-27:3).
- [E-0014-28 · L1–22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L69) (E-0014-28:3).

**Verificación antes de Óscar:** Código: inventariar expresiones en títulos, tablas, lecturas, canvas y pasos; detectar barras oblicuas, subíndices perdidos y fillText matemático. Capturas: revisar fracciones y fórmulas completas. Respetar O11: las imágenes de fórmulas antiguas están permitidas; no pedir conversión por sí sola.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-26:5 · L7–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L72).
- [E-0014-27:3 · L2–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L67).
- [E-0014-28:3 · L1–22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L69).
- [E-0014-29:3 · L1,3–4,6–10,17,26,36–38,45–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L64).
- [E-0014-35:5 · L8/12–16/19–25/28–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L75).
- [E-0014-36:5 · L5–8/9–11/13–15/19–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L71).
- [E-0014-37:8 · L9–12, L22–30, L50–115](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L30).
- [E-0014-43:5 · L2–5 y conjunto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L25).
- [E-0002-H01:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L53).
- [E-0002-H02:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L53).
- [E-0002-H03:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L51).
- [E-0002-H04:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L53).
- [E-0002-H05:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L53).
- [E-0002-H06:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L53).
- [E-0002-H07:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L53).
- [E-0002-H08:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L53).
- [E-0002-H10:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L53).
- [E-0002-H11:control19 · HTML · control 19](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L53).
- [E-0001:canvas · HTML · lienzos](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L42).

### D-012 · Tolerancia numérica cambia un caso matemático exacto

recurrente. 9 piezas; 9 incidencias mínimas. Gravedad: error matemático (peso4); puntuación36.

Reglas: B1, B2, B5, C10, F1; controles: 1, 2, 11, 13.

Ejemplos:
- [E-0002-H01 · HTML · 1. **Clasificación matemática falsa:** En det2-vivo se usa \|D\|<0,05 para escribir «cero» y otro umbr](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L21) (E-0002-H01:1).
- [E-0002-H02 · HTML · 1. **Clasificación matemática falsa:** La escena de volumen usa \|h\|<0,05 para afirmar determinante c](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L21) (E-0002-H02:1).
- [E-0002-H04 · HTML · 1. **Clasificación matemática falsa:** En prop-vivo con k=0,01, t=0: D=3k=0,03. El lienzo escribe «d](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L21) (E-0002-H04:1).

**Verificación antes de Óscar:** Código: una única fuente de estado para dibujo, clasificación y lectura; recorrer autoplay y casos a ambos lados de cada umbral, incluidos determinantes pequeños no nulos. Verificar coherencia con datos mostrados. No clasificar cero por cercanía si cambia existencia/unicidad o área.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: ESTADO declara corregida la clasificación por umbral en las9 hojas afectadas (H09 y8 de E-0002). Se conserva su frecuencia histórica; esta tarea no vuelve a certificar las versiones corregidas.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0002-H01:1 · HTML · 1. **Clasificación matemática falsa:** En det2-vivo se usa \|D\|<0,05 para escribir «cero» y otro umbr](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L21).
- [E-0002-H02:1 · HTML · 1. **Clasificación matemática falsa:** La escena de volumen usa \|h\|<0,05 para afirmar determinante c](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L21).
- [E-0002-H04:1 · HTML · 1. **Clasificación matemática falsa:** En prop-vivo con k=0,01, t=0: D=3k=0,03. El lienzo escribe «d](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L21).
- [E-0002-H05:1 · HTML · 1. **Clasificación matemática falsa:** En trasp-vivo con b=3,98: ambos determinantes son 4−3,98=0,02](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L21).
- [E-0002-H06:1 · HTML · 1. **Clasificación matemática falsa:** En prod-vivo con k=0,01: det A=0,01, det B=2 y det AB=0,02. E](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L21).
- [E-0002-H08:1 · HTML · 1. **Clasificación matemática falsa:** En cramer-vivo con m=0,509: Δ=0,018≠0, solución exacta x=−245](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L21).
- [E-0002-H10:1 · HTML · 1. **Clasificación matemática falsa:** En nota-vivo con a=0,51: D=4·0,51−2=0,04. El lienzo afirma «n](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L21).
- [E-0002-H11:1 · HTML · 1. **Clasificación matemática falsa:** En esc-vivo con k=0,01: D=2k=0,02 y área de la imagen=0,02π>0](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L21).
- [E-0001:dinamica · HTML · sis-vivo, líneas692/720–731; progresos0,48/0,98](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L18).

### D-013 · Secuencia contigua fragmentada entre láminas

recurrente. 34 piezas; 34 incidencias mínimas. Gravedad: menor (peso1); puntuación34.

Reglas: O10; controles: O10, sin pregunta numerada específica.

Ejemplos:
- [E-0014-01 · Lámina 6–8,11–13,19–24,34–41](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L66) (E-0014-01:7).
- [E-0014-02 · Láminas4–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L72) (E-0014-02:10).
- [E-0014-03 · Láminas5–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L68) (E-0014-03:8).

**Verificación antes de Óscar:** Código: comparar secuencias contiguas de la misma idea y figura; conservar inventario y orden de textos/fórmulas/objetos, clic por paso, y fuente mínima ≥80% del original solo donde ahorra. Capturas: comprobar cabida, permanencia y lectura. Los mapas de los informes son candidatos, no fusiones certificadas.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-01:7 · Lámina 6–8,11–13,19–24,34–41](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md#L66).
- [E-0014-02:10 · Láminas4–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L72).
- [E-0014-03:8 · Láminas5–63](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L68).
- [E-0014-04:8 · Láminas5–80](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L68).
- [E-0014-05:8 · Láminas6–68](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L68).
- [E-0014-06:7 · Láminas4–35](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md#L66).
- [E-0014-07:7 · Nueve pares en O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md#L66).
- [E-0014-08:6 · Pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L64).
- [E-0014-09:5 · Trece pares deO10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md#L62).
- [E-0014-10:5 · 31 pares deO10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md#L62).
- [E-0014-11:6 · 23 pares deO10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md#L64).
- [E-0014-12:5 · 11 pares deO10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L62).
- [E-0014-13:7 · 30 pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L66).
- [E-0014-14:6 · 24 pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md#L64).
- [E-0014-15:5 · 17 pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md#L62).
- [E-0014-16:5 · 21 pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md#L62).
- [E-0014-17:4 · 22 pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md#L60).
- [E-0014-18:4 · 27 pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md#L60).
- [E-0014-19:5 · 13 pares de O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md#L68).
- [E-0014-20:4 · O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L66).
- [E-0014-21:4 · O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L66).
- [E-0014-22:4 · O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L68).
- [E-0014-23:4 · O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md#L67).
- [E-0014-24:5 · O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L69).
- [E-0014-25:5 · O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L70).
- [E-0014-26:8 · O10.md](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L78).
- [E-0014-27:6 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L74).
- [E-0014-28:6 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L75).
- [E-0014-29:5 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md#L68).
- [E-0014-30:5 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md#L70).
- [E-0014-31:5 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md#L72).
- [E-0014-32:5 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md#L71).
- [E-0014-33:5 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L73).
- [E-0014-34:5 · O10](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/59f4944eba43949da11cf2beadf4b7021f5a9ad8/intercambio/entregas/E-0014-34/informe.md#L70).

### D-014 · Recurrencia sin primeros términos u origen explícitos

recurrente. 9 piezas; 9 incidencias mínimas. Gravedad: paso faltante (peso3); puntuación27.

Reglas: B4, D8; controles: 3.

Ejemplos:
- [E-0014-03 · Láminas9–18,33–38,41,46–49,54–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L56) (E-0014-03:2).
- [E-0014-04 · Láminas6–7,31–32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L66) (E-0014-04:7).
- [E-0014-05 · Láminas8,44–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L56) (E-0014-05:2).

**Verificación antes de Óscar:** Código: verificar dominio del índice, base, regla y términos iniciales por sustitución exacta; contrastar fórmula cerrada con recurrencia. Criterio humano: comprobar que los términos y la regla aparecen desarrollados para el alumno.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-03:2 · Láminas9–18,33–38,41,46–49,54–55](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L56).
- [E-0014-04:7 · Láminas6–7,31–32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md#L66).
- [E-0014-05:2 · Láminas8,44–48](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L56).
- [E-0014-13:6 · Láminas 96–97](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md#L64).
- [E-0014-20:2 · L4–14,19–22,24–34,40–54,60–66,71–88](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md#L56).
- [E-0014-21:2 · L14,20–21,23–26,29–32,34,39–40,43–45,49,54,56–57](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L56).
- [E-0014-22:2 · L12,16–18,21–34,36,38,43–53,59–61,63–69,71,76,82–84](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md#L56).
- [E-0014-27:2 · L3,5,7,9–11,13,15,17,19–20,22,24–26,28,30–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L62).
- [E-0014-37:3 · L67–69 y L95–106](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L25).

### D-015 · Afirmación general falsa fuera de hipótesis omitidas

recurrente. 6 piezas; 7 incidencias mínimas. Gravedad: error matemático (peso4); puntuación24.

Reglas: B1, B2, D10; controles: 1, 2, 8.

Ejemplos:
- [E-0014-08 · Láminas39–41](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L54) (E-0014-08:1).
- [E-0014-24 · L15–16](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L54) (E-0014-24:1).
- [E-0014-26 · L7–17,20–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L60) (E-0014-26:2).

**Verificación antes de Óscar:** Código: probar casos frontera, contraejemplos y tamaños admitidos; incluir signos, valores fuera del dominio y límites invertidos. Criterio humano: exigir hipótesis junto al enunciado y revisar el alcance de palabras como cualquier o siempre.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-08:1 · Láminas39–41](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md#L54).
- [E-0014-24:1 · L15–16](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md#L54).
- [E-0014-26:2 · L7–17,20–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L60).
- [E-0014-39:2 · L17–18](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L23).
- [E-0014-40:2 · L8](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L23).
- [E-0014-40:3 · L24–25](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L24).
- [E-0002-H06:orden · HTML · introducción del producto](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L27).

### D-016 · Aproximación escrita como igualdad exacta

recurrente. 5 piezas; 5 incidencias mínimas. Gravedad: error matemático (peso4); puntuación20.

Reglas: B1, B5; controles: 1.

Ejemplos:
- [E-0014-26 · L7–8,12,14](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L58) (E-0014-26:1).
- [E-0014-35 · L8/12–16/19–25/28–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L75) (E-0014-35:5).
- [E-0014-39 · L29, pasos 3→4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L22) (E-0014-39:1).

**Verificación antes de Óscar:** Código: aritmética racional o certificado de cotas compara ambos miembros de cada =; exigir ≈ si solo coinciden al redondear. Capturas: separar valor exacto, aproximación de la curva y ecuación exacta de su asíntota. Nunca convertir una igualdad verdadera en error solo porque aparece un decimal.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-26:1 · L7–8,12,14](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L58).
- [E-0014-35:5 · L8/12–16/19–25/28–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L75).
- [E-0014-39:1 · L29, pasos 3→4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L22).
- [E-0014-40:1 · L4](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L22).
- [E-0014-43:1 · L3,L6,L10–11,L15,L18,L20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L21).

### D-017 · Ficha accesible de fuentes y límites incompleta

recurrente. 18 piezas; 28 incidencias mínimas. Gravedad: menor (peso1); puntuación18.

Reglas: M2, M3, M6; controles: 23, 24, 25.

Ejemplos:
- [E-0014-35 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L79) (E-0014-35:7).
- [E-0014-36 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L75) (E-0014-36:7).
- [E-0014-37 · L117](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L33) (E-0014-37:11).

**Verificación antes de Óscar:** Código: exigir enlace de sección, nombre, comparación y límites en ficha accesible. Criterio humano: abrir y leer las fuentes; dos secciones de la misma institución no acreditan dos instituciones. Registrar por separado ficha no recibida y ausencia demostrada; controles23–24 no bloquean bajo régimen vigente.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-35:7 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L79).
- [E-0014-36:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L75).
- [E-0014-37:11 · L117](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L33).
- [E-0014-39:9 · L1–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L30).
- [E-0014-40:11 · Conjunto y L33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L32).
- [E-0014-41:5 · Conjunto,L36–37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L25).
- [E-0014-43:7 · Conjunto,L1,L21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L27).
- [E-0002-H01:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L57).
- [E-0002-H01:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L58).
- [E-0002-H02:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L57).
- [E-0002-H02:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L58).
- [E-0002-H03:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L55).
- [E-0002-H03:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L56).
- [E-0002-H04:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L57).
- [E-0002-H04:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L58).
- [E-0002-H05:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L57).
- [E-0002-H05:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L58).
- [E-0002-H06:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L57).
- [E-0002-H06:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L58).
- [E-0002-H07:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L57).
- [E-0002-H07:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L58).
- [E-0002-H08:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L57).
- [E-0002-H08:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L58).
- [E-0002-H10:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L57).
- [E-0002-H10:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L58).
- [E-0002-H11:control23 · HTML · control 23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L57).
- [E-0002-H11:control24 · HTML · control 24](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L58).
- [E-0001:fuentes · HTML · ficha de fuentes y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L44).

### D-018 · Definición clásica insuficiente o sustituida por intuición

recurrente. 6 piezas; 7 incidencias mínimas. Gravedad: paso faltante (peso3); puntuación18.

Reglas: A4, D13, M6; controles: 10, 25.

Ejemplos:
- [E-0014-02 · Láminas61,73–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L56) (E-0014-02:2).
- [E-0014-03 · Láminas39–42](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L54) (E-0014-03:1).
- [E-0014-05 · Láminas6–7](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L58) (E-0014-05:3).

**Verificación antes de Óscar:** Criterio humano: comparar enunciado y cuantificadores con dos fuentes académicas abiertas y leídas; conservar intuición como apoyo y verificar definición clásica antes de ejemplos. Código solo verifica presencia de ficha y enlaces, no su corrección.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-02:2 · Láminas61,73–74](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L56).
- [E-0014-03:1 · Láminas39–42](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md#L54).
- [E-0014-05:3 · Láminas6–7](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md#L58).
- [E-0014-26:3 · L2–3,6–17](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L62).
- [E-0014-35:3 · L16/21/24/35–45/47–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L68).
- [E-0014-40:5 · L5–13,L16–17](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L26).
- [E-0014-40:6 · L13,L15,L16,L25–27](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L27).

### D-019 · Diferencial sin representación completa en eje y región

recurrente. 6 piezas; 6 incidencias mínimas. Gravedad: confunde (peso2); puntuación12.

Reglas: H1, H2, H7, E8; controles: 16.

Ejemplos:
- [E-0014-21 · L6–14,17,22–40,44–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L64) (E-0014-21:3).
- [E-0014-26 · L7–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L72) (E-0014-26:5).
- [E-0014-27 · L4,10,18,29 y conceptos sin dibujo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L69) (E-0014-27:4).

**Verificación antes de Óscar:** Capturas de cada estado: señalar tira/rodaja y ancho rotulado en eje y región/cuerpo, con cotas y vínculo a la integral; no confundir incremento finito con diferencial ni inventar un sólido para una integral plana. Código: comprobar objetos y rótulos asociados.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-21:3 · L6–14,17,22–40,44–60](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md#L64).
- [E-0014-26:5 · L7–20](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L72).
- [E-0014-27:4 · L4,10,18,29 y conceptos sin dibujo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L69).
- [E-0014-37:6 · L61, L64–66, L79–81, L95–100](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L28).
- [E-0014-40:9 · L3–15,L19–23,L25,L29–32](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L30).
- [E-0014-43:6 · L3–4,L6,L8,L10–11,L15,L18](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L26).

### D-020 · Logotipo oficial ausente en la hoja inspeccionada

recurrente. 11 piezas; 11 incidencias mínimas. Gravedad: menor (peso1); puntuación11.

Reglas: K9; controles: 22.

Ejemplos:
- [E-0002-H01 · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L56) (E-0002-H01:logo).
- [E-0002-H02 · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L56) (E-0002-H02:logo).
- [E-0002-H03 · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L54) (E-0002-H03:logo).

**Verificación antes de Óscar:** Código/DOM e inspección visual: comprobar uso del activo oficial y su visibilidad sin redibujarlo. En JPG una marca tipográfica no acredita oficialidad. Pendiente general no bloqueante según régimen.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0002-H01:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md#L56).
- [E-0002-H02:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md#L56).
- [E-0002-H03:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md#L54).
- [E-0002-H04:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L56).
- [E-0002-H05:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md#L56).
- [E-0002-H06:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md#L56).
- [E-0002-H07:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L56).
- [E-0002-H08:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md#L56).
- [E-0002-H10:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md#L56).
- [E-0002-H11:logo · HTML · control22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md#L56).
- [E-0001:logo · HTML · artículo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L43).

### D-021 · Código, versión o estado visibles incompletos

recurrente. 11 piezas; 11 incidencias mínimas. Gravedad: menor (peso1); puntuación11.

Reglas: K8; controles: 22.

Ejemplos:
- [E-0014-25 · L1–99](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L72) (E-0014-25:6).
- [E-0014-26 · L1–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L76) (E-0014-26:7).
- [E-0014-27 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L76) (E-0014-27:7).

**Verificación antes de Óscar:** Código: exigir código estable, versión distinta y estado trazable visibles, no solo en nombre de carpeta. Comprobar respaldo del estado histórico; leer una APR impresa no autentica autorización y no permite inventarla.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-25:6 · L1–99](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md#L72).
- [E-0014-26:7 · L1–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L76).
- [E-0014-27:7 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L76).
- [E-0014-28:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L77).
- [E-0014-35:7 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L79).
- [E-0014-36:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L75).
- [E-0014-37:10 · L1–118 y L118](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L32).
- [E-0014-39:9 · L1–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L30).
- [E-0014-40:11 · Conjunto y L33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L32).
- [E-0014-41:5 · Conjunto,L36–37](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md#L25).
- [E-0014-43:7 · Conjunto,L1,L21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L27).

### D-022 · Cierre sin Fin y Muchas gracias

recurrente. 9 piezas; 9 incidencias mínimas. Gravedad: menor (peso1); puntuación9.

Reglas: O7; controles: P3 de presentaciones.

Ejemplos:
- [E-0014-26 · L1–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L76) (E-0014-26:7).
- [E-0014-27 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L76) (E-0014-27:7).
- [E-0014-28 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L77) (E-0014-28:7).

**Verificación antes de Óscar:** Código: revisar última lámina para ambas expresiones; captura final confirma que no quedan fuera de cuadro. Conservar resumen existente antes del cierre.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-26:7 · L1–21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L76).
- [E-0014-27:7 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L76).
- [E-0014-28:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L77).
- [E-0014-35:7 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L79).
- [E-0014-36:7 · L1–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L75).
- [E-0014-37:10 · L1–118 y L118](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L32).
- [E-0014-39:9 · L1–31](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md#L30).
- [E-0014-40:11 · Conjunto y L33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L32).
- [E-0014-43:7 · Conjunto,L1,L21](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L27).

### D-023 · Bloques extensos sin panel por idea

recurrente. 4 piezas; 4 incidencias mínimas. Gravedad: confunde (peso2); puntuación8.

Reglas: K2; controles: 20.

Ejemplos:
- [E-0014-27 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L72) (E-0014-27:5).
- [E-0014-28 · L1–23 y21–22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L73) (E-0014-28:5).
- [E-0014-37 · L9–12, L22–30, L50–115](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L30) (E-0014-37:8).

**Verificación antes de Óscar:** Capturas: una idea por recuadro institucional, con lectura y desarrollo legibles; no convertir un curso panorámico en lista de fórmulas. Código puede medir longitud y densidad de texto, pero criterio humano decide el corte.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-27:5 · L1–33](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md#L72).
- [E-0014-28:5 · L1–23 y21–22](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md#L73).
- [E-0014-37:8 · L9–12, L22–30, L50–115](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md#L30).
- [E-0001:pasos · HTML · encabezado, demostración y ejemplos](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md#L41).

### D-024 · Datos, modelo o error numérico sin interpretación suficiente

recurrente. 4 piezas; 4 incidencias mínimas. Gravedad: confunde (peso2); puntuación8.

Reglas: C2, B2, F8; controles: 2, 5, 13.

Ejemplos:
- [E-0014-12 · Láminas4–13,22–26,27–29](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L54) (E-0014-12:1).
- [E-0014-35 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L77) (E-0014-35:6).
- [E-0014-36 · L1–3/6–8/9–11/12–20/21–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L61) (E-0014-36:2).

**Verificación antes de Óscar:** Código: cada conjunto de datos/modelo tiene identificador y parámetros; un cambio exige aviso. Criterio humano: distinguir interpolación elegida, datos medidos y trayectoria real; dos puntos no determinan toda función. Distinguir error absoluto de falta de área y cero exacto de redondeo. Capturas: identificar el grupo utilizado en cada cuenta.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-12:1 · Láminas4–13,22–26,27–29](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md#L54).
- [E-0014-35:6 · L1–61](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L77).
- [E-0014-36:2 · L1–3/6–8/9–11/12–20/21–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L61).
- [E-0014-40:7 · L15](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L28).

### D-025 · Gráfico incompatible con soporte, centro o escala

recurrente. 2 piezas; 2 incidencias mínimas. Gravedad: error matemático (peso4); puntuación8.

Reglas: B1, F6, F8, H6; controles: 1, 12, 13, 18.

Ejemplos:
- [E-0014-35 · L35/38/40/42/45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L58) (E-0014-35:1).
- [E-0014-36 · L21–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L58) (E-0014-36:1).

**Verificación antes de Óscar:** Código: generar coordenadas y etiquetas desde los mismos parámetros de la fórmula; comprobar soporte, alturas, unidades y normalización. Capturas: colocar centros y barras respecto de graduaciones visibles, y declarar cualquier esquema que no esté a escala.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-35:1 · L35/38/40/42/45](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md#L58).
- [E-0014-36:1 · L21–23](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md#L58).

### D-026 · Interpretación de signos o magnitudes contradice la cuenta

recurrente. 2 piezas; 2 incidencias mínimas. Gravedad: error matemático (peso4); puntuación8.

Reglas: B1, C2, F8; controles: 1, 5, 13.

Ejemplos:
- [E-0014-02 · Lámina70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L54) (E-0014-02:1).
- [E-0002-H04 · HTML · definición de a prima](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L27) (E-0002-H04:prima).

**Verificación antes de Óscar:** Código: comparar signo y valor absoluto de los números citados con la conclusión verbal. Criterio humano: leer texto, cuenta y gráfico juntos; verificar que «magnitud» no se confunda con signo.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-02:1 · Lámina70](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md#L54).
- [E-0002-H04:prima · HTML · definición de a prima](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md#L27).

### D-027 · Cuenta visible irreproducible por precisión oculta

recurrente. 3 piezas; 3 incidencias mínimas. Gravedad: confunde (peso2); puntuación6.

Reglas: C2, C10, B5; controles: 1, 5.

Ejemplos:
- [E-0014-26 · L7–8,12,14](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L58) (E-0014-26:1).
- [E-0014-40 · L6 y L9](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L25) (E-0014-40:4).
- [E-0014-43 · L10,fila2](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L22) (E-0014-43:2).

**Verificación antes de Óscar:** Código: recalcular desde los datos realmente impresos, no los internos; separar exactos y aproximados e indicar precisión. Capturas: confirmar las cifras que lee el alumno. Distinguir falta de trazabilidad de un fallo de la integración o del cálculo interno.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-26:1 · L7–8,12,14](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md#L58).
- [E-0014-40:4 · L6 y L9](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md#L25).
- [E-0014-43:2 · L10,fila2](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md#L22).

### D-028 · Figura recortada en la exportación revisada

hallazgo aislado conservado. 1 piezas; 1 incidencias mínimas. Gravedad: confunde (peso2); puntuación2.

Reglas: H16; controles: 18.

Ejemplos:
- [E-0014-33 · L2/5–8/15–23/31–56, especialmente L7/8/38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L64) (E-0014-33:2).

**Verificación antes de Óscar:** Código: comparar cajas de figuras con límites de lámina. Captura individual exportada: comprobar que ejes, curva y rótulos quedan enteros. No trasladar automáticamente el defecto del JPG al archivo privado.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0014-33:2 · L2/5–8/15–23/31–56, especialmente L7/8/38](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md#L64).

### D-029 · Registro anuncia destino antes de llegar el objeto

hallazgo aislado conservado. 1 piezas; 1 incidencias mínimas. Gravedad: confunde (peso2); puntuación2.

Reglas: F8, G-1, G-3, G-6; controles: 13, 14, 15.

Ejemplos:
- [E-0002-H07 · HTML · autoplay progreso0,12](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L27) (E-0002-H07:sincronizacion).

**Verificación antes de Óscar:** Código: confrontar índice discreto anunciado y posición interpolada durante toda transición; sincronizar llegada o rotular explícitamente origen y destino. Capturas/vídeo de la transición confirman el significado, no solo el estado final.

Regla nueva: no se propone; existe regla aplicable. Se propone hacer verificable su cumplimiento.

Estado de las piezas: Frecuencia histórica del informe; no certifica que el defecto siga presente en una versión posterior.

Incidencias contadas (detalle íntegro en evidencias.json):
- [E-0002-H07:sincronizacion · HTML · autoplay progreso0,12](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md#L27).

## Control

Alcance de esta entrega: catálogo de informes, no una presentación nueva ni revisión de una versión corregida. Se responden las28 preguntas vigentes más las cuatro de presentaciones; no se reutilizan sus «sí» para certificar las54 piezas.

| # | Respuesta | Evidencia |
|---|---|---|
| 1 | sí | Frecuencias y orden se recalculan desde evidencias.json; validar.py coteja cobertura, unicidad,28 afirmaciones matemáticas y correspondencia JSON/MD. No se declara nueva comprobación de todas las cuentas de las piezas. |
| 2 | sí | Unidad y mínimo documental definidos; formulaciones con hipótesis omitidas separadas de aritmética falsa; estado pendiente no presume inspección privada. |
| 3 | no aplica | No hay recurrencias nuevas. |
| 4 | sí | Pesos y prioridad son una convención explícita de este catálogo, no un teorema ni tiempo medido. |
| 5 | sí | Cada frecuencia enlaza registros con pieza, localización, commit y fuente. |
| 6 | no aplica | No se desarrolla una clase ni una secuencia algebraica nueva. |
| 7 | no aplica | No hay despejes de una pieza de alumno. |
| 8 | sí | Se define puntuación=piezas× peso y se conserva alcance/hipótesis de cada hallazgo. |
| 9 | no aplica | No se presenta demostración matemática nueva. |
| 10 | sí | Se explican unidad de incidencia, peso, puntuación y pendiente; IDs enlazan a hallazgos. |
| 11 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 12 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 13 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 14 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 15 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 16 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 17 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 18 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 19 | no aplica | Este catálogo no contiene animaciones ni lienzos; no certifica las de las piezas. |
| 20 | no aplica | Informe Markdown solicitado, no hoja didáctica con animaciones. |
| 21 | no aplica | No es una clase; los defectos de práctica se inventarían indebidamente en un catálogo. |
| 22 | no aplica | Ficha de revisión E-0058 identificada. No es pieza de alumno; no se inventa logo. |
| 23 | sí | 54 informes y maestro con enlaces inmutables en Fuentes leídas/evidencias.json; no se atribuyen lecturas académicas nuevas. |
| 24 | sí | Límites y correcciones no verificadas declarados abajo. |
| 25 | no aplica | No se define un concepto matemático central para alumnos; el objeto son informes primarios. |
| 26 | sí | La metodología explica la notación de IDs y frecuencia antes de usarla. |
| 27 | no aplica | Sin animación de concepto general. |
| 28 | no aplica | Sin gráfico didáctico HTML nuevo. |
| P1 | no aplica | Entrega de revisión en Markdown/JSON; no se produce ni se recibe una presentación nueva. |
| P2 | no aplica | Entrega de revisión en Markdown/JSON; no se produce ni se recibe una presentación nueva. |
| P3 | no aplica | Entrega de revisión en Markdown/JSON; no se produce ni se recibe una presentación nueva. |
| P4 | no aplica | Entrega de revisión en Markdown/JSON; no se produce ni se recibe una presentación nueva. |

## Cuentas rehechas

87 agregados rehechos (piezas, incidencias y puntuación para 29 tipos):87 coinciden,0 diferencias; cobertura de 54 piezas. Verificar con validar.py. Los 28 hallazgos matemáticos se transcriben y deduplican desde sus informes, sin sumar comprobaciones de código como si fueran errores distintos. Esta tarea no vuelve a ejecutar todas las cuentas de las 43 presentaciones ni incorpora sus miles de comprobaciones al contador de esta entrega.

## Fuentes leídas

- [LEEME · canal y contrato](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/LEEME.md): formato y comunicación.
- [Prompt maestro v2 vigente · Partes4–6](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/taller/PROMPT-MAESTRO.md): clasificación contra reglas,28 controles,4 de presentaciones, excepciones O11 y controles22–24.
- [P-0058 completo](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/pedidos/P-0058-para-chatgpt.md): alcance y salida; [ESTADO](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/ESTADO.md) y todos los pedidos para ChatGPT: vigencia, sustituciones y entregas recibidas.

Fuentes primarias del catálogo (no citas de fuentes académicas de segunda mano):
- [E-0014-01 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/927969a61b1235d0cf5f8a1757d7ff7f84594a4c/intercambio/entregas/E-0014-01/informe.md): clasificación de hallazgos. SHA-256 `53ca5fe48ba28819c250d6fce6b05267017342fdc28f8cf42b7064bd9c754295`.
- [E-0014-02 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/28d64533410fae3c2e35e6e39a316eadc1af815e/intercambio/entregas/E-0014-02/informe.md): clasificación de hallazgos. SHA-256 `6d45a937523017dd98b43cd04dcd7b68e0d421f6710558e7ebf51c47ffb7c5de`.
- [E-0014-03 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/91f5bd3128acd7c599e0426b7e3509a9dc567059/intercambio/entregas/E-0014-03/informe.md): clasificación de hallazgos. SHA-256 `293df008588700846f89c916af8d684c1044ae4fdb69a7e3aa026ab6c10d1af6`.
- [E-0014-04 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe948e136dffc83601852c70e24f25e85fa28f9c/intercambio/entregas/E-0014-04/informe.md): clasificación de hallazgos. SHA-256 `9a28023d041d6169131fd15b6522c7d344ca37fab52961b6b0d36aac543f49b2`.
- [E-0014-05 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5bbd31a9e7732f635d4567f87452d1bde5d3da2a/intercambio/entregas/E-0014-05/informe.md): clasificación de hallazgos. SHA-256 `66d1d98e34cf791504281dad9cb2e64e1b21023730f78ea3d72f125deabafaac`.
- [E-0014-06 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6be603322e0a139bb0ba0ef0e6dd97a211a0f8f/intercambio/entregas/E-0014-06/informe.md): clasificación de hallazgos. SHA-256 `f4ef58f62ed805e619a650f29d44ae971a100951b3a7703bbe584927cda3f5a4`.
- [E-0014-07 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cb645335ffe111697fce89ead842be99bdb3d9ee/intercambio/entregas/E-0014-07/informe.md): clasificación de hallazgos. SHA-256 `475c14e118749128ce1587229c0227768ea27fd9a17db09372510f9773487f8f`.
- [E-0014-08 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/024ae36efba55a158a8fbf44b06f12189d843077/intercambio/entregas/E-0014-08/informe.md): clasificación de hallazgos. SHA-256 `25d42385b44fdc621ba33204dac76f42bd7e2ec23ebff7d34fe32d96819b1254`.
- [E-0014-09 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/80f8aa9db76459a087565d9d71e1d2dd42bb4ed7/intercambio/entregas/E-0014-09/informe.md): clasificación de hallazgos. SHA-256 `d43ccc3469c582ae252f4e8fb244eaa65f8f103cf5abc9672ba582f14fb5f921`.
- [E-0014-10 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/e91cae3dc870a1dd1f07945a0b33a5059775cd5b/intercambio/entregas/E-0014-10/informe.md): clasificación de hallazgos. SHA-256 `7e58f855ab27b1c843c8018fe523b4bc1c3d59c2ba7d2c55f08da41238e24345`.
- [E-0014-11 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3f9b7c7d508c3ea7be9b7265fcbff691b02c70a9/intercambio/entregas/E-0014-11/informe.md): clasificación de hallazgos. SHA-256 `ef17e813da4de3d9ee266ccb33a070d4262834cd7f83d99c33a874561bf42c96`.
- [E-0014-12 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/d3cc17c6a84eb22ea9f958d4802fe7d50e49857c/intercambio/entregas/E-0014-12/informe.md): clasificación de hallazgos. SHA-256 `8d58daca30f2576fa538a9db056b6237f2ae7beefab4ce9c7c1a6ef9eab73a31`.
- [E-0014-13 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7b5ee2e3c938c4db63ba2b20a6038e63e0f92ad7/intercambio/entregas/E-0014-13/informe.md): clasificación de hallazgos. SHA-256 `5a6f3df96dc386176568022fb48f9f4da5f9ad18043c02c653089fd1a3815b08`.
- [E-0014-14 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fa80d7ce7f57de97458b2a594f7b62515e3c6036/intercambio/entregas/E-0014-14/informe.md): clasificación de hallazgos. SHA-256 `51c12839a1cdc6225a3c76f960a0e9ff7b7e39a8d198f0116e31b154af88e9cc`.
- [E-0014-15 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/526ac99d57326539908b5a38afa009c8b4d2ef70/intercambio/entregas/E-0014-15/informe.md): clasificación de hallazgos. SHA-256 `e3c530d717177fc10d1cdf46426286a6bb99037cd541f2be54f34c100b312fcd`.
- [E-0014-16 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/4ffcbaea31ceb4fe737ceafbb5610723a597caa8/intercambio/entregas/E-0014-16/informe.md): clasificación de hallazgos. SHA-256 `5879190b93cd06474862f657a66ef7e8253fbc19fa63e5cf1f251ac3b63c03d9`.
- [E-0014-17 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/46f4bbfb97a4cc09a905221b3b95d187fd1dcf24/intercambio/entregas/E-0014-17/informe.md): clasificación de hallazgos. SHA-256 `ddd0c3a4d9c2f3138a4aa1bda7593411851df7284819220a4006d738a1d1b615`.
- [E-0014-18 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/eef976843ac5f9d867d6e9fa0c0f7dedab022a19/intercambio/entregas/E-0014-18/informe.md): clasificación de hallazgos. SHA-256 `cedb21df3d57c4a12ad47cce2ad93ac6bb751b2d1345f0f410c73be4c56b8a20`.
- [E-0014-19 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/bbf12f751d3872b9ba367d84f296c18a6b53595e/intercambio/entregas/E-0014-19/informe.md): clasificación de hallazgos. SHA-256 `c82846219a88684fb6caa1ad171c22ca149f98d72bc57e308c0777b29c722295`.
- [E-0014-20 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe2eed022e1125415e5cce9ea88ffe7f28cd82b9/intercambio/entregas/E-0014-20/informe.md): clasificación de hallazgos. SHA-256 `181a604aa3080ac404f595717f8c68db7c5b6ed7205fdb708e614ea701359c9b`.
- [E-0014-21 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/5e2bad5b10fd4b8f2be810ad92d4a1a792ef32a0/intercambio/entregas/E-0014-21/informe.md): clasificación de hallazgos. SHA-256 `852794ceb1d0a4e68a52e78b97b15cdeb39eadbac649e6b11549d8b2b8b2e0ff`.
- [E-0014-22 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2e26136e20b1c151a7d0ad5d356bcf77a1b46571/intercambio/entregas/E-0014-22/informe.md): clasificación de hallazgos. SHA-256 `d1065a65704da9205a13831d6156c22b111a9d7a4d0191e02ee9311edfab1edf`.
- [E-0014-23 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/806dfa070d84b47ee58a58069f70c10a54710e98/intercambio/entregas/E-0014-23/informe.md): clasificación de hallazgos. SHA-256 `f6e21b538b7bb9fb261aa2240c94463b808672aabb4cffe89fc2f3ac0c715d80`.
- [E-0014-24 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b95588e56a3bdb7bb85dd53c3ac20f07ba710e70/intercambio/entregas/E-0014-24/informe.md): clasificación de hallazgos. SHA-256 `be0ef876ddab06e313f54ae7293c1f8af619e657a1595095415d60d1acdcf74f`.
- [E-0014-25 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cc1bad8b8affa979df52c323025a84f1fc4b5dff/intercambio/entregas/E-0014-25/informe.md): clasificación de hallazgos. SHA-256 `5953d5e6c1c878919e830666ba640a841517bd4fca3dbbfea7861a78fa077df5`.
- [E-0014-26 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/fe76f0add1aae14376328df4b039a5c8f0db0117/intercambio/entregas/E-0014-26/informe.md): clasificación de hallazgos. SHA-256 `634f2f0775336713c090fcfa9da2888d723f4f3cc73a2ee0ec0147fe30ba3998`.
- [E-0014-27 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a92f0d297bbcb8012feffeff93debae18213d63c/intercambio/entregas/E-0014-27/informe.md): clasificación de hallazgos. SHA-256 `3303d563c5bf49e44496988b70c72358610d819aab281d5b9d3ef1d1e3385ab1`.
- [E-0014-28 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/2b766cbc9d05a41c2d905c8191063c9006ebaf2e/intercambio/entregas/E-0014-28/informe.md): clasificación de hallazgos. SHA-256 `8c659ecabbcfe24b2725f24f7ab3d31156124e5fcd942df730ac6329bdaaa969`.
- [E-0014-29 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/c6ac34ff1e90f10857738500a1d3ee470c68e1ff/intercambio/entregas/E-0014-29/informe.md): clasificación de hallazgos. SHA-256 `008d1a186584b888aded168b8575e9245cd596a6ac7f5366a0ffb7d8eedbe1ae`.
- [E-0014-30 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/7f3ae7b7def4084974c306a7d6de4a70b30029c9/intercambio/entregas/E-0014-30/informe.md): clasificación de hallazgos. SHA-256 `7201b55d30c575a8bcdd56247b3d892c8099d9ef04d0d4385c3161d3b65e2772`.
- [E-0014-31 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/f9a61da87f7dede6b97f48db6e51d1f8e5367529/intercambio/entregas/E-0014-31/informe.md): clasificación de hallazgos. SHA-256 `b0b5b6463a9e33936dead1eea20658dd8c5ca1090b5df590f526e46bb587ff89`.
- [E-0014-32 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/9645f981d71a613514c4a57c5bd9c3016426bd19/intercambio/entregas/E-0014-32/informe.md): clasificación de hallazgos. SHA-256 `1739d120f30f3ac8fbfad6b0cd0012c9ed84edd6c382c9bc8c750afecddf207a`.
- [E-0014-33 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/b964229ed49d272da7495bd14c0bfa02b5093da5/intercambio/entregas/E-0014-33/informe.md): clasificación de hallazgos. SHA-256 `5bdf60c910647d76b7184acaebc35b17e664767c3b7a9bcf3edc806f88a77377`.
- [E-0014-34 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/59f4944eba43949da11cf2beadf4b7021f5a9ad8/intercambio/entregas/E-0014-34/informe.md): clasificación de hallazgos. SHA-256 `f79f4fcfecccb8df00a59b8972107310e401628ff1cecb2f50a0474d11d388d1`.
- [E-0014-35 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/cf01c88ae66def86ef9e9ab48cd502ecd40ff553/intercambio/entregas/E-0014-35/informe.md): clasificación de hallazgos. SHA-256 `d93ab56164d4f0bc99cd4c1659912b89f01ce6e53faf489e18b01e7526a5a803`.
- [E-0014-36 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3bfe078c794804e513f379facafda63c82b1d04/intercambio/entregas/E-0014-36/informe.md): clasificación de hallazgos. SHA-256 `56446555bdb5c4b61a0f52932c9966d41ef9fb2a90c28b73c62fbc7340e3ca3a`.
- [E-0014-37 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/294ee185cda143f53adbbf07b4b8d1f795741a2c/intercambio/entregas/E-0014-37/informe.md): clasificación de hallazgos. SHA-256 `f67c9c04ef59f371337492189a63ff1900045bc112df2d59e8c7fd6cddba0504`.
- [E-0014-38 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/1ded1f39709a32d56040d18a9622070be77c271f/intercambio/entregas/E-0014-38/informe.md): clasificación de hallazgos. SHA-256 `4c1aa84007830acda68599d2ee7f6c9535299a3ef6893b1394aaed8c98f7b0c3`.
- [E-0014-39 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/faea936567123bb03565de89117d23725fc5007f/intercambio/entregas/E-0014-39/informe.md): clasificación de hallazgos. SHA-256 `5227c2019b0f1e9a1f5fa49458a85ba178407bfd6fa35f1dfa349c3b9da5d3de`.
- [E-0014-40 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/624b867e9d4e8f2c430d5057a8e492883ee148ff/intercambio/entregas/E-0014-40/informe.md): clasificación de hallazgos. SHA-256 `7c0ef717a4cefc7b8f81a6d26c09be0ed04b3af12c48082166abeed82a70e240`.
- [E-0014-41 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/3890ecf496fc1c6f2d6b740974f818201a688980/intercambio/entregas/E-0014-41/informe.md): clasificación de hallazgos. SHA-256 `ca4f1fdbc49738872aa54a1546f1fd6dd98978acbc108e7811dc8c9237842c85`.
- [E-0014-42 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/a3a4584e91ef52c1b58f27b88a0e759ab41545ac/intercambio/entregas/E-0014-42/informe.md): clasificación de hallazgos. SHA-256 `53084c2034f60fbcd7350b3326f26811f002590a44d4333e5f7339ff117b53f0`.
- [E-0014-43 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/26b7d37ce1cd25ac853c62abd3a0b3909e2ba2b9/intercambio/entregas/E-0014-43/informe.md): clasificación de hallazgos. SHA-256 `16ef127cad615d296476066f790a742e4f6b14f8017c6f4c48b485318d0e6c3e`.
- [E-0002-H01 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H01-de-chatgpt.md): clasificación de hallazgos. SHA-256 `319c540da2ee0b9521d92ab3607bc040221ed9e144ff734d136eed45b6ce6159`.
- [E-0002-H02 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H02-de-chatgpt.md): clasificación de hallazgos. SHA-256 `115d012166abb4d2020e948381d1fe47a6037399fe060159c440304cce5bdb29`.
- [E-0002-H03 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H03-de-chatgpt.md): clasificación de hallazgos. SHA-256 `77fe8f8bb16b7d185f6a4bff75866194f273eb055729355cf8f6116fda4a7fd7`.
- [E-0002-H04 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H04-de-chatgpt.md): clasificación de hallazgos. SHA-256 `09b835264958b460a68f213dd213234815920f80eb1f3897e7596e74c23f77ca`.
- [E-0002-H05 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H05-de-chatgpt.md): clasificación de hallazgos. SHA-256 `49852016ddf0cf605d8ea8a5a04179841f2f111eb4356951474d3f00b80c31c7`.
- [E-0002-H06 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H06-de-chatgpt.md): clasificación de hallazgos. SHA-256 `6de9572d05e89aab812480b7f228a0f7ea8be9bfc7b2d7505e776eb68a87bdab`.
- [E-0002-H07 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H07-de-chatgpt.md): clasificación de hallazgos. SHA-256 `17906c07a2fa6585a2d6af03bfa2c7d7c759de7f81c53071f7f79071c0ed5391`.
- [E-0002-H08 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H08-de-chatgpt.md): clasificación de hallazgos. SHA-256 `1301805cbd68b52f6a6f24e34ae014a632074980ed1fc445127dec87d2e92440`.
- [E-0002-H10 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H10-de-chatgpt.md): clasificación de hallazgos. SHA-256 `9a4a534407491dd85d166ae6f5268e85315a0bc290153305e103446f7d15d314`.
- [E-0002-H11 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0002-H11-de-chatgpt.md): clasificación de hallazgos. SHA-256 `1b24a1031e97ddf9706a5e131e4ce653be61783821ed7d77b3b6bbff0bbf4977`.
- [E-0001 · defectos, controles y límites](https://github.com/Oscar2676/oscaracademy-ejercicios/blob/53963d641bb86bd3f1846946d02649a8cb2c38c3/intercambio/entregas/E-0001-de-chatgpt.md): clasificación de hallazgos. SHA-256 `675d9b081caff2c0e9ca2be23b870239ced1380292f91e8841b5c7f471874a0f`.

Los enlaces académicos de aquellos informes son antecedentes de sus revisiones. No se afirman reabiertos en esta tarea, que cataloga informes; no se usa un resumen de buscador como lectura. Los textos completos de los hallazgos, líneas y commits están en evidencias.json.

## No pude comprobar

- Informes inaccesibles: ninguno de los54 pedidos como insumo. No se revisaron de nuevo todos los JPG, fuentes originales, clics, editabilidad, HTML820/390 ni el taller privado.
- Frecuencia física exacta de cada aparición en todas las láminas/clics: los informes agrupan rangos. Se entrega el mínimo documental explícito, no una cifra inventada.
- Correcciones posteriores de las 43 presentaciones: no se recibió versión corregida verificable; los 28 hallazgos se dejan pendientes. Una propuesta de corrección o APR impresa no acredita resolución.
- No se toma como defecto demostrado la ausencia de un estado final en un JPG inicial, ni notas privadas no recibidas, ni el riesgo de anticipar una respuesta por orden de clics no observado. Registros apartados en evidencias.json.
- La ausencia de fuentes/limitaciones o logo se conserva como pendiente no bloqueante; un original privado no recibido no se declara inexistente. No se certifica tiempo de revisión de cinco minutos.

## Usado sin demostrar (y avisado en la pieza)

La clasificación y los pesos son criterios editoriales explícitos, no una demostración. Los enunciados matemáticos citados conservan la evidencia de su revisión original; este catálogo no sustituye sus fuentes ni aporta una nueva revisión de las piezas.

## Dudas para Óscar

Ninguna decisión necesaria para entregar este catálogo. Claude puede contrastarlo y preparar v3 con Óscar; no se modifica el maestro ni se aprueba ni se publica desde esta entrega.

Creado por Oscar Morales León asistido por IA.
