"""Record and enforce overall Sonar measures in addition to its native gate."""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import requests


LIMITS = {"security_rating": 1.0, "reliability_rating": 2.0, "duplicated_lines_density": 3.0}
SOURCE_EXTENSIONS = {".py", ".html", ".css", ".js"}
MIN_NEW_COVERAGE = 80.0
VERIFIER_REVIEW_PATHS = {"tests/team/tools/sonar_gate.py", "tests/team/unit/test_sonar_gate.py"}
GENERATED_OR_LOCAL = {".venv", "instance", "__pycache__", "node_modules"}


def expected_sources():
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "backend", "frontend"])
    return {name for name in tracked.decode("utf-8").split("\0")
            if Path(name).suffix in SOURCE_EXTENSIONS
            and not GENERATED_OR_LOCAL.intersection(Path(name).parts)}


def changed_paths(baseline, revision):
    """Compare the exact analysis revisions and retain both sides of any rename."""
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (baseline, revision)):
        raise ValueError("Sonar baseline and revision must be full commit hashes")
    if subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() != revision:
        raise ValueError("Sonar candidate revision does not match the checkout")
    subprocess.run(["git", "merge-base", "--is-ancestor", baseline, revision], check=True)
    result = subprocess.check_output([
        "git", "diff", "--no-ext-diff", "--no-renames", "--ignore-submodules=none",
        "--name-only", "-z", baseline, revision, "--",
    ])
    return set(result.decode("utf-8").split("\0")) - {""}


def verify_new_coverage(native_gate, measures, changed, sources, baseline):
    if native_gate.get("status") != "OK":
        return False, "Native quality gate did not pass"
    conditions = native_gate.get("conditions")
    if (not isinstance(conditions, list) or not conditions
            or not isinstance(native_gate.get("ignoredConditions"), bool)
            or any(not isinstance(item, dict) or not item.get("metricKey")
                   or item.get("status") != "OK" for item in conditions)):
        return False, "Missing or malformed native gate evidence"

    line_measures = [item for item in measures if item["metric"] == "new_lines_to_cover"]
    line_period = line_measures[0].get("period") if len(line_measures) == 1 else None
    lines = line_period.get("value") if isinstance(line_period, dict) else None
    if not isinstance(lines, str) or not re.fullmatch(r"[0-9]+", lines):
        return False, "Missing or malformed new-lines-to-cover measure"

    coverage = [item for item in conditions if item["metricKey"] == "new_coverage"]
    if coverage:
        if len(coverage) != 1 or coverage[0].get("comparator") != "LT" or not int(lines):
            return False, "Malformed new-coverage condition"
        try:
            threshold = float(coverage[0]["errorThreshold"])
            actual = float(coverage[0]["actualValue"])
        except (KeyError, TypeError, ValueError):
            return False, "Malformed native coverage threshold or result"
        if MIN_NEW_COVERAGE <= threshold <= actual <= 100:
            return True, f"Evaluated: {actual:g}% new coverage meets the {threshold:g}% threshold"
        return False, f"Native coverage did not meet the required threshold of at least {MIN_NEW_COVERAGE:g}%"

    period = native_gate.get("period")
    if (int(lines) or native_gate["ignoredConditions"] or not isinstance(period, dict)
            or period.get("mode") != "PREVIOUS_VERSION"
            or period.get("parameter") != f"base-{baseline}"
            or any(item["metric"] == "new_coverage" for item in measures)):
        return False, "New coverage is absent without proof of zero applicable lines"

    # Keep these separate from documentation. Branch protection still requires review.
    tooling = changed & VERIFIER_REVIEW_PATHS
    docs = {path for path in changed
            if path.startswith("docs/") and Path(path).suffix in {".md", ".docx"}}
    if changed & sources or changed - docs - tooling:
        return False, "New coverage is absent and the diff changes production or unclassified files"
    if tooling:
        return True, "Not applicable to production: verifier/test changed and requires teammate review"
    return True, "Not applicable: zero coverable lines and the analyzed diff is documentation-only"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("output", type=Path)
    parser.add_argument("--baseline")
    parser.add_argument("--revision")
    args = parser.parse_args()
    if bool(args.baseline) != bool(args.revision):
        parser.error("--baseline and --revision must be supplied together")
    metrics = [*LIMITS, "complexity", "cognitive_complexity", "code_smells", "bugs",
               "vulnerabilities", "coverage", "line_coverage", "branch_coverage",
               "sqale_index", "sqale_rating", "ncloc", "ncloc_language_distribution",
               "security_hotspots", "new_coverage", "new_lines_to_cover"]
    host = os.environ["SONAR_HOST_URL"]
    token = os.environ["SONAR_TOKEN"]
    with requests.Session() as client:
        client.trust_env = False
        client.headers["Authorization"] = "Bearer " + token
        result = client.get(host + "/api/measures/component",
                            params={"component": args.project, "metricKeys": ",".join(metrics)}, timeout=25)
        if result.status_code != 200:
            raise RuntimeError(f"Sonar measures returned HTTP {result.status_code}")
        report = result.json()
        tree = client.get(host + "/api/components/tree",
                          params={"component": args.project, "strategy": "leaves", "qualifiers": "FIL", "ps": 500},
                          timeout=25)
        tree.raise_for_status()
        tree_data = tree.json()
        source_paths = {item["path"] for item in tree_data["components"]}
        native = client.get(host + "/api/qualitygates/project_status",
                            params={"projectKey": args.project}, timeout=25)
        native.raise_for_status()
        native_gate = native.json()["projectStatus"]
        history = client.get(host + "/api/project_analyses/search",
                             params={"project": args.project, "ps": 2}, timeout=25)
        history.raise_for_status()
        analyses = history.json()
        issues = client.get(host + "/api/issues/search",
                            params={"componentKeys": args.project, "rules": "python:S4502"}, timeout=25)
        issues.raise_for_status()
        s4502 = [{key: item.get(key) for key in ("key", "rule", "status", "issueStatus", "component", "line", "hash")}
                 for item in issues.json()["issues"]]
        new_issues = client.get(host + "/api/issues/search", params={
            "componentKeys": args.project, "inNewCodePeriod": "true", "resolved": "false",
        }, timeout=25)
        new_issues.raise_for_status()
        new_findings = [{key: item.get(key) for key in ("rule", "component", "line", "message")}
                        for item in new_issues.json()["issues"]]
        route = client.get(host + "/api/measures/component", params={
            "component": f"{args.project}:backend/routes/patient.py",
            "metricKeys": "complexity,cognitive_complexity,ncloc",
        }, timeout=25)
        route.raise_for_status()
        patient_route = route.json()["component"]
    measured = {item["metric"]: item.get("value") for item in report["component"]["measures"]}
    assertions = {key: key in measured and float(measured[key]) <= limit for key, limit in LIMITS.items()}
    required = expected_sources()
    checks = {
        "production_files_present": bool(required) and required <= source_paths,
        "source_inventory_complete": len(source_paths) == tree_data["paging"]["total"],
        "test_files_absent_from_production": not any(path.startswith("tests/") for path in source_paths),
        "coverage_imported": float(measured.get("coverage", 0)) > 0 and "branch_coverage" in measured,
    }
    coverage_verification = None
    if args.baseline:
        revisions = [item.get("revision") for item in analyses["analyses"]]
        checks["candidate_and_baseline_revisions"] = revisions == [args.revision, args.baseline]
        changed = changed_paths(args.baseline, args.revision)
        passed, reason = verify_new_coverage(
            native_gate, report["component"]["measures"], changed,
            required | source_paths, args.baseline,
        )
        checks["native_new_coverage_verified_or_not_applicable"] = passed
        coverage_verification = {"reason": reason, "changed_paths": sorted(changed)}
        print("Native new coverage:", reason)
    args.output.write_text(json.dumps({"raw": report, "limits": LIMITS, "passed": assertions,
                                      "scope_checks": checks, "source_paths": sorted(source_paths),
                                      "missing_sources": sorted(required - source_paths), "s4502": s4502,
                                      "open_new_issues": new_findings,
                                      "patient_route": patient_route,
                                      "native_gate": native_gate, "analysis_history": analyses,
                                      "new_coverage_verification": coverage_verification},
                                      indent=2) + "\n", encoding="utf-8")
    print("Overall Sonar gate:", assertions)
    print("Sonar source and coverage checks:", checks)
    print("Native gate and evaluated conditions:", native_gate["status"], native_gate["conditions"])
    print("Open new Sonar issues:", new_findings)
    return int(not (all(assertions.values()) and all(checks.values()) and native_gate["status"] == "OK"))


if __name__ == "__main__":
    sys.exit(main())
