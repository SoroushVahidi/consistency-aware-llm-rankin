# R1 C7 model-derived ordinal support

This numerical replay accompanies *Preference-Graph Repair and Retrieval Effectiveness: An Empirical Decomposition*. It covers the predeclared 100 judged-positive historical LLM families with nonunique certified optima and the 98-family sensitivity excluding two earlier FiQA pilot overlaps. It is separate from the 167-family peer-agreement analysis and from the 342-query canonical aggregate.

With Python 3.12, in this directory:

```sh
sha256sum -c SHA256SUMS
python3.12 -I replay.py projection.json > observed.json
diff -u EXPECTED.json observed.json
```

The primary result should show 33 changed repair choices and 33 changed full rankings. Versus the lexical rule, the ordinal-support rule yields 5 gains, 6 harms and 89 ties in nDCG@10, with a paired mean of about −0.00141. The 98-family check has 32 repair and ranking changes, 5 gains, 6 harms and 87 ties. The two rules also share one fixed greedy reference in each family.

The projection contains deletion penalties in frozen lexical order, committed ranking-change indicators, derived nDCG@10 scores for the three policies, sensitivity membership and aggregate exposure counts. One projected row corresponds to one independent query family, in frozen bootstrap order. Selection is reproduced by taking the first smallest penalty. Exposure totals are checked for reconciliation. The projection contains no document or query identifiers, text, provider replies, raw rankings or original grades. The public replay verifies selection counts and paired score statistics, including the seeded query bootstrap. Raw receipt checking, cost and extraction verification, and joining benchmark grades were rerun privately. Helium's signal is ordinal model support.
