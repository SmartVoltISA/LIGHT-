#!/usr/bin/env python3
"""Ω-BOUNDARY-TRANSFER-019: matched-rate random vs graph-clustered label errors.
Synthetic graph benchmark; known labels; no physical or deployed-AI inference.
"""
import json
import numpy as np
N=256
SEEDS=list(range(300,350))
RATES=[round(x,3) for x in np.arange(.01,.201,.01)]

def unique_edges(pairs):
    return sorted({(min(int(a),int(b)),max(int(a),int(b))) for a,b in pairs if a!=b})
def physical_graph(seed):
    edges=[]; labels=np.zeros(N,dtype=int)
    for y in range(16):
        for x in range(16):
            i=y*16+x; labels[i]=int(x>=8)
            edges += [(i,y*16+(x+1)%16),(i,((y+1)%16)*16+x)]
    return unique_edges(edges),labels
def sbm_graph(seed):
    rng=np.random.default_rng(10000+seed); block=np.repeat(np.arange(4),64); edges=[]
    for i in range(N):
        for j in range(i+1,N):
            if rng.random() < (.085 if block[i]==block[j] else .012): edges.append((i,j))
    return unique_edges(edges),(block%2).astype(int)
def ai_graph(seed):
    rng=np.random.default_rng(20000+seed); module=np.repeat(np.arange(4),64); edges=set()
    for m in range(4):
        nodes=np.arange(m*64,(m+1)*64)
        for i in range(64):
            a=int(nodes[i])
            for off in (1,2,4,8):
                b=int(nodes[(i+off)%64]); edges.add((min(a,b),max(a,b)))
    for m in range(4):
        for _ in range(180):
            a=int(rng.integers(m*64,(m+1)*64)); nxt=(m+1)%4
            b=int(rng.integers(nxt*64,(nxt+1)*64)); edges.add((min(a,b),max(a,b)))
    for _ in range(80):
        a,b=rng.choice(N,2,replace=False); edges.add((min(int(a),int(b)),max(int(a),int(b))))
    return sorted(edges),(module%2).astype(int)
def boundary(edges,labels):
    return {(u,v) for u,v in edges if labels[u]!=labels[v]}
def f1(pred,truth):
    if not pred and not truth:return 1.
    if not pred or not truth:return 0.
    tp=len(pred&truth); p=tp/len(pred); r=tp/len(truth)
    return 2*p*r/(p+r)
def random_errors(n,k,rng):
    return set(map(int,rng.choice(n,k,replace=False)))
def clustered_errors(adj,k,rng):
    # Grow a connected set from a random seed; restart only if a component is exhausted.
    chosen=set(); frontier=set()
    while len(chosen)<k:
        if not frontier:
            candidates=list(set(range(len(adj)))-chosen)
            if not candidates:break
            seed=int(rng.choice(candidates)); chosen.add(seed); frontier.update(v for v in adj[seed] if v not in chosen)
        else:
            v=int(rng.choice(list(frontier))); frontier.remove(v)
            if v in chosen:continue
            chosen.add(v)
            frontier.update(w for w in adj[v] if w not in chosen)
    return chosen
def main():
    domains={}
    for name,fn in (("physical_field",physical_graph),("information_network",sbm_graph),("synthetic_ai_state_graph",ai_graph)):
        records=[]
        for seed in SEEDS:
            edges,labels=fn(seed); truth=boundary(edges,labels)
            adj=[set() for _ in range(N)]
            for u,v in edges:adj[u].add(v);adj[v].add(u)
            for rate in RATES:
                k=max(1,round(rate*N))
                rng=np.random.default_rng(900000+seed*100+int(rate*1000))
                randset=random_errors(N,k,rng)
                clustset=clustered_errors(adj,k,np.random.default_rng(950000+seed*100+int(rate*1000)))
                assert len(randset)==len(clustset)==k
                for kind,errs in (("random",randset),("clustered",clustset)):
                    observed=labels.copy()
                    observed[list(errs)]=1-observed[list(errs)]
                    pred=boundary(edges,observed)
                    records.append({"seed":seed,"rate":rate,"error_count":k,"kind":kind,
                        "node_accuracy":float(np.mean(observed==labels)),
                        "boundary_f1":f1(pred,truth),
                        "predicted_boundary_density":len(pred)/len(edges),
                        "true_boundary_density":len(truth)/len(edges)})
        summary={}
        for rate in RATES:
            summary[f"{rate:.3f}"]={}
            for kind in ("random","clustered"):
                vals=[r for r in records if r["rate"]==rate and r["kind"]==kind]
                b=np.array([r["boundary_f1"] for r in vals])
                a=np.array([r["node_accuracy"] for r in vals])
                summary[f"{rate:.3f}"][kind]={"median_boundary_f1":float(np.median(b)),
                    "q25_boundary_f1":float(np.quantile(b,.25)),"q75_boundary_f1":float(np.quantile(b,.75)),
                    "median_node_accuracy":float(np.median(a))}
        domains[name]={"nodes":N,"seeds":SEEDS,"summary":summary,"per_seed":records}
    # Paired median gap at representative rates.
    gaps={}
    for name,d in domains.items():
        gaps[name]={}
        for rate in (.05,.10,.15,.20):
            s=d["summary"][f"{rate:.3f}"]
            gaps[name][f"{rate:.2f}"]=s["clustered"]["median_boundary_f1"]-s["random"]["median_boundary_f1"]
    result={"experiment":"Ω-BOUNDARY-TRANSFER-019","date":"2027-01-01","status":"executed",
      "scope":"synthetic graph benchmark comparing error spatial organization at matched node error count",
      "protocol":{"nodes_per_domain":N,"seeds":"300-349 (50)","node_error_rates":RATES,
        "error_matching":"random and graph-connected clustered patterns have exactly the same number of flipped nodes per seed and rate",
        "metrics":["edge-boundary F1","node accuracy","predicted boundary density"],
        "cluster_method":"connected graph frontier growth from seeded random starts"},
      "domains":domains,"clustered_minus_random_median_f1_at_selected_rates":gaps,
      "limitations":["All substrates and labels are synthetic; no physical or deployed AI data.",
        "Labels are known and errors are injected by flipping labels, not generated by a sensor or physical noise process.",
        "Clustered errors are graph-connected by construction; this is a controlled topology test, not a realistic noise model.",
        "Graph sizes, degree distributions and partition geometries differ.",
        "The experiment tests measurement sensitivity to error placement, not latent-state discovery or a universal Ω law."]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
