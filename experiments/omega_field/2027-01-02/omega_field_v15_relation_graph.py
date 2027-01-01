"""Ω-FIELD v1.5 — observation history and relation graph.

Facts are immutable observation records. Edges are explicitly labelled as
candidate relations; they do not assert physical identity, causation, split,
or merge. Missing detections are recorded as observation gaps only.
"""
from dataclasses import dataclass
from typing import Optional
import json
import math

@dataclass(frozen=True)
class Observation:
    frame: int
    observation_id: str
    x: float
    mass: Optional[float] = None
    width: Optional[float] = None

@dataclass(frozen=True)
class RelationCandidate:
    source_observation: str
    target_observation: str
    frame_delta: int
    relation_type: str
    descriptive_distance: float
    evidence: dict
    status: str = "HYPOTHESIS_ONLY"
    physical_identity_claim: bool = False
    causal_claim: bool = False

def validate_observations(frames):
    seen = set()
    for frame, obs_list in enumerate(frames):
        for o in obs_list:
            if o.frame != frame:
                raise ValueError("frame index mismatch")
            if o.observation_id in seen:
                raise ValueError("observation_id must be globally unique")
            seen.add(o.observation_id)
    return seen

def observation_ledger(frames):
    validate_observations(frames)
    return [
        {"frame": f, "observation_id": o.observation_id,
         "fact": "Detector reported an observation at this frame.",
         "measured": {"x": o.x, "mass": o.mass, "width": o.width}}
        for f, group in enumerate(frames) for o in group
    ]

def relation_candidates(frames, max_frame_gap=3, position_scale=1.0,
                        max_distance=4.0):
    """Generate links between nearby observations, without selecting a winner."""
    all_obs = [o for group in frames for o in group]
    edges = []
    for i, a in enumerate(all_obs):
        for b in all_obs[i+1:]:
            dt = b.frame - a.frame
            if dt <= 0 or dt > max_frame_gap:
                continue
            dx = abs(b.x-a.x)/max(position_scale, 1e-12)
            terms = {"normalized_position_difference": dx}
            distance = dx
            if a.mass is not None and b.mass is not None and a.mass > 0 and b.mass > 0:
                dm = abs(math.log(b.mass/a.mass))
                terms["absolute_log_mass_ratio"] = dm
                distance += 0.35*dm
            if a.width is not None and b.width is not None:
                dw = abs(b.width-a.width)
                terms["absolute_width_difference"] = dw
                distance += 0.25*dw
            if distance <= max_distance:
                edges.append(RelationCandidate(
                    a.observation_id, b.observation_id, dt,
                    "TEMPORAL_PROXIMITY_CANDIDATE", round(distance, 6), terms
                ))
    return edges

def frame_presence_report(frames):
    """Reports only observed / not observed; never asserts physical existence."""
    return [
        {"frame": f, "observed_count": len(group),
         "observation_ids": [o.observation_id for o in group],
         "physical_interpretation": "NOT_ASSERTED"}
        for f, group in enumerate(frames)
    ]

def graph_summary(frames, edges):
    nodes = sum(len(x) for x in frames)
    return {
        "observation_nodes": nodes,
        "candidate_relation_edges": len(edges),
        "edge_semantics": "candidate temporal proximity only",
        "identity_continuity_proven": False,
        "split_merge_proven": False,
        "causality_proven": False
    }

def self_test():
    frames = [
        [Observation(0, "o0-A", -1.0, 1.0, .5),
         Observation(0, "o0-B",  1.0, 1.0, .5)],
        [Observation(1, "o1-C",  0.0, 1.8, .7)],
        [],
        [Observation(3, "o3-D", -.8, .9, .5),
         Observation(3, "o3-E",  .9, .9, .5)]
    ]
    ledger = observation_ledger(frames)
    edges = relation_candidates(frames, max_frame_gap=3, max_distance=4.0)
    summary = graph_summary(frames, edges)
    assert len(ledger) == 5
    assert frame_presence_report(frames)[2]["observed_count"] == 0
    assert edges and all(e.status == "HYPOTHESIS_ONLY" for e in edges)
    assert all(not e.physical_identity_claim and not e.causal_claim for e in edges)
    assert not summary["identity_continuity_proven"]
    assert not summary["split_merge_proven"]
    try:
        observation_ledger([[frames[0][0]], [frames[0][0]]])
    except ValueError:
        duplicate_rejected = True
    else:
        duplicate_rejected = False
    assert duplicate_rejected
    return {"observation_nodes": summary["observation_nodes"],
            "candidate_edges": summary["candidate_relation_edges"],
            "gap_recorded_without_disappearance_claim": True,
            "no_identity_or_causality_claims": True,
            "duplicate_ids_rejected": duplicate_rejected}

if __name__ == "__main__":
    print(json.dumps(self_test(), indent=2))
