# Manifesto "Open Knowledge, No Secret Enclosure" — v1.0

**Status on 2026-12-25: non-operative statement.** Effective Date: none stated.

## What it is

A statement of the Author's will and a proposal for copyright reform.

Stands beside the license and does not change it. Supplemented by Addendum I.

## Signature

- `SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.asice`: signed **2026-10-09T17:55:08Z**, RFC 3161 timestamp 2026-10-09T17:55:13Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.asice`](SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.asice) | 69540 | `5813d1bb8260b9684ece2b65528de8ccd9a591d74f0766feb0f57f6bfd79b0dc` | `f336e4213691b68f37ef94c546d8b513` | pending |
| [`SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.asice.ots`](SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.asice.ots) | 654 | `384604c4a0628f07ae2e5898839ddffc85493709f01375158d4ac199cbeec39c` | `6bfc338397d4324c505c0493915c8cdd` | proof file, pending |
| [`SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.pdf`](SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.pdf) | 66195 | `1b9fecd6926d1186da6759ea452e89032802d0e745d184bbee531e79094d227b` | `f8f002d8f64ecb4a1322935b4d3eedc0` | pending |
| [`SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.pdf.ots`](SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.pdf.ots) | 584 | `5d5dcf116d6981d4c55db553fe3f68f98b9946fa2541be279bf839c5e81156e6` | `78623885a27e7e44d914b1383b26aa68` | proof file, pending |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- The signed text has no sentence that says "non-operative". That wording comes from the old README. The text itself separates moral judgment from legal enforceability (§VII, §X).

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
