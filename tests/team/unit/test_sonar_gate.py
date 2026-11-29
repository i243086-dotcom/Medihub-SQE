"""Regression checks for the Sonar coverage decision and its Git provenance."""

from pathlib import Path
import subprocess

import pytest

from tests.team.tools import sonar_gate


BASELINE = "1" * 40
DOC = "docs/team/final-report.docx"
PRODUCTION = "backend/routes/patient.py"
VERIFIER = "tests/team/tools/sonar_gate.py"
TEST = "tests/team/unit/test_sonar_gate.py"


def response(lines="0", *, actual=None, threshold="80", status="OK", ignored=False):
    gate = {
        "status": status,
        "conditions": [{"metricKey": "new_violations", "status": "OK",
                        "comparator": "GT", "errorThreshold": "0", "actualValue": "0"}],
        "ignoredConditions": ignored,
        "period": {"mode": "PREVIOUS_VERSION", "parameter": f"base-{BASELINE}"},
    }
    if actual is not None:
        gate["conditions"].append({"metricKey": "new_coverage", "status": "OK",
                                   "comparator": "LT", "errorThreshold": threshold,
                                   "actualValue": actual})
    measures = [{"metric": "new_lines_to_cover", "period": {"value": lines}}] if lines is not None else []
    return gate, measures


@pytest.mark.parametrize(("paths", "result", "message"), [
    ({DOC}, True, "documentation-only"),
    ({DOC, VERIFIER, TEST}, True, "requires teammate review"),
    ({".github/workflows/phase2-quality.yml"}, False, "unclassified"),
    ({"sonar-project.properties"}, False, "unclassified"),
    ({"tests/team/tools/other.py"}, False, "unclassified"),
    ({"docs/run.py"}, False, "unclassified"),
    ({DOC, PRODUCTION}, False, "production"),
])
def test_zero_lines_requires_a_classified_diff(paths, result, message):
    gate, measures = response()
    passed, reason = sonar_gate.verify_new_coverage(gate, measures, paths, {PRODUCTION}, BASELINE)
    assert passed is result
    assert message in reason


@pytest.mark.parametrize(("actual", "threshold", "ignored", "result"), [
    ("79.9", "80", False, False),
    ("79.9", "75", False, False),
    ("80", "80", False, True),
    ("85", "85", False, True),
    ("84.9", "85", False, False),
    (None, "80", False, False),
    (None, "80", True, False),
])
def test_production_change_requires_evaluated_coverage(actual, threshold, ignored, result):
    gate, measures = response("5", actual=actual, threshold=threshold, ignored=ignored)
    passed, _ = sonar_gate.verify_new_coverage(gate, measures, {PRODUCTION}, {PRODUCTION}, BASELINE)
    assert passed is result


@pytest.mark.parametrize(("lines", "gate_changes"), [
    ("0", {"status": "ERROR"}),
    ("0", {"status": None}),
    ("0", {"conditions": None}),
    ("0", {"ignoredConditions": None}),
    ("0", {"period": {"mode": "PREVIOUS_VERSION", "parameter": "base-wrong"}}),
    (None, {}),
    ("invalid", {}),
])
def test_unavailable_malformed_or_failed_evidence_fails(lines, gate_changes):
    gate, measures = response(lines)
    gate.update(gate_changes)
    passed, _ = sonar_gate.verify_new_coverage(gate, measures, {DOC}, {PRODUCTION}, BASELINE)
    assert not passed


def test_a_documentation_path_in_the_scanned_inventory_is_not_exempt():
    gate, measures = response()
    passed, _ = sonar_gate.verify_new_coverage(gate, measures, {DOC}, {DOC}, BASELINE)
    assert not passed


def test_missing_measure_period_fails():
    gate, measures = response()
    measures[0]["period"] = None
    passed, _ = sonar_gate.verify_new_coverage(gate, measures, {DOC}, {PRODUCTION}, BASELINE)
    assert not passed


def test_git_diff_uses_exact_checkout_and_includes_renamed_source(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()

    git("init", "--quiet")
    git("config", "user.name", "Sonar verifier test")
    git("config", "user.email", "test@example.invalid")
    Path(PRODUCTION).parent.mkdir(parents=True)
    Path(PRODUCTION).write_text("value = 1\n", encoding="utf-8")
    git("add", ".")
    git("commit", "--quiet", "-m", "Baseline")
    baseline = git("rev-parse", "HEAD")

    Path(DOC).parent.mkdir(parents=True)
    Path(DOC).write_text("documentation fixture", encoding="utf-8")
    git("add", ".")
    git("commit", "--quiet", "-m", "Documentation")
    docs_revision = git("rev-parse", "HEAD")
    assert sonar_gate.changed_paths(baseline, docs_revision) == {DOC}

    renamed = "docs/moved.py"
    git("mv", PRODUCTION, renamed)
    git("commit", "--quiet", "-m", "Move production file")
    revision = git("rev-parse", "HEAD")
    assert sonar_gate.changed_paths(docs_revision, revision) == {PRODUCTION, renamed}
    with pytest.raises(ValueError, match="does not match the checkout"):
        sonar_gate.changed_paths(baseline, docs_revision)
