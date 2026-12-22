# Lista de revisión final

El reviewer recorre cada punto. Un punto que no aplica se marca `n/a` con el motivo.

## Spec y estado
- [ ] Cada `R<n>` tiene un test, o una prueba manual con evidencia si no se puede automatizar.
- [ ] Todas las tareas de `tasks.md` están marcadas.
- [ ] No hay cambios que el spec no pida.
- [ ] `./init.sh --full` termina bien.

## Compatibilidad con upstream
- [ ] La lógica nueva está en su propio paquete o módulo.
- [ ] Los cambios en archivos existentes son mínimos y están justificados en `design.md`.
- [ ] Con el Smart Mix desactivado, la app se comporta igual que upstream.

## Datos
- [ ] Un cambio de esquema sube la versión de la base de datos, trae migración y JSON en `app/schemas`.
- [ ] La migración tiene un test que comprueba que el historial se conserva.
- [ ] No aparece `fallbackToDestructiveMigration`.

## Aplicación
- [ ] No hay trabajo de red o base de datos en el hilo principal.
- [ ] Los textos visibles están en `strings.xml`.
- [ ] Los fallos de red no bloquean ni cierran la app.
- [ ] Lo que toca reproducción se ha probado en el emulador, y lo de Android Auto en el DHU.

## Repositorio
- [ ] No hay claves, contraseñas ni keystores.
- [ ] No quedan logs de depuración ni archivos temporales.
