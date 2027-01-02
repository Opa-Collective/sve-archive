# S.V.E. — Systemic Verification Engineering
## Complete Research Archive 2025–2026: 68 works, 175 versions, papers + code + data

**Author:** Artiom Kovnatsky · ORCID [0009-0002-1230-1639](https://orcid.org/0009-0002-1230-1639)  · [OpenAlex](https://openalex.org/authors/A5038602183) · Independent Researcher  
**Archive edition:** 1.0 · 2026-12-21 · source: Zenodo backup of **26 November 2026**

**🌐 [sve-t.com](https://sve-t.com/)** · **💬 [Ask the archive (NotebookLM)](https://notebook.google.com/notebook/d918f78f-dbed-48d4-aa72-5ff717127a44)** · **⚖️ [License v6.0](https://codeberg.org/skovnats/sve-archive/src/branch/master/sve-license-registry)**  
💻 Code: sve-t on [Gitea](https://gitea.com/skovnats/sve-t) and [Hugging Face](https://huggingface.co/skovnats/sve-t) · 💬 Questions to the author: chat on [sve-t.com](https://sve-t.com/)

> **Why this archive exists.** All works below were published on Zenodo (community `zenodo.org/communities/sve`) between **31 Dec 2025 and 27 Nov 2026**. On **19 Dec 2026** the author's Zenodo account was suspended and nearly all records became inaccessible. An appeal has been filed with Zenodo support; the correspondence will be published openly at: [zenodo-case](https://codeberg.org/skovnats/SVE-Systemic-Verification-Engineering/src/branch/master/Community/zenodo/zenodo-case).
> This archive republishes these 68 works as **one publication**, from the backup of 26 Nov 2026, with every **original DOI**, date and description preserved. Three records published after the backup are not included, and five works (C08, E03, E05, L03, L04) have descriptions only. Details: [NOTICE_ZENODO.md](NOTICE_ZENODO.md).

> **Status of the programme.** The theoretical phase is complete. No further theoretical preprints are planned; the focus is now **practice and implementation**. See [AUTHOR_STATEMENT.md](AUTHOR_STATEMENT.md).

### Read the archive from an AI app

A public MCP server lets Claude and other AI apps search and read the works, their code and the license registry, and open the original PDF page. Read-only, no sign-in, queries and IP addresses are not logged:

    https://mcp.sve-t.com/mcp

- **Claude (web, desktop):** [Customize → Connectors](https://claude.ai/customize/connectors) → Add → Add custom connector, paste the address. If asked about
  authentication, choose "No sign-in".
- **Claude Code:** `claude mcp add --transport http sve https://mcp.sve-t.com/mcp`
- **Other apps:** add a remote server, transport "Streamable HTTP", no authentication.

Tools and examples: [MCP server page](https://github.com/Opa-Collective/sve-t/tree/master/mcp).

### At a glance

| | |
|---|---|
| Works (concepts) | **68**, in 10 thematic tracks |
| Published versions | **175**, each with its original Zenodo DOI |
| Period | 2025-12-31 → 2026-11-27 |
| Files | 825: 249 PDFs, 42 LaTeX sources, 58 code/data packages, Python and Rust code, figures, prompts |
| Zenodo usage (2026-12-18) | 67 public records · **8,446 views · 9,365 downloads** |
| Most downloaded | CogOS (1,472) · Ultimate Trolley Problem (1,204) · ADAM-PentaD (715) · Architecture Register (335) · CGS Method (275 / 491 views) |

### Zenodo statistics (final snapshot before removal, 18 Dec 2026)

| Publications | Views | Unique views | Downloads | Unique downloads |
|---:|---:|---:|---:|---:|
| 67 | 8,446 | 7,312 | 9,365 | 8,573 |

![Cumulative Zenodo views and downloads, June to December 2026](./kpi_trend.png)

<details>
<summary>Top-10 papers by downloads; views vs downloads</summary>

![Top-10 papers by downloads, and views vs downloads per paper](./dashboard.png)

</details>

Raw data: [`zenodo-stats-18-12-2026.zip`](./zenodo-stats-18-12-2026.zip)

### Eleven tracks

| Track | Theme | Start here |
|---|---|---|
| **A** | SVE Core: verification protocols, institutions, governance (S.V.E. 0–XII, Ω) | A14 S.V.E. Ω |
| **B** | AI alignment, LLM auditing, Cognitive Operating Systems (CogOS) | B01 CogOS · B03 CGS Method |
| **C** | Ethics, ontology and open systems (Utilitarismus 404, FSIM) | C07 Sealed Room · C02 FSIM |
| **D** | Graph geometry, systemic risk, antifragility, measured, with Python code | D05 Systemic Geometry |
| **E** | ANT / CANTGBoost: executable knowledge, CPU-first learning | E07 Executable Intelligence · E09 Atlas |
| **F** | Phase Algebra and certified numerics, with a Rust toolkit | F05 Phase Algebra V · F06 sve toolkit |
| **G** | Rotation-native hardware (ADAM-TPU) | G01 ADAM-PentaD |
| **H** | Theology, meaning and the Logos | H02 High Priests' Axiom 2.2 |
| **I** | Education, science policy, applied system design | I01 Academy v5 |
| **L** | Licensing, master roadmap, repository releases | L02 Register & Roadmap · L01 Meta-License |
| **N** | Research notes, feedback and open questions: attention, will, ignorance, joy and the Logos (Dec 2026, not on Zenodo) | N01 Feedback & Open Questions |

**Find by need** ("I need X → read these → code is here"): see the table at the top of [CATALOG.md](CATALOG.md).

### How the archive is organised

```
README.md                 this page
CATALOG.md / .csv         all 68 works: summary, original DOIs, dates, versions, usage, keywords, code
AUTHOR_STATEMENT.md       end of the theoretical phase; what comes next
NOTICE_ZENODO.md          suspension, backup, appeal, how to cite and verify
UPLOAD_METADATA.md        ready-to-paste metadata for repositories (OSF, Figshare, Internet Archive, Git)
RELATED_IDENTIFIERS.csv   the 68 original concept DOIs (relation: HasPart)
CITATION.cff, LICENSE.md
FILE_INDEX.csv            every file: new path ↔ original filename, Zenodo record, version, MD5, SHA-256
SHA256SUMS.txt            checksums of this whole archive
works/<track>/<code>_<title>/
    <code>_<title>_<version>.pdf   main paper (renamed)
    supplementary/                 other files of the latest version (PDFs prefixed with the code)
    earlier-versions/              files of earlier versions that differ from the latest
    zenodo-original/               original Zenodo description + full metadata of every version, unchanged
    README.md                      summary, DOIs, versions, usage, original description
sve-license-registry/     SVE Meta-License: all license information in one place
prior-art/                Zenodo prior-art manifest (original files and dates) as a zip
```

Every file can be traced to its Zenodo origin: `FILE_INDEX.csv` gives the original filename and record ID, and the MD5 matches the checksum Zenodo itself reported (see `prior-art/`).

### How to cite

Cite **this archive** and name the work. Add its original DOI (listed in each work's README and in CATALOG) as an identifier, marked "ex-Zenodo", because most of those DOIs do not open while the Zenodo account is suspended:

> Kovnatsky, A. (2026). *S.V.E. — Systemic Verification Engineering: Complete Research Archive 2025–2026* (Edition 1.0) [Data set]. https://doi.org/10.17605/OSF.IO/9U7S2

### License

From **22 Dec 2026, 21:22 CET** the **SVE Meta-License v6.0** (with all addenda) applies to the whole corpus; until then v5.5. Rights already granted under earlier licenses (including CC-BY 4.0) are unaffected.

**In short** (the signed text decides, this summary has no legal force):

- **Share-alike.** Use, change, share and sell without asking (§3). Whatever you build on it and pass on stays under the same license (§4.1).
- **Open.** The whole work stays open, not just a part of it (§4.2, §5). This includes AI models trained on it (§4.5).
- **Reproducible, negative results included.** Publish your research method and all results, also the failed ones (§9.2). Do not withhold what others need to reproduce a claimed result (§9.3).
- **Good fruits.** The results must do good (§8.1, §8.2). On suspicion anyone may start an audit, but whoever starts it passes through the same audit first or at the same time, never after (§8.3).
- **Money.** Commercial use needs no permission. **The Author's position: nobody owes him anything.** A percentage of proven benefit (gains, savings and the like) is only an option he proposes, for those who want it, and the parties agree on it freely. The license and ethics rules apply either way. *Note on the signed text:* §10 still words the share as an obligation, on the tiers of Appendix B (11 to 44 % of verified value). A clarification is in preparation.
- **Taxes today.** No country has passed the equality test yet: all 193 are UNKNOWN (§6.9.11). So a sale under the license may carry a price only if it creates no tax for such a country. Otherwise the product is given free of charge, or that paid feature is offered to nobody there (§6.9.14(c), §6.9.15(c)). No revenue share, royalty or profit may be sent there either (§6.9.6). The license limits the sale, not the country's tax law: ordinary wages are allowed (§6.9.6), and a person's own income tax is untouched (§6.9.15(c)).
- **If a country restricts access.** People keep free personal access everywhere, whatever their country does (§6.9.1, §6.9.18). Governments and companies have no rights by default (§6.9.19). Whoever cannot lawfully serve everyone must withdraw the product for everyone (§6.3). Where the access rule cannot be enforced at all, the license is void in that country as a last resort, and no fallback license replaces it (§6.7, §14).
- **Who and for whom.** Only a natural person can be a licensee (§2.1). Companies may not operate products on it for now (§6.9.15). What you offer must be open to everyone on the same terms (§6.2). Autonomous weapons, mass surveillance, large-scale manipulation and exploitation of minors are never allowed (§6.1).

Public copies: [License v6.0](https://archive.org/details/sve-meta-license-v-6-0) and its [Public Comment Supplement](https://archive.org/details/sve-meta-license-v-6-0-public-comment-supplement) on the Internet Archive. Earlier versions: [v5.5](https://archive.org/details/sve-meta-license-v-5-5) · [v5.0](https://archive.org/details/sve-meta-license-v-5-0) · [v4.0](https://archive.org/details/sve-v4.0) · [v1.3](https://archive.org/details/sve_public_license_v1.3). Also: [Unicorns Patch](https://archive.org/details/archive-SVE-Unicorns-Patch-v1.0) · [Manifesto Addendum I](https://archive.org/details/sve-manifesto-addendum-i-open-door-principle).

See [LICENSE.md](LICENSE.md) and the [license registry](https://codeberg.org/skovnats/sve-archive/src/branch/master/sve-license-registry).

### Note on method

Many works are marked `[wAI ~ wErrors]`: written with AI assistance and openly expected to contain errors. Claims are stated with falsifiers; corrections and refutations are invited.

## Links & Mirrors

**S.V.E. — Systemic Verification Engineering: Complete Research Archive 2025–2026**  
68 works, papers, code & data; restored from Zenodo backup of 26 Nov 2026.

### DOI

[![DOI OSF](https://img.shields.io/badge/DOI_(OSF)-10.17605%2FOSF.IO%2F9U7S2-blue?style=flat-square)](https://doi.org/10.17605/OSF.IO/9U7S2)
[![DOI Hugging Face](https://img.shields.io/badge/DOI_(Hugging_Face)-10.57967%2Fhf%2F12658-FFD21E?style=flat-square)](https://doi.org/10.57967/hf/12658)

<sub>Ex-Zenodo (account suspended 19 Dec 2026, may not open): 10.5281/zenodo.25495780 · community `zenodo.org/communities/sve`</sub>

### Git repositories

[![Codeberg](https://img.shields.io/badge/Codeberg-sve--archive-2185D0?style=flat-square&logo=codeberg&logoColor=white)](https://codeberg.org/skovnats/sve-archive)
[![GitLab](https://img.shields.io/badge/GitLab-sve--archive-FC6D26?style=flat-square&logo=gitlab&logoColor=white)](https://gitlab.com/opa-collective/sve-archive)
[![GitFlic](https://img.shields.io/badge/GitFlic-sve--archive-blue?style=flat-square)](https://gitflic.ru/project/skovnats/sve-archive)
[![SourceForge](https://img.shields.io/badge/SourceForge-sve--archive-darkblue?style=flat-square&logo=sourceforge&logoColor=white)](https://sourceforge.net/p/sve-archive/code/)
[![Gitea](https://img.shields.io/badge/Gitea-sve--archive-609926?style=flat-square&logo=gitea&logoColor=white)](https://gitea.com/skovnats/sve-archive)
[![GitHub](https://img.shields.io/badge/GitHub-sve--archive-24292e?style=flat-square&logo=github&logoColor=white)](https://github.com/skovnats/sve-archive)
[![GitHub Opa-Org](https://img.shields.io/badge/GitHub_Org-sve--archive-24292e?style=flat-square&logo=github&logoColor=white)](https://github.com/Opa-Collective/sve-archive)

### Data & cloud mirrors

[![Internet Archive](https://img.shields.io/badge/Internet_Archive-sve--archive-222222?style=flat-square&logo=internetarchive&logoColor=white)](https://archive.org/details/sve-research-archive-2025-2026_202612)
[![Hugging Face](https://img.shields.io/badge/Hugging_Face-sve--archive-FFD21E?style=flat-square&logo=huggingface&logoColor=white)](https://huggingface.co/datasets/skovnats/sve-archive)
[![Mega](https://img.shields.io/badge/Mega-sve--archive-D9272E?style=flat-square&logo=mega&logoColor=white)](https://mega.nz/folder/w9ZEmKSD#hewvRkjIH3mfF1_efyqgUw)
[![Proton Drive](https://img.shields.io/badge/Proton_Drive-sve--archive-8B8FFF?style=flat-square&logo=proton&logoColor=white)](https://drive.proton.me/urls/HYVY56MB6G#fKEz9CEps3tR)
[![Google Drive 1](https://img.shields.io/badge/Google_Drive-Mirror_1-4285F4?style=flat-square&logo=googledrive&logoColor=white)](https://drive.google.com/drive/folders/1Kf7Wu1NSSY--TkCOX7TVYiP40SCUw9xP?usp=sharing)
[![Google Drive 2](https://img.shields.io/badge/Google_Drive-Mirror_2-4285F4?style=flat-square&logo=googledrive&logoColor=white)](https://drive.google.com/drive/folders/1KUqQj8IHfkOQivNOKM8eL6ACAWCPjT3n?usp=sharing)

### IPFS

[![IPFS](https://img.shields.io/badge/IPFS-Public_Gateway-65C2CB?style=flat-square&logo=ipfs&logoColor=white)](https://ipfs.io/ipfs/bafybeigdwezjj3rhyqjhia2x4e4ag7lemgwas4re2ro7lrwfgrtntc7xri/)
[![Pinata](https://img.shields.io/badge/IPFS-Pinata-6D57FF?style=flat-square&logo=ipfs&logoColor=white)](https://crimson-advanced-rook-443.mypinata.cloud/ipfs/bafybeigdwezjj3rhyqjhia2x4e4ag7lemgwas4re2ro7lrwfgrtntc7xri/)

Root CID: `bafybeigdwezjj3rhyqjhia2x4e4ag7lemgwas4re2ro7lrwfgrtntc7xri`  
Pinata file ID: `01a29a22-96c4-7445-a46d-06616e778a4a`

| File | CID |
|---|---|
| LICENSE | [`QmUmU2NDnYYpvJBU3FdTtNAYjbPQB7yqe4wZdXqUy1gk98`](https://ipfs.io/ipfs/QmUmU2NDnYYpvJBU3FdTtNAYjbPQB7yqe4wZdXqUy1gk98) |
| README.md | [`Qmbxtwt96vdEi6WCUxEmvNVsCUBJSrQJidhYLQgVnZ2eHv`](https://ipfs.io/ipfs/Qmbxtwt96vdEi6WCUxEmvNVsCUBJSrQJidhYLQgVnZ2eHv) |
| SHA256SUMS.asice | [`Qmcmv9oniutFmYmLa3XjgFf5JEQCr9JFCg5k51s9RHXSqp`](https://ipfs.io/ipfs/Qmcmv9oniutFmYmLa3XjgFf5JEQCr9JFCg5k51s9RHXSqp) |
| SHA256SUMS.txt | [`QmddYJoHsu3m76gu315gG2iggAd6Qb3royySHNUQnemcoX`](https://ipfs.io/ipfs/QmddYJoHsu3m76gu315gG2iggAd6Qb3royySHNUQnemcoX) |
| SHA256SUMS.txt.ots | [`QmQJQSFaHywrZnFZ6N4VeHYFfEyoXfLYWWDtJJcXUDKZgW`](https://ipfs.io/ipfs/QmQJQSFaHywrZnFZ6N4VeHYFfEyoXfLYWWDtJJcXUDKZgW) |
| SVE-Research-Archive-2025... | [`QmeQagPEy3LyNpjAebHvnfGERVQwZUi61m52KGUkYLa6ea`](https://ipfs.io/ipfs/QmeQagPEy3LyNpjAebHvnfGERVQwZUi61m52KGUkYLa6ea) |
| SVE-Research-Archive-2025...zip | [`QmRmwSgy1RekEjaaef9HkCDW1KsNdB7SJwSmcfReLR1moC`](https://ipfs.io/ipfs/QmRmwSgy1RekEjaaef9HkCDW1KsNdB7SJwSmcfReLR1moC) |
| UPLOAD_METADATA.md | [`QmQVrcbxEC8FCpEnEHmCnzxQ3GL5bpmVzfW42VhwjKor7H`](https://ipfs.io/ipfs/QmQVrcbxEC8FCpEnEHmCnzxQ3GL5bpmVzfW42VhwjKor7H) |
| dashboard.png | [`QmYzhmC7hMYdRbS4yyJBVuG7TkAFnAY6n6os8zmEG7a85s`](https://ipfs.io/ipfs/QmYzhmC7hMYdRbS4yyJBVuG7TkAFnAY6n6os8zmEG7a85s) |
| kpi_trend.png | [`QmVb7wnpXRAHEQPELRCae3CFmCCvEyGytzpjGJeodAYgQn`](https://ipfs.io/ipfs/QmVb7wnpXRAHEQPELRCae3CFmCCvEyGytzpjGJeodAYgQn) |
| zenodo-stats-18-12-2026.zip | [`QmW2jMja1gucZVd2ZRFo5dVFgkBtaK9YsnEuGM6z39o2pc`](https://ipfs.io/ipfs/QmW2jMja1gucZVd2ZRFo5dVFgkBtaK9YsnEuGM6z39o2pc) |

### Unpacking the split archive

```bash
zip -s 0 SVE-Research-Archive-2025-2026---26-11-2026.zip --out full.zip && unzip full.zip
```
