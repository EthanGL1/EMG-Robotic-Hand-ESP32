# Project versions and checkpoints

Use the Git commit as the immutable checkpoint for each reviewed project state.

## Version records

- Firmware version roles and hashes: `firmware/CATALOGO_VERSIONES.md`.
- Mechanical file inventory and hashes: `cad/stl/MANIFEST.csv`.
- Public project inventory and hashes: `docs/PUBLIC_RELEASE_MANIFEST.csv` and `SHA256SUMS.txt`.
- Engineering changes: `CHANGELOG.md`.
- Python environments: `software/requirements.txt` and `software/mode1/requirements-mode1.txt`.

## Creating a release checkpoint

1. Record the firmware and software versions used for the release.
2. Review staged paths and confirm that only intended project files are included.
3. Regenerate the release inventory and checksums with `python tools/build_release_manifests.py`.
4. Confirm the checksum file, commit SHA, and Git tag are recorded together.
5. Keep the original firmware, data, and CAD sources in their versioned directories; create a new version when behavior or geometry changes.

Use annotated Git tags for reviewed release points. Never rewrite a published tag or a collaborator's commit.
