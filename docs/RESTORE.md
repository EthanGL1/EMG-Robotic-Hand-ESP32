# Restauración y recuperación

## Recuperar una versión retirada

Las versiones de Modo 3 que salieron del árbol activo siguen recuperables en el historial del repositorio. Consulta `docs/HISTORICAL_VERSION_TRACEABILITY.md` y el commit `2936ed0d1b4000f90744262fc04abe9a587568ee` para identificar el snapshot de referencia. Trabaja en un branch o un worktree limpio; no copies archivos encima del controlador vigente.

```powershell
git fetch origin
git show 2936ed0d1b4000f90744262fc04abe9a587568ee:firmware/mode3/v4_baseline/mano_abrir_cerrar_v4_latency/mano_abrir_cerrar_v4_latency.ino
```

Las rutas del snapshot anterior se muestran solo como coordenadas para lectura histórica.

## Restaurar un lanzamiento completo

1. Clona el repositorio y selecciona el commit de la publicación anotado en `docs/checkpoints/CHECKPOINT_29_RECONCILIATION.md`.
2. Verifica SHA-256 desde `SHA256SUMS.txt` y revisa `docs/PUBLIC_RELEASE_MANIFEST.csv`.
3. Instala dependencias del manifest pertinente en un entorno nuevo.
4. Ejecuta tests/compilación sin conectar ni programar hardware.
5. Para una recuperación experimental, utiliza un branch de trabajo y conserva el controlador publicado.

El ZIP original del firmware permanece en la ruta local del usuario y no forma parte del repositorio. Su hash y su miembro se registran en `firmware/mode3/multigesture_led_controller/VERSION.md`.
