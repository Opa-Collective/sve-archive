# SVE Meta-License — v5.5

**Status on 2026-12-25: superseded since 2026-12-22 21:22 CET.** Effective Date: Upon issue (§0.1).

## What it is

Consolidated anti-enclosure edition. It governed until v6.0 took effect.

Replaced v5.0. Replaced by v6.0 (v6.0 §0.1).

## Signature

- `License_v5_5.asice`: signed **2026-09-14T07:09:05Z**, RFC 3161 timestamp 2026-09-14T07:09:13Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`License_v5_5.asice`](License_v5_5.asice) | 136026 | `815e5b820b1b36ad3a775c01127d73bf75f2add7b43271ace3dafa5764e11c4a` | `9db9a8a3b35f463f1c4b9bfcc6b87e25` | pending |
| [`License_v5_5.asice.ots`](License_v5_5.asice.ots) | 829 | `f4b7034b343b3d20725f6111ae2f67d24a1ed68e796ee6e2edc6e1a362bca395` | `c0b2260be9bfe388e81f6074767b2936` | proof file, pending |
| [`License_v5_5.pdf`](License_v5_5.pdf) | 142933 | `c95d6d7d264e4cdf13e0254240accda955e258527d643d601b0c4f1bde63eb17` | `1b8699419fe426634441f362f53cece0` | pending |
| [`License_v5_5.pdf.ots`](License_v5_5.pdf.ots) | 724 | `663ff69e26be0244ed4d60dc221f7e90ec1df72bf0d3ac80dda52d51be0e4b98` | `c761001be100996aa2ca08da9ce8b4b2` | proof file, pending |
| [`source/LICENSE`](source/LICENSE) | 43335 | `7afb120cd55f734bcc89b9d7cf2cc5b94aad6fbd8ac58992c6696cc44d842178` | `f2c4893479bddc5a5c85013ea3af41f5` | — |
| [`source/License_v5_5.md`](source/License_v5_5.md) | 41474 | `a1b6dbc10ddfdd400af2c36a0371943090a303698e4b857e3f65f67fd07d31da` | `6e859fe8fa336e499509081b68545c81` | — |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- The text says 13.09.2026. The signature says 2026-09-14. See [A5](../AUDIT_REPORT.md#a5).
- `source/LICENSE` is not the signed text: §0.1, §14 and the ending differ. See [A4](../AUDIT_REPORT.md#a4).

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
