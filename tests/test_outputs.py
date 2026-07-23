import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}

def load_report() -> dict:
    assert REPORT_PATH.is_file(), f"missing required output file: {REPORT_PATH}"

    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError(f"{REPORT_PATH} is not valid JSON: {exc}") from exc

    assert isinstance(report, dict), "the report root must be a JSON object"
    return report

def test_success_criterion_1_report_structure() -> None:
    """Success criterion 1: report.json is a valid JSON object with exactly the required keys."""
    report = load_report()
    assert set(report.keys()) == REQUIRED_KEYS

def test_success_criterion_2_total_requests() -> None:
    """Success criterion 2: total_requests is the exact integer request-record count."""
    report = load_report()
    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6

def test_success_criterion_3_unique_ips() -> None:
    """Success criterion 3: unique_ips is the exact integer distinct-client count."""
    report = load_report()
    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == 3

def test_success_criterion_4_top_path() -> None:
    """Success criterion 4: top_path is the exact most frequently requested target."""
    report = load_report()
    assert isinstance(report["top_path"], str)
    assert report["top_path"] == "/index.html"
