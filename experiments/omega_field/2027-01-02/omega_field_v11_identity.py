"""Ω-FIELD v1.1 identity memory and lineage benchmark.
Synthetic ground-truth tests; no NLS field detector is involved.
Run: python omega_field_v11_identity.py
"""
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

GATE = 3.5
MAX_COST = 3.0
MAX_GAP = 5

def make_case(name, frames=31):
    rows=[]
    for f in range(frames):
        t=float(f)
        if name in ("free_motion","crossing","occlusion"):
            x1=-7+0.5*t; x2=7-0.5*t
            for eid,x,m,w in (("A",x1,1.0,.8),("B",x2,1.15,1.0)):
                if name=="occlusion" and eid=="A" and 13<=f<=16:
                    continue
                rows.append(dict(frame=f,t=t,truth_id=eid,x=x,mass=m,width=w))
        elif name=="birth_death":
            if f<=18: rows.append(dict(frame=f,t=t,truth_id="A",x=-5+.2*t,mass=1.,width=.8))
            if 8<=f<=25: rows.append(dict(frame=f,t=t,truth_id="B",x=4-.1*(t-8),mass=.9,width=.9))
        elif name=="split_merge":
            if f<10: rows.append(dict(frame=f,t=t,truth_id="P",x=0.,mass=1.4,width=1.2))
            elif f<22:
                rows += [dict(frame=f,t=t,truth_id="D1",x=-.18*(f-10),mass=.7,width=.7),
                         dict(frame=f,t=t,truth_id="D2",x=.18*(f-10),mass=.7,width=.7)]
            else: rows.append(dict(frame=f,t=t,truth_id="M",x=0.,mass=1.4,width=1.2))
    return rows

def run_tracker(rows):
    by_frame={}
    for r in rows: by_frame.setdefault(r["frame"],[]).append(r)
    active={}; dormant={}; next_id=1; records=[]; events=[]
    for frame in range(max(by_frame)+1):
        obs=by_frame.get(frame,[])
        pool={**dormant,**active}
        tids=list(pool)
        forced_new=set()
        lineage=None
        retired=set()

        # Candidate split: one active component becomes two nearby observations.
        if len(active)==1 and len(obs)>=2:
            pid,parent=next(iter(active.items()))
            near=sorted(enumerate(obs),key=lambda z:abs(z[1]["x"]-parent["x"]))[:2]
            ratio=sum(o["mass"] for _,o in near)/(parent["mass"]+1e-12)
            if max(abs(o["x"]-parent["x"]) for _,o in near)<=2*GATE and .55<=ratio<=1.45:
                forced_new={j for j,_ in near}
                lineage=("split",[pid],[j for j,_ in near],float(np.exp(-abs(np.log(ratio)))))
                retired.add(pid)

        # Candidate merge: two active components become one nearby observation.
        elif len(active)>=2 and len(obs)==1:
            child=obs[0]
            near=sorted(active.items(),key=lambda z:abs(z[1]["x"]-child["x"]))[:2]
            ratio=child["mass"]/(sum(p["mass"] for _,p in near)+1e-12)
            if max(abs(p["x"]-child["x"]) for _,p in near)<=2*GATE and .55<=ratio<=1.45:
                forced_new={0}
                lineage=("merge",[pid for pid,_ in near],[0],float(np.exp(-abs(np.log(ratio)))))
                retired.update(pid for pid,_ in near)

        # Lineage transitions retire old identities; descendants receive new IDs.
        for tid in retired:
            pool.pop(tid, None)
        tids=list(pool)

        # Global one-to-one assignment, including dormant tracks within MAX_GAP.
        cost=np.full((len(tids),len(obs)),1e6)
        for i,tid in enumerate(tids):
            old=pool[tid]
            dt=frame-old["last_frame"]
            predicted=old["x"]+old["v"]*dt
            for j,o in enumerate(obs):
                if j in forced_new or dt>MAX_GAP: continue
                distance=abs(o["x"]-predicted)
                if distance<=GATE:
                    cost[i,j]=(distance + .15*abs(np.log(o["mass"]/old["mass"]))
                               + .10*abs(o["width"]-old["width"]))
        matched={}
        if len(tids) and len(obs):
            ri,ci=linear_sum_assignment(cost)
            for i,j in zip(ri,ci):
                if cost[i,j]<=MAX_COST: matched[j]=tids[i]

        # Keep unmatched tracks dormant until their bounded memory expires.
        new_dormant={}
        for tid,old in pool.items():
            if tid not in matched.values() and frame-old["last_frame"]<MAX_GAP:
                new_dormant[tid]=old

        new_active={}
        for j,o in enumerate(obs):
            if j in matched:
                tid=matched[j]; old=pool[tid]
                dt=max(1,frame-old["last_frame"])
                velocity=(o["x"]-old["x"])/dt
                row_cost=cost[tids.index(tid)]
                feasible=np.sort(row_cost[row_cost<1e5])
                margin=float(feasible[1]-feasible[0]) if len(feasible)>1 else 1.0
                confidence=float(np.clip(.55+.15*margin,0,.99))
                if dt>1: confidence*=.90
                if len(feasible)>1 and margin<.15: confidence=min(confidence,.50)
                match_status="reidentified" if dt>1 else "matched"
            else:
                tid=next_id; next_id+=1; velocity=0.0
                confidence=.55; match_status="new_track_candidate"
            records.append(dict(frame=frame,truth_id=o["truth_id"],track_id=tid,
                                confidence=confidence,match_status=match_status))
            new_active[tid]=dict(x=o["x"],t=o["t"],v=velocity,mass=o["mass"],
                                 width=o["width"],last_frame=frame)

        if lineage:
            kind,parent_ids,child_indices,confidence=lineage
            child_ids=[next(r["track_id"] for r in reversed(records)
                           if r["frame"]==frame and r["truth_id"]==obs[j]["truth_id"])
                       for j in child_indices]
            events.append(dict(frame=frame,event=kind+"_candidate",
                               parent_ids=";".join(map(str,parent_ids)),
                               child_ids=";".join(map(str,child_ids)),
                               confidence=confidence,status="hypothesis_not_fact"))
        active=new_active
        dormant=new_dormant
    return pd.DataFrame(records),pd.DataFrame(events)

def score(df):
    switches=fragmentations=0
    for _,group in df.groupby("truth_id"):
        ids=group.sort_values("frame").track_id.to_numpy()
        switches+=int(np.sum(ids[1:]!=ids[:-1]))
        fragmentations+=max(0,len(set(ids))-1)
    return dict(identity_switches=switches,fragmentations=fragmentations,
                track_ids=int(df.track_id.nunique()),observations=len(df))

def main():
    cases=["free_motion","crossing","occlusion","birth_death","split_merge"]
    summaries=[]; all_events=[]
    expected={"free_motion":0,"crossing":0,"occlusion":0,"birth_death":0,"split_merge":0}
    for name in cases:
        tracked,events=run_tracker(make_case(name))
        result=score(tracked); result["case"]=name
        summaries.append(result)
        if not events.empty:
            e=events.copy(); e.insert(0,"case",name); all_events.append(e)
        assert result["identity_switches"]==expected[name], (name,result)
        assert result["fragmentations"]==expected[name], (name,result)
    summary=pd.DataFrame(summaries)[["case","observations","track_ids","identity_switches","fragmentations"]]
    summary.to_csv("omega_field_v11_identity_summary.csv",index=False)
    event_table=(pd.concat(all_events,ignore_index=True) if all_events else
                 pd.DataFrame(columns=["case","frame","event","parent_ids","child_ids","confidence","status"]))
    event_table.to_csv("omega_field_v11_lineage_events.csv",index=False)
    assert set(event_table.event)=={"split_candidate","merge_candidate"}
    assert len(event_table)==2
    print(summary.to_string(index=False))
    print("\nLineage hypotheses:")
    print(event_table.to_string(index=False))
    print("\nbenchmark_assertions=PASS (5/5 scenarios; 2 lineage events)")

if __name__=="__main__":
    main()
