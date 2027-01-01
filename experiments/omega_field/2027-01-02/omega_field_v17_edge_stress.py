"""Ω-FIELD v1.7 — candidate-edge stress benchmark with negative control.

Ground truth exists only in this synthetic benchmark. Candidate edges are
proximity-based temporal links; they are not physical identity or causality.
"""
from __future__ import annotations
import json, random, statistics
from dataclasses import dataclass

@dataclass(frozen=True)
class Obs:
    frame: int
    oid: str
    x: float
    mass: float
    width: float
    truth: str | None

def make_sequence(seed: int, frames=18, entities=3, noise=.12,
                  miss=.08, false_rate=.25, randomize_positions=False):
    rng=random.Random(seed)
    base=[(i, rng.uniform(-3,3), rng.uniform(.7,1.4), rng.uniform(.35,.8),
           rng.uniform(-.22,.22)) for i in range(entities)]
    result=[]
    for f in range(frames):
        group=[]
        for j,x0,m,w,v in base:
            if rng.random()<miss: continue
            x=x0+v*f+rng.gauss(0,noise)
            if randomize_positions: x=rng.uniform(-8,8)
            group.append(Obs(f,f"e{j}_f{f}",x,max(.05,m+rng.gauss(0,.06)),
                             max(.05,w+rng.gauss(0,.04)),f"e{j}"))
        nfalse=sum(rng.random()<false_rate*entities/4 for _ in range(4))
        for k in range(nfalse):
            group.append(Obs(f,f"z{f}_{k}",rng.uniform(-8,8),
                             rng.uniform(.2,1.8),rng.uniform(.2,1.0),None))
        result.append(group)
    return result

def evaluate(frames, max_dx=1.0, max_gap=1):
    obs=[o for g in frames for o in g]
    truth=set()
    for i,a in enumerate(obs):
        if a.truth is None: continue
        for b in obs[i+1:]:
            if b.truth==a.truth and 0 < b.frame-a.frame <= max_gap:
                truth.add((a.oid,b.oid))
    pred=set()
    for i,a in enumerate(obs):
        for b in obs[i+1:]:
            dt=b.frame-a.frame
            if 0<dt<=max_gap and abs(b.x-a.x)<=max_dx*dt:
                pred.add((a.oid,b.oid))
    tp=len(pred & truth); fp=len(pred-truth); fn=len(truth-pred)
    return {"tp":tp,"fp":fp,"fn":fn,
            "precision":tp/(tp+fp) if tp+fp else 0.0,
            "recall":tp/(tp+fn) if tp+fn else 0.0,
            "predicted_edges":len(pred),"true_edges":len(truth),
            "false_edge_fraction":fp/max(1,len(pred))}

def run_benchmark(seeds=40):
    rows=[]
    for scenario,noise,miss,false_rate in [
        ("clean",.04,.02,.05),("noisy",.18,.10,.25),
        ("high_noise",.35,.18,.40)]:
        for threshold in [.5,1.0,1.5,2.5]:
            metrics=[]; controls=[]
            for seed in range(seeds):
                seq=make_sequence(seed+1000,noise=noise,miss=miss,false_rate=false_rate)
                metrics.append(evaluate(seq,max_dx=threshold))
                neg=make_sequence(seed+9000,noise=noise,miss=miss,
                                  false_rate=false_rate,randomize_positions=True)
                controls.append(evaluate(neg,max_dx=threshold))
            rows.append({"scenario":scenario,"max_dx":threshold,"runs":seeds,
                "mean_precision":statistics.mean(x["precision"] for x in metrics),
                "mean_recall":statistics.mean(x["recall"] for x in metrics),
                "mean_false_edge_fraction":statistics.mean(x["false_edge_fraction"] for x in metrics),
                "mean_candidate_edges":statistics.mean(x["predicted_edges"] for x in metrics),
                "negative_control_mean_candidate_edges":statistics.mean(x["predicted_edges"] for x in controls),
                "negative_control_mean_precision":statistics.mean(x["precision"] for x in controls)})
    return {"benchmark":"omega_field_v17_candidate_edge_stress",
            "ground_truth_scope":"synthetic benchmark only","rows":rows,
            "interpretation_limit":"Synthetic edge-detection performance does not establish physical relations."}

def self_test():
    seq=make_sequence(7,frames=8,entities=2,noise=.02,miss=0,false_rate=0)
    m=evaluate(seq,max_dx=1.0)
    assert m["tp"]>0 and m["recall"]>0
    randomized=make_sequence(7,frames=8,entities=2,noise=.02,miss=0,
                             false_rate=0,randomize_positions=True)
    n=evaluate(randomized,max_dx=.1)
    assert n["predicted_edges"]<=m["predicted_edges"]
    out=run_benchmark(seeds=3)
    assert len(out["rows"])==12
    return {"positive_control_true_edges":m["true_edges"],
            "positive_control_detected_edges":m["tp"],
            "negative_control_candidate_edges":n["predicted_edges"],
            "benchmark_rows":len(out["rows"]),
            "claims_limited_to_synthetic_data":True}

if __name__=="__main__":
    result=run_benchmark()
    print(json.dumps({"self_test":self_test(),"benchmark":result},indent=2))
