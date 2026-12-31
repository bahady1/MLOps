"""Quality gate: exit with an error unless accuracy and F1 both reach the minimum."""

import argparse
import json
from pathlib import Path


def passes_gate(metrics: dict, threshold: float) -> bool:
    return metrics["accuracy"] >= threshold and metrics["f1"] >= threshold


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--metrics", required=True)
    parser.add_argument("--threshold", required=True, type=float)
    args = parser.parse_args()

    metrics = json.loads(Path(args.metrics).read_text())
    passed = passes_gate(metrics, args.threshold)

    print(
        f"QUALITY GATE {'PASSED' if passed else 'FAILED'}: "
        f"accuracy={metrics['accuracy']:.4f}, f1={metrics['f1']:.4f}, "
        f"minimum={args.threshold:.2f}"
    )
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
