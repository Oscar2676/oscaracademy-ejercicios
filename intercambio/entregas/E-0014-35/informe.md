ENTREGA E-0014-35 · de ChatGPT · 2026-12-03 17:52 UTC

Responde al pedido: P-0014 · pieza35 · «Estadística integral» REV05.

## Qué hice

Leí las61 láminas autorizadas,rehíce sus cuentas manualmente y con código,y contrasté las gráficas con los modelos escritos.
Abrí fuentes académicas de estadística,probabilidad e inferencia y separé errores de representación,condiciones omitidas y límites técnicos.
Entrego revisión sin corregir originales. No acredita tres revisiones independientes por tres agentes.

## Resultado

**Dictamen: vuelve a producción.** **118 comprobaciones:104 coinciden y14 discrepan en representación.** Las cuentas numéricas del texto verificadas coinciden con sus redondeos; los errores principales son ejes/escala que no representan los modelos de L35/38/40/42/45. No convertir ese resultado en «todo correcto».

Archivos en `intercambio/entregas/E-0014-35/`: `informe.md`, `recalcular.py`, `cuentas.json`, `O10.md`, `insumos.json`.

## Control

«No» técnico significa no comprobado desde JPG,no ausencia demostrada de originales privados. P-0014 excluye subir PPTX; aplicar O11 a fórmulas antiguas.

|N.º|Respuesta|Evidencia|
|---|---|---|
|1|no|104 cuentas coinciden,14 comprobaciones gráficas discrepan; D1 arriba de defectos.|
|2|no|Faltan condiciones para r,Z,n−1,inferencia y contraste chi cuadrada; D3.|
|3|no aplica|No hay recurrencias.|
|4|no|Se emplean resultados de CLT,sesgo,distribuciones e inferencia sin demostrarlos ni avisar sistemáticamente como prerrequisitos; D4.|
|5|no|Muchos números se calculan,pero índices/escala gráficos no corresponden y varios parámetros/errores se dan sin origen; D1/D4.|
|6|no|Operaciones y transformaciones agrupadas,especialmente L12–16/37/45/49–59; D4.|
|7|no|Sustitución,resta,cocientes y margen se agrupan en pocas líneas; D4.|
|8|no|Fórmulas de varianza,muestras,binomial,SE,intervalos y pruebas se usan como recetas sin deducción o aviso; D3/D4.|
|9|no|No se presentan objetivos/métodos de demostración para resultados enunciados; D4.|
|10|no|Σ,σ,μ,λ sí tienen presentación; faltan lecturas de x̄,p̂,E(X),r,H0/H1,α,β,χ² y fórmulas; D5.|
|11|no|Faltan guías completas Qué muestra/Cómo leer; figuras a menudo genéricas o de otro caso; D1/D2.|
|12|no|Contingencia,tallo/hojas,franjas normales,residuos,intervalos y transformación no están dibujados como lo que se nombra; D2.|
|13|no|Ejes/escala falsos en varios modelos y expresiones sin vínculo gráfico; D1/D2.|
|14|no|No se prueban clics ni permanencia desde JPG.|
|15|no|No se reproduce movimiento,ritmo ni pausas.|
|16|no aplica|No se escribe diferencial de integración ni se representa corte de cuerpo; áreas de densidad se evalúan como probabilidades,sin inventar sólidos.|
|17|no aplica|No hay giro ni eje de rotación.|
|18|no|Faltan nombres de ejes,categorías,coordenadas,cotas y unidades; D1/D2.|
|19|no|No hay LaTeX crudo,pero fracciones con barra oblicua,Σ sin límites en fórmula e intervalos partidos en viñetas incumplen composición exigida; D5.|
|20|sí|Paneles y enumeraciones breves; no largos bloques corridos.|
|21|no|Mini ejemplos resueltos no constituyen ejercicios A/B/C con pista y solución completa; D6.|
|22|no|Crédito distinto de K7 y sin código de pieza,REV05 ni estado visible; logo oficial no verificado,no bloqueante; D7.|
|23|no|No se ve ficha o sección de fuentes en61 JPG; esta revisión sí entrega lecturas exactas abajo. No se afirma que falten notas privadas.|
|24|no|Buenas advertencias sobre causalidad,percentiles,σ conocida y p-valor,pero límites de fórmulas/diseño no quedan completos; D3.|
|25|no|Definición de discreta L35 no distingue rango contable y binomial omite explícitamente p constante; D3. Núcleos contrastados con MIT/OpenStax abajo.|
|26|no|Significado de algunas letras sí,lectura completa desde primer uso no; D5.|
|27|sí|Normales y densidades se ilustran con curvas; recta de regresión corresponde al modelo lineal específico. Los fallos de escala se registran aparte.|
|28|no|Paneles laterales,gráficos sin rótulos completos; no HTML para medir H17 a820/390px; D2.|
|P1|no|Edición de textos/cajas/figuras no comprobable; fórmulas antiguas admitidas como imágenes por O11.|
|P2|no|Fuente privada de fórmulas no recibida; script revisor no la sustituye.|
|P3|no|L61 termina en inferencia de pendiente; no aparece Fin/Muchas gracias entre61 imágenes.|
|P4|no|Equivalencia HTML/PPTX por lámina/paso no verificable desde JPG.|

## Defectos numerados

1. **L35/38/40/42/45 · error matemático de representación.** Qué dice/muestra: L35/38 define X=número de caras en dos monedas,con valores0,1,2,pero abscisas del gráfico1,2,3; L40 Poissonλ2 usa abscisas1…6 para alturas14,27,27,18,9,4; L42 declara uniforme[0,10] con densidad1/10,pero figura de cinco barras con rótulos1 y abscisas1…5; L45 casoBin(100,0,5),media50,pero figura centrada en4 con abscisas1…7.
   Qué debería verse: L35/38 barras en0,1,2; si se representan probabilidades,alturas1/4,1/2,1/4; si se conservan conteos1,2,1,rotular «número de resultados entre cuatro equiprobables»,no simular escala de probabilidad. L40 soporte0,1,2,…; conλ2 probabilidades≈0,1353;0,2707;0,2707;0,1804;0,0902;0,0361 para0…5. Si usa14/27/… como porcentajes redondeados,declararlo,corregir abscisas y señalar cola restante; no son probabilidades14 y27. L42 rectángulo de0 a10,minutos,altura0,1 por minuto,área total1 y región2…5 de área0,3. L45 mostrar caso alrededor de50 y corte55,5,con normal deσ5; si la figura es meramente esquemática,debe decirlo y acompañarse del caso numérico correcto.
   Por qué:la variable,el soporte y la escala determinan qué probabilidad representa la figura.14 discrepancias automatizadas son6 abscisas deL35/38,6 deL40,altura deL42 ycentro deL45; no14 fórmulas aritméticas falsas. No se deduce nada de fórmulas privadas. Prioridad antes de diseño/compresión.

2. **L2–7/12–25/26–32/37/39/44/46–61 · confunde.** Qué muestra: categorías1/2/3 en lugar de bus/metro/bicicleta;20 bloques coloreados en lugar de contingencia;tarjetas en lugar de tallo/hojas;una sola distribución cuando se promete comparar;diagrama de caja sin escala;campana sin franjas deσ/Z;residuos sin segmento;intervalos sin parámetros/valores.
   Qué debería verse: L3 tabla con dos variables,totales12/8 ysubgrupo7; no inventar las demás celdas que el texto no proporciona: completar datos del ejemplo explícitamente al producir. L6 filas1\|2,4,7 y2\|1,3 con clave1\|2=12. L7 segunda distribución con ejes comunes. L12/17 rotular min,Q1,mediana,Q3,max conforme a regla elegida; si usa datos1…8,Q1=2,5,Q3=6,5,mediana4,5. L13–16 marcar media y desviaciones−2,0,2,cuadrados,unidades y raíz. L18 grid tiene12 bloques azules/8 rojos,pero el ejemplo calcula15 de20: mostrar selección15/5 si pretende representar75%,con leyenda; no atribuir una convención de percentiles falsa al texto,que sí reconoce interpolación.
   L20 sombrear franjas68/95/99,7% como aproximaciones; L21 marcar60,80,σ10 yZ2. L23–25 poner ejes,coordenadas y residuo observado7−predicho6=1. L26/27 distinguir asignación/muestreo con grupos identificados. L28–31 árbol con nombres de resultados y probabilidades en ramas; L32 categorías caras/sellos,no1/2. L37 multiplicaciones valor×probabilidad junto a datos. L39 valores8,4,2,1 requieren explicar escala×16 o sustituirlos por probabilidades1/2,1/4,1/8,1/16; no declarar que una probabilidad es8. L44 sombrear colaZ>1,con0,8413 y0,1587. L46/48 ampliar de dos muestras a distribución muestral o declarar que son solo ejemplos de estimadores.
   L49/51/56/57 mostrar intervalo numérico de cada caso además de esquema de cobertura; L58 barras agrupadas observado/esperado por categoría; L59 tabla real de contingencia; L60 mostrar exponencial y gráfica transformada ln y contra x,con parámetros/puntos. L61 datos o indicación de que pendiente/SE son dados: no se pueden reconstruir del gráfico sin ejes.
   Añadir Qué muestra/Cómo leer y ampliar lienzo/rótulos; comprobar H17 en HTML a820/390px. No inferir tipografía privada ni animación inexistente desde JPG. Por qué:F7/F8/H6/H14/H17. Corregir originales corresponde al productor.

3. **L16/21/24/35–45/47–61 · confunde.** Qué dice: definiciones y fórmulas correctas en sus condiciones,pero esas condiciones se omiten o quedan genéricas. Qué debería decir: L35 una variable discreta tiene rango finito o contable; asignar números a resultados define una variable aleatoria en general. L38 binomial requiere número fijo n de ensayos independientes,misma probabilidad p,éxito/fracaso;geométrica también p constante y soporte desde1 según convención usada. L21 σ>0; L24 r requiere dispersiones positivas y datos emparejados,no define correlación cuando una variable es constante.
   L16 dividir por n−1 exige n≥2 y el argumento de insesgadez de s² supone muestra aleatoria/iid con varianza finita; no afirmar que s es también insesgado. L47 CLT necesita hipótesis apropiadas,por ejemplo iid con varianza finita; independencia por sí sola y n36 no garantiza normalidad para cualquier población. L49/53 justificar normalidad de media o aproximación y diferencia entre σ conocida y s estimada. L48/51/54/57 indicar diseño,independencia y suficientes éxitos/fracasos para aproximaciones; los conteos numéricos de estos ejemplos sí son grandes. En dos grupos,explicitar independencia o tratar emparejamiento por otro método. L56 SE de diferencia2 es un dato supuesto,no deducido de dos medias.
   L58/59 indicar expectativas positivas,suficientemente grandes para aproximación,muestreo/independencia,grados de libertad y parámetros ajustados si se realiza una prueba completa. Los ejemplos0,8 ycelda6 son cuentas válidas; no inventar p-valor o tabla restante. L61 declarar supuestos del modelo lineal y n>2,grados n−2; sin n no calcular p-valor concreto. Conservar que correlación no prueba causalidad,que p no esP(H0),que potencia depende de alternativa yque cobertura de intervalo se refiere al procedimiento: son aciertos presentes. Por qué:B2/D1/D2/controles2/24/25.

4. **L8–16/28–45/47–61 · paso faltante.** Qué dice: fórmulas y cuentas comprimidas,con resultados de inferencia sin deducción o aviso. Qué debería verse: una operación nombrada por aparición y valores retenidos. L12 calcular ambas sumas y divisiones antes de RIQ; L14 sumar cuadrados antes de dividir; L15 separar raíz y redondeo; L16 explicar grados de libertad,derivar insesgadez o avisar resultado sin demostrar. L37 cada producto de esperanza antes de suma; L38 origen de multiplicidad2; L40 fórmula de Poisson antes de k0; L42 altura/ancho/área; L45 calcular np,n(1−p),varianza,raíz ycontinuidad por separado.
   L49/51/56/57 desdoblar SE,margen,límite inferior ysuperior con unidades yredondeo final; L53/54 hipótesis,estadístico,colas ycomparación conα antes de decisión; L58 cada contribuciónχ² por separado. Identificar como prerrequisitos sin demostración CLT,distribuciones de estadísticos,corrección de sesgo yresultados de regresión si no se demuestran aquí. No usar «bajo supuestos» como reemplazo de nombrarlos. Por qué:C1–C4/D3/D4.

5. **L8/12–16/19–25/28–61 · confunde.** Qué dice:fracciones con barra oblicua,Σxi sin límites escritos en fórmula,intervalos partidos entre viñetas y símbolos sin lectura. Qué debería verse: fórmulas compuestas con fracciones,límitesΣi1^3 xi completos,subíndices y operadores; lectura «equis barra»,«pe sombrero»,«esperanza de equis»,«hipótesis nula»,«alfa/beta»,«ji cuadrada»,etc. L49 intervalo[46,08;53,92],L51[0,504;0,696],L56[0,08;7,92],L57[0,064;0,336] como unidades completas,no extremos en viñetas distintas. L20 usar≈ también para95/99,7%; L44/51/53/54 mantener≈ en probabilidades o intervalos redondeados. LecturasΣ,σ,μ,λ ya están: ampliarlas,no pedirlas como inexistentes. Por qué:E/I3/D6/26.

6. **L1–61 · paso faltante.** Ejemplos breves no sustituyen práctica A/B/C con enunciado,pista y solución por operaciones; C cotidiano con datos/unidades. Identificar los datos como ilustrativos cuando no haya registro de encuesta/estudio; no afirmar que se realizó trabajo de campo sin respaldo. Por qué:L1/L3 ytrazabilidad.

7. **L1–61 · menor.** Crédito «creado por Óscar Morales León con asistencia IA» debe coincidir con K7 «Creado por Oscar Morales León asistido por IA.». Faltan código de pieza,REV05 yestado visible; no inventar aprobación. Añadir cierre «Fin/Muchas gracias» después deL61 y ficha de fuentes/alcances con lecturas exactas. Logo oficial no comprobado,no bloqueante. No se afirma ausencia en notas privadas.

## Cuentas rehechas

**118 comprobaciones:104 coinciden;14 discrepancias gráficas** descritas enD1. No son118 ejercicios ni14 errores de suma. El código mantiene las discrepancias como tales y verifica que estén localizadas en representación.

Recálculo manual:

- L2–6:5+3+2=10;12+8=20;7/12≈0,583=58,3% del decimal redondeado; seis puntos1+2+2+1;frecuencias2+5+7+3=17. Tallo/hojas12,14,17,21,23→1\|247 y2\|13. No se inventan tiempos exactos para intervalos sin límites dados.
- L8–18:2+4+6=12,media4;orden2,3,4,5,9→mediana4;moda de2,3,3,4,5 es3. Método de mitades de1…8:Q1(2+3)/2=2,5,Q3(6+7)/2=6,5,RIQ4. Desviaciones−2,0,2;cuadrados4,0,4,suma8;varianza población8/3≈2,67,σ√(8/3)≈1,63. Muestra n3,s²8/2=4,s2.75%de20=15. Definiciones y convenciones no se infieren de un boxplot sin escala.
- L20–25:normal central±1σ≈68,269%,±2σ≈95,450%,±3σ≈99,730%;regla empírica redondeada válida. Z(80−60)/10=2. Trasladar2,4,6 por10→12,14,16,media14,varianza permanece8/3. Residuo7−6=1,cuadrado1. No se calcula r ni recta numérica de puntos sin datos.
- L28–34:dado justo:par3/6=1/2. A{2,4,6},B{4,5,6},intersección{4,6},unión{2,4,5,6};3/6+3/6−2/6=4/6. Condicionalmayor3 dado par=2/3. Dos monedas independientes1/2·1/2=1/4. Frecuencia6/10=0,6,distinta de teórica0,5 sin contradicción.2·2=4,3!=6,permutaciones3·2=6,combinaciones6/2!=3.
- L35–43:dos monedas X0,1,2 con probabilidades1/4,2/4,1/4;E0·1/4+1·2/4+2·1/4=1;binomial n2,p1/2 media1,varianza1/2. Geométrica hasta éxito:1/2,1/4,1/8. Poissonλ2:P0=e⁻²≈0,135. E(X+Y)=4+6=10,suma de varianzas requiere condición adicional que el texto sí expresa como independencia. Uniforme[0,10]:densidad0,1,probabilidad2…5=3/10=0,3. Exponencialλ0,5/min:P(T>2)=e⁻¹≈0,368. Los problemas están en sus gráficos,D1/D2,no en estas cuentas.
- L44–50:Φ1≈0,8413,cola≈0,1587=15,87% del valor tabular redondeado. Bin100,0,5:media50,varianza25,σ5;correcciónX≤55→55,5,Z1,1. Muestras(2,4)/(4,6) medias3/5. SEσ12,n36→12/6=2.12/20=0,6;10/20=0,5. ICmedia50±1,96·2=50±3,92→[46,08;53,92]. n144,raíz12,SE1:mitad del anterior bajo mismo diseño.
- L51–57:60/100=0,6,SE√(0,6·0,4/100)≈0,0489898,margen≈0,09602,IC≈[0,504;0,696]. Zmedia(54−50)/2=2,pbilateralnormal≈0,0455003;rechazo5% dentro de modelo. Proporción bajoH0p0,5:SE0,05,Z(0,6−0,5)/0,05=2,mismap aproximada. Dosmedias54−50=4,SEdado2→IC4±3,92=[0,08;7,92],excluye0. Dosproporciones0,6−0,4=0,2,SEno combinado√0,0048≈0,069282,margen≈0,135793→[0,064;0,336]. Son aproximaciones normales con condiciones,no conclusiones universales.
- L58–61:χ²=(12−10)²/10+(8−10)²/10=4/10+4/10=0,8. Esperado celda10·12/20=6;no hay tabla completa para otra cuenta. Si y=a e^(bx),a>0→ln y=ln a+bx para reales;el gráfico transformado debe mostrar esa recta. Pendiente2,SE0,5→t4;sin n ymodelo completo no se informa un p-valor.

## Fuentes leídas

Abiertas y leídas el3-dic-2026. Comparaciones concretas,no cita de portada como sustituto del contenido. No se recibió ficha privada.

|Fuente/sección|Enlace exacto|Qué comparé|
|---|---|---|
|OpenStax Introductory Statistics2e,2.7|https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data|Varianza,σ/s,desviaciones y unidades.|
|MIT18.05 Reading5a,definición y propiedades de varianza|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class05-prep-a.pdf|Segundo contraste de varianza/σ y suma bajo independencia.|
|OpenStax2e,4.3 binomial|https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution|n fijo,p constante,independencia,soporte y momentos.|
|MIT18.05 Reading4a,discretas,Bernoulli/binomial/geométrica,pmf|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class04-prep-a.pdf|Segundo contraste de definición y gráficos de probabilidades/soportes.|
|OpenStax2e,4.6 Poisson|https://openstax.org/books/introductory-statistics-2e/pages/4-6-poisson-distribution|Parámetro,soporte desde0 y P0.|
|MIT18.443 Lecture2,Poisson Distribution Model,lámina14|https://ocw.mit.edu/courses/18-443-statistics-for-applications-spring-2015/6408c60bd43d4da05fc6837a12341c29_MIT18_443S15_LEC2.pdf|Segundo contraste de pmf,media,desviación y supuestos de conteo.|
|OpenStax2e,5.2 uniforme|https://openstax.org/books/introductory-statistics-2e/pages/5-2-the-uniform-distribution|Densidad1/(b−a) y área de intervalo.|
|MIT18.05 Reading5c,Uniform/Exponential/Normal|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class05-prep-c.pdf|Segundo contraste de densidades,soportes y parámetros.|
|OpenStax2e,8.1 media normal|https://openstax.org/books/introductory-statistics-2e/pages/8-1-a-single-population-mean-using-the-normal-distribution|SE,margen,σ conocida,cobertura.|
|MIT18.05 Reading22,intervalos con datos normales|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class22-prep.pdf|Segundo contraste de IC,z1,96 y vínculo con no rechazo de hipótesis.|
|OpenStax2e,8.3 proporción|https://openstax.org/books/introductory-statistics-2e/pages/8-3-a-population-proportion|SE estimado frente a teórico,margen y condiciones de aproximación.|
|MIT18.05 Reading7b,correlación|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class07-prep-b.pdf|Producto de desviaciones en denominador y alcance lineal.|
|OpenStax2e,12.3 regresión|https://openstax.org/books/introductory-statistics-2e/pages/12-3-the-regression-equation|Recta,mínimos cuadrados y residuos.|
|MIT18.05 Reading26,§3 modelo y mínimos cuadrados|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class26-prep.pdf|Segundo contraste de regresión,datos emparejados y objetivo de ajuste. No se atribuye a este PDF una demostración de todos los supuestos inferenciales deL61.|
|OpenStax2e,11.2 ajuste|https://openstax.org/books/introductory-statistics-2e/pages/11-2-goodness-of-fit-test|χ²,esperados,grados y aproximación.|
|MIT18.05 Reading19,§4.5 chi-square|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class19-prep.pdf|Segundo contraste de ajuste,esperados y grados de libertad.|

Los intentos de PennState10.3/14.1,OpenIntro os4.pdf yOpenStax9.4 fallaron: no se declaran leídos. No se afirma doble contraste exhaustivo de cada frase de61 láminas; sí de los núcleos de definición/modelos anteriores. La falta de precisión en la pieza mantiene control25 enno.

## No pude comprobar

Edición,clics,permanencia,animaciones,fuente y notas privadas;equivalenciaHTML/PPTX,teclado,ancho820/390 ytipografías originales;logo oficial,reproducción enMac,cada píxel oestado dinámico. Sí se leyeron61 imágenes. No se solicita subir PPTX excluidos. No hay datos originales completos de encuestas,intervalos de histograma,r/regresión,tabla de contingencia o n deL61 para reconstruirlos; no se inventan. Estos límites no impiden detectar errores de ejes/escala que sí son visibles.

## Usado sin demostrar (y avisado en la pieza)

No se ve aviso sistemático. Se usan corrección de sesgo n−1,propiedades de esperanza/varianza,modelos binomial/geométrico/Poisson,regla normal,CLT,fórmulas de IC/pruebas y distribución t de pendiente. L47 dice «bajo condiciones adecuadas» yL61 «bajo supuestos del modelo»,pero no los identifica por completo ni sustituye aviso de resultados sin demostrar. Debe completarlo productor. Conservar cautelas correctas de causalidad,p-valor,percentiles y potencia.

## Dudas para Óscar

Ninguna que impida revisión. Productor corrige copia nueva; no se corrige/publica/fusiona ni declara aprobación.
