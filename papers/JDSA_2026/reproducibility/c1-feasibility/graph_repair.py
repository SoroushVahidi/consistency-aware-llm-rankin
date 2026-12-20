"""Graph checks extracted from the frozen Phase 52 independent replay."""
from time import monotonic
import networkx as nx
from select_witnesses import exact, greedy

def independent_minimum(g):
    """Every topological permutation pays exactly its original backward arcs."""
    total=0
    for block in nx.strongly_connected_components(g):
        if len(block)<2:
            continue
        nodes=sorted(block)
        outgoing=[sum(1<<j for j,v in enumerate(nodes) if g.has_edge(u,v)) for u in nodes]
        dp=[0]*(1<<len(nodes))
        for state in range(1,len(dp)):
            rest=state
            best=len(g.edges)+1
            while rest:
                last=rest&-rest
                prefix=state^last
                best=min(best,dp[prefix]+(outgoing[last.bit_length()-1]&prefix).bit_count())
                rest^=last
            dp[state]=best
        total+=dp[-1]
    return total

def repair(nodes,edges):
    g=nx.DiGraph()
    g.add_nodes_from(nodes)
    g.add_edges_from(edges)
    order={node:i for i,node in enumerate(nodes)}

    def rank(graph):
        return sorted(graph,key=lambda d:(graph.in_degree(d)-graph.out_degree(d),order[d]))

    def check(deleted):
        assert set(deleted)<=set(g.edges)
        h=g.copy()
        h.remove_edges_from(deleted)
        assert nx.is_directed_acyclic_graph(h)
        return rank(h)

    raw=rank(g)
    deleted=greedy(g)
    g_rank=check(deleted)
    witness,lower,state=exact(g,deleted,monotonic()+15)
    proof_min=independent_minimum(g)
    certified=state!="unresolved" and witness is not None and len(witness)==lower==proof_min
    e_rank=check(witness) if certified else None
    return dict(cycle=not nx.is_directed_acyclic_graph(g),edge_count=len(edges),
        raw_order=raw,greedy_order=g_rank,greedy_removed=sorted(deleted),greedy_changed=g_rank!=raw,
        exact_order=e_rank,exact_removed=sorted(witness) if certified else None,
        certified_exact=certified,selector_certificate=state,selector_lower=lower,
        independent_minimum=proof_min,exact_changed=e_rank!=raw if certified else None)
