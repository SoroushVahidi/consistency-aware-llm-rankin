# Preference-Graph Repair and Retrieval Effectiveness: An Empirical Decomposition

When search rankers or language models compare documents in pairs, their preferences can form cycles: A beats B, B beats C, and C beats A. This study removes edges to break those cycles, then measures whether the repaired ranking changes the relevance of the results a reader sees.

**Breaking cycles often changed the order while preserving the evaluated relevance grades near the top.** In the 213-query analysis, among changed full rankings in pools with a judged-relevant document, the top-ten grade sequence stayed the same in 74 of 111 greedy repairs and 74 of 99 exact repairs. In fully assessed pools, it also stayed the same in 19 of 30 cases where the top ten changed. Equal-cost repairs can still produce different retrieval scores. The replay guide shows the scope of each result.

- **Read the study.** [Research Square preprint](https://doi.org/10.21203/rs.3.rs-11518675/v1) · [Public research PDF](LATEST_MANUSCRIPT.pdf) · [Editable public sources](papers/JDSA_2026/manuscript/README.md).
- **Reproduce a finding.** [Choose a result and its replay command](papers/JDSA_2026/AVAILABILITY_AND_REPRODUCTION.md#public-replay).
- **Find the data.** [Versioned research datasets and their uses](papers/JDSA_2026/AVAILABILITY_AND_REPRODUCTION.md#pinned-datasets).

The preprint and the repository PDF are public research versions by Soroush Vahidi. The filename `LATEST_MANUSCRIPT.pdf` refers to the repository copy. The current journal revision is private. The versioned releases below provide the numerical evidence cited in the revision.

## Quick replay

In an empty directory with Bash, `curl`, `unzip`, `sha256sum`, and Python 3.12, reproduce the numerical addendum from its archived inputs. The ZIP is about 34 KB. The final `diff` is silent on success.

```bash
set -e
base=https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases/download/jdsa-reproducibility-v1.2.0
zip=JDSA-numerical-replay-addendum.zip
curl -qfsSL "$base/$zip" -o "$zip"
curl -qfsSL "$base/$zip.sha256" -o "$zip.sha256"
sha256sum -c "$zip.sha256"
unzip -q "$zip" -d addendum
cd addendum
python3.12 -I replay.py > observed.json
diff -u EXPECTED.json observed.json
```

[What this replay verifies](papers/JDSA_2026/AVAILABILITY_AND_REPRODUCTION.md#numerical-addendum) · [Independent optimum certificate](papers/JDSA_2026/AVAILABILITY_AND_REPRODUCTION.md#historical-optimum-certificate)

## Repository layout

- [Implementation](src/consistency_ranker/) · [Experiment entry points](scripts/) · [Experiment documentation](docs/EXPERIMENTS.md).
- [Journal-revision evidence](papers/JDSA_2026/reproducibility/) · [Versioned numerical releases](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/releases).

## Related work and repository documentation

- [Earlier Research Square preprint](https://doi.org/10.21203/rs.3.rs-9335700/v1) · [Published acyclic ranking algorithm](https://doi.org/10.1007/s11227-026-08852-4).
- [SN Computer Science sources and replay](papers/SNCS_2026/README.md) · [ACM JDIQ sources and evidence](papers/JDIQ_2026/README.md) · [Separate acquisition-policy studies](papers/negative_result_2026/MANUSCRIPT_PLAN.md).
- [Experiment commands and test tiers](docs/EXPERIMENTS.md) · [Contributions and evidence](docs/CONTRIBUTIONS.md) · [Repository layout](docs/REPOSITORY_LAYOUT.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE).
- [Earlier README and setup recipes](https://github.com/SoroushVahidi/consistency-aware-llm-rankin/blob/252d7a8740d23ca7115f0c1910155a210454d4d6/README.md).
