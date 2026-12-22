# Arquitectura

## Dónde está cada cosa

Rutas relativas a `app/src/main/kotlin/app/vitune/android/`.

| Tema | Archivo |
|---|---|
| Base de datos Room, consultas y migraciones | `Database.kt` (`DatabaseInitializer`) |
| Reproductor, cola y sesión multimedia | `service/PlayerService.kt` |
| Registro de escuchas (`Event`, `totalPlayTimeMs`) | `onPlaybackStatsReady` en `service/PlayerService.kt` |
| Android Auto | `service/PlayerMediaBrowserService.kt` |
| Descarga de audio a la caché | `service/PrecacheService.kt` |
| Preferencias | `preferences/` |
| Pantallas de ajustes | `ui/screens/settings/` |

El cliente de YouTube Music está en `:providers:innertube`.

Android Auto usa `MediaBrowserService` y `MediaSession` del framework, no `MediaLibraryService` de
Media3. Los ejemplos de Media3 no se pueden copiar tal cual.

## Reglas

1. **Fácil de fusionar con upstream.** El código nuevo va en su propio paquete. En los archivos
   existentes, solo los puntos de enganche. `PlayerService.kt` y `Database.kt` son grandes y cambian
   en upstream: cuanto menos se toquen, mejor.
2. **Lógica separada de Android.** Puntuación, decaimiento y generación de la cola son Kotlin puro,
   con el reloj y el azar como parámetros, para probarlos sin emulador.
3. **Interruptor.** Todo el Smart Mix depende de una preferencia. Apagado, no cambia nada.
4. **El historial no se pierde.** Migraciones explícitas y probadas, nunca destructivas.
5. **La red puede fallar.** Sin conexión, el mix se genera igual, sin canciones nuevas.
6. **Sentido de las dependencias.** `:app` usa a los demás módulos. `:providers:*` no conoce la UI
   ni la base de datos.
7. **Sin dependencias nuevas** salvo que el spec aprobado las justifique.
