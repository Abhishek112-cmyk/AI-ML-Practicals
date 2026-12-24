#!/usr/bin/env python3
"""Unit 4 - Practical 21: Uncertain Reasoning with Confidence Factors (MYCIN Model)."""


def combine_cf(cf1: float, cf2: float) -> float:
    """Combine two independent Confidence Factors in [-1, 1] for the same hypothesis."""
    if not (-1.0 <= cf1 <= 1.0 and -1.0 <= cf2 <= 1.0):
        raise ValueError("Confidence factors must lie within [-1.0, 1.0].")

    if cf1 >= 0.0 and cf2 >= 0.0:
        return cf1 + cf2 * (1.0 - cf1)
    if cf1 < 0.0 and cf2 < 0.0:
        return cf1 + cf2 * (1.0 + cf1)

    denom = 1.0 - min(abs(cf1), abs(cf2))
    if denom == 0.0:
        return 0.0
    return (cf1 + cf2) / denom


def evaluate_uncertain_rules(
    evidence_cf: dict[str, float],
    rules: list[dict],
) -> dict[str, float]:
    """Propagate and combine rule confidence weights over uncertain observations."""
    beliefs: dict[str, float] = dict(evidence_cf)

    for rule in rules:
        premises: list[str] = rule["if"]
        op: str = rule.get("op", "AND").upper()
        premise_values = [beliefs.get(p, 0.0) for p in premises]

        premise_cf = min(premise_values) if op == "AND" else max(premise_values)
        if premise_cf <= 0.0:
            continue

        inferred_cf = premise_cf * float(rule["rule_cf"])
        conclusion = rule["then"]
        if conclusion in beliefs:
            beliefs[conclusion] = combine_cf(beliefs[conclusion], inferred_cf)
        else:
            beliefs[conclusion] = inferred_cf

    return beliefs


def main() -> None:
    print("=== Practical 21: Uncertain Reasoning using Confidence Factors (CF) ===")
    observed_evidence = {
        "high_fever": 0.85,
        "body_ache": 0.75,
        "sneezing": 0.60,
        "rapid_test_negative": 0.40,
    }

    diagnostic_rules = [
        {
            "if": ["high_fever", "body_ache"],
            "op": "AND",
            "then": "viral_influenza",
            "rule_cf": 0.80,
        },
        {
            "if": ["sneezing"],
            "op": "AND",
            "then": "viral_influenza",
            "rule_cf": 0.50,
        },
        {
            "if": ["rapid_test_negative"],
            "op": "AND",
            "then": "viral_influenza",
            "rule_cf": -0.45,
        },
    ]

    beliefs = evaluate_uncertain_rules(observed_evidence, diagnostic_rules)
    print("Observed Evidence CFs:")
    for k, v in observed_evidence.items():
        print(f"  {k:22s}: {v:+.2f}")

    print(
        f"\nCombined Confidence in 'viral_influenza': "
        f"CF = {beliefs['viral_influenza']:+.4f}"
    )


if __name__ == "__main__":
    main()
