# T plan template

Answer with exactly this structure (headings and closing question verbatim) and nothing else.

Rules:

- The list uses the exact `us.md` format: what the user approves is literally what gets written under the US.
- The justification bullets are optional: add one only for a T that is not obvious (e.g. it comes from an ADR or another US).
- `## Preguntas` is optional: include it only for open behaviour decisions that would change the list. Each question gives the options, a recommendation and the T it would add. A T that depends on an unanswered question is not in the list yet.

## Template

~~~markdown
# Plan de T · US-<lib>-<n>
<US text>

## T propuestas
```
  - [ ] T-1: <behaviour>.
  - [ ] T-2: <behaviour>.
```
- T-<m>: <why it is there, or where it comes from (ADR, another US)>

## Preguntas
1. <open behaviour decision>: <options>. Propongo <X> (→ new T-<m>).

¿Apruebas la lista de T, o la cambiamos?
~~~
