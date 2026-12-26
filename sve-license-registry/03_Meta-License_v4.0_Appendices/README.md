# Meta-License v4.0 Appendices A–G — v2.0 (appendices)

**Status on 2026-12-25: in use through v6.0.** Effective Date: 2026-04-01 (text).

## What it is

Declaration of Interim Custody v2.0 and Appendices A–G, including commercial tiers (B) and betrayal and restoration (F).

Supplements v4.0. v6.0 refers to it directly: Declaration v2.0 (§0.1), Appendix B (§10), Appendix F (§2, §8.4).

## Signature

- `_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.asice`: signed **2026-04-01T13:53:49Z**, RFC 3161 timestamp 2026-04-01T13:53:55Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.asice`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.asice) | 580625 | `04c475495e98613a22cb8ab944802f61bb9729053dd793b8f3536da5f3e4c68a` | `ecb8fe8ebee989fe60549851395fd787` | pending |
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.asice.ots`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.asice.ots) | 759 | `80ae986d0799aaeda2db121292add8c4174b67f280db6caa26a2385d37dd0fe7` | `bdfd3244d444bd45628184cd68eabc40` | proof file, pending |
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.pdf`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.pdf) | 1067222 | `63c4c284932bb1ad4d3c1346a084deb0d6a7fbffeb859f0b98fdf100a893fff1` | `19ecd6637cc9276085dd71456195513f` | pending |
| [`_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.pdf.ots`](_SVE-Systemic-Verification-Engineering_Meta_License_v4.0_Appendices_SIGNED.pdf.ots) | 759 | `fa22337a165d17e8c15413afe5ecd898c3253c531e695321f951ae97594cc05f` | `0dea59df2cb9cb209f4d3bf74c784492` | proof file, pending |
| [`source/SIGN_APPENDICES.md`](source/SIGN_APPENDICES.md) | 62476 | `a8a991e6287dc934e5ce827be02199c60c374b564e5b8e37362efb3a325bdbd3` | `a5e2d083b745a86ee9916572fe2e0806` | — |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- Declaration of Interim Custody v2.0 has no separate file. It is the first document in this PDF.

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
