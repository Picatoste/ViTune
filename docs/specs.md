# Specs

## Estados

| Estado | Significado | Quién lo pone |
|---|---|---|
| `draft` | Idea sin criterios de aceptación. No se empieza | Usuario |
| `pending` | Criterios escritos, falta el spec | Usuario, o el líder si se lo pide |
| `spec_ready` | Spec escrito, esperando al usuario | spec_author |
| `in_progress` | Spec aprobado, en desarrollo | Líder, tras el OK |
| `in_review` | Revisión aprobada, esperando al usuario | Líder |
| `done` | Aceptado por el usuario | Líder, tras el OK |
| `blocked` | Parado. El motivo está en `progress/current.md` | Cualquiera |

Hay dos aprobaciones del usuario: el spec antes de programar y el resultado antes de cerrar.

Las features con `"kind": "research"` son de solo lectura. No llevan spec: pasan de `pending` a
`in_progress`, dejan su informe en `progress/research_<name>.md`, pasan a `in_review` y esperan el OK.

## `requirements.md`

Qué debe pasar, en formato EARS. Cada requisito lleva un título `## R<n>`, un solo DEBE y se puede
comprobar. Los números no se reutilizan.

| Tipo | Forma |
|---|---|
| General | El sistema DEBE … |
| Evento | CUANDO …, el sistema DEBE … |
| Estado | MIENTRAS …, el sistema DEBE … |
| Opción | DONDE …, el sistema DEBE … |
| Error | SI … ENTONCES el sistema DEBE … |

```markdown
## R1
CUANDO termina una canción, el sistema DEBE guardar el tiempo real escuchado, sin contar los saltos.
```

## `design.md`

- Archivos nuevos y archivos existentes que se tocan, con el motivo de cada uno.
- Clases, funciones y tablas nuevas.
- Migración, si cambia la base de datos.
- Al menos una alternativa descartada y por qué.
- Riesgos y dudas para el usuario.

## `tasks.md`

Pasos en orden. Cada uno cita los requisitos que cubre, y entre todos los cubren todos.

```markdown
- [ ] T1: Add PlaybackSignal entity and migration. Cubre: R1, R2.
```

`.claude/harness/validate.py` comprueba los estados, los archivos y que ningún requisito quede sin
tarea.
