"""Replay the observed Phase 52 projection and each valid completion of row 1217."""
import argparse
from itertools import combinations
import json
from pathlib import Path

from graph_repair import repair


def evaluate(pools, completion=None):
    out = {}
    for name, pool in pools.items():
        nodes = pool["candidate_order"]
        assert sorted(nodes) == list(range(1, 16))
        arcs = {"reciprocal": [], "orientation_0": [], "orientation_1": []}
        valid = abstentions = pair_abstentions = discordance = missing_pairs = 0
        pairs = []
        for first, second in zip(pool["rows"][::2], pool["rows"][1::2], strict=True):
            assert len(first) == len(second) == 5
            assert first[1:3] == second[1:3][::-1] and {first[3], second[3]} == {0, 1}
            pairs.append(tuple(sorted(first[1:3])))
            choices = []
            decisions = []
            for seq, a, b, orientation, observed in (first, second):
                label = completion if seq == 1217 and completion is not None else observed
                assert label in (None, "A", "B", "N")
                valid += label is not None
                abstentions += label == "N"
                decisions.append(label)
                if label in ("A", "B"):
                    win, lose = (a, b) if label == "A" else (b, a)
                    arcs[f"orientation_{orientation}"].append((win, lose))
                    choices.append((win, lose))
            if len(choices) == 2 and choices[0] == choices[1]:
                arcs["reciprocal"].append(choices[0])
            elif len(choices) == 2:
                discordance += 1
            elif "N" in decisions:
                pair_abstentions += 1
            else:
                missing_pairs += 1
        assert sorted(pairs) == list(combinations(range(1, 16), 2))
        complete = valid == 210
        out[name] = {
            "valid": valid, "missing": 210 - valid, "abstentions": abstentions,
            "pairs_with_abstention": pair_abstentions, "discordant_decisive_pairs": discordance,
            "invalid_or_missing_without_abstention_pairs": missing_pairs,
            "primary_input_complete": complete,
            "graphs": {mode: repair(nodes, edges) for mode, edges in arcs.items()},
        }
    return out


def summarize(pools):
    complete = [p["graphs"]["reciprocal"] for p in pools.values() if p["primary_input_complete"]]
    gates = {
        "complete_pools": len(complete),
        "valid_greedy_pools": sum(g["greedy_order"] is not None for g in complete),
        "certified_exact_pools": sum(g["certified_exact"] for g in complete),
        "cyclic_pools": sum(g["cycle"] for g in complete),
        "greedy_movement_pools": sum(g["greedy_changed"] for g in complete),
        "exact_movement_pools": sum(g["exact_changed"] is True for g in complete),
    }
    assessable = all(gates[k] == 8 for k in ("complete_pools", "valid_greedy_pools", "certified_exact_pools"))
    if not assessable:
        verdict = "INCONCLUSIVE_INCOMPLETE_ACQUISITION_OR_PROOF"
    elif all(gates[k] for k in ("cyclic_pools", "greedy_movement_pools", "exact_movement_pools")):
        verdict = "SUPPORTS_FURTHER_BLINDED_PRECISION_PLANNING"
    else:
        verdict = "STOP_EXPANSION_LACK_OF_OBSERVED_OPPORTUNITY"
    return {**gates, "decision": verdict}


def replay(projection):
    pools = projection["pools"]
    rows = [row for pool in pools.values() for row in pool["rows"]]
    assert len(pools) == 8 and [r[0] for r in rows] == list(range(1, 1681))
    assert [r[0] for r in rows if r[-1] is None] == [1217]
    observed = evaluate(pools)
    affected = next(name for name, p in pools.items() if any(r[0] == 1217 for r in p["rows"]))
    counterfactuals = {}
    for answer in ("A", "B", "N"):
        alternative = evaluate(pools, answer)
        assert all(alternative[name] == observed[name] for name in pools if name != affected)
        counterfactuals[answer] = {"summary": summarize(alternative), "affected_pool": alternative[affected]}
    return {
        "observed": {"summary": summarize(observed), "pools": observed},
        "affected_pool": affected, "hypothetical_only": counterfactuals,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projection", type=Path)
    args = parser.parse_args()
    print(json.dumps(replay(json.loads(args.projection.read_text())), indent=2, sort_keys=True))
