#!/usr/bin/env python3
"""Ω-BOUNDARY-TRANSFER-017: one graph-boundary extractor across three synthetic substrates.
All values dimensionless. This is a measurement-transfer benchmark, not physical validation.
"""
import json
import numpy as np

N = 256
SEEDS = list(range(10))
THRESHOLD = 0.0
THRESHOLD_DELTA = 0.1
CLEAN_NOISE = 0.05
NOISY_AMPLITUDE = 0.65
REWIRE_SWAPS_PER_EDGE = 5

def unique_edges(pairs):
    return sorted({(min(int(a), int(b)), max(int(a), int(b))) for a,b in pairs if a != b})

def physical_graph():
    side=16; edges=[]; labels=np.zeros(N,dtype=int)
    for y in range(side):
        for x in range(side):
            i=y*side+x; labels[i]=int(x>=8)
            edges.append((i,y*side+(x+1)%side))
            edges.append((i,((y+1)%side)*side+x))
    return unique_edges(edges),labels

def sbm_graph(seed):
    rng=np.random.default_rng(10000+seed)
    labels=np.repeat(np.arange(4),N//4); edges=[]
    for i in range(N):
        for j in range(i+1,N):
            if rng.random() < (0.085 if labels[i]==labels[j] else 0.012):
                edges.append((i,j))
    return unique_edges(edges),(labels%2).astype(int)

def ai_graph(seed):
    rng=np.random.default_rng(20000+seed)
    module=np.repeat(np.arange(4),64); edges=set()
    for m in range(4):
        nodes=np.arange(m*64,(m+1)*64)
        for i in range(64):
            a=int(nodes[i])
            for offset in (1,2,4,8):
                b=int(nodes[(i+offset)%64]); edges.add((min(a,b),max(a,b)))
    for m in range(4):
        for _ in range(180):
            a=int(rng.integers(m*64,(m+1)*64)); nxt=(m+1)%4
            b=int(rng.integers(nxt*64,(nxt+1)*64)); edges.add((min(a,b),max(a,b)))
    for _ in range(80):
        a,b=rng.choice(N,2,replace=False); edges.add((min(int(a),int(b)),max(int(a),int(b))))
    return sorted(edges),(module%2).astype(int)

def boundary_edges(edges,labels):
    return {(u,v) for u,v in edges if labels[u]!=labels[v]}

def predict_edges(edges,states,q):
    labels=(states>=q).astype(int)
    return boundary_edges(edges,labels),labels

def f1(pred,truth):
    if not pred and not truth: return 1.0
    if not pred or not truth: return 0.0
    tp=len(pred & truth); p=tp/len(pred); r=tp/len(truth)
    return 2*p*r/(p+r) if p+r else 0.0

def components(n,edges,labels,value):
    adj=[[] for _ in range(n)]
    for u,v in edges:
        if labels[u]==value and labels[v]==value:
            adj[u].append(v); adj[v].append(u)
    seen=set(); sizes=[]
    for i in range(n):
        if labels[i]!=value or i in seen: continue
        stack=[i]; seen.add(i); size=0
        while stack:
            u=stack.pop(); size+=1
            for v in adj[u]:
                if v not in seen: seen.add(v); stack.append(v)
        sizes.append(size)
    return {"count":len(sizes),"largest_fraction":max(sizes,default=0)/n}

def rewire_degree_preserving(edges,seed,swaps):
    rng=np.random.default_rng(seed); e=set(edges); arr=list(e); attempts=done=0
    while done<swaps and attempts<max(1000,swaps*30):
        attempts+=1; a,b=arr[int(rng.integers(len(arr)))]; c,d=arr[int(rng.integers(len(arr)))]
        if len({a,b,c,d})<4: continue
        if rng.random()<0.5: x,y=a,d; z,w=c,b
        else: x,y=a,c; z,w=b,d
        p=(min(x,y),max(x,y)); q=(min(z,w),max(z,w))
        if p==q or p in e or q in e: continue
        e.remove((a,b)); e.remove((c,d)); e.add(p); e.add(q)
        arr=list(e); done+=1
    return sorted(e),done

def one_domain(name,graph_fn):
    rows=[]
    for seed in SEEDS:
        edges,truth_labels=graph_fn(seed) if name!="physical_field" else graph_fn()
        truth=boundary_edges(edges,truth_labels)
        rng=np.random.default_rng(30000+seed)
        clean_states=np.where(truth_labels==1,0.5,-0.5)+rng.uniform(-CLEAN_NOISE,CLEAN_NOISE,N)
        noisy_states=np.where(truth_labels==1,0.5,-0.5)+rng.uniform(-NOISY_AMPLITUDE,NOISY_AMPLITUDE,N)
        clean_pred,clean_labels=predict_edges(edges,clean_states,THRESHOLD)
        noisy_pred,_=predict_edges(edges,noisy_states,THRESHOLD)
        shift={f"{q:+.2f}":f1(predict_edges(edges,noisy_states,q)[0],truth)
               for q in (-THRESHOLD_DELTA,THRESHOLD,THRESHOLD_DELTA)}
        shuffled=truth_labels.copy(); np.random.default_rng(40000+seed).shuffle(shuffled)
        shuffle_pred=boundary_edges(edges,shuffled)
        rewired,swap_count=rewire_degree_preserving(edges,50000+seed,REWIRE_SWAPS_PER_EDGE*len(edges))
        rewired_truth=boundary_edges(rewired,truth_labels)
        rewired_pred,_=predict_edges(rewired,clean_states,THRESHOLD)
        rows.append({"seed":seed,"nodes":N,"edges":len(edges),"ground_truth_boundary_edges":len(truth),
          "clean_f1":f1(clean_pred,truth),"noisy_f1":f1(noisy_pred,truth),"threshold_shift_f1":shift,
          "shuffle_control_f1":f1(shuffle_pred,truth),"clean_boundary_density":len(clean_pred)/len(edges),
          "ground_truth_boundary_density":len(truth)/len(edges),"shuffle_boundary_density":len(shuffle_pred)/len(edges),
          "rewire":{"successful_degree_preserving_swaps":swap_count,"edge_count":len(rewired),
                    "rewired_truth_boundary_edges":len(rewired_truth),
                    "rewired_extractor_f1":f1(rewired_pred,rewired_truth),
                    "rewired_boundary_density":len(rewired_truth)/len(rewired)},
          "components":{"positive":components(N,edges,clean_labels,1),"negative":components(N,edges,clean_labels,0)}})
    med=lambda vals:float(np.median(np.asarray(vals,dtype=float)))
    return {"per_seed":rows,"summary":{
      "median_clean_f1":med([r["clean_f1"] for r in rows]),
      "median_noisy_f1":med([r["noisy_f1"] for r in rows]),
      "median_shuffle_control_f1":med([r["shuffle_control_f1"] for r in rows]),
      "median_noisy_threshold_f1":{q:med([r["threshold_shift_f1"][q] for r in rows]) for q in ("-0.10","+0.00","+0.10")},
      "median_clean_boundary_density":med([r["clean_boundary_density"] for r in rows]),
      "median_ground_truth_boundary_density":med([r["ground_truth_boundary_density"] for r in rows]),
      "median_rewired_boundary_density":med([r["rewire"]["rewired_boundary_density"] for r in rows]),
      "median_rewired_extractor_f1":med([r["rewire"]["rewired_extractor_f1"] for r in rows]),
      "median_shuffle_gap":med([r["clean_f1"]-r["shuffle_control_f1"] for r in rows])}}

def main():
    domains={"physical_field":one_domain("physical_field",physical_graph),
             "information_network":one_domain("information_network",sbm_graph),
             "synthetic_ai_state_graph":one_domain("synthetic_ai_state_graph",ai_graph)}
    homogeneous={}
    for name,fn in (("physical_field",physical_graph),("information_network",lambda:sbm_graph(0)),
                    ("synthetic_ai_state_graph",lambda:ai_graph(0))):
        edges,_=fn(); pred,_=predict_edges(edges,np.full(N,-0.5),THRESHOLD)
        homogeneous[name]={"predicted_boundary_edges":len(pred),"pass":len(pred)==0}
    criteria={}
    for name,d in domains.items():
        s=d["summary"]
        criteria[name]={"clean_pass":s["median_clean_f1"]>=0.90,
          "noise_pass":s["median_noisy_f1"]>=0.80,
          "shuffle_separation_pass":s["median_shuffle_gap"]>=0.25,
          "homogeneous_control_pass":homogeneous[name]["pass"]}
    print(json.dumps({"experiment":"Ω-BOUNDARY-TRANSFER-017","date":"2027-01-01","status":"executed",
      "claim_scope":"measurement transfer only; no shared physical/dynamical law implied",
      "protocol":{"nodes_per_domain":N,"seeds":SEEDS,"threshold":THRESHOLD,"threshold_delta":THRESHOLD_DELTA,
        "clean_bounded_noise":CLEAN_NOISE,"noisy_bounded_noise":NOISY_AMPLITUDE,
        "rewiring":"degree-preserving double-edge swaps; five successful swaps per original edge",
        "primary_metric":"edge-boundary F1 against independently generated ground-truth boundary edges",
        "decision_criteria":{"median_clean_f1":">=0.90","median_noisy_f1":">=0.80",
          "median_shuffle_gap":">=0.25","homogeneous_boundary_edges":"0"}},
      "domains":domains,"homogeneous_controls":homogeneous,"criteria":criteria,
      "overall_pass":all(all(v.values()) for v in criteria.values()),
      "limitations":["All three domains are synthetic graph benchmarks, including the physical-field lattice.",
        "Node-state values encode known binary labels; this tests extraction/measurement transfer, not discovery of latent states.",
        "Graph generators and partitions differ; node count is matched but degree distributions are not.",
        "Component counts use ordinary graph connectivity; no physical embedding or contour length is inferred.",
        "Degree-preserving rewiring changes graph topology; ground truth is recomputed on the rewired edge set.",
        "Ten seeds are exploratory; results do not establish universal transfer to real materials, information systems or deployed AI."]},
      ensure_ascii=False,indent=2))

if __name__=="__main__": main()
