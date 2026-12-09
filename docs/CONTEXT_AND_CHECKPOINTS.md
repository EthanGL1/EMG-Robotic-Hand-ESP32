# Contexto local y checkpoints

El repositorio público es el checkpoint versionado y reproducible del código liberado. La rama de reconciliación del PR mantiene el árbol activo de sketches, documentación y manifests.

El directorio local `contexto/` pertenece al proyecto privado y está excluido de este repositorio. No se copia ni modifica desde esta publicación. Para el estado científico local, consulta los checkpoints propios de esa carpeta; para la versión pública, consulta `docs/checkpoints/CHECKPOINT_29_RECONCILIATION.md`, `SHA256SUMS.txt` y `docs/PUBLIC_RELEASE_MANIFEST.csv`.

## Sincronización para colaboradores

1. Usa el commit remoto del PR como fuente de código y el hash reflejado en su checkpoint.
2. Antes de trabajar, ejecuta `git fetch origin`, revisa la rama y `git status`.
3. Confirma hashes de firmware, CSV y STL contra los manifests.
4. No reemplaces fuentes locales ni datos originales. Mantén resultados derivados bajo `data/processed_results/`.
5. Escribe nuevas grabaciones en `data/raw_csv/`; el ignore evita añadirlas automáticamente. Publicarlas requiere autorización documentada.
6. Registra pruebas con estado PASS/FAIL/BLOCKED/NOT RUN y condiciones concretas. No afirmes validaciones físicas basadas en compilaciones.
7. Actualiza un checkpoint nuevo en `docs/checkpoints/` después de una modificación funcional y sincroniza PR/README/manifests.

El ZIP de origen y la carpeta de Windows son inputs locales, no dependencias del repositorio público. Sus hashes y rutas se documentan en `LOCAL_SOURCE_RECONCILIATION.md`.
