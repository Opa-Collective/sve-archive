# (God) Father Declaration No. 0 — No. 0

**Status on 2026-12-25: operative since v6.0 took effect.** Effective Date: Not earlier than v6.0 (Status section).

## What it is

The Author personally accepts the office of (God) Father under v6.0 §2.

Companion to v6.0. It does not modify the license.

## Signature

- `God_Father_Declaration_No_0.asice`: signed **2026-09-19T10:45:01Z**, RFC 3161 timestamp 2026-09-19T10:45:12Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`God_Father_Declaration_No_0.asice`](God_Father_Declaration_No_0.asice) | 60212 | `d8c143067f4a9bac9eb2181eb29ee198033b14d6722a57ece21ddc93e9e98eca` | `1bfe2c3d802768f4f89ea997890f29db` | pending |
| [`God_Father_Declaration_No_0.asice.ots`](God_Father_Declaration_No_0.asice.ots) | 724 | `f80d5588b0c851c99f036e251cff798ba0a0bb8a4e795d9d8dc7519d80d4aee5` | `7a2e33ec7319f565118ea659a91de340` | proof file, pending |
| [`God_Father_Declaration_No_0.pdf`](God_Father_Declaration_No_0.pdf) | 61229 | `c576594c0e82bcde39f660c5446890a2289b01935c2ce59532d6c71b481ac4fa` | `be9c136cc0892ed0b52f2d5d86f03895` | pending |
| [`God_Father_Declaration_No_0.pdf.ots`](God_Father_Declaration_No_0.pdf.ots) | 654 | `78a44ac4493d67c53593951c31df079a826134a12818fa49569dd4672ccc7b35` | `9d2ef6744350719684b16467b9fc464c` | proof file, pending |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- The text says "not yet signed" with a target date of 22.12.2026. It was signed on 2026-09-19. See [A5](../AUDIT_REPORT.md#a5).

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
