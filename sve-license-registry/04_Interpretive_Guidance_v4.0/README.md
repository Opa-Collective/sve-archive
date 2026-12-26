# Interpretive Guidance / Auslegungshilfe — v1.0 (EN and DE)

**Status on 2026-12-25: interpretive, written for v4.0.** Effective Date: 2026-04-11 (text).

## What it is

Maps SVE terms to ordinary legal language for courts and counsel. Two separate documents, English and German.

Supplements v4.0. v5.5 and v6.0 refer to a *forthcoming* guidance, so no guidance for v6.0 is in the files.

## Signature

- `SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.asice`: signed **2026-04-11T16:11:01Z**, RFC 3161 timestamp 2026-04-11T16:11:07Z
- `SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.asice`: signed **2026-04-11T16:11:32Z**, RFC 3161 timestamp 2026-04-11T16:11:44Z

Dr. Artiom Kovnatsky signed with an Estonian ID card via DigiDoc4 (one signature per container). Certificate issuer: ESTEID2018 / SK ID Solutions AS (Estonia). The signature value, the signed digests and the timestamp were recomputed and match. The trust chain up to the EU Trusted List: NOT VERIFIED here.

## Files

| File | Size (bytes) | SHA-256 | MD5 | Timestamp (.ots) |
|---|---|---|---|---|
| [`SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.asice`](SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.asice) | 188807 | `a4e430841f10ee713983cfb1f2f5e196af26796a09ceffbbda88f90eeaf38a68` | `2c0e0e97a89e1d853bc0bc3a94fb49b5` | pending |
| [`SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.asice.ots`](SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.asice.ots) | 479 | `562b0f3bda71e9dcf9cf450cc1426626eefa45b147f2ab0f83becbbc77e86767` | `dd08927cf0a3d9c3347b86d5b9f29edf` | proof file, pending |
| [`SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.pdf`](SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.pdf) | 400092 | `a002b3b3236aadb9af4b6293aa92f3862b517225adfe8e49182197dbeaa74613` | `ba20143040a7cb948d990b4c69e0c9b6` | pending |
| [`SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.pdf.ots`](SVE_MetaLicense_v4_0_Auslegungshilfe_DE_Formal_wExecutive_Summary.pdf.ots) | 479 | `5b8482ac70013ec8e3e14ae4179f45c18fdf32e09e96cf6f016743fee5d475c7` | `e6a4802a6d05b749ef9acce672744c39` | proof file, pending |
| [`SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.asice`](SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.asice) | 195350 | `9101353ddaeb258b55c4edda4ccfc711288326e28c51d4695063d7a0a04fae57` | `0192cbfbab626338663cde4ca60aa739` | pending |
| [`SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.asice.ots`](SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.asice.ots) | 479 | `47838990f540a9b115c6b4e8f58e0f84d3309018d4e44c31aad8d9de96d18cb0` | `7209a93e91caae21c1cc6353cb5aea4a` | proof file, pending |
| [`SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.pdf`](SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.pdf) | 410928 | `ea1b61f7ca639aebd5965b5a24dd0e3ea652bd6fdde7ac7e5d9272ee2719bb6c` | `06e2339d29da00da5626de94789ec3fc` | pending |
| [`SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.pdf.ots`](SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_Formal_wExecutive_Summary.pdf.ots) | 479 | `00ec39195873e1b995c51d41e423816e6b10e96fe1a3271c7e03f52da14bf25f` | `cc732a934c7fa9bb772a8da0799963f0` | proof file, pending |
| [`source/SVE_MetaLicense_v4_0_Auslegungshilfe_DE_v5.0.md`](source/SVE_MetaLicense_v4_0_Auslegungshilfe_DE_v5.0.md) | 42636 | `98eb01ee3cdd6a9b1b2fcd081304c5a8595b696e89dd6fab7de298b7af1afe7e` | `220f3b64ea7518f0905e3449730406b3` | — |
| [`source/SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_v5.0.md`](source/SVE_MetaLicense_v4_0_Interpretive_Guidance_EN_v5.0.md) | 40511 | `5ebfa265d9270248353f14be9fc1c1a95ad366b9d2fd340acbeef3bc2fe7162f` | `1091d24da2d85a969f88f626133c9f2d` | — |

"Pending" means the proof was submitted to the calendars, but the Bitcoin block is not yet recorded in the file.

## Open items

- The signed texts still call themselves drafts: `FINAL DRAFT` (EN) and `ENTWURF` (DE). See [B4](../AUDIT_REPORT.md#b4).
- The source files are named `v5.0`, but the documents identify themselves as v1.0.

## Verify

```bash
sha256sum *.pdf *.asice                      # compare with the table above
for f in *.asice; do unzip -p "$f" '*.pdf' | sha256sum; done   # equals the .pdf hash
ots verify <file>.ots                        # needs the OpenTimestamps client
```

Open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/) to validate the signature. The cryptographic check is authoritative, not this table.
