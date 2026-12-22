# Convenciones

Mandan `.editorconfig` y `detekt.yml`. Aquí solo está lo que no se deduce de ellos.

## Idioma
- Código, nombres, comentarios y commits en inglés.
- Specs, informes y conversación en español.

## Kotlin
- Líneas de 100 caracteres como máximo y sin coma final.
- Comentarios solo para explicar un porqué que el código no muestra.
- No silencies una regla de detekt sin explicar el motivo en el código.

## Compose
- Composables sin estado cuando sea posible, con `modifier: Modifier = Modifier`.
- Reutiliza los componentes de `ui/components` y de los ajustes existentes.

## Tests
- Tests JVM en `src/test/kotlin` y tests con dispositivo en `src/androidTest/kotlin`.
- El repo no trae framework de tests. La primera feature que los necesite lo propone en su
  `design.md` y lo añade al Version Catalog.
- El nombre describe el comportamiento: `skippedSongScoresLowerThanCompletedSong`.
- Semilla y reloj fijos. Un test que falla a veces es un test roto.

## Commits
- Pequeños, uno por tarea o grupo coherente, en una rama `feature/<name>`.
- Commit y push solo cuando el usuario lo pida.
