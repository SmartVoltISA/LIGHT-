"""Re-run the canonical OMEGA-LIGHT 001–008 suite from the imported source archive.

Run from the LIGHT- repository root:
  python -m pip install -r archive/omega-structure-engine/requirements-research.txt
  python tools/reproduce_omega_light.py

This runner never edits archived source or historical result files. It writes a
new timestamped run directory under reproduction_runs/. It records environment,
commands, stdout/stderr, tests, regenerated outputs and JSON comparisons.
"""
from __future__ import annotations
import hashlib, json, os, platform, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "archive" / "omega-structure-engine"
RUNS = ROOT / "reproduction_runs"
EXPERIMENTS = [
    ("001", "experiments/coherent_light_matter_phase_001.py", "tests/test_coherent_light_matter_phase_001.py", None),
    ("002", "experiments/light_information_equal_energy_002.py", "tests/test_light_information_equal_energy_002.py", "experiments/light_information_equal_energy_002_results.json"),
    ("003", "experiments/light_energy_closure_003.py", "tests/test_light_energy_closure_003.py", "experiments/light_energy_closure_003_results.json"),
    ("004", "experiments/light_structure_004.py", "tests/test_light_structure_004.py", "experiments/light_structure_004_results.json"),
    ("005", "experiments/light_structure_005.py", "tests/test_light_structure_005.py", "experiments/light_structure_005_results.json"),
    ("006", "experiments/light_structure_006.py", "tests/test_light_structure_006.py", "experiments/light_structure_006_results.json"),
    ("007", "experiments/light_structure_007.py", "tests/test_light_structure_007.py", "experiments/light_structure_007_results.json"),
    ("008", "experiments/light_structure_008.py", "tests/test_light_structure_008.py", "experiments/light_structure_008_results.json"),
]

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def run(cmd: list[str], cwd: Path, env: dict[str, str], log: Path) -> int:
    p = subprocess.run(cmd, cwd=cwd, env=env, text=True, capture_output=True)
    log.write_text(
        "$ " + " ".join(cmd) + "\n\n[stdout]\n" + p.stdout +
        "\n[stderr]\n" + p.stderr + f"\n[exit_code]\n{p.returncode}\n",
        encoding="utf-8")
    return p.returncode

def compare(a, b, path="$", tol=1e-9):
    diffs = []
    if isinstance(a, dict) and isinstance(b, dict):
        if set(a) != set(b):
            diffs.append({"path": path, "kind": "keys", "old": sorted(a), "new": sorted(b)})
        for k in sorted(set(a) & set(b)):
            diffs.extend(compare(a[k], b[k], f"{path}.{k}", tol))
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append({"path": path, "kind": "length", "old": len(a), "new": len(b)})
        for i, (x, y) in enumerate(zip(a, b)):
            diffs.extend(compare(x, y, f"{path}[{i}]", tol))
    elif isinstance(a, (int, float)) and not isinstance(a, bool) and isinstance(b, (int, float)) and not isinstance(b, bool):
        delta = abs(float(a) - float(b))
        limit = tol * max(1.0, abs(float(a)), abs(float(b)))
        if delta > limit:
            diffs.append({"path": path, "kind": "numeric", "old": a, "new": b, "abs_delta": delta})
    elif a != b:
        diffs.append({"path": path, "kind": "value", "old": a, "new": b})
    return diffs

def main():
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = RUNS / stamp
    out.mkdir(parents=True, exist_ok=False)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC) + os.pathsep + env.get("PYTHONPATH", "")
    manifest = {
        "run_id": stamp, "started_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version, "platform": platform.platform(),
        "numpy": None, "scipy": None, "pytest": None,
        "source_root": str(SRC.relative_to(ROOT)), "experiments": [],
    }
    for module in ("numpy", "scipy", "pytest"):
        try:
            m = __import__(module)
            manifest[module] = getattr(m, "__version__", "installed")
        except Exception as e:
            manifest[module] = "unavailable: " + str(e)
    for ident, script, test, archived_json in EXPERIMENTS:
        source = SRC / script
        test_path = SRC / test
        row = {"id": ident, "source": script, "test": test,
               "source_sha256": sha256(source), "test_sha256": sha256(test_path)}
        test_rc = run([sys.executable, "-m", "pytest", "-q", test], SRC, env, out / f"{ident}_tests.log")
        row["test_exit_code"] = test_rc
        regenerated = out / f"{ident}_regenerated.json"
        if ident == "003":
            # Canonical 003 writes to a relative path; isolate its working directory.
            work = out / f"work_{ident}"; (work / "experiments").mkdir(parents=True)
            rc = run([sys.executable, str(source)], work, env, out / f"{ident}_run.log")
            produced = work / "experiments" / "light_energy_closure_003_results.json"
            if produced.exists(): regenerated.write_bytes(produced.read_bytes())
        else:
            rc = run([sys.executable, str(source)], SRC, env, out / f"{ident}_run.log")
            log = (out / f"{ident}_run.log").read_text(encoding="utf-8")
            marker = "[stdout]\n"
            stdout = log.split(marker, 1)[1].split("\n[stderr]", 1)[0] if marker in log else ""
            try:
                parsed = json.loads(stdout)
                regenerated.write_text(json.dumps(parsed, indent=2) + "\n", encoding="utf-8")
            except Exception:
                pass
        row["experiment_exit_code"] = rc
        row["regenerated_output_present"] = regenerated.exists()
        if archived_json:
            old = SRC / archived_json
            row["archived_json_sha256"] = sha256(old)
            if regenerated.exists():
                try:
                    row["comparison_differences"] = compare(
                        json.loads(old.read_text(encoding="utf-8")),
                        json.loads(regenerated.read_text(encoding="utf-8")))
                    row["comparison_status"] = "MATCH" if not row["comparison_differences"] else "DIVERGED"
                except Exception as e:
                    row["comparison_status"] = "COMPARISON_ERROR"
                    row["comparison_error"] = str(e)
            else:
                row["comparison_status"] = "NO_REGENERATED_JSON"
        else:
            row["comparison_status"] = "NO_HISTORICAL_JSON; stdout and tests retained"
        row["replicated"] = bool(test_rc == 0 and rc == 0 and
                                  row.get("comparison_status") in ("MATCH", "NO_HISTORICAL_JSON; stdout and tests retained"))
        manifest["experiments"].append(row)
    manifest["finished_utc"] = datetime.now(timezone.utc).isoformat()
    manifest["overall_status"] = (
        "ALL_REPRODUCED" if all(x["replicated"] for x in manifest["experiments"])
        else "REPRODUCTION_INCOMPLETE_OR_DIVERGED")
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"run_directory": str(out.relative_to(ROOT)),
                      "overall_status": manifest["overall_status"],
                      "experiments": manifest["experiments"]}, indent=2))
    return 0 if manifest["overall_status"] == "ALL_REPRODUCED" else 2

if __name__ == "__main__":
    raise SystemExit(main())
