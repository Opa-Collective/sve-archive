# Manifesto Addendum I: The Open-Door Principle — v1.0

**Status on 2026-12-25: non-operative statement, status disputed.** Effective Date: none stated.

## What it is

States that any influence on a person's mind must be disclosed, consented to and open to audit.

Supplements the Manifesto. Under its §VIII it binds within the SVE terms only "to the extent those terms incorporate this Addendum". v6.0 was signed earlier and does not mention it.

## Signature

- `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice`: signed **2026-12-03T18:29:59Z**, RFC 3161 timestamp 2026-12-03T18:30:06Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice`](SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice) | 94438 | `68e04c77c35a0d4e5596db51805f98932586c228d649436c0e36cb7f71c02fbf` | `3b0ee983705b67edbc8dbeefb4d228c8` | pending |
| [`SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice.ots`](SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice.ots) | 829 | `f6fb3121e0fb94f4b67f60f5a4c43d0ff8f4284f83d922cd4e244c67b137f423` | `ef427dabca83d3a509e150ee1f905f50` | proof file, pending |
| [`SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf`](SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf) | 91147 | `32f57692e41cd58da38ec2ab01df9dcb55b0e57bf78e9a0cca2dbfbfe3b101e3` | `92033f7d70c21170034094c7aa8de8cd` | pending |
| [`SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf.ots`](SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf.ots) | 724 | `b6e03d5da14bc62e188da427d1dd997edba19304005d6085e9942e7195f657e7` | `f788bc1353dc0304ec24652e6d7fa70e` | proof file, pending |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- The sources describe its status differently. See [B3](../AUDIT_REPORT.md#b3).

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
