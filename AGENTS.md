# Instructions for project agents

Read `README.md`, `docs/PROJECT_STATUS.md`, `docs/CONTEXT_AND_CHECKPOINTS.md`, and the relevant component guide before changing files. Treat the versioned source files in this repository as the public snapshot; do not assume access to the private workspace or its recordings.

Keep hardware observations separate from configured values and source-derived calculations. Do not report physical latency, sampling rate, force, torque, joint range, isolation, safety, or human-use results unless a dated measurement with a method and evidence is added. Mode 1 acquisition and Mode 3 servo control are separate.

Do not add participant recordings, partial captures, personal identifiers, internal manuscripts, third-party research PDFs, or local context/checkpoint archives. Do not create a blanket license. The CC BY-NC notice in `docs/THIRD_PARTY_NOTICES.md` applies only to the attributed InMoov meshes.

After a material change, update the affected version and status docs, test the affected software, regenerate `docs/PUBLIC_RELEASE_MANIFEST.csv` and `SHA256SUMS.txt`, then review the full diff. Any public push requires a direct, repository-specific authorization from the project owner.
