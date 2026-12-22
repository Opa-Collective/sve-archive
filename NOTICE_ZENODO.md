# Notice: Zenodo suspension and the provenance of this archive

## What happened

| Date (UTC unless noted) | Event |
|---|---|
| 2025-12-31 | First publications in the Zenodo community `sve` (S.V.E. 0–XII) |
| 2026-11-26 / 27 | Full backup of all records, files and metadata: `zenodo_backup-26-11-2026.zip` (latest timestamp inside: 2026-11-27T20:49:26Z) |
| 2026-12-18 | Last complete statistics snapshot: 67 public records, 8,446 views, 9,365 downloads |
| 2026-12-19 | Author's Zenodo account suspended; records inaccessible; public listing dropped to 2 records |
| 2026-12-20 | Prior-art manifest published with checksums and OpenTimestamps proofs (see `prior-art/`) |
| 2026-12-21 | This archive (Edition 1.0) |
| 2026-12-22 21:22 CET | SVE Meta-License v6.0 applies to the entire corpus |

**Appeal.** An appeal has been filed with Zenodo support. The correspondence will be published openly at: `<APPEAL_URL>`

## Original identifiers

- Every work keeps its **original Zenodo DOIs**: the version DOI of each release and the concept DOI covering all versions. They are listed in `CATALOG.csv`, in each work's `README.md` and in `zenodo-original/*_metadata.json`.
- DOIs are never reassigned. The original DOIs remain the canonical references. If Zenodo restores the records, they take precedence; this archive is a mirror.
- Since 2026-12-19 version DOIs return 404 at the DataCite API but remain registered in the global DOI Handle System (`https://doi.org/api/handles/<DOI>`); concept DOIs remained resolvable at DataCite at the time of writing.

## What is and is not included

- **Included:** the 68 published works (175 versions) in the backup; all their files that were in the backup; original descriptions and metadata of every version.
- **Not included, published after the backup:**
  - 25385593 · *Systemic Verification Engineering: … S.V.E. Public Meta-License v6.0 & Public Comment Supplement* (2026-12-18)
  - 25395927 · *Attention is ALL you need 404, Part II: Check & Mate …* (2026-12-18)
  - 24716518 · *FEEDBACK AND OPEN QUESTIONS* (2026-12-01)
- **Not included, too large for the backup:** 66 files (~20.3 GB, mostly repository release zips). Their Zenodo MD5 checksums are recorded in the prior-art manifest, so any surviving copy can be verified.
- **Not included:** 10 unpublished drafts. Their DOIs were reserved but never registered.

## How to verify

1. `sha256sum -c SHA256SUMS.txt`: integrity of this archive.
2. `FILE_INDEX.csv`: MD5 of each file. It matches `md5_zenodo` in `prior-art/…/ZENODO_MANIFEST.csv`, the checksum Zenodo itself reported, so it proves the file is the one that was published.
3. `prior-art/`: the original manifest with OpenTimestamps (`.ots`) proofs anchored in Bitcoin, plus the SHA-256 of the full backup zip (`8d14438813625a184539eb58ae974a0e8df5ec4ddecba4af374ed07b6fee7b57`).
4. External traces: OpenAlex author profile (https://openalex.org/authors/A5038602183), which indexes the works independently; DataCite (`https://api.datacite.org/dois/<DOI>`), the DOI Handle System and the Internet Archive.

## Full backup mirrors

| Mirror | Link |
|---|---|
| MEGA | https://mega.nz/file/h9IGgK4b#VQxa05C6lgderP1onS7FbxndPH86E--Ow0SrAqmLYco |
| Proton Drive | https://drive.proton.me/urls/39GVQ9HCWC#YynTpRtjENPO |
| Google Drive (1) | https://drive.google.com/file/d/1AbQvCYAowzqyH73iKaOetn3GCXjCZTdX/view?usp=sharing |
| Google Drive (2) | https://drive.google.com/file/d/12AHDKQyY7-oa4QlYyvPzigqZLE5vooej/view?usp=sharing |
| Prior-art manifest (Codeberg) | https://codeberg.org/skovnats/SVE-Systemic-Verification-Engineering/src/branch/master/sve-zenodo-prior-art |

This notice states facts. It contains no assessment of the suspension and is not legal advice.
