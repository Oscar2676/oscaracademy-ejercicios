# La integral de Riemann · v7 · borrador para revisión cruzada

Abrir `completa_v7.html`, o una de las cuatro clases. Mantener `estilo_v7.css` y `pasos_v7.js` en la misma carpeta. No requiere conexión, CDN ni dependencias de pago para estudiar. El navegador debe soportar MathML nativo.

- Clase 1: láminas 1–9.
- Clase 2: láminas 10–17.
- Clase 3: láminas 18–23.
- Clase 4: láminas 24–33.
- `Integral_de_Riemann_v7_editable.pptx`: textos, fórmulas Office Math y diagramas nativos editables. Las entradas por clic están declaradas en OOXML. No está probado en PowerPoint.
- `formulas_v7.tex`: todas las fórmulas, incluidas las de los diagramas.
- `fuente_v7.json`: contenido común de ambas salidas. Los diagramas se describen mediante datos en `preparar.py`, de los que salen objetos nativos en PPTX y SVG con MathML en HTML.
- `mapa_equivalencia_v7.json`, `verificacion_v7.json` y `prueba_pasos_v7.json`: correspondencia y controles estructurales/lógicos.

## Alcance frente a v6

Se leyeron las 33 imágenes y el PDF de `materia/calculo-integral/integral-de-riemann/`, y se recuperó `Integral_de_Riemann_v6.pptx` como referencia. No apareció el generador original en el repositorio ni en la búsqueda de archivos. Esta v7 es una reconstrucción temática desde una fuente nueva, no una conversión del PPTX. **No se afirma que conserve exactamente todos los clics, curvas y valores de v6.**

Se conserva la secuencia de 33 temas y los cuatro cortes del pedido. Para hacer reproducibles los diagramas numéricos antes basados en una curva sin fórmula visible, se usa una función explícita: la parábola sobre el intervalo de cero a dos. Se rehacen las tablas de cotas y el ejemplo no uniforme. Las aplicaciones se concretan con cilindro, tubo y resorte. El último tema conserva las ideas clave y añade «Fin» y «Muchas gracias».

No se obtuvo archivo oficial del logotipo: se deja el espacio, según la autorización expresa de P-0003. No se inventa ni redibuja.

## Regeneración

Requiere Python 3 con lxml y SymPy, Pandoc y Node.js con `@oai/artifact-tool`. El generador de PPTX resuelve el paquete instalado mediante `CODEX_PRIMARY_RUNTIME_NODE_MODULES`. En el entorno de producción de esta entrega se utilizó el runtime preinstalado y Pandoc 3.1.11.1. El directorio `_build/` contiene intermedios y no se entrega.

```sh
python crear_fuente.py
python preparar.py
python html_v7.py
node pptx_v7.mjs
python terminar_pptx.py
python validar.py
node probar_pasos.cjs
```

La fuente LaTeX y las fórmulas HTML/PPTX salen de los mismos datos. Pandoc se usa sobre **nuestro LaTeX**, para producir MathML y Office Math. El HTML nunca se obtiene del PPTX.

## Antes de integrar

Claude debe realizar la revisión cruzada completa, comprobar fórmulas dibujadas, legibilidad móvil, clics en PowerPoint y funcionamiento de teclado en navegador real. El controlador se probó con un DOM mínimo, no con un navegador. Las láminas aún tienen operaciones agrupadas y resultados usados sin prueba general, declarados en el material. La ficha E-0003 los identifica. La entrega no ha pasado la puerta completa y no debe presentarse como terminada ni publicarse.

Creado por Oscar Morales León asistido por IA.
