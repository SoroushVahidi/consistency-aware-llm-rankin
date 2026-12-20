# Availability and reproduction boundaries

The project code and the two numerical releases are public. Their bundled notices describe the terms of the published components. The private source archives and provider records remain in the research archive. [Project repository](https://github.com/SoroushVahidi/consistency-aware-llm-rankin)

## Public replay

Download the ZIPs and their SHA-256 files as directed by the [v1.2.0 release instructions](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.2.0). The commands below assume Python 3.12 and verified extractions into `original/`, `extension/`, and `addendum/`. Create the original output directory with `mkdir -p original/checks`.

| Result | Command and input |
|---|---|
| Original 213-query graphs, 639 rankings, 426 branch records and six-graph all-optima check | In `original/`, run `python3.12 -I historical/assemble.py historical/components checks/assembled`, then `python3.12 -I historical/verify_graph_replay.py --output checks/graphs`. Run `python3.12 -I historical/verify_relevance_profiles.py --input checks/assembled/attribution/numeric_inputs.json --reference checks/assembled/attribution/references.json --output checks/profiles` and `python3.12 -I historical/verify_optimum_envelope.py --input checks/assembled/envelope/numeric_inputs.json --reference checks/assembled/envelope/reference_results.json --output checks/optima`. [v1.1.0](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.1.0) |
| Canonical 35 corrected comparisons and supporting evaluations | In `original/measurements/`, run `python3.12 code/verify_canonical.py --package . --output ../checks/canonical-inference` with the original ZIP’s pinned dependencies. Its README gives the separate pinned source-grade, TREC, LETOR, native-human and EXP06 commands. [v1.1.0](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.1.0) |
| Assessed archive, 51 equal-cost witness comparisons, historical sensitivity, standard TREC and power | Use the extension’s pinned dependencies. In `extension/`, run `python acquire.py work/external-source` and `python external.py work/external-source work/external-results`. Use the release instructions for source-grade acquisition and `historical.py`, `standard_trec.py`, `bounds.py` and `power.py`. [v1.2.0 verification extension](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.2.0) |
| Later historical sensitivity, the 167-family numerical comparison and completed model assessments | In `addendum/`, run `python3.12 -I replay.py > observed.json` and `diff -u EXPECTED.json observed.json`. This scores committed rankings and previously recorded A/B/N decisions. Its replay alone does not independently certify the cost or completeness of the archived deletion sets. [v1.2.0 numerical addendum](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.2.0) |
| Independent certification of the 167 historical families | Run `python3.12 -I verify_historical_optima.py JDSA-reproducibility-v1.1.0.zip JDSA-numerical-replay-addendum.zip` with the companion’s mask file beside the script. This verifies feasibility, minimum costs and complete sets of 1,499 optima, and links generated orders to the addendum. [Certificate companion](reproducibility/) |

The detailed [resource and claim matrix](RESOURCE_PROVENANCE_MATRIX.md) covers original/converted datasets, original and adapted code, models, derived outputs, source versions, access evidence, all central tables/figures and reconstruction limits. [Permissions](PERMISSIONS_AND_RESOURCE_RIGHTS.md) distinguishes verified notices from pending source/provider applicability. The copy-ready manuscript declaration and Online Resource 1 follow these limits.

The [eight-pool blinded feasibility replay](reproducibility/c1-feasibility/) reconstructs the observed R1 C1 graph endpoints and three explicitly hypothetical completions from a text-free numerical projection. It reports the frozen observed verdict separately from the missing-row sensitivity.

## Pinned datasets

- [Consistency-Aware Judgments v1, scientific revision f9317638ca1cc422661f704168335576d36ca995](https://huggingface.co/datasets/SoroushVahidi/consistency-aware-judgments/tree/f9317638ca1cc422661f704168335576d36ca995): four heterogeneous record classes, 56,332 records; author Soroush Vahidi; recorded CC BY-SA 4.0 in the pinned card/CFF. Not a query count or complete current experiment input. Excludes FiQA, Cohere, source text and October prospective responses.
- [Ranking-pool nDCG outputs, revision 4d6d9d372c24e541875990923ab5569454b6b44b](https://huggingface.co/datasets/SoroushVahidi/ranking-pool-ndcg-results/tree/4d6d9d372c24e541875990923ab5569454b6b44b): 93,504 author-derived numeric measurements, 342 query identities, 66 configurations, 1,056 summary rows; CC BY 4.0 results/MIT original validation code. This separate release provides processed-output checks, not a full reconstruction of this paper.
- [Related MWFAS metrics](https://huggingface.co/datasets/SoroushVahidi/mwfas-heuristic-metrics/tree/5b6cd5620ca0a1c9b3be5e8d996bf8e3c467e79f) and [extension](https://huggingface.co/datasets/SoroushVahidi/mwfas-benchmark-extension/tree/117cd82e5b863238377c5effe7430ce771062cf4): existing structural research lineage, not additional retrieval observations.

The [EXP06 Table 4/5 release](https://huggingface.co/datasets/SoroushVahidi/mwfas-benchmark-extension/tree/33902c7cc409794a43c17fc5428cf022f440da48/releases/table45-v2-20261019) supplies `table45.tar.gz` for the EXP06 structural checks in v1.1.0. Follow `exp06/results/REPRODUCE.md` in the v1.1.0 ZIP. The extension and original ZIPs carry their own exact upstream file pins for the retrieval and source-grade replays.

Every pinned resource above returns HTTP 200 without authentication; scientific revisions, card metadata and redirects are recorded in `audit/RESOURCE_ACCESS_20261026.json`. The [earlier retrieval preprint](https://doi.org/10.21203/rs.3.rs-9335700/v1) and [published ranking algorithm](https://doi.org/10.1007/s11227-026-08852-4) remain prior disclosures. No dataset DOI was established from the inspected records, and no DOI is invented.

Public ranking-output check: download the pinned release files into a separate directory, keep the Hub's `.gitattributes` transport file outside that directory (it is not part of the release checksum ledger), and run `python3 validation/validate_public.py`. The unmodified validator passes with 21 release files, 20 checksummed payloads, 93,504 comparison rows and 1,056 stored means. A literal full Hub checkout fails membership because of that extra transport file; the adjustment and successful result are recorded in `audit/PUBLIC_RANKING_VALIDATION_20261026.json`. It does not recompute original nDCG from qrels/rankings or reproduce corrected35 inference.

## Historical private evidence and source build

`packages/JDSA_Confidential_Processed_Evidence.zip`, SHA-256 `c31fff08567d3fc0504e0a303a2328067175b8820541746588c30cfee484f7b3`, is the preserved private 35-file reviewer archive. The current public package commands are listed above. [Historical reviewer access record](REVIEWER_ACCESS.md)

Fresh isolated execution independently reproduces all 35 corrected comparisons from 34,783 paired processed observations, with 342/290 query units, zero Holm rejections and maximum numerical reference difference 0.0. Direct graph checks confirm 1,025 records split 646/379 and saved greedy feasibility/cost. Python 3.12.3/NumPy 2.3.5 were used; the quick check is standard-library only. No GPU, optimizer, external corpus, API credentials or network connection is needed after dependency provisioning. No research experiment is rerun. Other families' saved p-values and exact statuses are preservation checks, not fresh statistical inference or optimality certificates.

The historical recovery independently verified the selected-cache projections for all 426 attribution records on 213 query units and all eight optimum repairs over six diagnostic graphs. The public v1.1.0 package contains the cleared numerical components for those checks. The historical records give the scope of the original recovery. [Gap resolution](REPRODUCIBILITY_GAP_RESOLUTION.md) · [Offline verification](OFFLINE_VERIFICATION.md)

All 12 original canonical score files and four original canonical qrel files match their historical protocol hashes. This recovers processed inputs, not exact scorer execution. The MiniLM weight/tokenizer revision, original corpus conversion identity and unsaved canonical exact-ranking permutations remain unresolved. Historical model judgments/scoring were not regenerated; newer corpus/model revisions and proxy datasets were not substituted.

The flat JDSA source archive contains the original data-free verifiers and their schema and license guide. Use the separately released packages for the numerical inputs.

To rebuild the historical public editorial source, check out [the public release source commit](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/tree/f09e808745463ee7a66714dcaa2dc5e6565cd078/papers/JDSA_2026). Its scientific snapshot is `53083f31a2f698ecc29ba284f8eb7d070567aefd`. Install TeX Live with pdfLaTeX, BibTeX, TikZ, algorithmicx, booktabs/tabularx, seqsplit and xurl. Run:

```sh
bash papers/JDSA_2026/manuscript/build.sh
python papers/JDSA_2026/scripts/package_sources.py
python papers/JDSA_2026/scripts/validate_package.py
```

The source archive's `build.sh` produces equivalent identified and anonymous PDFs after extraction. Packaging editorial artifacts requires the separately prepared ignored `editorial/` files; ordinary manuscript builds and validation do not require experiment inputs. Full code installation (`pip install -e '.[exact]'`) is unnecessary for document or reviewer checks. Historical `docs/REPRODUCTION_CANONICAL.md` describes a narrower score-derived program and does not override the corrected estimand or current input-access limits.

## Scientific-revision additions

The editable source ZIP additionally contains `stratify_selected_cache.py`, its explicitly synthetic unit tests and STRATIFIED_ATTRIBUTION.md. They define the fixed descriptive analysis of the existing selected cache. Private enriched inputs and original query linkage are excluded; no extra public or confidential sharing clearance is inferred. The aggregate TeX tables and minimal derived worked case are manuscript content, not a raw input release. See the scientific-revision validation report for current PDF/source checks; earlier validation counts describe the prior preparation state. The separate prospective replication remains outside this manuscript revision.
