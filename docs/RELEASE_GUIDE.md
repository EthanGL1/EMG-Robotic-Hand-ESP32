# Release procedure

1. Keep source versions in the existing mode/version directories. Add a new version directory when behavior, pins or protocol change.
2. Review `git status --short` and stage only release files.
3. The five approved EMG recordings are explicitly listed in `tools/build_release_manifests.py`. Other CSV files remain excluded unless deliberately added to the release allowlist.
4. Regenerate `docs/PUBLIC_RELEASE_MANIFEST.csv` and `SHA256SUMS.txt` with `python tools/build_release_manifests.py` after staging the intended files.
5. Review manifest entries and checksums, commit the release, and record the commit SHA and version tag.
6. Preserve source originals and previous versions; do not rewrite published Git history.

Release manifests describe content and hashes. They do not establish data consent, asset identity, physical validation or regulatory suitability.
