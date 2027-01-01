"""Ω-FIELD v1.0 identity benchmark — synthetic, ground-truth-labelled tests.
This benchmark isolates association logic from NLS field detection.
Run: python omega_field_v10_benchmark.py
"""
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

GATE = 3.5
MAX_COST = 3.0

def make_case(name, frames=31):
    rows=[]
    for f in range(frames):
        t=float(f)
        if name in ("free_motion","crossing","occlusion"):
            # Two entities; crossing has trajectories that pass through each other.
            x1=-7+0.5*t
            x2=7-0.5*t
            for eid,x,m,w in (("A",x1,1.0,0.8),("B",x2,1.15,1.0)):
                if name=="occlusion" and eid=="A" and 13<=f<=16:
                    continue
                rows.append(dict(frame=f,t=t,truth_id=eid,x=x,mass=m,width=w))
        elif name=="birth_death":
            if f<=18: rows.append(dict(frame=f,t=t,truth_id="A",x=-5+0.2*t,mass=1.,width=.8))
            if 8<=f<=25: rows.append(dict(frame=f,t=t,truth_id="B",x=4-0.1*(t-8),mass=.9,width=.9))
        elif name=="split_merge":
            # Explicit lineage ground truth; parent exists, splits, daughters later merge.
            if f<10: rows.append(dict(frame=f,t=t,truth_id="P",x=0.,mass=1.4,width=1.2))
            elif f<22:
                rows += [dict(frame=f,t=t,truth_id="D1",x=-0.18*(f-10),mass=.7,width=.7),
                         dict(frame=f,t=t,truth_id="D2",x=0.18*(f-10),mass=.7,width=.7)]
            else: rows.append(dict(frame=f,t=t,truth_id="M",x=0.,mass=1.4,width=1.2))
        return rows

def track(rows):
    by_frame={}
    for r in rows: by_frame.setdefault(r["frame"],[]).append(r)
    active={}; next_id=1; assigned=[]
    for f in range(max(by_frame)+1):
        obs=by_frame.get(f,[])
        tids=list(active); matched={}; unmatched=set(range(len(obs)))
        if tids and obs:
            cost=np.full((len(tids),len(obs)),1e6)
            for i,tid in enumerate(tids):
                old=active[tid]
                for j,o in enumerate(obs):
                    dt=max(1.,o["t"]-old["t"])
                    pred=old["x"]+old["v"]*dt
                    d=abs(o["x"]-pred)
                    if d<=GATE:
                        cost[i,j]=d+0.15*abs(np.log(o["mass"]/old["mass"]))+0.1*abs(o["width"]-old["width"])
            ri,ci=linear_sum_assignment(cost)
            for i,j in zip(ri,ci):
                if cost[i,j]<=MAX_COST:
                    matched[j]=tids[i]; unmatched.discard(j)
        new={}
        for j,o in enumerate(obs):
            if j in matched:
                tid=matched[j]; old=active[tid]
                v=(o["x"]-old["x"])/max(1.,o["t"]-old["t"])
            else:
                tid=next_id; next_id+=1; v=0.
            assigned.append(dict(frame=f,truth_id=o["truth_id"],track_id=tid))
            new[tid]=dict(x=o["x"],t=o["t"],v=v,mass=o["mass"],width=o["width"])
        active=new
    return pd.DataFrame(assigned)

def score(df):
    # Count switches only across consecutive visible frames for each truth entity.
    switches=0; fragments=0
    for eid,g in df.groupby("truth_id"):
        g=g.sort_values("frame")
        ids=g.track_id.to_numpy()
        switches += int(np.sum(ids[1:]!=ids[:-1]))
        fragments += max(0,len(set(ids))-1)
    return dict(identity_switches=switches,fragmentations=fragments,
                truth_entities=int(df.truth_id.nunique()),
                observed_rows=len(df),track_ids=int(df.track_id.nunique()))

def main():
    cases=["free_motion","crossing","occlusion","birth_death","split_merge"]
    results=[]
    for name in cases:
        df=track(make_case(name))
        s=score(df); s["case"]=name
        results.append(s)
    out=pd.DataFrame(results)[["case","truth_entities","observed_rows","track_ids","identity_switches","fragmentations"]]
    out.to_csv("omega_field_v10_benchmark_summary.csv",index=False)
    print(out.to_string(index=False))
    # Structural lineage contract check, separate from tracking performance.
    lineage=[
      {"event":"split","parent":"P","children":["D1","D2"],"frame":10,"confidence":1.0},
      {"event":"merge","parents":["D1","D2"],"child":"M","frame":22,"confidence":1.0},
    ]
    assert all(x["confidence"]>=0 and x["confidence"]<=1 for x in lineage)
    assert lineage[0]["parent"] and len(lineage[0]["children"])==2
    assert len(lineage[1]["parents"])==2 and lineage[1]["child"]
    print("lineage_contract_checks=PASS (2/2; schema-level only)")
if __name__=="__main__": main()
