# Data availability and reproduction

Use this guide to choose a result, locate the versioned inputs, and verify the expected output. Public replays require no model-provider credentials. Record notices, component licenses, and source restrictions are in the packages and in the [resource and claim matrix](RESOURCE_PROVENANCE_MATRIX.md).

## Public replay

| Finding and study population | Versioned artifact and replay | Expected output |
|---|---|---|
| Relevance-grade preservation in the 213-query historical cohort | [v1.1.0 original package](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.1.0) · [Graph and profile commands](#historical-213-query-decomposition) | 639 rankings, 426 branch records. Grade sequence unchanged on 74/111 changed greedy and 74/99 changed exact orders in judged-positive pools. |
| Complete optimum enumeration on six diagnostic graphs | [v1.1.0 original package](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.1.0) · [Run the optimum envelope](#six-graph-enumeration) | 241,920 orders, six verified minimum costs and eight distinct optima. |
| Grade preservation in fully assessed pools and utility differences between equal-cost witnesses | [v1.2.0 verification extension](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/download/jdsa-reproducibility-v1.2.0/JDSA-reproducibility-phase26-extension.zip) · [Run the assessed-pool checks](#assessed-pools-and-equal-cost-witnesses) | 19/30 changed top-ten orders preserved every recorded grade. Scores differed on 15/51 equal-cost witness comparisons. |
| Complete optimum families for 167 historical weighted graphs | [Pinned optimum certificate](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/tree/e68a68024b8f31bc4cf5a980601758174306eea5/papers/JDSA_2026/reproducibility) · [Run the certificate](#historical-optimum-certificate) | 167 matched minimum costs, 1,499 optimal deletion sets and 167 matching archived ranking signatures under fixed extraction. |
| Historical selection bounds, 167-family ranking scores and recorded model checks | [v1.2.0 numerical addendum](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/download/jdsa-reproducibility-v1.2.0/JDSA-numerical-replay-addendum.zip) · [Run the scoring replay](#numerical-addendum) | Byte-for-byte match to `EXPECTED.json`, including 7 gains, 9 harms and 151 ties for peer agreement versus lexical selection. |
| Eight-pool blinded feasibility pilot and missing-reply sensitivity | [Pinned C1 replay](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/tree/252d7a8740d23ca7115f0c1910155a210454d4d6/papers/JDSA_2026/reproducibility/c1-feasibility) · [Run the pilot replay](#blinded-feasibility-pilot) | Observed verdict inconclusive with 7/8 complete pools. Every valid hypothetical completion yields 8/8 complete pools, zero reciprocal cycles and zero repair-induced movement. |
| Corrected canonical inference on the score-derived comparisons | [v1.1.0 original package](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.1.0) · [Run the canonical inference](#canonical-inference-and-supporting-results) | 35 corrected comparisons and zero Holm rejections. |

### What can be regenerated

The public numerical inputs let you rebuild graph and ranking stages, independently prove costs and optimum sets for the stated cohorts, and recalculate grades, metrics, bounds and reported statistics. The assessed-pool replay also downloads pinned upstream inputs. The numerical addendum scores committed orders and replays recorded A/B/N labels. The blinded feasibility check starts from recorded labels and evaluates the three hypothetical completions separately. Regenerating provider judgments and refitting the historical peer-agreement rule require private inputs. The certificate tests whether the published peer-selected ranking signatures are attainable by certified optima.

### Prepare the release files

Use Python 3.12. Follow the [v1.2.0 download and checksum instructions](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.2.0) to fetch the ZIPs required for your chosen result. The commands below assume those checks pass and use the extraction directories `original/`, `extension/`, and `addendum/`.

### Historical 213-query decomposition

From `original/`:

```sh
mkdir -p checks
python3.12 -I historical/assemble.py historical/components checks/assembled
python3.12 -I historical/verify_graph_replay.py --output checks/graphs
python3.12 -I historical/verify_relevance_profiles.py \
  --input checks/assembled/attribution/numeric_inputs.json \
  --reference checks/assembled/attribution/references.json --output checks/profiles
```

### Six-graph enumeration

From `original/`, after the assembly step above:

```sh
python3.12 -I historical/verify_optimum_envelope.py \
  --input checks/assembled/envelope/numeric_inputs.json \
  --reference checks/assembled/envelope/reference_results.json --output checks/optima
```

### Assessed pools and equal-cost witnesses

From `extension/`, with the pinned Linux x86-64 dependencies:

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: --require-hashes -r requirements-linux-x86_64-py312.txt
python acquire.py work/external-source
python external.py work/external-source work/external-results
```

Acquisition needs about 187 MB of public inputs. The [release instructions](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/tag/jdsa-reproducibility-v1.2.0) also give exact commands for the source grades, historical sensitivity, standard TREC, bounds and power.

### Historical optimum certificate

Use the verifier and its mask file from the pinned companion in the table. Put both verified ZIPs beside them.

```sh
python3.12 -I verify_historical_optima.py \
  JDSA-reproducibility-v1.1.0.zip JDSA-numerical-replay-addendum.zip
```

### Numerical addendum

From `addendum/`:

```sh
python3.12 -I replay.py > observed.json
diff -u EXPECTED.json observed.json
```

### Blinded feasibility pilot

From the pinned C1 companion directory:

```sh
sha256sum -c SHA256SUMS
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -s replay.py projection.json > observed.json
diff -u EXPECTED.json observed.json
```

### Canonical inference and supporting results

Install the original package's pinned dependencies, then run the following from `original/measurements/`.

```sh
python3.12 code/verify_canonical.py --package . --output ../checks/canonical-inference
```

The original ZIP's README gives the source-grade, TREC, LETOR and native-human commands. For the EXP06 structural check, follow `exp06/results/REPRODUCE.md` in that ZIP and use the [pinned Table 4/5 bundle](https://huggingface.co/datasets/SoroushVahidi/mwfas-benchmark-extension/tree/33902c7cc409794a43c17fc5428cf022f440da48/releases/table45-v2-20261019).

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

For the historical public source build, check out [the public release source commit](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/tree/f09e808745463ee7a66714dcaa2dc5e6565cd078/papers/JDSA_2026). Its scientific snapshot is `53083f31a2f698ecc29ba284f8eb7d070567aefd`. Install TeX Live with pdfLaTeX, BibTeX, TikZ, algorithmicx, booktabs/tabularx, seqsplit and xurl. Run:

```sh
bash papers/JDSA_2026/manuscript/build.sh
```

The source archive's `build.sh` produces equivalent identified and anonymous PDFs after extraction. Packaging editorial artifacts requires the separately prepared ignored `editorial/` files; ordinary manuscript builds and validation do not require experiment inputs. Full code installation (`pip install -e '.[exact]'`) is unnecessary for document or reviewer checks. Historical `docs/REPRODUCTION_CANONICAL.md` describes a narrower score-derived program and does not override the corrected estimand or current input-access limits.

## Scientific-revision additions

The editable source ZIP additionally contains `stratify_selected_cache.py`, its explicitly synthetic unit tests and STRATIFIED_ATTRIBUTION.md. They define the fixed descriptive analysis of the existing selected cache. Private enriched inputs and original query linkage are excluded; no extra public or confidential sharing clearance is inferred. The aggregate TeX tables and minimal derived worked case are manuscript content, not a raw input release. See the scientific-revision validation report for current PDF/source checks; earlier validation counts describe the prior preparation state. The separate prospective replication remains outside this manuscript revision.
