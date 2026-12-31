#!/usr/bin/env python3
"""Ω-MULTIBOUNDARY-004: 2D excursion-set component count.
Synthetic scalar field, standard library only; not a physical optics simulation.
"""
from __future__ import annotations
import json, math

DOMAIN = 5.0
SIGMA = 1.0
DISTANCES = (1.6, 2.0, 2.4, 2.8, 3.2)
THRESHOLDS = (0.3, 0.5, 0.7, 0.9)
GRID_SIZES = (81, 101, 151, 201, 301, 401)


def intensity(x: float, y: float, d: float) -> float:
    left = math.exp(-(((x+d/2)**2+y*y)/(SIGMA**2)))
    right = math.exp(-(((x-d/2)**2+y*y)/(SIGMA**2)))
    return left + right


def component_count(d: float, q: float, n: int, connectivity: int = 4) -> int:
    if connectivity not in (4, 8):
        raise ValueError("connectivity must be 4 or 8")
    step = 2.0*DOMAIN/(n-1)
    mask = []
    for j in range(n):
        y = -DOMAIN+j*step
        row = []
        for i in range(n):
            x = -DOMAIN+i*step
            row.append(intensity(x,y,d) >= q)
        mask.append(row)
    if connectivity == 4:
        offsets = ((-1,0),(1,0),(0,-1),(0,1))
    else:
        offsets = tuple((dx,dy) for dx in (-1,0,1) for dy in (-1,0,1) if (dx,dy)!=(0,0))
    seen = set()
    count = 0
    for j in range(n):
        for i in range(n):
            if not mask[j][i] or (i,j) in seen:
                continue
            count += 1
            stack = [(i,j)]
            seen.add((i,j))
            while stack:
                x0,y0 = stack.pop()
                for dx,dy in offsets:
                    x1,y1=x0+dx,y0+dy
                    if 0<=x1<n and 0<=y1<n and mask[y1][x1] and (x1,y1) not in seen:
                        seen.add((x1,y1))
                        stack.append((x1,y1))
    return count


def main() -> None:
    threshold_table = {
        str(q): [component_count(d,q,151,4) for d in DISTANCES]
        for q in THRESHOLDS
    }
    resolution_table = {
        str(n): [component_count(d,0.5,n,4) for d in DISTANCES]
        for n in GRID_SIZES
    }
    expected = [1,1,2,2,2]
    assert threshold_table["0.5"] == expected
    assert all(values == expected for values in resolution_table.values())
    result = {
        "experiment":"Ω-MULTIBOUNDARY-004",
        "status":"synthetic_2d_scalar_field_model_check_not_physical_optics",
        "model":"sum of two 2D Gaussian intensity profiles",
        "domain_half_width":DOMAIN,"sigma":SIGMA,
        "distances":list(DISTANCES),"thresholds":list(THRESHOLDS),
        "threshold_component_counts_4_connected":threshold_table,
        "resolution_component_counts_q_0_5_4_connected":resolution_table,
        "checks":{"q_0_5_split_sequence_is_1_1_2_2_2":True,
                  "same_sequence_all_tested_grid_sizes":True},
        "interpretation":[
          "A 2D superlevel set can change from one connected component to two.",
          "The split distance depends on the selected threshold.",
          "The tested component count is stable across the tested grid sizes.",
          "This is a synthetic scalar-field model, not a full wave-optics simulation."
        ]
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
