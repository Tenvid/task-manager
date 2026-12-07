# GREEN report template

Answer with exactly this structure (headings and closing question verbatim) and nothing else.

Rules:

- `## Cambio` shows only the changed fragment, not the whole file.
- `## Ejecución` always runs the full suite, and its output is trimmed to the summary line.
- `## Notas` is optional: include it only when naive code is kept on purpose, saying which T will force the real code. No other free text.
- `## Siguiente` says whether the commit will be a new WIP commit or an amend of the current one (see `.claude/rules/commits.md`).
- When RED used a sabotage, replace `## Cambio` with the variant below.

## Template

~~~markdown
# GREEN · US-<lib>-<n>/T-<m>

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

## Notas
- Simplificación deliberada: <naive code kept on purpose and which T will force it>

## Siguiente: commit + REFACTOR
- Commit: <new `wip(<scope>): US-<lib>-<n> <title>` | `--amend` of `<hash>`>

¿Doy GREEN por bueno y hago el commit?
~~~

## Variant: restoring after a sabotage

~~~markdown
## Cambio
Restaurado `<original code>` en `<file>:<line>`. `git diff <src>` vacío respecto al commit.
~~~
