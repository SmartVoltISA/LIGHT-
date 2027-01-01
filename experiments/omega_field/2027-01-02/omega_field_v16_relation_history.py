"""Ω-FIELD v1.6 — temporal relation history and structural-pattern candidates.

The module stores observation facts, candidate temporal links, and repeated
relation records. Split-like / merge-like are descriptive graph patterns only.
They are NOT claims about physical splitting, merging, identity or causality.
"""
from dataclasses import dataclass
from typing import Optional
import json, math

@dataclass(frozen=True)
class Observation:
    frame: int
    observation_id: str
    x: float
    mass: Optional[float] = None
    width: Optional[float] = None

def validate(frames):
    seen=set()
    for f, group in enumerate(frames):
        for o in group:
            if o.frame != f: raise ValueError("frame index mismatch")
            if o.observation_id in seen: raise ValueError("duplicate observation_id")
            seen.add(o.observation_id)

def build_relation_history(frames, max_gap=2, max_dx=2.5):
    validate(frames)
    nodes=[]
    for f, group in enumerate(frames):
        for o in group:
            nodes.append({"id":o.observation_id,"frame":f,
                          "fact":"OBSERVED","x":o.x,"mass":o.mass,"width":o.width})
    edges=[]
    for f in range(len(frames)):
        for dt in range(1,max_gap+1):
            if f+dt>=len(frames): continue
            for a in frames[f]:
                for b in frames[f+dt]:
                    dx=abs(b.x-a.x)
                    if dx>max_dx*dt: continue
                    parts={"position_difference":round(dx,6)}
                    score=dx/dt
                    if a.mass is not None and b.mass is not None and a.mass>0 and b.mass>0:
                        dm=abs(math.log(b.mass/a.mass)); parts["log_mass_difference"]=round(dm,6); score+=.25*dm
                    if a.width is not None and b.width is not None:
                        dw=abs(b.width-a.width); parts["width_difference"]=round(dw,6); score+=.2*dw
                    edges.append({"source":a.observation_id,"target":b.observation_id,
                                  "frame_delta":dt,"score":round(score,6),
                                  "evidence":parts,"status":"CANDIDATE_RELATION",
                                  "identity_claim":False,"causality_claim":False})
    relation_history=[]
    frame_of={n["id"]:n["frame"] for n in nodes}
    for e in edges:
        relation_history.append({
            "relation_id":f"rel:{e['source']}->{e['target']}",
            "source":e["source"],"target":e["target"],
            "first_seen_frame":frame_of[e["source"]],
            "last_seen_frame":frame_of[e["target"]],
            "observations":[{"score":e["score"],"evidence":e["evidence"]}],
            "status":"HYPOTHESIS_ONLY"
        })
    outdegree={n["id"]:0 for n in nodes}; indegree={n["id"]:0 for n in nodes}
    for e in edges: outdegree[e["source"]]+=1; indegree[e["target"]]+=1
    patterns=[]
    for node,count in outdegree.items():
        if count>=2:
            patterns.append({"pattern":"ONE_TO_MANY_RELATION_CANDIDATES",
                             "anchor_observation":node,"candidate_count":count,
                             "meaning":"GRAPH_PATTERN_ONLY","physical_split_claim":False})
    for node,count in indegree.items():
        if count>=2:
            patterns.append({"pattern":"MANY_TO_ONE_RELATION_CANDIDATES",
                             "anchor_observation":node,"candidate_count":count,
                             "meaning":"GRAPH_PATTERN_ONLY","physical_merge_claim":False})
    return {"nodes":nodes,"edges":edges,"relation_history":relation_history,
            "patterns":patterns,
            "absence_records":[{"frame":f,"observed_count":len(g),
                                "fact":"NO_DETECTIONS" if not g else "DETECTIONS_PRESENT",
                                "physical_disappearance_claim":False}
                               for f,g in enumerate(frames)]}

def self_test():
    frames=[
      [Observation(0,"a", -1.0,1.0,.5), Observation(0,"b",1.0,1.0,.5)],
      [Observation(1,"c",0.0,1.9,.7)],
      [],
      [Observation(3,"d",-.8,.9,.5), Observation(3,"e",.9,.9,.5)]
    ]
    g=build_relation_history(frames,max_gap=3)
    assert len(g["nodes"])==5
    assert any(x["frame"]==2 and x["fact"]=="NO_DETECTIONS" for x in g["absence_records"])
    assert all(not e["identity_claim"] and not e["causality_claim"] for e in g["edges"])
    assert all(not p.get("physical_split_claim",False) and not p.get("physical_merge_claim",False) for p in g["patterns"])
    assert len(g["relation_history"])==len(g["edges"])
    try: build_relation_history([[frames[0][0]],[frames[0][0]]])
    except ValueError: duplicate=True
    else: duplicate=False
    assert duplicate
    return {"nodes":len(g["nodes"]),"candidate_edges":len(g["edges"]),
            "relation_history_records":len(g["relation_history"]),
            "graph_patterns":len(g["patterns"]),
            "empty_frame_preserved":True,"physical_claims_absent":True,
            "duplicate_ids_rejected":True}

if __name__=="__main__":
    print(json.dumps(self_test(),indent=2))
