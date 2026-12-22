# Prior-art manifest (original files, original dates)

`ZENODO_PRIOR-ART-MANIFEST_2026-12-20.zip` is the prior-art statement published on 2026-12-20, unchanged. File modification times inside the zip are the originals.

It contains:
- `ZENODO_MANIFEST.csv` / `.md`: all 185 Zenodo record IDs and 706 file rows, with DOIs, exact creation timestamps, MD5 (Zenodo) and SHA-256 (backup), usage and licenses
- `STATS_TIMELINE.csv`: 109 statistics snapshots, 2026-06-29 → 2026-12-20
- `SHA256SUMS.txt` and the OpenTimestamps proofs (`*.ots`)
- `README.md` and the build scripts

Verify the timestamps with `ots verify SHA256SUMS.txt.ots`. Also mirrored on [Codeberg](https://codeberg.org/skovnats/SVE-Systemic-Verification-Engineering/src/branch/master/sve-zenodo-prior-art).
