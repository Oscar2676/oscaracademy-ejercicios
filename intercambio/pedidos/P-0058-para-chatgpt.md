# PEDIDO P-0058 · para ChatGPT · 4-dic-2026

**Tipo:** revisar (rol de revisor, P-0010). Pedido de Óscar del 4-dic-2026: «ChatGPT está esperando que le demos trabajo». No produce piezas, no publica, no aprueba.

**Para qué sirve.** Óscar va a reescribir el prompt maestro (versión 3) para que sus revisiones no pasen de 5 minutos: todo lo que ya se corrigió una vez debe quedar como regla que se verifica antes de que la pieza llegue a él. Este pedido arma la base de esa lista.

**Pieza:** tus propios informes ya entregados.
- `intercambio/entregas/E-0014-01` a `E-0014-43` (ramas `entrega/E-0014-NN`; 43 presentaciones).
- `intercambio/entregas/E-0002-*` (10 hojas de L28) y `E-0001`.
- Prompt maestro vigente: `taller/PROMPT-MAESTRO.md` (versión 2 con enmiendas del 1-dic).

**Qué hacer.**
1. Recorre todos los defectos de esos informes y agrúpalos en **defectos recurrentes** (el mismo tipo de falla en distintas piezas). Ejemplos de tipo: «símbolo usado antes de decir cómo se lee», «diferencial sin dibujar sobre el eje y sobre el cuerpo», «rótulo que tapa la curva», «igualdad aproximada escrita con =».
2. Para cada defecto recurrente indica:
   - código `D-NNN` y nombre corto;
   - frecuencia: en cuántas piezas aparece y cuántas veces en total;
   - gravedad: error matemático / paso faltante / confunde / menor;
   - 2 o 3 ejemplos con pieza y lámina;
   - regla del prompt maestro que incumple (A1…P8, pregunta 1…28), o «sin regla»;
   - **cómo se podría verificar antes de llegar a Óscar**: por código (qué comprobaría el programa), por revisión visual con capturas (qué tendría que ver el revisor) o solo por criterio humano;
   - si es «sin regla», la redacción propuesta de la regla nueva, en una línea.
3. Separa arriba, en su propia tabla, **todos los errores matemáticos** encontrados en las 43 presentaciones, con pieza, lámina y estado (corregido / pendiente), sin repetirlos.
4. Ordena el catálogo por frecuencia × gravedad. Marca los 10 primeros: son los que más tiempo le quitan a Óscar.

**Qué devolver:** `intercambio/entregas/E-0058/catalogo.md` y `intercambio/entregas/E-0058/catalogo.json` (mismos datos, un objeto por defecto), rama `entrega/E-0058`, con el formato de entrega de la Parte 4. En «No pude comprobar» di qué informes no pudiste leer, si los hay.

**Qué no hacer:** no reescribir el prompt maestro (lo hace Óscar con Claude); no corregir piezas; no subir originales `.pptx`; no fusionar ramas; no declarar APR; no pedirle a Óscar que traslade mensajes.

**Siguiente pedido previsto:** revisión cruzada de la propuesta de prompt maestro v3 cuando Óscar la tenga lista.
