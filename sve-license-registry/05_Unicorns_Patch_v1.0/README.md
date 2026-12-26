# SVE-Unicorns Patch (Founder Mode) — v1.0

**Status on 2026-12-25: operative, subject to v6.0 §6.9.15.** Effective Date: 2026-06-26 (text).

## What it is

A founder license: freedom to operate for 44 years under six commandments, then full opening.

v6.0 §11 keeps it "unchanged", but subjects it to §6.9.15(a), which suspends every legal entity while no jurisdiction is TRUE.

## Signature

- `SVE-Unicorns-Patch-v1.0-SIGNED.asice`: signed **2026-06-26T11:44:02Z**, RFC 3161 timestamp 2026-06-26T11:44:08Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`SVE-Unicorns-Patch-v1.0-SIGNED.asice`](SVE-Unicorns-Patch-v1.0-SIGNED.asice) | 148604 | `e3bff95147a2fab159b60e2b4a45af6f4aa61d2ef392fabc66b148e73c0ceb04` | `174b9d1a2bc078d2a75d625cf6b85e85` | pending |
| [`SVE-Unicorns-Patch-v1.0-SIGNED.asice.ots`](SVE-Unicorns-Patch-v1.0-SIGNED.asice.ots) | 654 | `51a00548f5ee73c20d1e1c6062e45ac2c4741e83ac6d4aecba0437a318825c48` | `bb46bb0d5fd62e139f3532d159f6f1c9` | proof file, pending |
| [`SVE-Unicorns-Patch-v1.0-SIGNED.pdf`](SVE-Unicorns-Patch-v1.0-SIGNED.pdf) | 211001 | `6b796027b757cf17eb76c142b2dcceafed844386aea0e8960f897d6efebae58e` | `fbb7f13295c7cf60a35c1d32c68d579a` | pending |
| [`SVE-Unicorns-Patch-v1.0-SIGNED.pdf.ots`](SVE-Unicorns-Patch-v1.0-SIGNED.pdf.ots) | 584 | `96c8205ef129eea5ff7caf583e98d2438572028e802665f633ef80e2d593a160` | `e8059c5f071601dacf6807feda05bf72` | proof file, pending |
| [`SVE-Unicorns-Patch-v1_0.md`](SVE-Unicorns-Patch-v1_0.md) | 18878 | `5c72a63e60da52388dc83a6b7c76acee78a25bb9ff9789d17010573fcecdf26c` | `d9407ff425e5de47b73b77871e5f38aa` | pending |
| [`SVE-Unicorns-Patch-v1_0.md.ots`](SVE-Unicorns-Patch-v1_0.md.ots) | 654 | `1fe93f222744fe0529acf7bbaacaa7ff871e9c410b187bcb799f967a0bff9617` | `e79354b759a474ed521aa577aaefe28f` | proof file, pending |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- See [B2](../AUDIT_REPORT.md#b2) for the effect of §6.9.15(a).

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
