"""Ω-FIELD v1.8 — multi-feature relation evidence benchmark.
Synthetic benchmark only. Candidate links are not physical relations.
"""
from __future__ import annotations
import json, math, random, statistics
from dataclasses import dataclass

@dataclass(frozen=True)
class Obs:
    frame:int; oid:str; entity:str|None; x:float; mass:float; width:float

def build(seed, frames=24, entities=3, noise=.12, miss=.08, false_rate=.25,
          scale=1.0, shuffle_motion=False):
    r=random.Random(seed)
    specs=[(f"E{j}",r.uniform(-4,4),r.uniform(-.22,.22),
            r.uniform(.65,1.5),r.uniform(.35,.9)) for j in range(entities)]
    out=[]
    for t in range(frames):
        row=[]
        for eid,x0,v,m,w in specs:
            if r.random()<miss: continue
            xx=x0+v*t*scale+r.gauss(0,noise)
            if shuffle_motion: xx=r.uniform(-8,8)
            mm=max(.03,m+r.gauss(0,.04)); ww=max(.03,w+r.gauss(0,.03))
            if shuffle_motion: mm=r.uniform(.2,1.8); ww=r.uniform(.2,1.0)
            row.append(Obs(t,f"{eid}_{t}",eid,xx,mm,ww))
        nf=sum(r.random()<min(.9,false_rate) for _ in range(entities))
        for k in range(nf):
            row.append(Obs(t,f"F{t}_{k}",None,r.uniform(-8,8),
                           r.uniform(.2,1.8),r.uniform(.2,1.0)))
        out.append(row)
    return out

def _velocity(obs, lookup):
    prev=lookup.get((obs.entity,obs.frame-1))
    return None if prev is None else obs.x-prev.x

def candidate_edges(frames, distance_gate=1.0, velocity_gate=.45,
                    mass_log_gate=.45, width_log_gate=.5,
                    min_score=.58, ambiguity_band=.08):
    allobs=[o for row in frames for o in row]
    lookup={(o.entity,o.frame):o for o in allobs if o.entity is not None}
    pred=[]; truth=set()
    for a in allobs:
        for b in allobs:
            dt=b.frame-a.frame
            if not (0<dt<=2): continue
            if a.entity is not None and a.entity==b.entity: truth.add((a.oid,b.oid))
            dx=abs(b.x-a.x)
            ds=math.exp(-dx/(distance_gate*dt))
            va=_velocity(a,lookup); vb=_velocity(b,lookup)
            motion=.5 if va is None or vb is None else math.exp(-abs(va-vb)/(velocity_gate+1e-9))
            ms=math.exp(-abs(math.log(b.mass/a.mass))/(mass_log_gate+1e-9))
            ws=math.exp(-abs(math.log(b.width/a.width))/(width_log_gate+1e-9))
            score=.25*(ds+motion+ms+ws)
            if score>=min_score: pred.append((a.oid,b.oid,score))
    pset={(a,b) for a,b,_ in pred}
    tp=len(pset&truth); fp=len(pset-truth); fn=len(truth-pset)
    return {"tp":tp,"fp":fp,"fn":fn,"predicted":len(pset),"truth":len(truth),
            "precision":tp/max(1,tp+fp),"recall":tp/max(1,tp+fn),
            "false_fraction":fp/max(1,tp+fp),
            "abstention_band_edges":sum(abs(s-min_score)<=ambiguity_band for _,_,s in pred)}

def benchmark(seeds=40):
    rows=[]
    for name,noise,miss,fr in [("clean",.04,.02,.05),("noisy",.18,.10,.25),("severe",.35,.18,.4)]:
        for scale in (.5,1.0,2.0):
            real=[]; neg=[]
            for s in range(seeds):
                real.append(candidate_edges(build(2000+s,noise=noise,miss=miss,false_rate=fr,scale=scale)))
                neg.append(candidate_edges(build(9000+s,noise=noise,miss=miss,false_rate=fr,scale=scale,shuffle_motion=True)))
            avg=lambda k,x: statistics.mean(z[k] for z in x)
            rows.append({"scenario":name,"scale":scale,"runs":seeds,
                "precision":avg("precision",real),"recall":avg("recall",real),
                "false_fraction":avg("false_fraction",real),
                "candidate_edges":avg("predicted",real),
                "negative_control_candidate_edges":avg("predicted",neg),
                "negative_control_precision":avg("precision",neg),
                "abstention_band_edges":avg("abstention_band_edges",real)})
    return {"version":"1.8","benchmark":"synthetic relation-evidence","rows":rows,
            "limits":["Synthetic identity ground truth is not physical causality.",
            "Fixed equal weights; no per-regime tuning.",
            "Scale is a controlled motion multiplier, not universal physical scale.",
            "Negative control randomizes positions and mass/width, not a complete null model.",
            "Candidate edges remain hypotheses, never facts."]}

def self_test():
    m=candidate_edges(build(77,frames=12,entities=2,noise=.01,miss=0,false_rate=0),min_score=.5)
    n=candidate_edges(build(77,frames=12,entities=2,noise=.01,miss=0,false_rate=0,shuffle_motion=True),min_score=.9)
    assert m["tp"]>0 and m["recall"]>0
    assert 0<=m["precision"]<=1 and 0<=m["recall"]<=1
    return {"positive_control_true_edges":m["truth"],"positive_control_detected":m["tp"],
            "negative_control_detected":n["predicted"],"metrics_bounded":True}
if __name__=="__main__":
    print(json.dumps({"self_test":self_test(),"benchmark":benchmark()},indent=2))
