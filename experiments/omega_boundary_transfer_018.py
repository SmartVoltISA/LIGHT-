#!/usr/bin/env python3
"""Ω-BOUNDARY-TRANSFER-018: held-out noise-response benchmark.
Synthetic graph benchmark only. Labels are known reference partitions; no physical or deployed-AI data.
"""
import json
import numpy as np

N = 256
TRAIN_SEEDS = list(range(100, 130))
TEST_SEEDS = list(range(200, 250))
NOISE_LEVELS = [round(x, 2) for x in np.arange(0.0, 0.801, 0.05)]
THRESHOLDS = [round(x, 3) for x in np.arange(-0.30, 0.301, 0.025)]

def unique_edges(pairs):
    return sorted({(min(int(a), int(b)), max(int(a), int(b))) for a,b in pairs if a != b})

def physical_graph(seed):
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

def boundary_edges(edges, labels):
    return {(u,v) for u,v in edges if labels[u]!=labels[v]}

def f1(pred, truth):
    if not pred and not truth: return 1.0
    if not pred or not truth: return 0.0
    tp=len(pred & truth); p=tp/len(pred); r=tp/len(truth)
    return 2*p*r/(p+r) if p+r else 0.0

def balanced_accuracy(pred, truth):
    pred=np.asarray(pred,dtype=int); truth=np.asarray(truth,dtype=int)
    tpr=np.mean(pred[truth==1]==1); tnr=np.mean(pred[truth==0]==0)
    return float((tpr+tnr)/2)

def make_state(labels, amplitude, seed, domain_code):
    rng=np.random.default_rng(700000 + domain_code*100000 + seed*31 + int(round(amplitude*1000)))
    return np.where(labels==1,0.5,-0.5)+rng.uniform(-amplitude,amplitude,N)

def graph_for(name, seed):
    return {"physical_field":physical_graph,"information_network":sbm_graph,
            "synthetic_ai_state_graph":ai_graph}[name](seed)

def main():
    output={}
    for domain_code,name in enumerate(("physical_field","information_network","synthetic_ai_state_graph")):
        train_cache={}
        train_graphs={seed:graph_for(name,seed) for seed in TRAIN_SEEDS}
        test_graphs={seed:graph_for(name,seed) for seed in TEST_SEEDS}
        for amp in NOISE_LEVELS:
            scores={q:[] for q in THRESHOLDS}
            for seed,(edges,labels) in train_graphs.items():
                states=make_state(labels,amp,seed,domain_code)
                truth=boundary_edges(edges,labels)
                for q in THRESHOLDS:
                    pred_labels=(states>=q).astype(int)
                    scores[q].append(f1(boundary_edges(edges,pred_labels),truth))
            # Deterministic tie-break: choose threshold closest to zero, then lower numeric threshold.
            best=max(THRESHOLDS,key=lambda q:(float(np.median(scores[q])),-abs(q),-q))
            train_cache[f"{amp:.2f}"]={"selected_threshold":best,
                "calibration_median_f1":float(np.median(scores[best])),
                "calibration_median_f1_at_zero":float(np.median(scores[0.0]))}
        test_rows=[]
        for amp in NOISE_LEVELS:
            q_cal=train_cache[f"{amp:.2f}"]["selected_threshold"]
            f1_fixed=[]; f1_cal=[]; node_ba=[]; node_accuracy=[]
            for seed,(edges,labels) in test_graphs.items():
                states=make_state(labels,amp,seed,domain_code)
                truth=boundary_edges(edges,labels)
                fixed=(states>=0.0).astype(int)
                calibrated=(states>=q_cal).astype(int)
                f1_fixed.append(f1(boundary_edges(edges,fixed),truth))
                f1_cal.append(f1(boundary_edges(edges,calibrated),truth))
                node_ba.append(balanced_accuracy(fixed,labels))
                node_accuracy.append(float(np.mean(fixed==labels)))
            def summary(vals):
                a=np.asarray(vals,dtype=float)
                return {"median":float(np.median(a)),
                        "q25":float(np.quantile(a,.25)),
                        "q75":float(np.quantile(a,.75)),
                        "mean":float(np.mean(a))}
            test_rows.append({"noise_amplitude":amp,"calibrated_threshold":q_cal,
                "fixed_threshold_boundary_f1":summary(f1_fixed),
                "calibrated_threshold_boundary_f1":summary(f1_cal),
                "fixed_threshold_node_balanced_accuracy":summary(node_ba),
                "fixed_threshold_node_accuracy":summary(node_accuracy)})
        output[name]={"nodes":N,"train_seeds":TRAIN_SEEDS,"test_seeds":TEST_SEEDS,
                      "calibration_threshold_grid":THRESHOLDS,
                      "calibration":train_cache,"held_out_test":test_rows}
    # Noise failure point: first tested amplitude where median held-out boundary F1 < .80.
    for name,d in output.items():
        for method,key in (("fixed","fixed_threshold_boundary_f1"),("calibrated","calibrated_threshold_boundary_f1")):
            fail=next((r["noise_amplitude"] for r in d["held_out_test"] if r[key]["median"]<.80),None)
            d.setdefault("first_noise_below_f1_080",{})[method]=fail
    result={"experiment":"Ω-BOUNDARY-TRANSFER-018","date":"2027-01-01",
      "status":"executed","scope":"synthetic held-out noise-response benchmark",
      "protocol":{"nodes_per_domain":N,"training_seeds":TRAIN_SEEDS,"held_out_test_seeds":TEST_SEEDS,
        "noise_amplitudes":NOISE_LEVELS,"state_encoding":"labels mapped to ±0.5 plus seeded uniform noise in [-a,+a]",
        "fixed_threshold":0.0,"calibration":"per-domain, per-noise-level threshold selected on training seeds by median edge-boundary F1; test seeds held out",
        "threshold_grid":THRESHOLDS,"primary_metric":"held-out edge-boundary F1",
        "secondary_metrics":["node balanced accuracy","node accuracy","interquartile range"],
        "decision_note":"No pass threshold is used to declare a universal law; report full response curves and first sampled amplitude below F1=0.80."},
      "domains":output,
      "limitations":["All three substrates are synthetic; the physical-field substrate is a graph lattice, not a calibrated physical field.",
        "Node states encode known binary labels, so this tests robustness of measurement under noise, not discovery of latent states.",
        "Threshold calibration uses supervised ground-truth boundary labels on training seeds and is therefore an optimistic upper-bound diagnostic, not an unsupervised procedure.",
        "Graph degree distributions and partition geometries differ across domains.",
        "Noise is independent bounded uniform node noise; correlated, adversarial and sensor-specific noise are not tested.",
        "Noise transition is sampled on a 0.05 amplitude grid; reported failure points are bracketed to that resolution."]}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__": main()
