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

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** memoria del proyecto (`/init`)
- **Prompt clave (literal):**
  > dame 5 ideas de aplicaciones pequeñas completas que tenga harness y metodologia ODD hecha con agente de codigo IA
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

### Entrada 2

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** plan (`devolver` y `calcular_multa` con TDD)
- **Prompt clave (literal):**
  > Quiero implementar `devolver` y `calcular_multa` de `prestamos.py` con TDD, una función a la vez. Propón un plan: para cada función, qué tests escribirías (uno por cada regla del docstring, incluidos los casos límite) y en qué orden. No escribas código todavía.
- **Prompt de crítica (literal):**
  > Critica el plan antes de aceptarlo: ¿cubre cada regla del docstring y sus casos límite? ¿Empieza por los tests? ¿Propone tocar `catalogo.py` o `reporte.py`, o agregar dependencias? Ajusta lo que falte sin escribir código.
- **Qué propuso el agente:** para `devolver`, tres tests (éxito, id inexistente, ya devuelto) y luego su implementación; para `calcular_multa`, tests de caso normal, error y tope, y luego `min(dias * 50, 1000)`. Orden: todo RED de una función antes de su GREEN, sin tocar archivos protegidos ni agregar dependencias.
- **Decisión:** ajustado. Acepté el orden y la cobertura; rechacé cualquier compensación del error de `dias_de_atraso` dentro de `calcular_multa` y añadí un paso previo: ejecutar `python reporte.py` después de `feat: devolver` para comprobar los días de atraso antes de fijar los valores esperados de la multa. Añadí también el caso límite de 20 y 21 días (tope de 1000 céntimos) y la búsqueda de `devolver` por id, no por posición.
- **Cómo lo verifiqué:** contrasté cada test propuesto con los docstrings de `prestamos.py` y comprobé que el plan no menciona `catalogo.py`, `reporte.py` ni dependencias nuevas.

### Entrada 3

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED y GREEN de `devolver`
- **Prompt clave (literal):**
  > Escribe en `test_prestamos.py` los tests de `devolver`, uno por cada regla de su docstring, con el mismo estilo que los tests de `prestar`. No modifiques `prestamos.py`.
- **Prompt de implementación (literal):**
  > Implementa `devolver` en `prestamos.py` para que pasen los tests. No modifiques los tests.
- **Qué propuso el agente:** tres tests (guarda la fecha, id inexistente, ya devuelto) y una implementación que recorre la lista, valida y escribe `devuelto`.
- **Decisión:** ajustado. Añadí un cuarto test para comprobar que la búsqueda es por `id` y no por posición, porque el docstring habla de ids y la lista puede tener huecos. Acepté la implementación porque no toca tests ni archivos protegidos.
- **Cómo lo verifiqué:** en RED, `python -m pytest` dio 4 failed / 10 passed con `NotImplementedError`, confirmando que los tests prueban lo nuevo; en GREEN dio 14 passed. Ejecuté `python reporte.py`, revisé `git diff -- prestamos.py` y dejé los commits `test: devolver (RED)` y `feat: devolver` separados.

### Entrada 4

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** error detectado en el código provisto (`dias_de_atraso`)
- **Prompt clave (literal):**
  > Escribe en `test_prestamos.py` un test de `dias_de_atraso` que demuestre este error: según el docstring, devolver en la fecha límite debe dar 0 y un día después debe dar 1, pero el código devuelve 1 y 2 respectivamente. No modifiques `prestamos.py`.
- **Qué propuso el agente:** tres tests (en la fecha límite → 0, un día después → 1, una semana después → 7) y corregir `dias_de_atraso` cambiando `<` por `<=` y quitando el `+ 1` del cálculo.
- **Decisión:** aceptado. Rechacé restar un día dentro de `calcular_multa` o alterar los tests, porque el error está en `dias_de_atraso` y compensarlo en otro lugar rompería el contrato de esa función. No había cambios sin commit en `prestamos.py`, así que no hizo falta `git stash`.
- **Cómo lo verifiqué:** `python reporte.py` mostraba 1, 2 y 33 días donde el docstring exige 0, 1 y 32; tras el fix, `python -m pytest` dio 17 passed y el reporte mostró 0, 1 y 32. Commits separados: `test: dias_de_atraso (RED)` y `fix: dias_de_atraso`.

### Entrada 5

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED y GREEN de `calcular_multa`
- **Prompt clave (literal):**
  > Escribe en `test_prestamos.py` los tests de `calcular_multa`: el caso normal, los errores y los casos límite que indican su docstring y los de las funciones que usa. Los valores esperados deben salir de los docstrings, no de lo que devuelve el código. No modifiques `prestamos.py`.
- **Prompt de implementación (literal):**
  > Implementa `calcular_multa` en `prestamos.py` para que pasen los tests. No modifiques los tests.
- **Qué propuso el agente:** ocho tests (sin devolver, en fecha límite, antes de la fecha límite, 1, 10, 19, 20 y 21 días) y una implementación que valida `devuelto`, usa `dias_de_atraso` y devuelve `min(dias * 50, 1000)`.
- **Decisión:** aceptado. Calculé los valores esperados desde los docstrings (50 céntimos por día, tope de 1000) y no desde la salida del código. Mantuve 20 y 21 días para comprobar el tope exacto y que no se supera.
- **Cómo lo verifiqué:** en RED, 8 failed / 17 passed con `NotImplementedError`; en GREEN, 25 passed. `python reporte.py` mostró S/ 0.00, S/ 0.50 y S/ 10.00 (32 días-topeado). Revisé `git diff` y dejé `test: calcular_multa (RED)` antes de `feat: calcular_multa`.

### Entrada 6

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED y GREEN de `renovar` (opcional)
- **Prompt clave (literal):**
  > Si te queda tiempo, haz `renovar` con el mismo ciclo.
- **Prompt de trabajo (literal):**
  > Escribe en `test_prestamos.py` los tests de `renovar`, uno por cada regla de su docstring, con el mismo estilo que los de `devolver`. No modifiques `prestamos.py`. Luego implementa `renovar` sin tocar los tests.
- **Qué propuso el agente:** cinco tests (éxito, id inexistente, ya devuelto, ya renovado, vencido) y una implementación que valida en ese orden y suma 7 días a la `fecha_limite` anterior, no a `hoy`.
- **Decisión:** aceptado. Verifiqué que la regla del plazo se cumple con `hoy = 2026-11-02` y límite `2026-11-03`: el nuevo límite es `2026-11-10`, no `2026-11-09`.
- **Cómo lo verifiqué:** RED con 5 failed / 25 passed (`NotImplementedError`); GREEN con 30 passed. Commits `test: renovar (RED)` y `feat: renovar` separados.

## Declaración de uso de IA

- **Modelo y proveedor:** Big Pickle, proveedor `opencode` (OpenCode).
- **Qué hizo la IA:** propuso el `AGENTS.md` y el plan de trabajo; escribió los tests en RED para `devolver`, `calcular_multa` y `renovar`; implementó las tres funciones; detectó el error de `dias_de_atraso` y lo corrigió en su origen; ejecutó `python -m pytest` y `python reporte.py` en cada ciclo y preparó esta bitácora con los prompts literales.
- **Qué hice yo:** entregué la URL del repositorio plantilla, elegí trabajar con el agente en modo ejecutor, acepté el plan con el ajuste de comprobar `dias_de_atraso` antes de fijar los valores esperados de la multa, verifiqué los comandos y el orden de los commits, y me encargo de publicar el repositorio.

## Anexo: prompts escritos por Victor

Transcripción literal, en orden cronológico, de los mensajes que Victor escribió al agente durante esta sesión.

1. > dame 5 ideas de aplicaciones pequeñas completas que tenga harness y metodologia ODD hecha con agente de codigo IA

2. > Solo las ideas

3. > puedes hacer un inventario de tienda bodega online

4. > Solo dame el resumen de lo que harías

5. > igual un resumen de un tablero KANBAN con agente de codigo,harness y metodologia ODD

6. > necesito resolver esta practica con tu ayuda de agente

7. > Parte práctica: biblioteca de préstamos con un agente Tienes 75 minutos. Vas a completar el módulo de préstamos de una biblioteca con OpenCode (u otro agente), con el mismo flujo del laboratorio S3: memoria del proyecto, plan, test primero, implementación, verificación y commit. Se evalúa cómo diriges y compruebas al agente, no cuánto código escribe. Las instrucciones detalladas paso a paso están en el README.md del repositorio plantilla. No asumas que el código provisto está libre de errores. Antes de empezar Abre el repositorio plantilla (enlace arriba) y pulsa Use this template para crear tu propio repositorio público. Si no puedes, descarga el ZIP y luego haz git init y un primer commit. Clona tu repositorio con git clone y entra en la carpeta. Solo después abre opencode en esa carpeta (/undo restaura archivos solo dentro de un repositorio de Git). Comprueba el punto de partida: python -m pytest debe mostrar 10 passed; python reporte.py muestra pendiente en las columnas que faltan. Qué tienes que hacer Obligatorio: implementar devolver y calcular_multa de prestamos.py con TDD, una función a la vez. Opcional: renovar, si te queda tiempo. Las reglas de cada función están en su docstring. El dinero se maneja en céntimos enteros. Hitos y commits esperados Minutos Trabajo Commits 0–5 Paso 0: tests y reporte — 5–15 /init, revisar AGENTS.md, entrada 1 de ai-log.md docs: AGENTS.md revisado 15–25 Agente Plan: plan para devolver y calcular_multa con TDD; criticarlo; entrada 2 de ai-log.md — 25–38 devolver: RED y luego GREEN test: devolver (RED) y feat: devolver 38–62 calcular_multa: RED con los casos límite y luego GREEN test: calcular_multa (RED) y feat: calcular_multa (y un fix: si encuentras un error) 62–70 renovar (opcional) test: y feat: 70–75 Declaración de uso de IA y git push docs: El RED y el GREEN van en commits separados, y cada RED va antes de su GREEN. Restricciones No modifiques catalogo.py ni reporte.py. Solo la biblioteca estándar de Python (pytest solo para los tests). Los mensajes de error deben ser exactamente los de los docstrings. El dinero se maneja en céntimos enteros. Nunca cambies un test para que pase. No subas prestamos.json. Lo que se revisará en tu repositorio AGENTS.md revisado por ti: comandos, archivos protegidos, solo biblioteca estándar, mensajes exactos, céntimos enteros y no cambiar tests para que pasen. Sin descripción archivo por archivo. python -m pytest todo en verde, incluidos tus tests de devolver y calcular_multa, con los casos límite que indican los docstrings. git log con al menos 6 commits y cada RED antes de su GREEN. catalogo.py y reporte.py sin cambios, sin dependencias nuevas y sin prestamos.json. ai-log.md con al menos 4 entradas (AGENTS.md, plan, RED/GREEN y los errores que detectes), con los prompts literales y tus decisiones con sus razones. La declaración de uso de IA al final de ai-log.md: qué modelo y proveedor usaste, qué hizo la IA y qué hiciste tú. Entrega Haz git push y pega la URL pública de tu repositorio abajo antes de la hora límite. Puedes volver a enviarla las veces que necesites; se guarda la última. Entrega de tu repositorio Todavía no has enviado tu repositorio. URL pública de tu repositorio en GitHub

8. > Selección en el cuestionario: «Pegar URL de GitHub» y «Agente ejecutor (Recommended)»

9. > https://github.com/Sleeperstar/examen-ia-biblioteca-prestamos

10. > https://github.com/salmista20/laboratorio28

11. > Ya,mi nombre: Victor Llallico y email: i2212613@continental.edu.pe

12. > cumpliste todas las especificaciones del Readme.md

13. > estaria todo completo salvo el archivo ai-log.md que tengo que completar algunas cosas

14. > poner la fecha de hoy en el archivo ai-log.md y el primer prompt que te indique en prompt clave

15. > ya no ,estas seguro que todo esta perfecto?

16. > arregla el punto 3 y completa al final del archivo ai-log.md todos los prompts que yo te escribí
