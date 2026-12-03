ENTREGA E-0014-36 · de ChatGPT · 2026-12-03 18:07 UTC

Responde al pedido: P-0014 · pieza36 · «Estadística prototipo» REV04.

## Qué hice

Leí las23 láminas autorizadas y rehíce cuentas manualmente y con código exacto/simbólico.
Contrasté media,mediana,dispersión,histograma y normal con fuentes realmente abiertas,y comprobé el orden de los rótulos en las normales.
Entrego revisión y propuesta O10 sin corregir originales. No acredita tres revisiones independientes por tres agentes.

## Resultado

**Dictamen: vuelve a producción.**55 comprobaciones:52 coinciden y3 discrepan en representación. Las cuentas numéricas verificadas son correctas; enL21–23 el marcador central está a derecha de la marca5 aunqueμ=0 oμ=2. Prioridad:corregir ejes/escala,antes de compresión o diseño.

Archivos en `intercambio/entregas/E-0014-36/`: `informe.md`, `recalcular.py`, `cuentas.json`, `O10.md`, `insumos.json`.

## Control

«No» técnico significa no comprobado desde JPG,no ausencia demostrada en originales privados. P-0014 excluye subir PPTX; O11 permite fórmulas antiguas como imágenes manteniendo edición de textos/cajas/figuras.

|N.º|Respuesta|Evidencia|
|---|---|---|
|1|no|52 cuentas/contrastes coinciden y3 discrepancias del centro normal frente al eje; D1.|
|2|no|Ejemplos correctos,pero regla de posición de mediana necesita explicitar n impar;definiciones de población/tamaño yσ>0 deben acompañar fórmula; D3.|
|3|no aplica|No hay recurrencias.|
|4|no|Propiedades de media,varianza,área normal y parámetros sin prueba/aviso sistemático; D3.|
|5|no|Números principales se identifican,pero origen/escala de ejes normales no concuerda; D1.|
|6|no|Suma,división,cuadrados,raíz y redondeo se agrupan; D4.|
|7|no|No todas las sustituciones y simplificaciones se muestran línea a línea; D4.|
|8|no|Reglas de mediana,varianza y normal requieren origen o aviso y casos; D3/D4.|
|9|no|No se anuncia método de demostración para resultados usados; D3.|
|10|no|Σ,σ,μ,xi sí presentados; falta lectura completa de suma y n en posición/varianza; D5.|
|11|no|Preguntas y cambios progresivos existen; falta guía completa Qué muestra/Cómo leer y registro íntegro verificable; D2.|
|12|no|Desviaciones necesitan distancias/mean común y normal ejes concordantes; D1/D2.|
|13|no|Vínculo número/figura bueno en reparto,histograma yσ,pero falla centro normal y falta escala de densidad; D1/D2.|
|14|no|No se prueban clics,retención y permanencia de cada expresión desde JPG.|
|15|no|No se reproduce ritmo ni movimiento.|
|16|no aplica|No hay diferencial ni corte de cuerpo.|
|17|no aplica|No hay rotación ni eje de giro.|
|18|no|Faltan nombres/escala de ejes y distancias; normales no corresponden a rótulos; D1/D2.|
|19|no|Σ tiene límites visibles y no hay LaTeX crudo;fracciones8/3 y raíces con cociente lineal necesitan composición exigida; D5.|
|20|sí|Paneles y textos cortos,conservan pregunta y conclusión; no grandes bloques corridos.|
|21|no|Cinco secuencias explicativas sin práctica A/B/C con pista/solución; D6.|
|22|no|Crédito distinto de K7,sin código/REV04/estado visible. Logo oficial no verificado,no bloqueante; D7.|
|23|no|No se ve ficha de fuentes en23 JPG. Lecturas exactas de esta revisión abajo; notas privadas no vistas.|
|24|no|Falta aviso de alcance,caso par,población y área normal sobre todaR frente a ventana finita; D3.|
|25|sí|Media/mediana con OpenStax/Lane;varianza con OpenStax/MIT;normal con OpenStax/MIT. D1 es representación que contradice parámetros,no una redefinición admisible.|
|26|no|Buenas lecturas deΣ/σ/μ/xi,pero cada símbolo de las expresiones no se lee al primer uso; D5.|
|27|sí|Normal usa curvas;rectas de datos son ejes de puntos,necesarias en comparación de dispersión.|
|28|no|Gráficos en panel lateral y rótulos incompletos;sin HTML no se mide H17 a820/390px; D2.|
|P1|no|Edición de textos/cajas/figuras no comprobable con JPG; respetar O11.|
|P2|no|Fuente privada de fórmulas no recibida; script revisor no la sustituye.|
|P3|no|L23 termina en normal;no aparece Fin/Muchas gracias entre23 imágenes.|
|P4|no|Equivalencia HTML/PPTX por lámina/paso no comprobable.|

## Defectos numerados

1. **L21–23 · error matemático de representación.** Qué muestra:L21μ0,σ1;L22μ2,σ1;L23μ2,σ1,7;pero los tres marcadores centrales aparecen a derecha de la marca5. Qué debería verse:en normal,centro/máximo sobrex=μ;μ0 coincide con marca0 yμ2 queda entre0 y5. Mismo eje con graduación consistente;traslación0→2 y cambio deσ1→1,7 no desplazan etiquetas arbitrariamente.
   Por qué:centro y escala determinan los parámetros representados. Inspección directa deL21 JPG individual y otros dos; código detecta marcador dorado en x≈286,377,377 píxeles,y marca5 está aproximadamentex230. Solo comprueba orden derecha/izquierda,no inventa una media numérica a partir de píxeles. La separación es amplia y no depende de un píxel de redondeo. Tres discrepancias,no tres cuentas aritméticas falsas. No corregir simplemente el textoμ para acomodarlo al dibujo:rehacer sistema de coordenadas y curva según los parámetros solicitados.

2. **L1–3/6–8/9–11/12–20/21–23 · confunde.** Qué muestra:reparto,ordenamiento yagrupación útiles,pero falta registro completo/guía y algunas distancias/unidades. Qué debería verse:L1–3 mantener total12 y mostrar de dónde sale cada ficha que pasa deC aA; datos iniciales y estados finales quedan con referencias,como ya hace suma inicial. L6–8 retener renglones x1=2,x1+x2=6 yx1+x2+x3=12 por separado,no únicamente el renglón acumulado final. Las tarjetas sí conservan valores;no afirmar que los datos desaparecen.
   L9–11 mantener lista original yordenada,con flechas de movimiento y selección central; indicar posición3 frente a valor5min. L13–15 poner media4 en eje común y distancias−2,0,2;cuadrados de área4 con lado2 y unidades cuadradas,no solo marcas aisladas. L12 compara(3,4,5) con(1,4,7);L19/20 compara(3,4,5) con(2,4,6):son ejemplos diferentes,ambos correctos. Avisar que cambia segundo grupo para que alumno no atribuyaσ1,63 al grupo(1,4,7),cuyoσ=√6≈2,45.
   L16–18 conservar intervalos yconteos correctos3,3,1,1,rotular tiempo/minutos yfrecuencia;guiar datos en extremos,por ejemplo3 entra[3,5),7 entra[7,9). Los anchos2 son iguales yla proporcionalidad de área/frecuencia es válida. L19/20 comparar escalas comunes como ya hace figura;mantener los datos yσ redondeadas correctas. L21–23 añadir rótulo densidad,unidades ycurva continua de referencia;rectángulos de dibujo son aproximación visual,no masas discretas de la normal.
   Añadir Qué muestra/Cómo leer y medir H17 en HTML a820/390px. No atribuir ausencia de animación o edición privada desde capturas. Por qué:F7/F8/G2/G3/H6/H14/H17.

3. **L9–11/13–15/19–23 · confunde.** Qué dice:posición(n+1)/2,varianza poblacional8/3 yárea normal1,sin desarrollar todos sus casos/alcances. Qué debería decir:para n impar,posición central entera(n+1)/2;para n par,promediar los dos valores centrales. En este ejemplo n5 ymediana5min son correctos. Para población finita,media=sumadatos/N,N>0;varianza=promediocuadrados respecto aμ;σraíz de varianza,no otra suma. Si se trata muestra,distinguir división por n−1 en otro caso,con sus condiciones;no cambiar la cuenta poblacional válida de esta pieza.
   Normal conσ>0,densidad definida en todaR,área total1 sobre todaR,no área de una ventana truncada ni suma de alturas de barras. Mostrar origen de normalización o avisar que se usa sin demostrar,junto a reglas de media,varianza y mediana que no se demuestren. Por qué:B2/D1–D4/controles2/4/8/24. El prototipo no necesita transformarse aquí en curso de inferencia;revisión se limita a sus cinco conceptos.

4. **L1–3/6–8/9–11/13–15/19–20 · paso faltante.** Qué dice:2+4+6=12,12÷3=4,cuadrados4,0,4 yraíz de varianza con pocas transiciones. Qué debería verse:2+4=6,luego6+6=12;dividir12 entre3;en mediana,5+1=6 y6÷2=3 antes de seleccionar valor;cada resta ycada cuadrado por separado,4+0=4,4+4=8,8÷3,después raíz yredondeo. L20 calcular ambos grupos desde sus datos antes de dar√(2/3) y√(8/3). Nombrar cada operación yretener registro;no repetir páginas completas para un solo cambio. Por qué:C1–C4.

5. **L5–8/9–11/13–15/19–23 · confunde.** Qué dice:lecturas útiles,Σ con límites visibles,pero no todas las fórmulas se leen completas yvarianza usa8/3 lineal. Qué debería verse:leer «sumatoria desde i igual uno hasta tres de equis sub i»,«ene es cantidad de datos»,«mu es media poblacional»,«sigma al cuadrado es varianza»,«raíz cuadrada de ocho tercios»;fracciones compuestas verticales ysubíndices claros. Mantener explicación de sigma mayúscula/minúscula,posición i yvalor xi ya presente. L4 afirma sigma es18.ªletra:correcto,ver tabla académica abierta;no marcar como error. Por qué:D6/E/I3/26.

6. **L1–23 · paso faltante.** Secuencias explicativas no son práctica A/B/C;añadir enunciado,pista ysolución por operaciones en tres niveles,C cotidiano con datos/unidades. Los ejemplos de fichas/espera son válidos,pero no reemplazan práctica diferenciada. Por qué:L1/L3.

7. **L1–23 · menor.** Crédito «creado por Óscar Morales León con asistencia IA» debe coincidir con K7 «Creado por Oscar Morales León asistido por IA.». Añadir código de pieza,REV04 yestado,sin declarar aprobación;no basta numeración1/3 de secuencia. Añadir Fin/Muchas gracias yfuentes/alcances. Logo oficial no verificado,no bloqueante. No se afirma ausencia en notas privadas.

## Cuentas rehechas

**55 comprobaciones:52 coinciden,3 discrepancias gráficas.**Incluye contrastes de densidades declaradas ymediciones del orden de rótulos;no55 ejercicios ni3 errores de suma. Código necesita checkout con las fuentes JPG para inspección de píxeles;composición/animación privada no evaluada.

Recálculo manual:

- L1–3:2+4+6=12,3+4+5=12,4+4+4=12;las tres medias12/3=4. Cambia distribución,conserva total ycantidad de personas. No se pierde ninguna ficha en las cuentas.
- L4–8:sigma ocupa posición18 en alfabeto griego estándar;Σ suma índices1…5 incluye5términos. Ejemplo de tres datos:x1=2,x2=4,x3=6;primeracumulado2,segundo6,tercero12. Límites visibles son1…3 en ese ejemplo,no1…5.
- L9–11:8,2,9,3,5 ordenados2,3,5,8,9;n5;posición(5+1)/2=3;valor en esa posición5min. Dos datos menores2,3 ydos mayores8,9;posición3 no mediana3.
- L12:grupo3,4,5 media4,cuadrados1,0,1→varianza2/3,σ≈0,8165. Grupo1,4,7 media4,cuadrados9,0,9→varianza6,σ≈2,4495. Misma media,mayor dispersión;ilustración correcta.
- L13–15:datos2,4,6,media4;restas−2,0,2,cuadrados4,0,4,suma8,varianza poblacional8/3. No dividir por2 si el ejemplo está definido como población completa.
- L16–18:datos1,2,2,3,4,4,5,7. Intervalos[1,3),[3,5),[5,7),[7,9) contienen3,3,1,1;total8;cada ancho2. Áreas de barras altura3,3,1,1 son6,6,2,2,proporcionales a frecuencias con factor2. No se afirma que área sea igual al conteo sin considerar ancho.
- L19–20:grupo1(3,4,5),varianza2/3,σ√(2/3)≈0,82;grupo2(2,4,6),varianza8/3,σ√(8/3)≈1,63. Es segundo grupo distinto del deL12;ambos resultados son correctos con sus datos.
- L21–23:para densidad normal f(x)=exp[−(x−μ)²/(2σ²)]/[σ√(2π)],conσ>0,integral sobreR=1,derivada enμ=0 ymáximo enμ. Casos(μ,σ)=(0,1),(2,1),(2,1,7) deben centrar en0,2,2. Alturas teóricas de picos≈0,39894;0,39894;0,23467. Ampliarσ baja pico yensancha;no cambiaμ. Estas son propiedades de las densidades declaradas,no mediciones de área del JPG. Figura contradice el ordenμ<5 porD1.

## Fuentes leídas

Abiertas y leídas el3-dic-2026;lecturas anteriores de esta misma sesión se identifican. No se usó ficha privada.

|Fuente/sección|Enlace exacto|Qué comparé|
|---|---|---|
|OpenStax Introductory Statistics2e,2.5|https://openstax.org/books/introductory-statistics-2e/pages/2-5-measures-of-the-center-of-the-data|Media,mediana,posición impar ycaso par.|
|David M.Lane,Online Statistics Education,Measures of Central Tendency|https://onlinestatbook.com/2/summarizing_distributions/measures.html|Segundo contraste académico de media/mediana ydistinción población/muestra en notación.|
|OpenStax2e,2.7|https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data|Varianza/σ,unidades;leída en esta sesión al revisarREV05.|
|MIT18.05 Reading5a,definición de varianza/σ|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class05-prep-a.pdf|Segundo contraste de dispersión como promedio cuadrático yσraíz;lectura de esta sesión.|
|OpenStax2e,2.2 histogramas|https://openstax.org/books/introductory-statistics-2e/pages/2-2-histograms-frequency-polygons-and-time-series-graphs|Clases,conteos,ejes yancho.|
|NIST/SEMATECH,EDA1.3.3.14 y1.3.5.1|https://www.itl.nist.gov/div898/handbook/eda/section3/histogra.htm y https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm|Contraste científico adicional de histograma,media ymediana;fuente gubernamental,no se presenta como una segunda universidad.|
|OpenStax2e,6.1|https://openstax.org/books/introductory-statistics-2e/pages/6-1-the-standard-normal-distribution|Media,σ ytransformación de coordenadas.|
|MIT18.05 Reading5c,normal|https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class05-prep-c.pdf|Segundo contraste de densidad,parámetros,soporte yárea;leída en esta sesión.|
|John Burkardt,tabla Greek Alphabet,FSU|https://people.sc.fsu.edu/~jburkardt/fun/wordplay/greek_alphabet.html|Orden18 de sigma;no se usa como fuente de resultados estadísticos.|

## No pude comprobar

PPTX privado:edición,estados,clics,retención,ritmo,fuente ynotas;HTML:equivalencia por lámina/paso,teclado ymedidas820/390px;logo oficial,tipografías originales,reproducción enMac,cada píxel/estado de animación. Sí se leyeron23 imágenes yse inspeccionóL21 individual. No se solicita subir originales excluidos. Una comprobación del orden de rótulos no valida los gráficos normales completos:debe rehacerlos productor yvolver a revisar.

## Usado sin demostrar (y avisado en la pieza)

No se ve aviso sistemático. Regla de mediana,varianza ypropiedades de normal aparecen como resultados. Añadir demostración accesible donde corresponda oaviso explícito de prerrequisito. No se exige añadir inferencia no incluida en este prototipo. Reparto yconteos particulares sí se ilustran.

## Dudas para Óscar

Ninguna que impida revisión. Productor corrige copia nueva;no se corrige/publica/fusiona ni declara aprobación.
