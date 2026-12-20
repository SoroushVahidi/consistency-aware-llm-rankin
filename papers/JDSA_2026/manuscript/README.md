# JDSA editable manuscript sources

These tracked sources accompany the [public research PDF](../../../LATEST_MANUSCRIPT.pdf) of *Preference-Graph Repair and Retrieval Effectiveness: An Empirical Decomposition*. For numerical results and exact input revisions, start with the [public replay guide](../AVAILABILITY_AND_REPRODUCTION.md#public-replay).

`main.tex` uses the official Springer Nature class with `iicol`; `supplement.tex` produces the 37-page Online Resource 1. All editable dependencies, bibliography, native figure source and five build-critical PDF figure assets remain here. The publisher class and bibliography style are unmodified.

From repository root:

```sh
bash papers/JDSA_2026/manuscript/build.sh
```

All four generated documents stay in ignored `build/`: `main.pdf`, `supplement.pdf`, `main_anonymous.pdf` and `supplement_anonymous.pdf`. They are verification/submission-preparation artifacts, not additional tracked canonical versions. The identified supplement is the Online Resource 1 PDF; name a private submission copy `ESM_1.pdf` if required by the journal. The anonymous fallbacks remain reproducible; they do not guarantee unlinkability.

The source-only `packages/JDSA_sources.zip` contains editable dependencies, compiled BBLs, data-free verifiers and their schema/test documentation. It excludes compiled main/supplement PDFs and all private experimental/editorial inputs. The five figure PDFs are supporting inputs, not manuscript versions. A frozen earlier scientific-source ZIP under `audit/` remains a historical preservation artifact, not a current download.

The [public v1.2.0 release](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.2.0) supplies the cleared numerical companion packages. This source directory preserves the public research version. `audit/SCIENTIFIC_WRITING_MANIFEST.json` identifies this editorial version; the validation command dispatches to the writing-specific preservation checks. Earlier validation receipts remain historical. The complete passage classification, relocation inventory and change report are retained privately outside Git.
