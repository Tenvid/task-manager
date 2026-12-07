# US closure template

Answer with exactly this structure (headings and closing question verbatim) and nothing else.

Rules:

- The `T-<m> cerrada` line is included only when the last T has just been closed in this same answer.
- `## Cobertura` copies the US block exactly as it is in `us.md`: every T must be `[x]` and reference its tests.
- The final commit message is shown in full, so the user can correct it before it is made. It follows `.claude/rules/commits.md` and references the US.
- `Fuera del commit` is always present: list the uncommitted files (or lines) that do not belong to this US, or `nada`.
- Closing a US is its own breakpoint ("after completing a US"). After the approval, mark the US `[x]`, make the final commit and stop: do not start the next US.

## Template

~~~markdown
# Cierre · US-<lib>-<n>
<US text>
T-<m> cerrada: `[x]` en `doc/<lib>/us.md`, commit `<hash>`.

## Cobertura
```
<US block in us.md: every T [x] with its tests>
```

## Commit final
```
<type>(<scope>): <title>

<body>

Refs: US-<lib>-<n>
```
- `--amend` con nuevo mensaje sobre `<hash>` (wip). Después no se vuelve a tocar.
- Fuera del commit: <uncommitted files that do not belong to this US | nada>

## Siguiente
- <next pending US in us.md | ninguna>

¿Das US-<lib>-<n> por completa y hago el commit final?
~~~
