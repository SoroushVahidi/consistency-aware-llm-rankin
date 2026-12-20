"""Archived author-side selection recipe for unit-cost witnesses."""
from math import ceil, isfinite
from time import monotonic
import warnings

import networkx as nx
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix

def cycle(graph):
    try:
        return nx.find_cycle(graph)
    except nx.NetworkXNoCycle:
        return []

def greedy(graph):
    new=graph.copy()
    removed=[]
    while found:=cycle(new):
        edge=min(found)
        new.remove_edge(*edge)
        removed.append(edge)
    return set(removed)

def exact(graph,best,deadline,exclude=None):
    components=[set(c) for c in nx.strongly_connected_components(graph) if len(c)>1]
    if not best:
        return set(),0,"acyclic"
    members={n:i for i,c in enumerate(components) for n in c}
    edges=sorted((u,v) for u,v in graph.edges if u in members and members[u]==members.get(v))
    gids={edge:i for i,edge in enumerate(edges)}
    core=nx.DiGraph()
    core.add_nodes_from(sorted(members))
    core.add_edges_from(edges)
    witness=None if exclude is not None else best
    upper=len(best)
    seed=core.copy()
    cuts={}
    while found:=cycle(seed):
        row=tuple(sorted(gids[e] for e in found))
        cuts[row]=1
        seed.remove_edges_from(found)
    lower=len(cuts)
    if lower==upper and exclude is None:
        return witness,lower,"disjoint_cycle_certificate"
    options={"mip_rel_gap":0.0,"threads":1}
    while monotonic()<deadline:
        row_i=[]; col_i=[]; vals=[]; lo=[]; hi=[]
        for i,indices in enumerate(cuts):
            row_i.extend([i]*len(indices))
            col_i.extend(indices)
            vals.extend([1.0]*len(indices))
            lo.append(1.0)
            hi.append(np.inf)
        i=len(lo)
        row_i.extend([i]*len(edges))
        col_i.extend(range(len(edges)))
        vals.extend([1.0]*len(edges))
        lo.append(float(lower))
        hi.append(float(upper))
        if exclude is not None:
            i=len(lo)
            idx=[gids[e] for e in sorted(exclude)]
            row_i.extend([i]*len(idx))
            col_i.extend(idx)
            vals.extend([1.0]*len(idx))
            lo.append(0.0)
            hi.append(float(len(idx)-1))
        mat=csc_matrix((vals,(row_i,col_i)),shape=(len(lo),len(edges)))
        remaining=deadline-monotonic()
        if remaining<=0:
            break
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore",message="Unrecognized options detected")
            result=milp(np.ones(len(edges)),integrality=np.ones(len(edges)),
                        bounds=Bounds(np.zeros(len(edges)),np.ones(len(edges))),
                        constraints=LinearConstraint(mat,np.array(lo),np.array(hi)),
                        options={**options,"time_limit":remaining})
        if result.status==2:
            if exclude is not None:
                return None,lower,"unique"
            raise AssertionError("Known feasible incumbent excluded")
        dual=getattr(result,"mip_dual_bound",None)
        if dual is not None and isfinite(dual):
            lower=max(lower,ceil(dual-1e-6))
        if result.x is None:
            if witness is not None and len(witness)==lower:
                return witness,lower,"integer_bound_certificate"
            break
        removed={edge for edge,x in zip(edges,result.x) if x>.5}
        retained=core.copy()
        retained.remove_edges_from(removed)
        if not (found:=cycle(retained)):
            if exclude is not None:
                assert len(removed)==upper and removed!=exclude
                return removed,upper,"alternate_certified"
            if len(removed)<=upper:
                witness=removed
                upper=len(removed)
            if upper==lower:
                return witness,lower,"cycle_cut_certificate"
        else:
            cuts[tuple(sorted(gids[e] for e in found))]=1
            residual=retained
            while found:
                residual.remove_edges_from(found)
                found=cycle(residual)
                if found:
                    cuts[tuple(sorted(gids[e] for e in found))]=1
            if witness is not None and len(witness)==lower:
                return witness,lower,"integer_bound_certificate"
    if witness is not None and len(witness)==lower:
        return witness,lower,"integer_bound_certificate"
    return witness,lower,"unresolved"
