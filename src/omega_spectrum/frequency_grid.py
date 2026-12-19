"""Finite logarithmic frequency grids with explicit endpoint semantics."""
import math

def logarithmic_grid(f_min_hz, f_max_hz, points_per_decade=12):
    if isinstance(f_min_hz, bool) or isinstance(f_max_hz, bool) or not math.isfinite(f_min_hz) or not math.isfinite(f_max_hz):
        raise ValueError("frequency bounds must be finite numbers")
    if f_min_hz <= 0 or f_max_hz < f_min_hz:
        raise ValueError("require 0 < f_min_hz <= f_max_hz")
    if not isinstance(points_per_decade, int) or isinstance(points_per_decade, bool) or points_per_decade < 1:
        raise ValueError("points_per_decade must be a positive integer")
    if f_min_hz == f_max_hz:
        return [float(f_min_hz)]
    decades = math.log10(f_max_hz / f_min_hz)
    n = max(1, math.ceil(decades * points_per_decade))
    lo, hi = math.log10(f_min_hz), math.log10(f_max_hz)
    values = [10 ** (lo + (hi-lo)*i/n) for i in range(n+1)]
    values[0], values[-1] = float(f_min_hz), float(f_max_hz)
    return values

def grid_from_registry_band(registry, band, finite_upper_hz=None, points_per_decade=12):
    rows = [x for x in registry.get("coverage", []) if x.get("band") == band]
    if len(rows) != 1:
        raise ValueError("unknown or duplicated band: " + str(band))
    row = rows[0]
    upper = row.get("frequency_max_hz")
    if upper is None:
        upper = finite_upper_hz
    elif finite_upper_hz is not None:
        upper = min(float(upper), float(finite_upper_hz))
    if upper is None:
        raise ValueError("open-ended band requires an explicit finite_upper_hz")
    return logarithmic_grid(float(row["frequency_min_hz"]), float(upper), points_per_decade)
