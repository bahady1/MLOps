"""Compare the observed accuracy with the drift threshold.

Drift is an expected decision, not an error, so the script exits normally
in both cases and writes the decision to a JSON file.
"""

import argparse
import json
from pathlib import Path

BASELINE_ACCURACY = 0.892
MAX_DEGRADATION = 0.10
# Rounded so that floating-point noise does not move the 0.792 threshold.
DRIFT_THRESHOLD = round(BASELINE_ACCURACY - MAX_DEGRADATION, 3)


def is_drift(accuracy: float) -> bool:
    return accuracy < DRIFT_THRESHOLD


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--metrics", required=True)
    parser.add_argument("--scenario", required=True)
    parser.add_argument("--result", required=True)
    args = parser.parse_args()

    metrics = json.loads(Path(args.metrics).read_text())
    drift = is_drift(metrics["accuracy"])
    result = {
        "scenario": args.scenario,
        "accuracy": metrics["accuracy"],
        "f1": metrics["f1"],
        "baseline_accuracy": BASELINE_ACCURACY,
        "drift_threshold": DRIFT_THRESHOLD,
        "drift_detected": drift,
        "decision": "DRIFT DETECTED" if drift else "NO DRIFT",
    }

    Path(args.result).parent.mkdir(parents=True, exist_ok=True)
    Path(args.result).write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
