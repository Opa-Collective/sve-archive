# Audit report

Audit date: 2026-12-25. Input: 273 files in three folders (`License/`, `SVE-Unicorns-Patch-v1.0/`, `SVE_Meta-License/`), 85,981,011 bytes, 169 distinct contents. Codeberg, Zenodo, X and archive.org were not reachable, so this report covers only the uploaded files.

## Result

| Check | Result |
|---|---|
| Signature containers (`.asice`) | 14 distinct, all intact |
| Signed PDF inside equals the standalone PDF | 14 of 14 in this registry. One altered copy exists in the old tree ([A1](#a1)) |
| Signature value, signed digests, RFC 3161 timestamp | 14 of 14 match when recomputed |
| Certificate at signing time (embedded OCSP response) | `good` in 14 of 14. The signature on the OCSP response itself was not checked |
| Signer certificate | Issued by ESTEID2018 / SK ID Solutions AS. It declares itself qualified (eIDAS) |
| Trust chain up to the EU Trusted List | NOT VERIFIED. Open each `.asice` in DigiDoc4 |
| `.ots` proofs | 34 distinct. All commit to a known file. None is anchored in Bitcoin ([A3](#a3)) |
| Hashes quoted in old READMEs and manifests | 619 entries checked. Apart from the exceptions in [A1](#a1) and [A6](#a6), all match a file or an older snapshot of it |
| Source text (`.md`) against signed PDF | v5.0, v5.5 and v6.0: same text. v4.0, Appendices, Unicorns Patch and Guidance: compared by software, differences seen are table layout and line order; not proofread word by word |

## A. Findings

<a id="a1"></a>
### A1. A published copy of the signed v1.3 PDF was altered after signing

In `SVE_Meta-License/…/SVE_Meta-License_PRE_v5/`, three files differ from their originals in `SVE-Unicorns-Patch-v1.0/`:

| File | Original SHA-256 | Altered SHA-256 |
|---|---|---|
| `_SVE-Systemic-Verification-Engineering_License_SIGNED.pdf` | `4b65cd55…2e60e` (1,509,194 bytes) | `8ac2ccc4…6c6fa` (1,509,226 bytes) |
| `src/SIGN.md` | `afb8e704…62e88` (19,832 bytes) | `bc85ce03…` (19,834 bytes) |
| `src/pdfs/…SVE_Public_License.md….pdf` | `a0aa4aa8…11e8e` (352,124 bytes) | `1bf659b4…90b61` (352,156 bytes) |

`github.com` links were replaced by `codeberg.org` links, also inside the PDFs. The visible text of the PDFs is unchanged. Even so, the altered v1.3 PDF no longer matches the signature, its `.ots` proof, or the hash in the README next to it. The likely cause is a repository-wide search and replace.

The original is safe: it is in the `.asice` and in this registry. **To do:** replace the altered copy on Codeberg, or remove it.

<a id="a2"></a>
### A2. Old files give the wrong operative version

v6.0 §0.1 set the Effective Date at 22 December 2026, 21:22 CET, and that time has passed. These files still name v5.5 as operative:

- `SVE_Meta-License_v6_0/README.md`, `SVE_Meta-License_v5_5/README.md` and the README of the Public-Comment Supplement
- `LICENSE` in the Public-Comment Supplement and in the Addendum I folder
- `SVE_Meta-License_v6_0/MANIFEST_RAW.md` (comment)
- the Addendum I `README.md` ("operative until v6.0 takes effect", correct when written)
- `License/README.md`, which also calls v5.5 "pending signature", although it was signed on 2026-09-14

**To do:** update the README and `LICENSE` that visitors to the repository see first.

<a id="a3"></a>
### A3. No timestamp is anchored in Bitcoin

All 34 proofs contain only pending calendar entries (alice, bob, finney), including those from October 2025. The old READMEs describe most of them as "Bitcoin anchor". In this state the proofs depend on the calendar servers staying online.

By the Author's decision, the original `.ots` files are kept unchanged.

<a id="a4"></a>
### A4. Copies that are not the signed text

- `07_License_v5.5/source/LICENSE`: the old README calls it a content copy. §0.1, one sentence in §14 and the ending differ from the signed v5.5. The file itself says that the signed instrument controls.
- `unsigned/earlier_drafts/SVE_Public_Meta_License_v4.0.md`: an earlier draft. It lacks the quorum rule, the corrections clause and other passages of the signed v4.0.
- `unsigned/earlier_drafts/SVE_MetaLicense_v4_0_*`: guidance drafts with an empty signature block. Two of the PDFs have the same names as the signed ones but different contents.

<a id="a5"></a>
### A5. Dates in the text and in the signature differ

| Document | Date in the text | Signing time (UTC) |
|---|---|---|
| v5.0 | 02.07.2026 | 2026-08-02 12:56:04 |
| v5.5 | 13.09.2026 (repeated in the predecessor table of v6.0) | 2026-09-14 07:09:05 |
| (God) Father Declaration No. 0 | "not yet signed", target 22.12.2026 | 2026-09-19 10:45:01 |

The v5.0 date may be a swap of day and month. The signed files must not be changed. This registry uses the signing time.

<a id="a6"></a>
### A6. Smaller record errors

- The old READMEs say that the `.ots` files for the Interpretive Guidance are missing. They exist for all four files (EN and DE, `.pdf` and `.asice`) and match.
- `MANIFEST_RAW.md.ots` and `hashsum.md.ots` belong to older versions of those files, which existed only inside a zip. They were recovered into `tools/manifests/v4.0/`.
- The old v6.0 README cites "Checkpoint 7" in `SHA256SUMS.txt`. The only uploaded `SHA256SUMS.txt` has four entries, all for v1.3.
- `hashsum.md` contains the hash of empty input (`e3b0c442…`) where a combined hash was intended, a hash of its own earlier version, and entries for `.DS_Store`.
- MD5 values for v5.5 were missing. They are now in its [README](07_License_v5.5/README.md).
- The old README calls the Jurisdictional Table CSV "signed". The container holds only the PDF.
- 66 relative links in the old Markdown files point to nothing. The Appendices `.asice.ots` link lacks the leading underscore in every README that has it.

<a id="a7"></a>
### A7. Structure

- 104 of the 273 files are redundant copies. The folder for v1.3–v4.0 was stored twice, once nested four levels deep.
- Two folder names contain a colon (`License:SVE_…`). A Git checkout on Windows fails on them.

## B. Decisions of the Author

On 2026-12-25 the Author decided: **only a natural person can be a licensee**, and the points below stay as they are.

<a id="b0"></a>
### B0. Only a natural person can be a licensee

The signed v6.0 says the same: §2.1 excludes legal entities as rightsholders, and §2.7 makes the rule non-severable. Two points to know when reading other texts:

- §2.2 is not a license for entities. It lets an entity operate a product only through a named natural person who accepts the license and is personally liable. §6.9.15(a) suspends that route while no jurisdiction is TRUE.
- `01_License_v1.3/source/Standard_Commercial_License_Agreement.md`, an unsigned v1.3 template, names a company as licensee. It does not fit v6.0. The file is unchanged and marked in the README of its folder.

<a id="b1"></a>
### B1. The "Oral Addendum" in `License/README.md`

An unsigned passage dated 18.12.2026 adds a ground for automatic revocation. It is not in the signed v6.0. It is not a withdrawal or replacement of v6.0 under §0.1.

<a id="b2"></a>
### B2. Effect of v6.0 §6.9.15(a) since 22 December 2026

While no jurisdiction is TRUE, the clause bars every legal entity from building, hosting or offering a Corpus-based product or service. The Jurisdictional Table lists 193 of 193 states as UNKNOWN. `License/README.md` still describes commercial use by corporations, and the Unicorns Patch is affected as well (§11). The legal effect was not assessed here.

<a id="b3"></a>
### B3. Status of Manifesto Addendum I

- The signed text gives no Effective Date. Its §VIII makes it binding only where the SVE terms incorporate it.
- The old README calls it non-operative.
- According to the audit request, a post on X and the Zenodo record say that it takes effect with v6.0 and already applies as the Author's will. NOT VERIFIED: neither text is in the files.

<a id="b4"></a>
### B4. Interpretive Guidance

Both signed guidance documents still carry a draft label, and both explain v4.0. v6.0 announces a forthcoming guidance.

<a id="b5"></a>
### B5. Personal data

- The Gmail PDF in `License/` shows the full Bcc list of the notice of 2 November 2026 and a mailbox URL. In this registry it is only in `archive/`.
- (God) Father Declaration No. 0 contains a phone number and a postal address as contact details. It is signed and cannot be edited.
- Every `.asice` contains the signer's personal code inside the certificate. That is normal for this format and cannot be removed without breaking the signature. The new READMEs do not repeat it.

## C. Keeping old links alive

Posts and records point to paths under `License/`. Keep the old folders where they are and publish this registry next to them. `archive/` adds about 86 MB to the repository.

## D. Not in the new structure

19 old files are only in `archive/`: old READMEs, three old zips (stored twice), two outdated `LICENSE` copies, the three altered files and the Gmail PDF. The reason for each is in [MIGRATION_MAP.csv](MIGRATION_MAP.csv).
