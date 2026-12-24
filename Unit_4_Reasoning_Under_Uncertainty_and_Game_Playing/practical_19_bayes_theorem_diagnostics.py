#!/usr/bin/env python3
"""Unit 4 - Practical 19: Conditional & Posterior Probabilities using Bayes' Theorem."""


def bayes_diagnostic(
    prior_disease: float,
    sensitivity: float,
    false_positive_rate: float,
) -> dict[str, float]:
    """Compute marginal and posterior diagnostic probabilities via Bayes' Theorem."""
    if not (0.0 <= prior_disease <= 1.0 and 0.0 <= sensitivity <= 1.0 and 0.0 <= false_positive_rate <= 1.0):
        raise ValueError("Probabilities must lie in [0, 1].")

    prior_healthy = 1.0 - prior_disease
    specificity = 1.0 - false_positive_rate
    false_negative_rate = 1.0 - sensitivity

    # Law of Total Probability: P(Pos) and P(Neg)
    p_pos = sensitivity * prior_disease + false_positive_rate * prior_healthy
    p_neg = false_negative_rate * prior_disease + specificity * prior_healthy

    posterior_given_pos = (sensitivity * prior_disease) / p_pos if p_pos > 0 else 0.0
    posterior_given_neg = (false_negative_rate * prior_disease) / p_neg if p_neg > 0 else 0.0

    return {
        "prior_disease": prior_disease,
        "sensitivity": sensitivity,
        "specificity": specificity,
        "false_positive_rate": false_positive_rate,
        "p_pos": p_pos,
        "p_neg": p_neg,
        "posterior_disease_given_pos": posterior_given_pos,
        "posterior_disease_given_neg": posterior_given_neg,
    }


def main() -> None:
    print("=== Practical 19: Medical Diagnosis with Bayes' Theorem ===")
    # Scenario: Rare condition affects 1% of population; test has 99% sensitivity, 5% false-positive rate
    res1 = bayes_diagnostic(prior_disease=0.01, sensitivity=0.99, false_positive_rate=0.05)
    print(f"Prior P(Disease)                 = {res1['prior_disease']:.4f}")
    print(f"Sensitivity P(Pos | Disease)     = {res1['sensitivity']:.4f}")
    print(f"False Positive P(Pos | ~Disease) = {res1['false_positive_rate']:.4f}")
    print(f"Marginal P(Positive Test)        = {res1['p_pos']:.4f}")
    print(f"Posterior P(Disease | Positive)  = {res1['posterior_disease_given_pos']:.4f} ({res1['posterior_disease_given_pos']*100:.2f}%)")
    print(f"Posterior P(Disease | Negative)  = {res1['posterior_disease_given_neg']:.6f}")

    # Sequential Bayesian update after a second independent positive test
    res2 = bayes_diagnostic(
        prior_disease=res1["posterior_disease_given_pos"],
        sensitivity=0.99,
        false_positive_rate=0.05,
    )
    print(
        f"Posterior after 2nd Positive     = {res2['posterior_disease_given_pos']:.4f} "
        f"({res2['posterior_disease_given_pos']*100:.2f}%)"
    )


if __name__ == "__main__":
    main()
