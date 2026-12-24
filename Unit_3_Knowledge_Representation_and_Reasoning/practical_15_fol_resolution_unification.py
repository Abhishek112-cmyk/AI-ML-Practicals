#!/usr/bin/env python3
"""Unit 3 - Practical 15: First-Order Logic (FOL) Unification & Resolution Theorem Prover."""

import heapq
from typing import Any


def is_variable(term: Any) -> bool:
    return isinstance(term, str) and term.startswith("?")


def apply_subst(term: Any, subst: dict[str, Any]) -> Any:
    if is_variable(term):
        while is_variable(term) and term in subst:
            term = subst[term]
        if isinstance(term, tuple):
            return tuple(apply_subst(t, subst) for t in term)
        return term
    if isinstance(term, tuple):
        return tuple(apply_subst(t, subst) for t in term)
    return term


def occurs_check(var: str, term: Any, subst: dict[str, Any]) -> bool:
    term = apply_subst(term, subst)
    if var == term:
        return True
    if isinstance(term, tuple):
        return any(occurs_check(var, sub, subst) for sub in term)
    return False


def unify(x: Any, y: Any, subst: dict[str, Any] | None = None) -> dict[str, Any] | None:
    """Robinson's Unification Algorithm with occurs check."""
    if subst is None:
        subst = {}
    else:
        subst = dict(subst)

    x = apply_subst(x, subst)
    y = apply_subst(y, subst)

    if x == y:
        return subst
    if is_variable(x):
        if occurs_check(x, y, subst):
            return None
        subst[x] = y
        return subst
    if is_variable(y):
        if occurs_check(y, x, subst):
            return None
        subst[y] = x
        return subst
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            subst = unify(a, b, subst)
            if subst is None:
                return None
        return subst
    return None


def standardize_apart(clause: list[tuple] | tuple[tuple, ...], counter: int) -> list[tuple]:
    """Rename variables in a clause uniquely before resolution to avoid variable capture."""
    mapping: dict[str, str] = {}

    def rename(term: Any) -> Any:
        if is_variable(term):
            if term not in mapping:
                mapping[term] = f"?v{counter}_{len(mapping)}"
            return mapping[term]
        if isinstance(term, tuple):
            return tuple(rename(t) for t in term)
        return term

    return [rename(lit) for lit in clause]


def complement_predicate(pred: str) -> str:
    return pred[4:] if pred.startswith("NOT_") else f"NOT_{pred}"


def literal_sort_key(lit: tuple) -> tuple[str, str]:
    def scrub_vars(term: Any) -> str:
        if is_variable(term):
            return "?"
        if isinstance(term, tuple):
            return "(" + ",".join(scrub_vars(t) for t in term) + ")"
        return str(term)

    return (lit[0], ",".join(scrub_vars(a) for a in lit[1:]))


def canonicalize_clause(clause: list[tuple] | tuple[tuple, ...]) -> tuple[tuple, ...]:
    """Order literals deterministically and alpha-normalize variable names (?x0, ?x1, ...)."""
    ordered = sorted(clause, key=literal_sort_key)
    mapping: dict[str, str] = {}

    def norm(term: Any) -> Any:
        if is_variable(term):
            if term not in mapping:
                mapping[term] = f"?x{len(mapping)}"
            return mapping[term]
        if isinstance(term, tuple):
            return tuple(norm(t) for t in term)
        return term

    deduped = dict.fromkeys(norm(lit) for lit in ordered)
    return tuple(deduped.keys())


def is_tautology(clause: tuple[tuple, ...]) -> bool:
    lit_set = set(clause)
    for lit in clause:
        comp = (complement_predicate(lit[0]), *lit[1:])
        if comp in lit_set:
            return True
    return False


def factor_clause(clause: tuple[tuple, ...], counter: int) -> list[tuple[tuple[tuple, ...], dict]]:
    """Generate single-step MGU factors so resolution is refutation-complete."""
    std = standardize_apart(clause, counter)
    factors: list[tuple[tuple[tuple, ...], dict]] = []
    for i in range(len(std)):
        for j in range(i + 1, len(std)):
            if std[i][0] != std[j][0] or len(std[i]) != len(std[j]):
                continue
            subst = unify(std[i], std[j], {})
            if subst is not None:
                reduced = [apply_subst(std[k], subst) for k in range(len(std)) if k != j]
                canon = canonicalize_clause(reduced)
                if not is_tautology(canon):
                    factors.append((canon, subst))
    return factors


def format_clause(clause: tuple[tuple, ...] | list[tuple]) -> str:
    if not clause:
        return "{}"
    parts = []
    for lit in clause:
        pred, *args = lit
        sign = "~" if pred.startswith("NOT_") else ""
        base = pred[4:] if pred.startswith("NOT_") else pred
        parts.append(f"{sign}{base}({', '.join(map(str, args))})")
    return " v ".join(parts)


def reconstruct_proof(
    target: tuple[tuple, ...],
    parents: dict[tuple[tuple, ...], tuple[tuple[tuple, ...], tuple[tuple, ...] | None, str]],
) -> list[str]:
    visited: set[tuple[tuple, ...]] = set()
    ordered_steps: list[str] = []

    def dfs(cl: tuple[tuple, ...]) -> None:
        if cl in visited or cl not in parents:
            return
        visited.add(cl)
        p1, p2, desc = parents[cl]
        dfs(p1)
        if p2 is not None:
            dfs(p2)
        ordered_steps.append(desc)

    dfs(target)
    return ordered_steps


def resolution_prove(
    kb_clauses: list[list[tuple]],
    negated_goal: list[tuple],
    max_clauses: int = 500,
) -> tuple[bool, list[str]]:
    """Prove theorem by Unit-Preference Resolution Refutation (with MGU factoring)."""
    initial_raw = [list(c) for c in kb_clauses] + [list(negated_goal)]
    for raw in initial_raw:
        if len(raw) == 0:
            return True, ["Empty clause {} already present in input."]

    clauses: list[tuple[tuple, ...]] = []
    seen: set[tuple[tuple, ...]] = set()
    parents: dict[tuple[tuple, ...], tuple[tuple[tuple, ...], tuple[tuple, ...] | None, str]] = {}
    pq: list[tuple[int, int, tuple[tuple, ...]]] = []
    push_id = 0
    step_counter = 1

    def add_clause(cl: tuple[tuple, ...]) -> None:
        nonlocal push_id
        if cl in seen or is_tautology(cl):
            return
        seen.add(cl)
        clauses.append(cl)
        heapq.heappush(pq, (len(cl), push_id, cl))
        push_id += 1

    for raw in initial_raw:
        add_clause(canonicalize_clause(raw))

    processed: list[tuple[tuple, ...]] = []

    while pq and len(seen) < max_clauses:
        _, _, current = heapq.heappop(pq)

        # 1. MGU Factoring on current clause
        for factored, f_subst in factor_clause(current, step_counter):
            step_counter += 1
            if factored not in seen:
                desc = f"Factor ({format_clause(current)}) with {f_subst} => {format_clause(factored)}"
                parents[factored] = (current, None, desc)
                if len(factored) == 0:
                    return True, reconstruct_proof(factored, parents)
                add_clause(factored)

        # 2. Binary Resolution against all previously processed clauses
        for partner in processed:
            c1 = standardize_apart(current, step_counter)
            c2 = standardize_apart(partner, step_counter + 1)
            step_counter += 2

            for i1, lit1 in enumerate(c1):
                comp_pred = complement_predicate(lit1[0])
                target = (comp_pred, *lit1[1:])
                for i2, lit2 in enumerate(c2):
                    if lit2[0] != comp_pred or len(lit2) != len(target):
                        continue
                    subst = unify(target, lit2, {})
                    if subst is None:
                        continue

                    rem = [apply_subst(c1[k], subst) for k in range(len(c1)) if k != i1] + [
                        apply_subst(c2[k], subst) for k in range(len(c2)) if k != i2
                    ]
                    resolvent = canonicalize_clause(rem)
                    if is_tautology(resolvent) or resolvent in seen:
                        continue

                    desc = (
                        f"Resolve ({format_clause(current)}) & ({format_clause(partner)}) "
                        f"=> {format_clause(resolvent)}"
                    )
                    parents[resolvent] = (current, partner, desc)
                    if len(resolvent) == 0:
                        return True, reconstruct_proof(resolvent, parents)
                    add_clause(resolvent)

        processed.append(current)

    return False, []


def main() -> None:
    print("=== Practical 15: FOL Unification & Resolution Refutation ===")

    u = unify(("Teaches", "?prof", ("Course", "AI")), ("Teaches", "DrSharma", "?subject"))
    print(f"1. Unification Demo: {u}")

    # Classic Colonel West Theorem in CNF:
    # 1. American(x) & Weapon(y) & Sells(x, y, z) & Hostile(z) -> Criminal(x)
    # 2. Missile(x) -> Weapon(x)
    # 3. Enemy(x, America) -> Hostile(x)
    # 4. Facts: American(West), Missile(M1), Sells(West, M1, Nono), Enemy(Nono, America)
    kb = [
        [
            ("NOT_American", "?x"),
            ("NOT_Weapon", "?y"),
            ("NOT_Sells", "?x", "?y", "?z"),
            ("NOT_Hostile", "?z"),
            ("Criminal", "?x"),
        ],
        [("NOT_Missile", "?x"), ("Weapon", "?x")],
        [("NOT_Enemy", "?x", "America"), ("Hostile", "?x")],
        [("American", "West")],
        [("Missile", "M1")],
        [("Sells", "West", "M1", "Nono")],
        [("Enemy", "Nono", "America")],
    ]
    negated_goal = [("NOT_Criminal", "West")]

    proved, trace = resolution_prove(kb, negated_goal)
    print(f"\n2. Theorem 'Criminal(West)' Proved via Refutation: {proved}")
    for idx, step in enumerate(trace, start=1):
        print(f"   Step {idx}: {step}")


if __name__ == "__main__":
    main()
