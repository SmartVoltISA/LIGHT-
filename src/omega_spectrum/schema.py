"""Dependency-free validation for spectrum registry and experiment records."""
import math
REQUIRED_FIELDS = {"frequency_hz","spectral_amplitude","spectral_phase","bandwidth_hz","polarization","temporal_envelope","pulse_duration_s","peak_intensity_w_m2","incident_energy_j","absorbed_energy_j_or_unknown","photon_number_or_not_applicable","material_model","initial_state","temperature_k","density_kg_m3_or_number_density","boundary_conditions","observables","solver_and_version","resolution","convergence_status","validation_reference","seed_or_initial_condition_id","result_status"}
ALLOWED_RESULT_STATUS = {"exploratory","pilot","validated","replicated","null","failed","not_applicable"}
def _finite(v): return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)
def validate_registry(registry):
    errors=[]
    if not isinstance(registry,dict): return ["registry must be an object"]
    if not registry.get("schema_version"): errors.append("schema_version is required")
    bands=registry.get("coverage")
    if not isinstance(bands,list) or not bands: errors.append("coverage must be a non-empty list")
    else:
        seen=set()
        for i,b in enumerate(bands):
            if not isinstance(b,dict): errors.append(f"coverage[{i}] must be an object"); continue
            name=b.get("band"); low=b.get("frequency_min_hz"); high=b.get("frequency_max_hz")
            if not isinstance(name,str) or not name: errors.append(f"coverage[{i}].band is required")
            elif name in seen: errors.append("duplicate band: "+name)
            else: seen.add(name)
            if not _finite(low) or low<=0: errors.append(f"coverage[{i}] minimum must be finite and positive")
            if high is not None and (not _finite(high) or high<=0 or (_finite(low) and high<low)): errors.append(f"coverage[{i}] maximum must be null or finite and >= minimum")
    fields=registry.get("required_fields")
    if not isinstance(fields,list) or not fields or any(not isinstance(x,str) for x in fields): errors.append("required_fields must be a non-empty list of strings")
    return errors
def validate_record(record, required_fields=None):
    required=REQUIRED_FIELDS if required_fields is None else set(required_fields)
    if not isinstance(record,dict): return ["record must be an object"]
    errors=[f"missing required field: {k}" for k in sorted(required-record.keys())]
    if "frequency_hz" in record and (not _finite(record["frequency_hz"]) or record["frequency_hz"]<=0): errors.append("frequency_hz must be finite and positive")
    for k in ("bandwidth_hz","pulse_duration_s","peak_intensity_w_m2","incident_energy_j"):
        if k in record and record[k] is not None and (not _finite(record[k]) or record[k]<0): errors.append(k+" must be null or finite and non-negative")
    if "result_status" in record and record["result_status"] not in ALLOWED_RESULT_STATUS: errors.append("invalid result_status")
    for k in required:
        if k in record and record[k] is None and not (k.endswith("_or_unknown") or k.endswith("_or_not_applicable")): errors.append(k+" cannot be null; use explicit unknown/not_applicable")
    return errors
