# CLAUDE.md

## Descripción del proyecto
ViTune es una aplicación nativa de Android (fork de ViMusic) para streaming de música sin anuncios desde YouTube Music y reproducción local. Está desarrollada en Kotlin con interfaz declarativa en Jetpack Compose, Material You, reproducción en segundo plano y caché de canciones para uso offline.

Este repo es un fork personal (`origin` = Picatoste/ViTune) del original (`upstream` = bartoostveen/ViTune, rama `master`). Licencia GPL-3.0: cualquier versión publicada debe seguir siendo GPL-3.0 con el código abierto.

## Arquitectura y módulos
Proyecto multimódulo con Gradle Kotlin DSL (`build.gradle.kts` / `settings.gradle.kts`), Version Catalog (`gradle/libs.versions.toml`) y Nix Flakes (`flake.nix`) para entornos reproducibles. Paquete raíz: `app.vitune.android`. `minSdk` 24, `targetSdk` 37.

- `:app`: la aplicación en sí. Contiene la base de datos Room (esquemas en `app/schemas`), servicios de reproducción (`service`), pantallas y componentes de UI (`ui/screens`, `ui/components`, `ui/items`), preferencias, modelos y utilidades.
- `:core:*`: librerías compartidas de apoyo: `data`, `ui` (tema y utilidades de UI) y `material-compat`.
- `:compose:*`: utilidades genéricas de Compose, no pantallas: `persist`, `preferences`, `routing`, `reordering`.
- `:providers:*`: clientes de red e integraciones externas: `innertube` (YouTube Music), `piped`, `lrclib`, `kugou`, `sponsorblock`, `translate`, `github` y `common`.
- `:ktor-client-brotli`: extensión de Ktor para compresión Brotli.

## Comandos habituales
Compilar y comprobar (necesita JDK y Android SDK, o el entorno Nix del flake):
- **APK de depuración:** `./gradlew assembleDebug`
- **Análisis estático:** `./gradlew detekt` (configuración en `detekt.yml`)
- **Limpiar:** `./gradlew clean`

Comprobaciones de CI (Forgejo, `.forgejo/workflows/check.yml`): `nix fmt -L --accept-flake-config -- --ci` y `nix flake check --accept-flake-config`.

Hoy el repo no tiene directorios de tests. No des por hecho que existe `testDebugUnitTest`: si añades tests, créalos y documéntalo aquí.

## Convenciones y reglas de desarrollo
- **Estilo y formato:** respeta `.editorconfig` y `detekt.yml`. Ejecuta `./gradlew detekt` antes de dar por cerrada una tarea que modifique Kotlin.
- **Red y concurrencia:** Ktor (con Brotli cuando aplique) y Kotlin Coroutines / Flow. No bloquees `Dispatchers.Main`.
- **UI en Compose:** `@Composable` sin estado siempre que sea posible, elevando el estado, y respetando el tema dinámico / Material You de `:core:ui`.
- **Límites de módulos:** los `:providers:*` no dependen de la UI ni de `:app`. `:app` los coordina.
- **Dependencias:** añade versiones al Version Catalog y comprueba antes si ya hay una librería equivalente. Renovate (`renovate.json`) las actualiza automáticamente.
- **Room:** si cambias entidades, genera la migración y versiona el esquema en `app/schemas`.

## Flujo con git
- Trabaja en ramas propias, no directamente en `master`.
- Para traer novedades del original: `git fetch upstream` y `git merge upstream/master`.
- Sube los cambios a `origin`. Nunca hagas push a `upstream`.
