# Revisión de lanzamiento

1. Ejecuta `git fetch origin` y confirma que el branch del PR sigue siendo el destino.
2. Revisa `git status`, árbol, cambios y contribuciones desde el último commit. No uses force push/reset.
3. Comprueba el ZIP y los sketches fuente; coteja hashes y pinout por versión.
4. Ejecuta tests Python, sintaxis, `pip check` por entorno, compile-all, diagnósticos sin abrir COM, meshes, BOM, KiCad ERC y enlaces internos. Etiqueta cada resultado PASS/FAIL/BLOCKED/NOT RUN con alcance.
5. Revisa privacidad/licencias, mallas permitidas y exclusiones. Solo los cinco CSV enumerados están aprobados en este índice. Nuevas grabaciones personales no se publican sin autorización.
6. Prepara el índice Git selectivamente. El generador lee archivos staged; actualiza `docs/PUBLIC_RELEASE_MANIFEST.csv` y `SHA256SUMS.txt`, vuelve a hacer stage y comprueba hashes.
7. Revisa el diff staged, nombres, secretos, artefactos temporales y conteo de sketches.
8. Crea un commit con mensaje claro, empuja al branch del PR existente y verifica que el SHA remoto coincide. Mantén el PR abierto y no hagas merge automático.
9. Actualiza el README del proyecto, los documentos técnicos y el índice de contexto privado. Mantén los resultados de ejecución y los checkpoints operativos fuera del repositorio público.

La publicación registra archivos y bytes. No prueba la seguridad, consentimiento, autoría de hardware ni validación física.
