# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada paso del laboratorio, otra cada vez que deshagas un cambio del agente y otra por cada error que detectes.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: memoria del proyecto, plan, RED de devolver, GREEN de devolver, error detectado)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas.
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), reporte (`python reporte.py`), lectura del cambio...
```

## Ejemplo

### Entrada 1

- **Fecha:** el día del laboratorio
- **Paso del laboratorio:** memoria del proyecto (`/init`)
- **Prompt clave (literal):**
  > /init
- **Qué propuso el agente:** creó `AGENTS.md` con un resumen del proyecto, cómo ejecutarlo y una descripción de los archivos.
- **Decisión:** ajustado. Quité la descripción archivo por archivo, porque el agente la puede deducir leyendo el código. Agregué lo que no puede adivinar: que `catalogo.py` y `reporte.py` no se modifican, que los mensajes de error deben ser exactamente los del docstring y que nunca se cambia un test solo para que pase.
- **Cómo lo verifiqué:** leí el archivo completo antes de guardarlo y comprobé que los comandos que menciona funcionan: `python -m pytest` pasa los tests que vienen con el proyecto y `python reporte.py` muestra la tabla.

## Registro de la práctica

### Entrada 1

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** memoria del proyecto (`AGENTS.md`)
- **Prompt clave (literal):**
  > Ejecuta `/init` y revisa el `AGENTS.md` que propone (si `/init` no existe en tu versión, escríbelo tú). Debe: incluir los comandos `python -m pytest` y `python reporte.py`; decir que no se tocan `catalogo.py` ni `reporte.py`; permitir solo la biblioteca estándar (pytest solo para los tests); pedir los mensajes de error exactos de los docstrings; decir que el dinero se maneja en céntimos enteros; prohibir cambiar un test solo para que pase. Borra lo que el agente puede deducir leyendo el código: la descripción archivo por archivo y los consejos genéricos.
- **Qué propuso el agente:** un `AGENTS.md` con los dos comandos, las seis reglas del enunciado y una lista descriptiva de los archivos del proyecto.
- **Decisión:** ajustado. Quité la descripción archivo por archivo y los consejos genéricos porque se deducen leyendo el código; conservé solo los comandos y las reglas que el agente no puede inferir (archivos protegidos, biblioteca estándar, mensajes exactos, céntimos, prohibición de cambiar tests).
- **Cómo lo verifiqué:** leí el archivo completo y ejecuté `python -m pytest` (10 passed) y `python reporte.py` (tabla con `pendiente` en días de atraso y multa).

## Declaración de uso de IA

Completa esta sección al final del examen:

- **Modelo y proveedor:** (por ejemplo: el modelo y el servicio que usaste en OpenCode)
- **Qué hizo la IA:** ...
- **Qué hice yo:** ...
