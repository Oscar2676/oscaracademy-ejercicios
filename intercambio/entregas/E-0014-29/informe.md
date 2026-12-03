ENTREGA E-0014-29 · de ChatGPT · 2026-12-03 15:06 UTC

Responde al pedido: P-0014 · pieza29 · «Campos de pendientes» ED01 · Alternativa B · REV03.

## Qué hice

Leí las53 láminas autorizadas, sus cuentas y figuras, y rehíce los cálculos a mano y con código exacto/simbólico.
Contrasté definición de campo, solución, Euler, equilibrio y límites de unicidad con fuentes académicas realmente abiertas.
Entrego defectos y propuesta O10 sin modificar la presentación. Esta es revisión cruzada, no certificación de tres revisiones por tres agentes.

## Resultado

**Dictamen: vuelve a producción.** 91 comprobaciones,91 coinciden; no encontré resultados falsos en las cuentas examinadas. La pieza sí explica dominio, malla finita, igualdad frente a aproximación, dato inicial, unicidad local y un contraejemplo completo con derivada en la unión. Los pendientes no deben borrar esos aciertos.

Archivos en `intercambio/entregas/E-0014-29/`: `informe.md`, `recalcular.py`, `cuentas.json`, `O10.md`, `insumos.json`.

## Control

«No» por acceso técnico significa no comprobado, no ausencia demostrada en un original privado. P-0014 excluye subir PPTX. O11 permite conservar imágenes antiguas de fórmulas y requiere editabilidad de textos/cajas/figuras.

|N.º|Respuesta|Evidencia|
|---|---|---|
|1|sí|91 comprobaciones coinciden; archivo cuentas.json y manual abajo; el código no certifica cada píxel del campo.|
|2|sí|L6 dominioR², L37 h>0/n≥0, L43 rectángulo/regularidad, L45–47 y≥0/derivada solo y>0, L48/49 x≠0.|
|3|sí|L37–41 Euler tiene inicial, índices, regla de abscisa/altura y tres términos completos; se comprobaron los tres. No enuncia fórmula cerrada que deba cotejarse.|
|4|sí|L2 avisa reglas de derivación/TVM; L27 avisa consecuencia del TVM; L43/52 unicidad sin demostración; L47 raíz y límite como prerrequisitos.|
|5|sí|L7–9 coordenadas y cálculo de pendiente; L12–14 nueve sustituciones; L19–22 candidata y comprobación; L39–41 cada subida/altura.|
|6|no|Quedan igualdades con operaciones juntas L3/4/8/9/17/20/21/27/36; D1. No se informa ausencia general de desarrollo.|
|7|no|L20/21/36 despejes válidos pero última línea agrupa productos/simplificación; D1.|
|8|sí|Secante→derivada L3/4; campo L7–17; solución L19–29; Euler L37/38 y ejemplos; origen y límites expuestos.|
|9|sí|L19 propone candidata, L27 anuncia completitud, L44 prueba por mismo problema inicial, L45 anuncia contraejemplo y L46 comprueba unión.|
|10|no|Lecturas útiles en L5/6/15/26/37/43, pero no completa la lectura de todos los signos en primer uso; D3.|
|11|no|L11/16/23/30/35/42/49 tiene guía de qué mirar, pero no se puede verificar cada estado real en movimiento desde JPG.|
|12|no|L43 nombra rectángulo abierto sin delimitarlo en figura; L19 usa a,b sin marcarlos en dibujo de recta; D2.|
|13|no|Expresiones concretas se corresponden bien, pero secante/derivada general y a,b no están rotulados completamente en figuras; D2.|
|14|no|JPG no prueba clic por operación y retención de todos los estados; conservar lo ya visible.|
|15|no|Movimiento/ritmo no reproducibles en JPG.|
|16|no aplica|dy/dx es notación de derivada, explícitamente explicada L5; no hay integral ni cuerpo de espesor diferencial. Incrementos h/Δ sí se dibujan.|
|17|no aplica|No hay rotación ni eje de giro.|
|18|no|Puntos/cotas principales están, pero numerosos rótulos de campos/candidata son diminutos; D2. No se certifica legibilidad durante movimiento.|
|19|no|Fracciones principales bien compuestas; L17 conserva1/2 y2/2 con barra lineal y fórmulas en títulos como texto; completar E1; D3.|
|20|sí|Composición por cuatro pasos con color, separadores y lecturas en tarjetas; L2/52 usa recuadros. No hay bloques largos continuos.|
|21|no|Ejemplos guiados completos, sin bloque A/B/C con pista, práctica propia y C cotidiano; D4.|
|22|no|CódigoED01/AlternativaB/REV03/Pendiente de APR sí; crédito difiere de literalK7. Logo oficial no comprobado, no bloqueante; D6.|
|23|no|L52 nombra fuentes/temas y remite enlaces exactos a notas privadas; no se pueden leer destinos desde JPG. Esta ficha sí los entrega. No bloqueante.|
|24|sí|L33 separa signo local de comportamiento al infinito; L43 limita garantía local; L47 explica fallo de hipótesis; esta ficha declara límites técnicos.|
|25|sí|Campo/malla, solución y Euler coinciden con OpenStax/Lamar/UBC; intuición de mapa no reemplaza definición clásica L15/18.|
|26|no|Faltan algunas lecturas al primer uso (Δ, desigualdades, implica, límite y pertenencia); D3. No ignorar lecturas existentes de R²,C,N0.|
|27|sí|Derivada general L4 usa parábola; familia L25–31 y contraejemplo L45–47 son curvas. Recta solución x−1 corresponde a ejemplo específico, no reemplaza todos los conceptos por rectas.|
|28|no|Figuras laterales pequeñas. No hay HTML para ensayo820/390px, ancho y fuentesH17; D2.|
|P1|no|Edición de textos/cajas/figuras no comprobable sin PPTX; fórmulas antiguas como imágenes permitidas porO11.|
|P2|no|Fuente privada de fórmulas no recibida; código del revisor no la sustituye.|
|P3|sí|L53 dice «Fin» y «Muchas gracias».|
|P4|no|Equivalencia HTML/PPTX por lámina/paso no comprobable con JPG.|

## Defectos numerados

1. **L3/4/8/9/17/20/21/27/36 · paso faltante.** Qué dice: pasos numerados correctos con más de una operación dentro de la misma aparición. Qué debería verse: un clic por operación nombrada y resultados anteriores visibles. L3 m=Δy/Δx→4/2→2; L4 desarrollar para u=x²,x0=1: (1+h)²−1=1+2h+h²−1=2h+h², dividir por h≠0 y tomar límite; distinguir secante h1 (pendiente3) de tangente (pendiente2). No son dos pendientes contradictorias.
   L8:3−(−0,40)→3+0,40→3,40; L9 realizar ambas restas antes del cociente y después dividir−0,80/0,40. L17 separar fracción de su valor decimal. L20 separar productos de(−1)(−a) y(−1)(−1), después a1. L21 evaluar1−1,0·x, restar/simplificar, multiplicar por−1 y finalmente escribir candidata. L27 separar derivada de diferencia, sustitución de u', resta2x−2x=0 y consecuencia del TVM ya avisada. L36 separar resta de x en ambos miembros, productos por−1 y ordenación y=x−c. Por qué:C1–C4. No se piden cuentas nuevas con valores distintos ni se afirma que la pieza salte toda la derivación; gran parte del desarrollo ya es explícita.

2. **L3–9,12–16,18–29,36–49 · confunde.** Qué muestra: campo/curvas con ejes, puntos, cotas y fórmulas concordantes, pero rótulos muy pequeños en paneles laterales. Qué debería verse: figuras ampliadas en copia nueva/HTML con todo ancho y pasos fuera debajo; rótulos legibles sin ampliar manualmente. Para cada concepto general conservar curvas no lineales, no sustituir por una recta para ganar espacio. En L4 añadir x0,x0+h,u(x0),u(x0+h) junto a sus posiciones y vincular P(1,1),Q(2,4) con ese ejemplo. En L19 mostrar ordenada b y razón de pendiente a antes de hallar1 y−1. L43 delimitar rectángulo alrededor de P0 donde f,f_y son continuas, manteniendo el campo y el aviso local. En cada malla evitar que puntos/cotas/tangentes se mezclen con los pequeños trazos; no borrar coordenadas ya presentes.
   L7–9 y39–42 ya dibujan avances/subidas correctamente; conservarlos. Los cambios de signo, equilibrio y frontera x0 están bien identificados y no son errores. Probar capturas820/390px y todos los estados con etiquetas≥15/13px y anchoH17. Desde JPG no se mide tipografía original ni se certifica animación; no se dice que falten efectos privados. Por qué:F7/F8/H6/H17, controles12/13/18/28.

3. **L1,3–4,6–10,17,26,36–38,45–48 · confunde / menor de formato.** Qué dice: lecturas de muchas letras y términos, pero no todas las notaciones al primer uso. Qué debería verse: «delta equis»,«delta y»,«tiende a»,«distinto de»,«mayor/menor que»,«mayor o igual»,«pertenece a» e «implica» antes de usarlos; leer cociente de secante completo y límite. Conservar la explicación excelente de dy/dx como derivada L5, R² L6, m_ij L15, C L26, N0 L37 y parcial L43. Presentar significado de derivada como pendiente antes de exponer su fórmula, sin suponer lectura simbólica solo por la figura. Componer fracciones1/2,2/2 y fórmulas en títulos/lecturas conformeE1; no convertir por obligación todas las imágenes antiguas en ecuaciones editables, puesO11 lo permite. Por qué:D6/26/E1. No exigir glosario repetido que entorpezca las cuentas.

4. **L1–53 · paso faltante.** Qué muestra: ejemplos bien resueltos, sin sección de ejercicios A/B/C. Qué debería verse: tres ejercicios distintos con enunciado, pista y solución completa, C de vida cotidiana con cantidades/unidades. Puede utilizarse una situación de cambio con campo interpretado, dejando claros modelo y limitaciones; no convertir en C cotidiano una parábola sin contexto. Conservar ejemplos y contraejemplo actuales. Por qué:L1/L3, control21.

5. **O10 · menor.** El mapa adjunto estima53→45, ocho parejas de misma secuencia. Es condicional: tamaño≥80% original solo donde ahorre, todas las operaciones/puntos conservados y cabida por verificar. No se ejecutó fusión; no imponer45 si hacen falta más láminas para resolverD1–D4.

6. **L1–53 · menor.** Qué dice: «creado por Óscar Morales León con asistencia IA»; identificación/versión/estado sí están. Qué debería decir el crédito segúnK7: «Creado por Oscar Morales León asistido por IA.». Mantener código y estado real, sin inventar aprobación. Logo oficial no comprobado, pendiente general no bloqueante. L53 sí tiene cierre requerido: no pedir otro cierre ausente ficticio.

## Cuentas rehechas

91 comprobaciones coinciden. JSON enumera cada cuenta; incluye algunas muestras suplementarias de campo, no91 ejercicios distintos. Recálculo manual independiente:

- L3–4: Δx2,Δy4,m2. En u=x²,P(1,1),Q(2,4):h1,Δy3,m_sec3, tangente2. Cociente general2+h→2.
- L7–9: m=1−3=−2,h1/5,mh−2/5. P−=(4/5,17/5),P+=(6/5,13/5); diferencias−4/5 y2/5 dan−2. El segmento es local, no se presenta como solución completa.
- L11–14: columnas x−1,0,1 sobre y−1,0,1 tienen pendientes (0,−1,−2),(1,0,−1),(2,1,0), coinciden. L17 acortar Δx1→1/2,Δy2→1 conserva m2.
- L19–24: u=ax+b,u'=a; x−u=(1−a)x−b fuerza a1,b−1 en intervalo. u=x−1 satisface u'=1=x−u, valores(0,−1),(1/2,−1/2),(2,1). Verifica una solución, no unicidad sin hipótesis, como avisa L22.
- L25–30: derivadas de x²−1,x²,x²+1 son2x; diferencia de cualquier solución y x² tiene derivada0, luego constante en intervalo por TVM avisado. Dato u(0)2 da C2; verificación de ecuación y dato correcta.
- L31–35: y'=2x se anula solo x0 y no admite solución constante en intervalo; y'=1−y tiene equilibrio y1 y pendientes1,0,−1 en y0,1,2. Debajo1,1−y>0; encima1,1−y<0. No se infiere convergencia al infinito solo de ese signo, como explica L33.
- L36: x−y=c→y=x−c; todas esas rectas tienen derivada1, campo sobre ellas c. Solo c1 es solución; y=x (isoclina0) no lo es.
- L37–42 Euler para f=x−y,h1/2,P0(0,1): m0−1,Δy0−1/2,P1(1/2,1/2); m1=0,Δy1=0,P2(1,1/2); m2=1/2,Δy2=1/4,P3(3/2,3/4). Igualdades del algoritmo no afirman exactitud de solución; L38 lo distingue correctamente.
- L43: f_y=−1 continua; hipótesis suficientes para garantía local. L44 prueba de no cruce requiere esa unicidad: razonamiento correcto.
- L45–47: u0 y v0 para x≤0,v=x² para x>0 satisfacen y'=2√y. Derecha2√(x²)=2x porque x>0; izquierda ambos0. Cocientes laterales0 y h tienden0, v'(0)=0=2√v(0). u(0)=v(0)=0, valores en1 distintos0/1. Parcial1/√y para y>0 tiende+∞ y no tiene extensión continua en0. El fallo de una condición suficiente no implica siempre no unicidad, tal como advierteL47.
- L48/49: 1/x no se define x0; signos y muestras en±1,±2 concordantes. No se representa una pendiente vertical como sustituto de división por cero.

Teoremas generales y estados visuales no se demuestran por código; las cuentas y argumentos manuales anteriores se contrastan con las fuentes.

## Fuentes leídas

Abiertas y leídas el3-dic-2026; no se usó RAG privado ni se copiaron textos/figuras. La búsqueda inicial de UBC dio resultados irrelevantes; se verificó la página primaria exacta, no esos resultados.

|Fuente/sección|Enlace exacto|Qué comparé|
|---|---|---|
|OpenStax Calculus2,4.1 definición de solución|https://openstax.org/books/calculus-volume-2/pages/4-1-basics-of-differential-equations|Función solución, comprobación, inicial y familia.|
|OpenStax Calculus2,4.2 Creating Direction Fields/Theorem4.1|https://openstax.org/books/calculus-volume-2/pages/4-2-direction-fields-and-numerical-methods|Campo y malla, pendientes, trayectoria, algoritmo de Euler.|
|Robert Israel, UBC, First Order DEs and Direction Fields|https://personal.math.ubc.ca/~israel/m215/dfield/dfield.html|Segunda fuente del concepto central: trazos locales, muestra finita, isoclinas y no cruce condicionado a regularidad. La pieza expresa definición clásica con fórmulas, no sustituye por metáfora de la fuente.|
|Lamar1.2 Direction Fields|https://tutorial.math.lamar.edu/Classes/DE/DirectionFields.aspx|Pendiente por punto, signo, equilibrio e isoclinas.|
|Lamar2.9 Euler’s Method|https://tutorial.math.lamar.edu/Classes/DE/EulersMethod.aspx|Segundo contraste de aproximación por tangente y avance.|
|Lamar2.6 IoV, teorema no lineal|https://tutorial.math.lamar.edu/Classes/DE/IoV.aspx|Regularidad en rectángulo, conclusión local y ejemplos cuando falla hipótesis. Segundo contraste con UBC para no cruce.|
|OpenStax Calculus1,4.4 Corollary1/Theorem4.6|https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem|Derivada nula implica constante en intervalo y completitud de familia de L27.|

## No pude comprobar

PPTX privado: clics, retención, ritmo, edición y tamaño original de letra; fuente privada de fórmulas/notas con enlaces; HTML equivalente, teclado y adaptación820/390px; logo oficial, copia en Mac y correspondencia exacta de cada píxel de malla. Todas53 imágenes fueron leídas; JPG no acredita reproducción. No se solicita subir originales excluidos por P-0014.

## Usado sin demostrar (y avisado en la pieza)

L2 reglas elementales de derivación/TVM; L27 consecuencia de derivada nula en intervalo; L43 y52 existencia/unicidad; L47 derivada y límite de raíz: **sí están avisados**. No se afirma que falte ese aviso. La clase demuestra las verificaciones particulares, generalidad de x²+C y contraejemplo por ramas/unión; no depende de demostrar todo el teorema de existencia dentro de esta presentación.

## Dudas para Óscar

Ninguna que impida la revisión. Corresponde al productor corregir; no se modifica/publica/fusiona ni declara aprobación.
