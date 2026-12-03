ENTREGA E-0014-31 · de ChatGPT · 2026-12-03 17:12 UTC

Responde al pedido: P-0014 · pieza 31 · ED03 «Modelos exponenciales con ecuaciones diferenciales» REV01.

## Qué hice

Leí las 50 láminas autorizadas, rehíce sus cuentas manualmente y mediante código exacto/simbólico.
Contrasté modelo, solución, duplicación, semirreducción y límites de aplicación con fuentes académicas realmente abiertas.
Entrego revisión y propuesta O10 sin corregir las láminas. Esta revisión no acredita tres revisiones independientes por tres agentes.

## Resultado

**Dictamen: vuelve a producción.** Las 86 comprobaciones coinciden; no encontré resultados falsos en las cuentas verificadas. Se conserva correctamente el caso cero, se prueba la familia completa sin dividir por N, se justifica unicidad/globalidad y se distinguen tasa instantánea, factor e incremento relativo. Los datos son expresamente ilustrativos: no atribuirlos a una sustancia o población real.

Archivos en `intercambio/entregas/E-0014-31/`: `informe.md`, `recalcular.py`, `cuentas.json`, `O10.md`, `insumos.json`.

## Control

«No» técnico significa no comprobado desde JPG; no demuestra una falta en los originales privados. P-0014 excluye subir PPTX; O11 admite fórmulas antiguas como imágenes, manteniendo edición de textos/cajas/figuras.

|N.º|Respuesta|Evidencia|
|---|---|---|
|1|sí|86 comprobaciones coinciden; detalle reproducible y recálculo manual abajo. No certifica cada píxel ni todos los teoremas.|
|2|sí|L2 distingue tiempo físico t≥0 de solución real; L5 cociente N≠0; L15 factor no nulo; L17 intervalo; L31/42 N0>0 y signos de k; L44 denominador no nulo.|
|3|no aplica|Se evalúan fórmulas explícitas en tiempos sucesivos, no se define un algoritmo por recurrencia.|
|4|sí|L2/11/20/21/49 avisan derivación, propiedades exponenciales/logarítmicas, límites y consecuencia del TVM como prerrequisitos.|
|5|sí|L25–27 y37–39 identifican k desde dos datos; L29/40 cada valor sale de fórmula; L31–33/42–43 deducen tiempos.|
|6|no|Varias operaciones en una línea/etapa; D1.|
|7|no|L10/13/15/25/26/29/38/40/43/44 necesitan desdoblar sustitución y simplificación; D1.|
|8|sí|L8–17 prueba origen, completitud y dato; L18/19 incluyen cero; L31–33 y42–43 derivan fórmulas con restricciones y unidades.|
|9|sí|L8 aclara que verificar no prueba completitud; L9 propone expresión de derivada cero; L10–12 cumple método; L17 deduce unicidad/globalidad.|
|10|no|L2/3/6/15/43/44 explican muchas cantidades, pero falta lectura de algunos signos al primer uso; D3.|
|11|no|Hay guías de lectura y estados finales concordantes, pero no secuencia completa verificable desde JPG; tangentes/factor auxiliar/intervalos requieren dibujo explícito; D2.|
|12|no|L3 menciona tangente sin trazarla; L9–11 introduce W sin gráfica propia; L31–33/42–45 tiempos y cambios sin cotas generales; D2.|
|13|no|N y datos numéricos concordantes; W constante, tasa tangente y cociente relativo no quedan identificados en figura propia; D2.|
|14|no|No se prueban clics ni permanencia de cada operación desde imágenes finales.|
|15|no|No se reproduce movimiento, pausas ni ritmo.|
|16|no aplica|d/dt es operador derivada, no corte de un sólido; la pieza lo aclara L8. No hay integral ni cuerpo de espesor diferencial.|
|17|no aplica|No hay giro ni eje de rotación.|
|18|no|L34 ya dibuja Δt y ΔN correctamente, pero rótulos pequeños en figuras y cotas generales de duración pendientes; D2.|
|19|sí|Fórmulas compuestas visualmente, fracciones/exponentes legibles en expresiones principales y sin LaTeX crudo; edición aparte P1.|
|20|sí|Pasos numerados con colores y recuadros; L2/49 tarjetas; no largos bloques corridos.|
|21|no|Casos desarrollados con cantidades genéricas no constituyen práctica A/B/C, con pista, solución y C cotidiano; D4.|
|22|no|ED03/REV01/Pendiente de APR sí; crédito distinto del literal K7. Logo oficial no verificado, no bloqueante; D6.|
|23|no|L49 nombra obras/secciones y remite enlaces a notas privadas no vistas; esta ficha entrega enlaces abiertos. Pendiente no bloqueante.|
|24|sí|L7/20/23/36/37/46 explican idealización continua, dato ilustrativo, límites físicos y validación; no confunde exactitud matemática con medición.|
|25|sí|Modelo clásico N'=kN y exponencial contrastado con OpenStax y Lamar; segunda lectura central independiente realmente abierta.|
|26|no|Falta lectura inicial de ∈, ℝ, prima, corchetes de unidad, límites, valor absoluto y Δ; D3.|
|27|sí|Curvas exponenciales para el concepto; horizontales L18/19 son casos cero/constante, recta L35/36 es comparación expresamente lineal.|
|28|no|Figuras laterales pequeñas; no HTML para medir H17 a820/390 px; D2.|
|P1|no|Edición de textos/cajas/figuras no comprobable desde JPG; respetar O11 para fórmulas antiguas.|
|P2|no|Fuente privada de fórmulas no recibida; código del revisor no la sustituye.|
|P3|sí|L50 dice «Fin» y «Muchas gracias».|
|P4|no|Correspondencia HTML/PPTX por lámina y paso no verificable desde JPG.|

## Defectos numerados

1. **L8–16/25–27/29–33/35–45 · paso faltante.** Qué dice: deducciones correctas con dos o más operaciones agrupadas. Qué debería verse: una operación nombrada por clic, conservando las anteriores. L8 derivar exponencial con cadena y después multiplicar por C. L10 expandir producto, factorizar, sustituir N'=kN, restar kN−kN y multiplicar por cero por separado. L12 ya separa reunión de exponentes, cero y e⁰: conservar esas líneas, explicitar cancelación final.
   L13 desdoblar k·0=0, e⁰=1, C·1=C y simetría C=N0. L14 calcular derivada antes de reconocer kN; no limitarse a escribir N' al final de igualdad. L15 escribir la misma multiplicación por e^(−kt0) en ambos miembros, reunir exponentes, reducir a e⁰ y despejar C; L16 evaluar t=t0 antes de simplificar.
   L25 dividir ambos lados por100, luego reducir400/100; L26 aplicar ln a ambos miembros, usar ln(exp(2k))=2k, dividir por2, usar ln(2²)=2ln2 y cancelar2 por separado. L29/30 no revelar potencia, producto y resultado como una sola operación. L31 separar sustitución de t+TD, propiedad del producto y cancelación del factor positivo; L32 nombrar división por k>0; L33 evaluar cociente exacto y después unidad.
   L35/36 separar productos por0/1/2 de sumas. L38 separar ln1=0, resta y división por2. L39/40 separar potencia negativa, recíproco y división numérica. L42 separar sustitución, reunión de exponentes, cancelación y aplicación de ln. L43 escribir −ln2÷(−ln2/2), multiplicar por recíproco, cancelar signos y ln2 antes de2h. L44 factorizar N(t) en el numerador, cancelar con denominador no nulo y escribir resultado; L45 separar exp(ln2)=2 de2−1=1. Por qué: C1–C4. La matemática es válida; el defecto es presentación de operaciones agrupadas.

2. **L3–6/9–17/25–45, especialmente L3/9–11/31–33/42–45 · confunde.** Qué muestra: N y casos numéricos en paneles pequeños; algunas expresiones nuevas solo están en texto. Qué debería verse: L3 trazar tangentes en(0,100) y(2,400), con triángulos de pendiente y tasas100ln2 y400ln2; distinguir tangente de secante. L4 marcar también punto de altura200 y su tasa200k si se usa esa comparación. L6 conservar unidades en ejes y exponente sin dimensión: es correcto, no cambiarlo por una unidad de cantidad.
   L9–11 mostrar W(t)=e^(−kt)N(t) como función constante C, con eje temporal, altura C y correspondencia con los factores; una curva de N por sí sola no representa W. L12/13/17 ya muestran tres curvas de familia rotuladas: conservarlas y ampliar rótulos. L25/26 ya tienen ambos datos y proyecciones; mantenerlos. L29 marcar todos los valores calculados en la curva, conservándolos; L30 es un estado final útil para verificar esa presencia, no motivo para borrar puntos.
   L31–33 marcar t y t+TD con cota TD en eje temporal y alturas N(t)/2N(t). L42–43 hacer lo análogo con TM y N(t)/2. L44/45 cotar h, N(t), N(t+h), diferencia vertical y el cociente relativo; la curva exponencial sin esos rótulos no muestra por sí sola R(h). L34 ya distingue Δt=1h y aumentos100/200/400, y L40/41 conserva(0,80),(2,40),(4,20),(6,10): mantenerlos, no pedirlos como inexistentes.
   Ampliar gráficos y contraste de rótulos sin cambiar paleta institucional. En HTML comprobar lienzo de ancho completo, lecturas debajo y mínimos H17 a820/390px. No deducir tamaño tipográfico original de la resolución JPG ni afirmar ausencia de animación privada. Por qué:F7/F8/H6/H14/H17; controles11–13/18/28.

3. **L1–50 · confunde.** Qué dice: se explica significado de N,t,k,N0,e,ln,unidades,Nestrella y valor absoluto; no todos los signos se leen al aparecer. Qué debería verse: desde primer uso «ene prima», «ene sub cero», «pertenece a los reales», «corchetes indican dimensión», «tiende a más infinito», «distinto de cero», «delta ene», «valor absoluto de ka», «te sub de/eme». L2 precisar verbalmente «logaritmo natural, función inversa de la exponencial natural»; no atribuir función inversa al número e. L15 sí explica Nestrella y L43 sí explica signo del valor absoluto: completar lectura sin borrar lo correcto. Por qué:D6/26.

4. **L1–50 · paso faltante.** Qué muestra: dos ejemplos ilustrativos de crecimiento y reducción de una «cantidad», sin práctica A/B/C. Qué debería verse: tres ejercicios de distinto nivel con enunciado, pista y solución por operaciones, C con contexto cotidiano, datos/unidades y justificación del modelo. Un caso puede usar ahorro con capitalización continua idealizada o concentración bajo hipótesis explícitas; no presentarlo como dato real sin fuente. No basta renombrar el mismo ejemplo algebraico como cotidiano. Por qué:L1/L3, control21.

5. **O10 · menor.** Estimación50→38 con doce parejas contiguas; mapa adjunto. No se ejecutó fusión ni se autoriza quitar pasos/datos/figuras. Cabida, retención y letra≥80% requieren comprobar original. Las ampliaciones D1–D4 pueden aumentar el total final.

6. **L1–50 · menor.** Código, versión y estado sí figuran. Crédito visible «creado por Óscar Morales León con asistencia IA» debe coincidir con literal K7 «Creado por Oscar Morales León asistido por IA.». Logo oficial no comprobado, pendiente no bloqueante. Conservar cierre L50. Por qué:K7; no declarar aprobación.

## Cuentas rehechas

**86 verificaciones, 86 coinciden.** Incluye identidades, datos, puntos y comprobaciones suplementarias; no significa86 ejercicios diferentes. El código usa hipótesis de denominador no nulo donde corresponde; una cancelación simbólica no autoriza dividir por N=0.

Recálculo manual independiente:

- L3–6:N=100·2^t da N'=100·2^t·ln2; en0 vale100ln2 y en2 vale400ln2. Duplicar N duplica kN:200k=2(100k). Si N tiene dimensión Q y t dimensión T, N' tiene Q/T; de Q/T=[k]Q resulta[k]=T⁻¹ y[kt]=1, sin dimensión. En los ejemplos se usa el valor numérico de t en horas, como la pieza explica: no tomar logaritmo de una magnitud dimensional.
- L8–12:(Ce^(kt))'=Cke^(kt)=kN. Para cualquier solución diferenciable en intervaloI, W=e^(−kt)N tiene W'=−ke^(−kt)N+e^(−kt)N'=e^(−kt)(N'−kN)=0. Consecuencia del TVM avisada→W=C. Multiplicar por e^(kt)>0 da N=Ce^(kt). No se divide por N; incluye la función cero. El código verifica producto y sustitución, no pretende demostrar por muestreo el TVM general.
- L13–17:N(0)=Ce⁰=C=N0, así N=N0e^(kt). Su derivada satisface ecuación y su valor en0 satisface dato. Si N(t0)=Nestrella, C=Nestrella e^(−kt0) y N(t)=Nestrella e^[k(t−t0)], con el mismo dato y ecuación. Toda solución con ese dato coincide en intervalo común; la fórmula se extiende a todoR. No es una afirmación de globalidad de toda ecuación diferencial.
- L18–24:N0=0 implica N=0 y N'=0 para todo k; N'/N entonces no existe. k=0 implica constante N0. Con N0>0, el signo de N' es el de k; k>0 crece sin cota en el modelo, k<0 decrece a0 sin alcanzarlo en tiempo real finito. Con N0<0 el signo de derivada cambia respecto del caso físico positivo, y la pieza lo avisa. Tres curvas con N0=100 y k=ln2,0,−ln2 son100·2^t,100,100·2^(−t), todas pasan por(0,100).
- L25–30:400=100e^(2k)→4=e^(2k)→ln4=2k→k=ln4/2=ln2 por hora. N=100e^[(ln2)t]=100·2^t. En t0,1,2,3,4 da100,200,400,800,1600. Incrementos100,200,400; factores2 en cada hora. Se mantienen valores exactos, sin reemplazar ln2 por decimal.
- L31–34:para N0>0,k>0, N(t+TD)=2N(t) equivale a e^(kTD)=2; factor cancelado positivo. TD=ln2/k>0, independiente de t y N0. k=ln2 por hora→TD=1h; N(t+1)=2N(t). En cada base Δt=1h, alturasΔN=100,200,400, concordantes con L34.
- L35/36:L=100+100t da L0=100,L1=200,L2=300,L'=100; N2=400. Coincidir en0 y1 no identifica el mecanismo del modelo. Pendiente de la secante es(200−100)/(1−0)=100, no igual a las tangentes exponenciales de L3.
- L37–41:40=80e^(2k)→1/2=e^(2k)→2k=ln(1/2)=−ln2→k=−ln2/2 por hora. N=80·2^(−t/2). En t0,2,4,6,8 da80,40,20,10,5. Incrementos−40,−20,−10; razón1/2. Todos los puntos rotulados concuerdan y el valor permanece positivo.
- L42/43:con k<0,N0>0 se cancela N0e^(kt)>0 y e^(kTM)=1/2; kTM=−ln2. TM=−ln2/k=ln2/|k|>0. Sustituir k=−ln2/2 da TM=2h. No hay signo erróneo: OpenStax suele escribir decaimiento con coeficiente positivo y exponente−kt; esta pieza usa k negativo en+kt, equivalente.
- L44/45:N(t+h)=N(t)e^(kh), h>0; para N(t)≠0, R(h)=[N(t+h)−N(t)]/N(t)=e^(kh)−1. Con k=ln2,h1h, R1=2−1=1→100%. k sigue siendo ln2 por hora; ni1 ni100% reemplazan el coeficiente instantáneo. El cociente es adimensional.
- L12–17/47/48:familias50·2^t,100·2^t,150·2^t tienen en t3 alturas400,800,1200, concordantes con rótulos y eje. Las condiciones junto a TD/TM en cierre coinciden con sus deducciones.

## Fuentes leídas

Abiertas y leídas el3-dic-2026. No se atribuye lectura de notas privadas ni RAG no disponible.

|Fuente/sección|Enlace exacto|Qué comparé|
|---|---|---|
|OpenStax Calculus1,6.8 Exponential Growth and Decay, modelos/duplicación/half-life|https://openstax.org/books/calculus-volume-1/pages/6-8-exponential-growth-and-decay|Tasa proporcional, fórmula y tiempos. Convención de decaimiento e^(−kt) con k>0 equivale a k<0 en la pieza; no corregir un signo válido.|
|Lamar, Modeling with First Order DEs, Population, ejemplo3|https://tutorial.math.lamar.edu/Classes/DE/Modeling.aspx|Segunda fuente académica del modelo: separar proporcionalidad y aportes externos, determinar constante desde dos datos, unidades temporales e hipótesis. El ejemplo ajeno tiene otros datos y términos externos: no copiar su fórmula al caso puro.|
|OpenStax Calculus2,4.4, Population Growth and Carrying Capacity, introducción|https://openstax.org/books/calculus-volume-2/pages/4-4-the-logistic-equation|Interpretación de tasa proporcional constante y límites físicos del crecimiento ilimitado.|
|OpenStax Calculus1,4.4, consecuencia derivada nula implica constante|https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem|Justificación de W'=0→W=C en intervalo; prerequisito ya avisado.|
|OpenStax Calculus2,4.1, definición y verificación|https://openstax.org/books/calculus-volume-2/pages/4-1-basics-of-differential-equations|Satisfacer ecuación por sustitución y dato inicial por separado.|

## No pude comprobar

Edición, fuente/notas privadas, clics, permanencia, animaciones y ritmo en PPTX; equivalencia HTML/PPTX, teclado, adaptación820/390px y tipografías originales; logo oficial, reproducción en Mac y cada píxel/estado dinámico. Sí se leyeron las50 imágenes autorizadas. No se solicita subir originales excluidos por P-0014. No se conoce evidencia empírica de los ejemplos: la pieza expresamente los propone como ilustración, así que no es un dato inventado atribuido a medición.

## Usado sin demostrar (y avisado en la pieza)

L2/49 reglas de derivación, propiedades exponenciales/logarítmicas y límites elementales; L11 consecuencia del TVM; L20/21 límites exponenciales. Están avisados y no se marca una ausencia ficticia. La familia completa, dato, tiempos y cambio relativo sí se deducen dentro de la pieza.

## Dudas para Óscar

Ninguna que impida esta revisión. Corrige el productor en copia nueva; no se modifican/publican/fusionan originales ni se declara aprobación.
