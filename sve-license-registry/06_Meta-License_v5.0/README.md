# SVE Meta-License — v5.0

**Status on 2026-12-25: superseded.** Effective Date: Upon signature (§6).

## What it is

A short envelope over v4.0 that adds full SVE coverage, two residual fallbacks and an anti-patent clause.

Extends v4.0. Replaced by v5.5.

## Signature

- `SVE_Meta-License_v5_0.asice`: signed **2026-08-02T12:56:04Z**, RFC 3161 timestamp 2026-08-02T12:56:10Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`SVE_Meta-License_v5_0.asice`](SVE_Meta-License_v5_0.asice) | 169134 | `3554d3b99aefa01e3ecda07f47b03751a8c1f4d5c3877e0c807abdb1f6a4c676` | `073b12f7de40f565ed0e7afc4fb56dfd` | pending |
| [`SVE_Meta-License_v5_0.asice.ots`](SVE_Meta-License_v5_0.asice.ots) | 689 | `a98f3de2df9294428320574ed7187a3f7cfff2fecf0c158154a49dfa1ed4380b` | `a858581f4fdd2fe762e786a9c1674632` | proof file, pending |
| [`SVE_Meta-License_v5_0.pdf`](SVE_Meta-License_v5_0.pdf) | 175995 | `bc9c51e0e715fe140f85f9f0ca7a7e12613dc8871775613ef8753dd166d2cd92` | `62a5472d80a48640c9d269df0cb1206e` | pending |
| [`SVE_Meta-License_v5_0.pdf.ots`](SVE_Meta-License_v5_0.pdf.ots) | 619 | `116914577a9d75aeeaebab6f98e0fa31a5437916e526eee30806ce8fb241bc8e` | `cf3841ecc75dd8470a968c34eb312190` | proof file, pending |
| [`source/License`](source/License) | 2846 | `c317fed68188570c12d1cb00d53bb1b24aee27ca4b6e51123bf1e1a345e662c3` | `22ca89cd8688596cbc94f87fe85fa974` | — |
| [`source/SVE_Meta-License_v5_0.md`](source/SVE_Meta-License_v5_0.md) | 3425 | `d74c2a6063a180d3bf9e11d9f096ce73a6e9ba617bae235ae4e3e0b2a3744738` | `c7a21cb6cd7b4fa1a64dca9fc4600821` | — |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- The text says 02.07.2026. The signature says 2026-08-02. See [A5](../AUDIT_REPORT.md#a5).

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
