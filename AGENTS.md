# AGENTS.md

## Comandos

- `python -m pytest` — ejecuta toda la suite; debe terminar en verde antes de cada commit.
- `python reporte.py` — muestra la tabla de ejemplo; `pendiente` indica una función aún no implementada.

## Reglas del proyecto

- No modificar `catalogo.py` ni `reporte.py`.
- Solo biblioteca estándar de Python; pytest únicamente en los tests.
- Los mensajes de error deben ser exactamente los de los docstrings, con el id correspondiente.
- El dinero se maneja en céntimos enteros (`50` = S/ 0.50).
- Nunca cambiar un test para que pase: si el código provisto está mal, corregir la función en su origen y crear antes un test que demuestre el error.
- Los valores esperados de los tests salen de los docstrings, no de lo que devuelve el código.
