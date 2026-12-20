"""Replay paired statistics from C7's released numerical projection."""
import json
from math import fsum
from pathlib import Path
from random import Random
import sys


def contrast(values, seed):
    improved = sum(v > 1e-12 for v in values)
    harmed = sum(v < -1e-12 for v in values)
    out = {
        "families": len(values), "query_units": len(values),
        "improved": improved, "harmed": harmed, "tied": len(values) - improved - harmed,
        "mean_ndcg_at_10_difference": fsum(values) / len(values),
    }
    rng = Random(seed)
    # The frozen roster has one family per distinct query in each scope.
    clusters = [(v, 1) for v in values]
    boot = []
    for _ in range(10000):
        sample = rng.choices(clusters, k=len(clusters))
        boot.append(fsum(v for v, _ in sample) / sum(n for _, n in sample))
    boot.sort()
    out["paired_query_cluster_bootstrap_95_percentile"] = [boot[250], boot[9750]]
    return out


def replay(data):
    all_rows = data["families"]
    results = {}
    for i, (name, rows) in enumerate((
        ("focused_100", all_rows),
        ("untouched_98", [r for r in all_rows if r["sensitivity"]]),
    )):
        cov = data["exposure"][name]
        coverage = cov["coverage"]
        directional = cov["directed_support_disposition"]
        assert len(rows) == (100, 98)[i]
        assert sum(len(r["penalties"]) for r in rows) == (805, 797)[i]
        assert coverage["scheduled"] == coverage["attempted"] == coverage["valid"]
        assert coverage["missing"] == coverage["invalid"] == 0
        assert coverage["complete_pairs"] * 2 == coverage["valid"]
        assert coverage["both_abstain_pairs"] * 2 + coverage["one_abstention_pairs"] == coverage["abstentions"]
        assert sum(coverage[k] for k in ("both_abstain_pairs", "one_abstention_pairs",
                                         "mapped_agreement_pairs", "mapped_order_disagreement_pairs")) == cov["distinct_pairs"]
        assert sum(directional.values()) == sum(r["edge_incidences"] for r in rows)
        chosen = [r["penalties"].index(min(r["penalties"])) for r in rows]
        assert all(r["ranking_changed"] <= (index != 0) for r, index in zip(rows, chosen))
        out = {
            "families": len(rows), "distinct_pairs": cov["distinct_pairs"], "coverage": coverage,
            "supported_families": len(rows), "technical_fallback_families": 0,
            "tied_secondary_minimum_families": sum(r["penalties"].count(min(r["penalties"])) > 1 for r in rows),
            "optima_distinguished": sum(len(set(r["penalties"])) > 1 for r in rows),
            "changed_optimum": sum(index != 0 for index in chosen),
            "changed_full_order": sum(r["ranking_changed"] for r in rows),
            "changed_ndcg_at_10": sum(abs(r["scores"]["helium"] - r["scores"]["lexical"]) > 1e-12 for r in rows),
            "directed_support_disposition": directional, "contrasts": {},
        }
        for first, second in (("helium", "lexical"), ("helium", "greedy"), ("lexical", "greedy")):
            out["contrasts"][f"{first}_minus_{second}"] = contrast(
                [r["scores"][first] - r["scores"][second] for r in rows], 53137 + i
            )
        results[name] = out
    return results


if __name__ == "__main__":
    print(json.dumps(replay(json.loads(Path(sys.argv[1]).read_text())), indent=2, sort_keys=True))
