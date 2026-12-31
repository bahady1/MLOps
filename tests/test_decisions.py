import pytest

from app.check_drift import DRIFT_THRESHOLD, is_drift
from app.quality_gate import passes_gate


def test_drift_threshold():
    assert DRIFT_THRESHOLD == 0.792


@pytest.mark.parametrize(
    "accuracy, expected", [(0.93, False), (0.792, False), (0.791, True), (0.52, True)]
)
def test_is_drift(accuracy, expected):
    assert is_drift(accuracy) is expected


@pytest.mark.parametrize(
    "accuracy, f1, expected",
    [(0.9, 0.9, True), (0.8, 0.8, True), (0.79, 0.9, False), (0.9, 0.79, False)],
)
def test_quality_gate_needs_both_metrics(accuracy, f1, expected):
    assert passes_gate({"accuracy": accuracy, "f1": f1}, 0.80) is expected
