# Anti-Enclosure Interpretive Declaration No. 1 — No. 1

**Status on 2026-12-25: operative since v6.0 took effect.** Effective Date: Together with v6.0 (§9.5).

## What it is

Explains how the anti-enclosure rules of v6.0 are to be read.

Supplements v6.0 and is subordinate to it. In a conflict, v6.0 governs (§9.3).

## Signature

- `SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.asice`: signed **2026-10-09T17:53:50Z**, RFC 3161 timestamp 2026-10-09T17:54:44Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.asice`](SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.asice) | 76061 | `5cf81f3052825906d74d6f95996a749cda415d1f2d074e29e585788b76bf04bc` | `0179a9d79c7cb173a57a60f0700e772a` | pending |
| [`SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.asice.ots`](SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.asice.ots) | 759 | `3dce65ebfc23dc259cb1486b13efa1b8c7eb4c3ee43c2107b10333c57e0163fb` | `e712bb9a16e1a9a052854819800eef82` | proof file, pending |
| [`SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.pdf`](SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.pdf) | 72567 | `8ddb007538345376bed56fc49831315c9f42328d9ea8437a3a7daa8b0e6460e2` | `c9469711121af199fabf59804958064d` | pending |
| [`SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.pdf.ots`](SVE_Anti-Enclosure_Interpretive_Declaration_No_1_Public-Comment_Supplement_to_the_Signed_v6.0.pdf.ots) | 689 | `8f2e8b76bcc689d5673f59505fd3b4fa86a77102771b71cdeb4b17c26bb5f7bf` | `001c4b76f0716cd262875a754958a554` | proof file, pending |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- §10 lists proposals for a future version. They do not amend v6.0.

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
