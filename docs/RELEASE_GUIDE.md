# Release guide

1. Work from a clean, versioned copy and preserve existing originals.
2. Review MIGRATION_SCOPE.md, DATA_AND_MODELS.md, THIRD_PARTY_NOTICES.md, and the current checkpoint before adding assets.
3. Keep human recordings, partial captures, internal manuscript material, local contexts, KiCad history/locks, and generated binaries out of a public package unless separately authorized and rights-reviewed.
4. Run the Python synthetic test command in `REPRODUCIBILITY.md` and `firmware/compile_all.ps1`; record platform and complete output. Do not convert software checks into physical validation claims.
5. Stage only reviewed public files, inspect `git diff --cached --name-status`, then run `python tools/build_release_manifests.py` from the repository root. It indexes paths in the Git index, excluding the generated manifest/checksum path from the common content list; `SHA256SUMS.txt` adds the generated manifest. Arbitrary CSV/JSON, archives, office documents, media, model/data binaries, private folders, caches, and `.git` are blocked unless explicitly allowlisted. Review both outputs and confirm no recordings or private material are listed.
6. Publish a review branch or pull request from the current remote head. Do not force-push, rewrite history, or merge before the required human review. Re-fetch and verify the remote branch/PR after publication.

The project-owner authorization for the 8 December 2026 migration applies to the named GitHub repository and the review branch for this reconciliation. It does not establish a general reuse license for project files or permission to redistribute the private recordings.
