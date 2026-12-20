"""Independently verify the archived IJDSA 167-family optimum sets."""

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import cache
from hashlib import file_digest
import json
from pathlib import Path
from zipfile import ZipFile


ORIGINAL_SHA = "822918795f8f0765e7f6ab108dfec32c5af6dd83993fdf469081101a6cfc3231"
ADDENDUM_SHA = "1b926e1a669652fa37649026846142e5fd3ecf3d8369979ec89d63ab4d0a6405"
METHODS = ("copeland", "topological_raw_score_sum", "topological_raw_copeland")
FIXED_ARMS = ("lexical", "archived_scip", "greedy")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verified_json(path, digest, member):
    with path.open("rb") as stream:
        require(file_digest(stream, "sha256").hexdigest() == digest, f"Unexpected ZIP bytes: {path}")
        with ZipFile(stream) as archive:
            return json.loads(archive.read(member))


def graph_data(record):
    order = record["tie_order"]
    n = len(order)
    require(sorted(order) == list(range(n)), "Invalid lexical tie order")
    matrix = record["views"]["none"]["adjacency"]
    weights = {}
    for u, original_u in enumerate(order):
        for v, original_v in enumerate(order):
            cost = Fraction(matrix[original_u][original_v]) * 4
            require(cost.denominator == 1 and cost >= 0, "Expected nonnegative quarter weights")
            if cost:
                require(u != v, "Unexpected self-loop")
                weights[u, v] = int(cost)
    arc_bits = {edge: 1 << i for i, edge in enumerate(weights)}
    to_local = {i: j for j, i in enumerate(order)}
    saved = {}
    for stage in ("greedy", "scip_exact"):
        deleted = [(to_local[u], to_local[v]) for u, v, _ in record["views"][stage]["deleted"]]
        require(len(deleted) == len(set(deleted)), "Repeated archived deletion")
        saved[stage] = sum(arc_bits[edge] for edge in deleted)
    return n, weights, arc_bits, saved


def components(n, arc_bits):
    reachable = [{v} for v in range(n)]
    for u, v in arc_bits:
        reachable[u].add(v)
    for pivot in range(n):
        for v in range(n):
            if pivot in reachable[v]:
                reachable[v].update(reachable[pivot])
    remaining = set(range(n))
    while remaining:
        seed = min(remaining)
        group = sorted(v for v in reachable[seed] if seed in reachable[v])
        yield group
        remaining.difference_update(group)


def optimum_sets(n, weights, arc_bits):
    total = 0
    masks = {0}
    for group in components(n, arc_bits):
        cost, local_masks = component_optima(group, weights, arc_bits)
        total += cost
        masks = {left | right for left in masks for right in local_masks}
    return total, masks


def component_optima(group, weights, arc_bits):
    size = len(group)

    @cache
    def solve(subset):
        if not subset:
            return 0, {0}
        best = float("inf")
        optima = set()
        for j, first in enumerate(group):
            if not subset & (1 << j):
                continue
            rest = subset ^ (1 << j)
            tail_cost, tail_masks = solve(rest)
            back = 0
            cost = tail_cost
            for i, later in enumerate(group):
                edge = later, first
                if rest & (1 << i) and edge in arc_bits:
                    back |= arc_bits[edge]
                    cost += weights[edge]
            if cost < best:
                best, optima = cost, set()
            if cost == best:
                optima.update(mask | back for mask in tail_masks)
        return best, optima

    result = solve((1 << size) - 1)
    solve.cache_clear()
    return result


def scores(n, edges):
    result = [0] * n
    for u, v in edges:
        result[u] += 1
        result[v] -= 1
    return result


def topological(n, edges, priority, reverse_ties=False):
    incoming = [0] * n
    successors = [[] for _ in range(n)]
    for u, v in edges:
        incoming[v] += 1
        successors[u].append(v)
    available = {v for v in range(n) if not incoming[v]}
    ordering = []
    while available:
        node = min(available, key=lambda v: (-priority[v], -v if reverse_ties else v))
        available.remove(node)
        ordering.append(node)
        for v in successors[node]:
            incoming[v] -= 1
            if not incoming[v]:
                available.add(v)
    require(len(ordering) == n, "A retained graph is cyclic")
    return tuple(ordering)


def replay_rankings(n, weights, arc_bits, masks, cost, saved):
    raw_copeland = scores(n, weights)
    raw_weighted = [0] * n
    for (u, _), weight in weights.items():
        raw_weighted[u] += weight
    lexical = min(masks, key=lambda mask: tuple(bool(mask & bit) for bit in arc_bits.values()))
    orders = {}
    for mask in masks | {saved["greedy"]}:
        removed = [edge for edge, bit in arc_bits.items() if mask & bit]
        if mask in masks:
            require(sum(weights[edge] for edge in removed) == cost, "Incorrect archived mask cost")
        residual = weights.keys() - set(removed)
        copeland = scores(n, residual)
        orders[mask] = (
            tuple(sorted(range(n), key=lambda v: (-copeland[v], v))),
            topological(n, residual, raw_weighted, reverse_ties=True),
            topological(n, residual, raw_copeland),
        )
    fixed = lexical, saved["scip_exact"], saved["greedy"]
    possible = {orders[mask] for mask in masks}
    signature = tuple(
        (tuple(orders[mask][i] for mask in fixed), tuple(sorted(orders[mask][i] for mask in masks)))
        for i in range(len(METHODS))
    )
    return (cost, len(masks), signature), possible


def signature_for_addendum(row):
    extracts = [row["orders"][method] for method in METHODS]
    signature = tuple(
        (tuple(tuple(view["arms"][arm]) for arm in FIXED_ARMS),
         tuple(sorted(tuple(order) for order in view["optimum_orders"])))
        for view in extracts
    )
    peer = tuple(tuple(view["arms"]["peer_proxy"]) for view in extracts)
    return (row["certified_cost_quarters"], row["committed_mask_count"], signature), peer


def match_peer_orders(possible, archived_peers):
    """Match occurrences even when several families share a ranking signature."""
    matched = {}

    def pair(i, seen):
        for j, peer in enumerate(archived_peers):
            if j in seen or peer not in possible[i]:
                continue
            seen.add(j)
            if j not in matched or pair(matched[j], seen):
                matched[j] = i
                return True
        return False

    return len(possible) == len(archived_peers) and all(pair(i, set()) for i in range(len(possible)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original_zip", type=Path)
    parser.add_argument("addendum_zip", type=Path)
    args = parser.parse_args()
    graphs = verified_json(args.original_zip, ORIGINAL_SHA,
                           "historical/components/historical-213-weighted-graphs.json")
    addendum = verified_json(args.addendum_zip, ADDENDUM_SHA, "numerical-inputs.json")
    mask_file = Path(__file__).with_name("historical-optima.jsonl")
    rows = [json.loads(line) for line in mask_file.read_text().splitlines()]
    require(len(rows) == len({row["unit"] for row in rows}) == 167, "Unexpected certificate roster")
    signatures = defaultdict(list)
    count = 0
    for row in rows:
        unit = row["unit"]
        n, weights, arc_bits, saved = graph_data(graphs[unit])
        archived = {int(mask, 16) for mask in row["masks"]}
        require(len(archived) == len(row["masks"]), f"{unit}: duplicate archived mask")
        cost, masks = optimum_sets(n, weights, arc_bits)
        require(cost == row["cost_quarters"], f"{unit}: archived cost is incorrect")
        require(masks == archived, f"{unit}: archive differs from the complete minimum set")
        require(saved["scip_exact"] in masks, f"{unit}: historical solver witness is outside the optimum set")
        signature, possible = replay_rankings(n, weights, arc_bits, archived, cost, saved)
        signatures[signature].append(possible)
        count += len(archived)
    require(count == 1499, "Unexpected count of verified deletion sets")

    peers = defaultdict(list)
    for row in addendum["historical_repair_families"]:
        signature, peer = signature_for_addendum(row)
        peers[signature].append(peer)
    require(signatures.keys() == peers.keys(), "Addendum and verified rankings have different signatures")
    require(all(match_peer_orders(group, peers[sig]) for sig, group in signatures.items()),
            "An addendum peer ranking triple cannot be bound to a single optimum")

    print(json.dumps({
        "families": len(rows),
        "feasible_archived_masks": count,
        "families_matching_independent_minimum_cost": len(rows),
        "families_matching_complete_optimum_sets": len(rows),
        "addendum_families_matching_regenerated_rankings": sum(map(len, peers.values())),
        "fixed_extraction_policies": list(METHODS),
    }, indent=2))


if __name__ == "__main__":
    main()
