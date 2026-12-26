# S.V.E. Meta-License — v4.0

**Status on 2026-12-25: superseded, partly incorporated.** Effective Date: Upon signature, target 2026-04-01 (text).

## What it is

The framework license: Fruits Test (§0), Core Principles (§2), governance and amendment rules.

Extends v1.3. Replaced as the operative license by v5.0, v5.5 and v6.0, but v6.0 still relies on its Core Principles (v6.0 §6.7, §14).

## Signature

- `_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.asice`: signed **2026-04-01T13:53:31Z**, RFC 3161 timestamp 2026-04-01T13:53:36Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.asice`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.asice) | 289857 | `f140e5f3349d4f257a0ce9f809e7916b369255d30d3fe3e96f4fc86027d50a3b` | `90932fae73e34af076bef310573a5599` | pending |
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.asice.ots`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.asice.ots) | 549 | `42a2fca7e20f427f627f9c26857efa6d531bb04941cde5fa4b091112008bcf13` | `084a99cc17e88e093b65531d3b038040` | proof file, pending |
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.pdf`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.pdf) | 492516 | `96cc3a15a4075b66c216c59f95d73c40ae519e2c5ec0dd02d8ec362ff6401fce` | `e82d70d2832c336f734151e03e9866cb` | pending |
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.pdf.ots`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_SIGNED.pdf.ots) | 584 | `daac88b7ea292005f102869e357c80ffd11fcf7a52b39cfd106e6a56620c3ba3` | `2db895c64de6cd049bb8f5efaec88ca7` | proof file, pending |
| [`source/SIGN.md`](source/SIGN.md) | 19832 | `afb8e704297ca6493eec64cf7a7ec30e65624b7be8c74becd2e80710bd462e88` | `bee5eaea3265b1c53b7ab106e7ecb08e` | — |
| [`source/Screenshot 2026-03-19 at 20.17.47.png`](source/Screenshot%202026-03-19%20at%2020.17.47.png) | 1690841 | `8a07e570f71d53d69711891389f413be0347524c451c00321cb449cd90071d98` | `eaa1d110420a32bb1455d511ca743c0c` | — |
| [`source/cases/SVE-Case-01-Pharma-Trial-Suppression-v1.0.md`](source/cases/SVE-Case-01-Pharma-Trial-Suppression-v1.0.md) | 4838 | `2560f6ceac1f375f86ed72e493598bf88dcbd30bb1a6b601589493962c1ef580` | `52b14293011d7431dff944cde5167fbf` | — |
| [`source/cases/SVE-Case-02-Academic-Non-Reproducibility-v1.0.md`](source/cases/SVE-Case-02-Academic-Non-Reproducibility-v1.0.md) | 5859 | `3bcf71beb0c3efa2ebcffef73267c8f2f701f79a67594f69a3f42233cab6ea18` | `48e456b5ffe49408fc8830afaf358c08` | — |
| [`source/cases/SVE-Case-03-Surveillance-Manipulation-v1.0.md`](source/cases/SVE-Case-03-Surveillance-Manipulation-v1.0.md) | 6690 | `28288427bcf9c7ca01487f5f728f1b226e5a54b81a286f22637d94851a7f190d` | `3d553b049762623374b6ac7100c29a5f` | — |
| [`source/cases/SVE-Case-04-Environmental-Data-Fraud-v1.0.md`](source/cases/SVE-Case-04-Environmental-Data-Fraud-v1.0.md) | 6493 | `27707d0c9a1c074a50b8baf00ff0319ec1209cbcfa31fc3a058032145430d833` | `5327a67b8b26a10e4dd032c396d7798e` | — |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- `source/SIGN.md` is the source of the signed PDF. The four files in `source/cases/` were found only inside an old zip and are not signed.

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
