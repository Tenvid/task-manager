# Test proposal template

Answer with exactly this structure (headings and closing question verbatim) and nothing else.

Rules:

- The `T-<m-1> cerrada` line is included only when the previous T has just been closed in this same answer.
- `Qué comprueba` explains the approach of the test (e.g. "compares with `asdict` to cover future fields"), not just a restatement of the T.
- `## Decisiones de diseño` is optional: include it only when there is a real decision to take before the test (e.g. method vs function). The table always marks one option as recommended, and the closing question becomes `¿Vamos con la opción <X> y empiezo RED?`.
- When the test will pass with the current code, replace `## RED esperado` with the sabotage variant below, so the user approves the sabotage before anything is broken.

## Template

~~~markdown
# Test propuesto · US-<lib>-<n>/T-<m>
<T text>
T-<m-1> cerrada: `[x]` en `doc/<lib>/us.md`, commit `<hash>`.

## Test
`<file>::<test_name>`
```python
<full test code>
```
- Qué comprueba: <the behaviour, and why the test is designed this way>

## Decisiones de diseño
| Opción | Uso | Comentario |
|---|---|---|
| **A. <option>** (recomendada) | `<code>` | <pros/cons> |
| B. <option> | `<code>` | <pros/cons> |

## RED esperado
- Fallo: `<expected error>`: <why it is the right reason>
- Stub: <`<signature>` en `<file>` | no hace falta>

¿Empiezo RED?
~~~

## Variant: test that will pass with the current code

~~~markdown
## RED esperado
- Pasará con el código actual: <why>.
- Sabotaje propuesto: `<broken code>` en `<file>`: <which plausible bug it represents>
~~~
