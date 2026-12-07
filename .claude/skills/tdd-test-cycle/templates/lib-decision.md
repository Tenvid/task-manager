# Lib decision template

Answer with exactly this structure (headings and closing question verbatim) and nothing else.

Rules:

- Both questions of `.claude/rules/workflow.md` are always answered, each with its reason.
- `Movimiento` is always present, even when it is `ninguno`, so the user sees before approving whether the US will be moved or renamed.
- If the user answers with another lib, answer again with this template, showing the new `Movimiento`.

## Template

```markdown
# Decisión de lib · US-<lib>-<n>
<US text>

## Preguntas de workflow.md
- ¿Feature completamente nueva, sin relación con el código existente? <Sí | No>: <why>
- ¿Necesita cambios de comportamiento en más de una lib? <Sí | No>: <why>

## Propuesta
- Lib: `<lib>` (existente | nueva)
- Movimiento: <ninguno | `US-<old>-<n>` → `US-<lib>-<m>` en `doc/<lib>/us.md`>

¿Confirmas la lib?
```
