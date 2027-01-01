"""Ω-FIELD v1.4: observation ledger separated from interpretation.

The ledger never deletes an entity and never converts a missing detection into
physical disappearance. It records only what the detector reported. Candidate
links are hypotheses with transparent descriptive distances, not verdicts.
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
class Event:
    frame: int
    event_type: str
    subject_id: str
    observation_id: Optional[str]
    fact: str
    interpretation: str = "NONE"

def build_ledger(frames):
    """Record detector reports only; frames are consecutive lists of observations."""
    events, seen_ids = [], set()
    for frame, observations in enumerate(frames):
        current = {o.observation_id for o in observations}
        if len(current) != len(observations):
            raise ValueError("observation_id must be unique within a frame")
        for o in observations:
            if o.frame != frame:
                raise ValueError("Observation.frame must match its frame index")
            if o.observation_id in seen_ids:
                raise ValueError("observation_id must be globally unique")
            seen_ids.add(o.observation_id)
            events.append(Event(frame, "OBSERVED", o.observation_id,
                                o.observation_id, "Detector reported this observation."))
    return events

def candidate_links(previous, current, position_scale=1.0):
    """Rank possible links descriptively; never promote one to physical identity."""
    out = []
    for old in previous:
        for new in current:
            parts = [abs(new.x - old.x) / max(position_scale, 1e-12)]
            if old.mass is not None and new.mass is not None and old.mass > 0 and new.mass > 0:
                parts.append(abs(math.log(new.mass / old.mass)))
            if old.width is not None and new.width is not None:
                parts.append(abs(new.width - old.width))
            out.append({
                "from_observation": old.observation_id,
                "to_observation": new.observation_id,
                "descriptive_distance": sum(parts),
                "status": "HYPOTHESIS_ONLY",
                "physical_identity_claim": False
            })
    return sorted(out, key=lambda x: x["descriptive_distance"])

def frame_report(previous, current):
    """Absence/presence report. Absence is not a physical disappearance claim."""
    events = []
    for old in previous:
        events.append({
            "subject_observation": old.observation_id,
            "status": "NOT_OBSERVED_IN_CURRENT_FRAME",
            "fact": "No corresponding detection is asserted in this frame.",
            "physical_disappearance": "NOT_ESTABLISHED"
        })
    for new in current:
        events.append({
            "subject_observation": new.observation_id,
            "status": "OBSERVED_IN_CURRENT_FRAME",
            "fact": "Detector reported this observation.",
            "physical_origin": "UNKNOWN"
        })
    return events

def self_test():
    a = Observation(0, "obs-A0", -1.0, 1.0, .5)
    b = Observation(1, "obs-B1", 0.0, 1.0, .5)
    ledger = build_ledger([[a], [b]])
    report = frame_report([a], [])
    links = candidate_links([a], [b])
    assert len(ledger) == 2
    assert report[0]["status"] == "NOT_OBSERVED_IN_CURRENT_FRAME"
    assert report[0]["physical_disappearance"] == "NOT_ESTABLISHED"
    assert links[0]["status"] == "HYPOTHESIS_ONLY"
    assert links[0]["physical_identity_claim"] is False
    try:
        build_ledger([[a], [a]])
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate observation IDs must be rejected")
    return {"ledger_events": len(ledger), "absence_is_not_disappearance": True,
            "candidate_link_is_not_identity": True, "duplicate_ids_rejected": True}

if __name__ == "__main__":
    print(json.dumps(self_test(), indent=2))
