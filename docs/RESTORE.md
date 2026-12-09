# Restauración y recuperación

## Recuperar un firmware histórico

Las versiones de Modo 3 retiradas del árbol activo siguen en el historial Git. Consulta docs/HISTORICAL_VERSION_TRACEABILITY.md y firmware/CATALOGO_VERSIONES.md para identificar la versión y el commit. Usa una rama o worktree limpio; no copies archivos históricos encima del firmware vigente.

    git fetch origin
    git log --all --oneline -- firmware/mode3
    git show <commit>:<ruta/versionada/al/sketch.ino>

Verifica SHA-256 con SHA256SUMS.txt cuando el archivo forme parte de un lanzamiento. Los nombres históricos de ruta solo sirven para localizar fuentes dentro del historial.

## Recuperar un lanzamiento

1. Clona el repositorio y selecciona la rama o commit publicado.
2. Comprueba SHA256SUMS.txt y docs/PUBLIC_RELEASE_MANIFEST.csv.
3. Instala las dependencias del entorno que corresponda.
4. Ejecuta las verificaciones reproducibles sin programar ni activar hardware.
5. Para una recuperación experimental, usa una rama aislada y conserva intacta la versión vigente.

El archivo ZIP de origen del firmware no se distribuye en el repositorio. Su hash, el hash del sketch incluido y las modificaciones versionadas están en firmware/mode3/multigesture_led_controller/VERSION.md. Los archivos de contexto y experimentación locales se conservan fuera del repositorio público.
