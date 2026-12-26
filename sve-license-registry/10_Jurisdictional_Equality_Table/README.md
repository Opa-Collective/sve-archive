# Jurisdictional Equality Status Table — snapshot 2026-09-14

**Status on 2026-12-25: non-binding reference.** Effective Date: none stated.

## What it is

Status of 193 UN member states under v6.0 §6.9. All 193 are UNKNOWN on Indicators I and II, and PASSING on the Gate.

Supplements v6.0 §6.9.11. It calls itself "DRAFT / ESTIMATIVE / NON-BINDING".

## Signature

- `Jurisdictional_Equality_Status_Table_2026-09-14.asice`: signed **2026-09-19T10:45:21Z**, RFC 3161 timestamp 2026-09-19T10:45:26Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`Jurisdictional_Equality_Status_Table_2026-09-14.asice`](Jurisdictional_Equality_Status_Table_2026-09-14.asice) | 228468 | `760888e1166cd2d33b4acfac5212d319eaa37208e289bfcd7f4fd6e1b344f67a` | `1e7934efceaafd3f663a37a2853fdc83` | pending |
| [`Jurisdictional_Equality_Status_Table_2026-09-14.asice.ots`](Jurisdictional_Equality_Status_Table_2026-09-14.asice.ots) | 654 | `a4450d9f5b7a77fbdf8bf3213e32918f0cea877ca0ba9ca1bc5d7e0b119620c3` | `85fe0687f85389c54c43f205cc308693` | proof file, pending |
| [`Jurisdictional_Equality_Status_Table_2026-09-14.csv`](Jurisdictional_Equality_Status_Table_2026-09-14.csv) | 77658 | `3356507c748bb9dad3f3b2b2b65a19dddae07381c24de214ad970d0851b61ae5` | `aa21a4fa1ad7861100ba869a4362796b` | pending |
| [`Jurisdictional_Equality_Status_Table_2026-09-14.csv.ots`](Jurisdictional_Equality_Status_Table_2026-09-14.csv.ots) | 689 | `2fa8d67e4adafc362c11997669636ea3d57966d8c560ad85af4604c92024adf7` | `7ff18db5133b60528d708a0808df9e1c` | proof file, pending |
| [`Jurisdictional_Equality_Status_Table_2026-09-14.pdf`](Jurisdictional_Equality_Status_Table_2026-09-14.pdf) | 253245 | `6e01fcb2bf095f48e57340b5e8136e4fe3a45fc48bcd63d301f3f446d128d24a` | `0745cad1145c4535c7c18f97ddf9ac52` | pending |
| [`Jurisdictional_Equality_Status_Table_2026-09-14.pdf.ots`](Jurisdictional_Equality_Status_Table_2026-09-14.pdf.ots) | 759 | `cdc8ebffc87840ba32850eb6d3a1804b3028d557c8f5e44cdf57cd8c949da45a` | `5e5e5725f4b88e2b29c42551b2c15832` | proof file, pending |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- The `.csv` is timestamped but not signed: the `.asice` contains only the PDF.

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
