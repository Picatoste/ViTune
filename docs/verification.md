# Verificación

No basta con decir que funciona: cada requisito necesita una prueba que se pueda repetir.

| Cambio | Prueba mínima |
|---|---|
| Lógica pura | Test unitario JVM |
| Esquema de Room | Test de migración desde la versión anterior, con datos |
| Reproducción o servicios | Test si es posible, y prueba en el emulador |
| Pantallas | Prueba en el emulador con captura |
| Android Auto | Prueba con el DHU, y en el coche antes de cerrar |
| CI | Ejecución correcta del workflow |

Todo cambio pasa además `./init.sh --full`. Mientras desarrollas, ejecuta solo los tests del módulo
que tocas.

## `progress/impl_<name>.md`

- Archivos cambiados.
- Tabla `R<n>` → test o prueba manual, con su resultado.
- Final de la salida de `./init.sh --full`.
- Lo que no se ha podido probar, dicho claramente.

Una prueba manual anota los pasos, el dispositivo y lo observado. Si solo la puede hacer el usuario,
como la del coche, queda pendiente hasta que la confirme.
