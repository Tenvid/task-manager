# RED report template

Answer with exactly this structure (headings and closing question verbatim) and nothing else.

Rules:

- `## Cambios de soporte` is optional: include it only if there is a stub or a new import, and only with the bullets that apply.
- Trim the pytest output to the lines that explain the failure.
- When the test already passed and was verified with a sabotage, replace `## Ejecución` with the variant below.

## Template

~~~markdown
# RED · US-<lib>-<n>/T-<m>
<T text>

## Test
`<file>::<test_name>`
```python
<full test code>
```

## Cambios de soporte
- Stub: `<signature>` en `<file>`
- Imports: <what was added>

## Ejecución
```
$ <command>
<only the relevant lines: the assertion or exception and the summary>
```
- Motivo: <why this is the expected failure: missing behaviour, not a typo or an import error>

## Siguiente: GREEN
<minimal change proposed, in one sentence>
```python
<code>
```

¿Paso a GREEN?
~~~

## Variant: test already passed (sabotage)

~~~markdown
## Ejecución
- Código real: `1 passed`
- Sabotaje temporal en `<file>:<line>`: `<broken code>`
```
<failure with the sabotage>
```
- Motivo: <why this failure proves the test catches the bug>

⚠️ `<file>` está roto a propósito. GREEN = restaurar `<original code>`.
~~~
