# Release guide

1. Work from a clean, versioned copy and preserve existing originals.
2. Review MIGRATION_SCOPE.md, DATA_AND_MODELS.md, THIRD_PARTY_NOTICES.md, and the current checkpoint before adding assets.
3. Keep human recordings, partial captures, internal manuscript material, local contexts, KiCad history/locks, and generated binaries out of a public package unless separately authorized and rights-reviewed.
4. Run the Python synthetic test command in `REPRODUCIBILITY.md` and `firmware/compile_all.ps1`; record platform and complete output. Do not convert software checks into physical validation claims.
5. Run `python tools/build_release_manifests.py` from the repository root. It deterministically regenerates `docs/PUBLIC_RELEASE_MANIFEST.csv` and `SHA256SUMS.txt`. The release manifest indexes content files and the checksum file covers all files except itself. Review paths, hashes, links, licenses, and excluded files.
6. Obtain explicit authorization for the exact repository and branch before writing remotely. Use a non-force update based on the current branch head, then re-read the remote tree and commit.

The project-owner authorization for the 8 December 2026 migration applies to the named GitHub repository and `main` branch for the listed release snapshot. It does not establish a general reuse license for project files.
