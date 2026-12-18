"""Compare two Inspector Cloud browser reports by rule, ignoring timestamps."""

import argparse
import json
from pathlib import Path


def read_report(path):
    report = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(report, dict) or report.get("version") != 1:
        raise ValueError("Expected a version 1 browser report")
    preset = report.get("preset")
    if preset not in ("invoice", "triage"):
        raise ValueError("Unsupported rule set")
    checks = report.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError("Expected a nonempty checks array")
    outcomes = {}
    for check in checks:
        if not isinstance(check, dict) or not isinstance(check.get("passed"), bool):
            raise ValueError("Each rule needs a boolean result")
        key = check.get("rule")
        if not isinstance(key, str) or not key or key in outcomes:
            raise ValueError("Rule names must be unique and nonempty")
        outcomes[key] = check["passed"]
    if report.get("passed") is not all(outcomes.values()):
        raise ValueError("Overall result disagrees with the rule results")
    return preset, outcomes


def compare(before, after):
    preset, previous = read_report(before)
    other_preset, current = read_report(after)
    if preset != other_preset or previous.keys() != current.keys():
        raise ValueError("Choose reports with the same preset and rule names")

    def score(values):
        return f"{sum(values.values())}/{len(values)}"

    lines = [f"{preset:<11}{score(previous)} -> {score(current)}"]
    labels = {True: "PASS", False: "FAIL"}
    for rule, old in previous.items():
        if old != current[rule]:
            lines.append(f"{rule:<11}{labels[old]} -> {labels[current[rule]]}")
    if len(lines) == 1:
        lines.append("No rule outcomes changed")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        print(compare(args.before, args.after))
    except (OSError, ValueError) as error:
        parser.error(str(error))
