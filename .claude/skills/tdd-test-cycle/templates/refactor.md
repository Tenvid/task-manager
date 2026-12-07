# REFACTOR report templates

The REFACTOR phase has two answers: the **proposal** (when entering the phase, right after the GREEN commit) and the **applied** report (after applying what the user approved). Answer each one with exactly its structure (headings and closing question verbatim) and nothing else.

Rules:

- Number the proposals so the user can approve them one by one.
- `## Descartado` is optional but recommended: list the options considered and why they were rejected. Omit it only if nothing was considered.
- If there is nothing worth changing, use the "no changes" variant: the answer goes straight to closing the T, so there is never an empty stop.
- `## Cambio` shows only the changed fragment, not the whole file.
- `## Ejecución` always runs the full suite, and its output is trimmed to the summary line.
- Closing the US (marking it `[x]` and rewording the WIP commit into the final one) is not part of these templates.

## Template 1: proposal

~~~markdown
# REFACTOR · US-<lib>-<n>/T-<m>
Commit de GREEN: `<hash> <message>` (nuevo | amend)

## Propuestas
1. **<title>**: <benefit in one sentence>
   ```python
   <resulting code>
   ```

## Descartado
- <option considered>: <why not>

¿Aplico las propuestas?
~~~

### Variant: no changes

Replaces `## Propuestas` and the closing question:

~~~markdown
## Propuestas
Ninguna: <justification in one sentence>.

¿Doy T-<m> por cerrada?
~~~

## Template 2: applied

~~~markdown
# REFACTOR aplicado · US-<lib>-<n>/T-<m>

## Cambio
`<file>`
```python
<changed fragment>
```

## Ejecución
```
$ <full suite command>
<summary line: N passed>
```

## Siguiente: cerrar T
- `doc/<lib>/us.md`: marcar `[x]` T-<m> → `(<tests>)`
- Commit: `--amend` de `<hash>`
- Después: <next T | all T covered → closing the US>

¿Doy T-<m> por cerrada?
~~~
