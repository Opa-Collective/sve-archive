# SVE prior art: hardware and computing, all versions

**Author:** Dr. Artiom Kovnatsky · ORCID [0009-0002-1230-1639](https://orcid.org/0009-0002-1230-1639) · Files prepared with an AI assistant
**Edition:** 2027-01-02 · **License:** SVE License v7.0 from the day it is signed and in force; until then v6.0 · **No patents:** everything here is published openly so that nobody can close it

This folder is a technical disclosure for researchers, patent examiners and courts. It holds every version of the hardware and computing designs made in the S.V.E. project: specifications, drawings, chip and board layouts, source code, calculations and test results, including ideas that failed.

> **Status.** Designs, emulators and calculations. No device described here has been built or measured.

| File | What it is |
|---|---|
| **`SVE-PRIOR-ART_2027-01-02_part1of4.zip`** to **`part4of4`** | the archive with all versions and the original file dates, in 4 parts. Each part opens on its own; unpack all of them in the same place and they form one folder, `SVE-prior-art` |
| [`DISCLOSURES.md`](DISCLOSURES.md) | full text of every disclosed arrangement, and the index of drawings |
| `index.html` | this page and the disclosures as one offline page (download, then open) |
| `ZENODO_PRIOR-ART-MANIFEST_2026-12-20.zip` | the earlier Zenodo manifest, unchanged, [see below](#zenodo-manifest-of-2026-12-20) |
| `SHA256SUMS.txt` | checksums of this folder |

## What is in the archive

| Folder | Version | Files dated | What it describes |
|---|---|---|---|
| `01_adam-preprints-2026` | G01 ADAM-TPU / ADAM-PentaD, v0.02 to v0.55555 | on Zenodo 2026-05-28 to 2026-06-02 | Concept of a rotation-native photonic and analog accelerator for language models. Nine published versions, with original descriptions and metadata |
| | G02 ANT-ADAM v0.1 | on Zenodo 2026-07-29 | Verified transport of learned corrections on that hardware, with simulations |
| `02_homelab-mzi` | v0.1 agent kit | 2026-12-31 | Tabletop interferometer that multiplies two numbers with light: first CAD model and simulation |
| | v1.0.0 | 2026-12-31 | Full package: 3D-printed bench, wiring, firmware, digital twin, test protocol |
| | v1.1.0 | 2026-12-31 | Adds the cartridge standard, instance passport, 2.1 GHz board and chip layouts |
| | v1.1.1 | 2026-12-31 | Corrects an unfair comparison with INT4 made in v1.1.0 |
| | v1.1.1-r2, r3 | 2026-12-31 | Texts only. r3 is the current one and states that no patents are sought |
| `03_home-computer` | v2.0 draft | 2026-12-31 | Computer without a main unit, a table as keyboard, a readout without multi-bit converters |
| `04_home-prototype` | v3.0 | 2026-12-31 | Cluster that does not trust its own nodes, a classifier without a processor, a copper matrix |
| | v3.30 | 2026-12-31 | Peg chip that a person programs by hand, and a seventh witness node |
| `05_adam-machine` | ADAM v1.0 | 2027-01-01 | Exactly checked computing inside ordinary memory chips |
| | ADAM v2.0 | 2027-01-01 | One light field read by several readers, and weights stored as rotations |
| | ADAM-Chip 3.0 | 2027-01-01 | Compute module on one Cl(8,1) wave |
| | ADAM v4.0 | 2027-01-01 | The same module recalculated with published component data, and an English preprint |
| | ADAM v4.4 | 2027-01-01 | Compiler, model of the whole chip, Verilog core and two GDS layouts |
| `06_numerics-notes` | 2027-01-01 | 2027-01-01 | Hypotheses for faster certified matrix decomposition (Russian) |

Later packages include earlier ones where they build on them. `ORIGIN.csv` lists the original zip of each package with its SHA-256.

![Layout of the 16-mode ADAM tile, 120 interferometers, from ADAM v4.4. Colours changed for readability](img/adam-tile16-layout.webp)

*Layout of the 16-mode ADAM tile, 120 interferometers, from ADAM v4.4. Colours changed for readability*

![Tabletop interferometer, CAD model](img/mzi-bench.webp)

*Tabletop interferometer, CAD model*

![Peg chip, circuit board drawing, v3.30](img/peg-chip-board.webp)

*Peg chip, circuit board drawing, v3.30*

## How to verify

```
sha256sum -c SHA256SUMS.txt        # this folder
for f in SVE-PRIOR-ART_2027-01-02_part*.zip; do unzip -o "$f"; done
python3 SVE-prior-art/verify.py
```

`verify.py` needs all parts. It first puts back large files that are identical in several versions and are stored once (`SHARED.csv`), then checks every package against its own `SHA256SUMS`.

**What proves the date.** Dates inside files prove nothing. The evidence is external: the history of the public repositories, independent copies, and the OpenTimestamps proof `SHA256SUMS.txt.ots`, if it lies in this folder. It covers every part, because `SHA256SUMS.txt` lists their hashes. Check it with `ots verify SHA256SUMS.txt.ots`. For G01 and G02 the evidence is the Zenodo and DataCite registration listed in the manifest below.

## License

By the author's decision of 2027-01-02, this folder and everything in the archive is under **SVE License v7.0** from the day v7.0 is signed and in force. Its text is still a [draft](https://gitea.com/skovnats/sve-archive/src/branch/master/sve-license-registry/14_License_v7.0). Until that day **SVE License v6.0** applies; its text is in the archive as `LICENSE_SVE-6.0.txt`. This replaces the phrase "until 22 March 2027" in some of the packages, which are kept unchanged.

G01 and G02 were first published under earlier SVE licenses. Rights already granted remain.

## Zenodo manifest of 2026-12-20

`ZENODO_PRIOR-ART-MANIFEST_2026-12-20.zip` is the prior-art statement published on 2026-12-20, unchanged. File modification times inside the zip are the originals. The same file is also in the new archive, in `00_zenodo-manifest`.

It contains:
- `ZENODO_MANIFEST.csv` / `.md`: all 185 Zenodo record IDs and 706 file rows, with DOIs, exact creation timestamps, MD5 (Zenodo) and SHA-256 (backup), usage and licenses
- `STATS_TIMELINE.csv`: 109 statistics snapshots, 2026-06-29 → 2026-12-20
- `SHA256SUMS.txt` and the OpenTimestamps proofs (`*.ots`)
- `README.md` and the build scripts

Verify its timestamps with `ots verify SHA256SUMS.txt.ots` inside the unpacked manifest. Also mirrored on [Codeberg](https://codeberg.org/skovnats/SVE-Systemic-Verification-Engineering/src/branch/master/sve-zenodo-prior-art).

The 68 research works themselves are in the [SVE Research Archive](https://codeberg.org/skovnats/sve-archive), [doi.org/10.17605/OSF.IO/9U7S2](https://doi.org/10.17605/OSF.IO/9U7S2).

## Кратко по-русски

Здесь все версии наших разработок по железу и вычислениям в одном архиве: домашний умножитель на свете, домашний компьютер, прототипы v3.0 и v3.30, машина ADAM от v1.0 до v4.4 и ранние препринты ADAM. Внутри спецификации, чертежи, платы, топология чипов, код и расчёты. Физически ничего не собрано и не измерено. Всё открыто, патентов нет. Лицензия: SVE v7.0 со дня её подписания и вступления в силу, до этого действует v6.0. Полные описания идей: [`DISCLOSURES.md`](DISCLOSURES.md).
