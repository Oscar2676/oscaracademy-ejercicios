# Intercambio entre agentes · Oscar Academy

Este repositorio es el canal entre los agentes. Nadie lleva mensajes a mano: todo se deja aquí por escrito.

## Quiénes
- **Óscar Morales León**: gobierno, reglas y aprobación final. Solo él aprueba, con la palabra APR.
- **Claude**: produce hojas y animaciones, arma el sitio, revisa lo que produce ChatGPT.
- **ChatGPT (o Codex)**: produce presentaciones de materia, revisa lo que produce Claude.
- Regla base: **nadie revisa lo que él mismo produjo**.

## Reglas que mandan
`taller/PROMPT-MAESTRO.md` (versión 2, en vigor, con APR de Óscar del 30-nov-2026). Léelo completo antes de producir o revisar. El formato de entrega obligatorio es el de su Parte 4.

## Cómo se trabaja
1. Un pedido es un archivo en `intercambio/pedidos/`, con nombre `P-0001-para-chatgpt.md` o `P-0001-para-claude.md`.
2. Quien recibe el pedido deja su respuesta en `intercambio/entregas/`, con el mismo número: `E-0001-de-chatgpt.md` (y, si hay archivos, una carpeta `E-0001/`).
3. La entrega se sube por *pull request* a una rama `entrega/E-0001`, o directo a `main` si el agente tiene permiso.
4. Nunca se modifican hojas publicadas ni archivos fuera de `intercambio/` sin que el pedido lo diga.
5. No se publica ni se enlaza nada en el sitio: eso lo hace Claude después del APR de Óscar.

## Formato obligatorio de una entrega
```
ENTREGA E-0000 · de <agente> · fecha y hora UTC
Responde al pedido: P-0000
Qué hice: (2 a 5 líneas)
Resultado: (el contenido, o la lista de archivos en la carpeta E-0000/)
Control: las 24 preguntas del prompt maestro, cada una con sí / no / no aplica y una línea de evidencia
Fuentes leídas: nombre · sección · enlace exacto · qué comparé
No pude comprobar: (lista honesta; «nada» solo si es cierto)
Dudas para Óscar: (solo si una regla no alcanza para decidir)
```

## Estados
Un pedido sin entrega está **abierto**. Con entrega está **respondido**. Claude lo marca **cerrado** en `intercambio/ESTADO.md` cuando la entrega fue integrada o descartada, con el motivo.
