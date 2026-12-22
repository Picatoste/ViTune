# Mapa del repo para agentes

Lee solo lo que necesites para tu tarea.

| Archivo | Qué contiene | Cuándo leerlo |
|---|---|---|
| `CLAUDE.md` | Módulos, comandos y reglas del fork | Siempre |
| `feature_list.json` | Features y su estado | Al empezar |
| `progress/current.md` | Dónde se quedó la última sesión | Al empezar |
| `progress/history.md` | Features cerradas | Si falta contexto |
| `docs/specs.md` | Estados, formato de los specs y aprobaciones | Antes de leer o escribir un spec |
| `docs/architecture.md` | Dónde va cada cosa y qué no se puede romper | Antes de diseñar o programar |
| `docs/conventions.md` | Estilo de Kotlin, Compose y tests | Antes de programar |
| `docs/verification.md` | Qué pruebas exige cada tipo de cambio | Antes de dar algo por terminado |
| `CHECKPOINTS.md` | Lista de revisión final | Al revisar |
| `specs/<name>/` | Spec de cada feature | Antes de implementarla |

## Flujo

```
draft → pending → [spec_author] → spec_ready → ⏸ usuario → in_progress
      → [implementer → reviewer] → in_review → ⏸ usuario → done
```

## Reglas

- Una sola feature activa a la vez.
- Sin spec aprobado por el usuario no se toca código de la aplicación.
- Nadie aprueba su propio trabajo: el implementer no revisa y el reviewer no corrige.
- Los informes se escriben en `progress/`. En el chat solo va la ruta.
- Si el spec no encaja con el código real, para y pregunta. No improvises.

## Comprobaciones

- `./init.sh`: herramientas y estado del harness, en segundos. Al empezar una sesión.
- `./init.sh --full`: además detekt, tests y APK de depuración. Antes de pedir revisión.
