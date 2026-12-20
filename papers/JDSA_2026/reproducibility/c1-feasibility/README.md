# Eight-pool blinded feasibility pilot

This replay accompanies *Preference-Graph Repair and Retrieval Effectiveness: An Empirical Decomposition*, reviewer 1 comment 1. It reruns reciprocal and single-orientation graph construction, greedy and independently certified exact unit-cost repair, fixed Copeland extraction, and the frozen feasibility rule. The observed pilot is inconclusive because one reserved presentation has no durable reply. All seven complete reciprocal graphs were acyclic. Greedy and exact repair changed no full order on those seven graphs.

The sensitivity varies only row 1,217 over the three valid labels, with the other 1,679 labels unchanged. Its reverse display returned N, so none of the three scenarios can add a reciprocal edge. All three give eight assessable pools, eight certified optima, zero reciprocal cycles, and zero movements in either arm. They conditionally reach the stop-expansion branch. The observed verdict and missing response remain in the archive.

## Run with Python 3.12

```sh
sha256sum -c SHA256SUMS
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -s replay.py projection.json > observed.json
diff -u EXPECTED.json observed.json
```

## Inputs and scope

Each pool uses local vertex labels 1–15 and the archived BM25 tie order. Each projected row contains the schedule ordinal, the local vertices in display order, the orientation index, and the parsed A, B or N label. The sole null is the unreturned reservation. The projection supplies no native identities, corpus text, prompts, raw provider replies, relevance grades or membership labels. It is derived from the independently checked frozen private graph schedule and receipt ledger. The package checks the numerical graph procedure from recorded labels. Raw-receipt and acquisition verification were performed privately.

`select_witnesses.py` preserves the original greedy and exact witness routines. The replay independently checks optimum cost using a subset-order recurrence and validates deletion membership and retained acyclicity. The three hypothetical outcomes are labeled separately in `EXPECTED.json`. The two cyclic orientation-1 graphs are descriptive. Orientation 0 and the matched reciprocal graphs are evaluated separately. The eight deliberately balanced pools give no representative-sample grade-profile or precision estimate. No provider calls or qrels are used by this package.

Use the repository's MIT license for the original verification code. The text-free numerical projection is supplied for verification of the manuscript. No license to the underlying benchmark material or provider artifacts is granted here.
