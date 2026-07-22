"""Verifier for the dynamo/log-report task."""

import json
from pathlib import Path
from typing import Any

REPORT_PATH = Path("/app/report.json")

EXPECTED_KEYS = {
    "total_requests",
    "unique_ips",
    "top_path",
}

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def load_report() -> dict[str, Any]:
    assert REPORT_PATH.is_file(), f"{REPORT_PATH} does not exist"

    try:
        report = json.loads(
            REPORT_PATH.read_text(encoding="utf-8")
        )
    except json.JSONDecodeError as exc:
        raise AssertionError(
            f"{REPORT_PATH} is not valid JSON: {exc}"
        ) from exc

    assert isinstance(report, dict), (
        f"{REPORT_PATH} must contain a JSON object, "
        f"not {type(report).__name__}"
    )

    return report


def is_integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def test_report_is_valid_json_object() -> None:
    """Criterion 1: report.json exists and contains one valid JSON object."""
    load_report()


def test_report_has_exactly_required_keys() -> None:
    """Criterion 2: the object contains exactly the three required keys."""
    report = load_report()

    assert set(report) == EXPECTED_KEYS, (
        f"Expected {sorted(EXPECTED_KEYS)}, "
        f"got {sorted(report)}"
    )


def test_total_requests_is_correct() -> None:
    """Criterion 3: total_requests equals the non-empty request-line count."""
    report = load_report()
    value = report.get("total_requests")

    assert is_integer(value), (
        f"total_requests must be an integer, got {value!r}"
    )
    assert value == EXPECTED_TOTAL_REQUESTS, (
        f"Expected {EXPECTED_TOTAL_REQUESTS}, got {value!r}"
    )


def test_unique_ips_is_correct() -> None:
    """Criterion 4: unique_ips equals the distinct client-IP count."""
    report = load_report()
    value = report.get("unique_ips")

    assert is_integer(value), (
        f"unique_ips must be an integer, got {value!r}"
    )
    assert value == EXPECTED_UNIQUE_IPS, (
        f"Expected {EXPECTED_UNIQUE_IPS}, got {value!r}"
    )


def test_top_path_is_correct() -> None:
    """Criterion 5: top_path equals the most frequently requested path."""
    report = load_report()
    value = report.get("top_path")

    assert isinstance(value, str), (
        f"top_path must be a string, got {value!r}"
    )
    assert value == EXPECTED_TOP_PATH, (
        f"Expected {EXPECTED_TOP_PATH!r}, got {value!r}"
    )
