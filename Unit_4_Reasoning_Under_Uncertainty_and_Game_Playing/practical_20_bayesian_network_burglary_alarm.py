#!/usr/bin/env python3
"""Unit 4 - Practical 20: Bayesian Network (Burglary-Earthquake-Alarm Problem)."""

from itertools import product

# Conditional Probability Tables (Russell & Norvig standard Burglary-Alarm BN)
P_B = {True: 0.001, False: 0.999}
P_E = {True: 0.002, False: 0.998}

P_A_GIVEN_BE = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001,
}

P_J_GIVEN_A = {True: 0.90, False: 0.05}
P_M_GIVEN_A = {True: 0.70, False: 0.01}

VARIABLES = ("B", "E", "A", "J", "M")


def prob_true(var: str, assignment: dict[str, bool]) -> float:
    if var == "B":
        return P_B[True]
    if var == "E":
        return P_E[True]
    if var == "A":
        return P_A_GIVEN_BE[(assignment["B"], assignment["E"])]
    if var == "J":
        return P_J_GIVEN_A[assignment["A"]]
    if var == "M":
        return P_M_GIVEN_A[assignment["A"]]
    raise KeyError(f"Unknown variable: {var}")


def joint_probability(b: bool, e: bool, a: bool, j: bool, m: bool) -> float:
    """Compute full joint probability P(B=b, E=e, A=a, J=j, M=m)."""
    assign = {"B": b, "E": e, "A": a, "J": j, "M": m}
    total = 1.0
    for var in VARIABLES:
        p_t = prob_true(var, assign)
        total *= p_t if assign[var] else (1.0 - p_t)
    return total


def enumeration_ask(query_var: str, evidence: dict[str, bool]) -> dict[bool, float]:
    """Exact inference by enumeration: P(query_var | evidence)."""
    if query_var not in VARIABLES:
        raise KeyError(f"Unknown query variable: {query_var}")

    hidden_vars = [v for v in VARIABLES if v != query_var and v not in evidence]
    unnormalized: dict[bool, float] = {True: 0.0, False: 0.0}

    for q_val in (True, False):
        acc = 0.0
        for hidden_vals in product((True, False), repeat=len(hidden_vars)):
            assign = dict(evidence)
            assign[query_var] = q_val
            assign.update(zip(hidden_vars, hidden_vals))
            acc += joint_probability(
                assign["B"], assign["E"], assign["A"], assign["J"], assign["M"]
            )
        unnormalized[q_val] = acc

    norm = unnormalized[True] + unnormalized[False]
    return {True: unnormalized[True] / norm, False: unnormalized[False] / norm}


def main() -> None:
    print("=== Practical 20: Burglary-Alarm Bayesian Network ===")
    jp = joint_probability(b=False, e=False, a=True, j=True, m=True)
    print(f"1. Joint P(~B, ~E, A, J, M) = {jp:.8f}")

    post_b = enumeration_ask("B", {"J": True, "M": True})
    print(
        f"2. Posterior P(Burglary | JohnCalls=T, MaryCalls=T): "
        f"True={post_b[True]:.5f}, False={post_b[False]:.5f}"
    )

    post_a = enumeration_ask("A", {"J": True, "M": True})
    print(
        f"3. Posterior P(Alarm    | JohnCalls=T, MaryCalls=T): "
        f"True={post_a[True]:.5f}, False={post_a[False]:.5f}"
    )


if __name__ == "__main__":
    main()
