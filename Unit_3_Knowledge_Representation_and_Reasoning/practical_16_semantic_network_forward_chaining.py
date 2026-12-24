#!/usr/bin/env python3
"""Unit 3 - Practical 16: Semantic Network Knowledge Representation & Forward Chaining."""


def forward_chain_semantic_net(
    edges: list[tuple[str, str, str]],
) -> set[tuple[str, str, str]]:
    """Infer transitive is_a hierarchy and inherited properties using Forward Chaining."""
    facts: set[tuple[str, str, str]] = set(edges)

    changed = True
    while changed:
        changed = False
        snapshot = list(facts)
        for src1, rel1, dst1 in snapshot:
            if rel1 != "is_a":
                continue
            for src2, rel2, dst2 in snapshot:
                if src2 != dst1:
                    continue
                # Rule 1: Transitive is_a (src1 is_a dst1 & dst1 is_a dst2 => src1 is_a dst2)
                if rel2 == "is_a" and src1 != dst2:
                    candidate = (src1, "is_a", dst2)
                    if candidate not in facts:
                        facts.add(candidate)
                        changed = True
                # Rule 2: Property inheritance (src1 is_a dst1 & dst1 rel2 dst2 => src1 rel2 dst2)
                elif rel2 != "is_a":
                    candidate = (src1, rel2, dst2)
                    if candidate not in facts:
                        facts.add(candidate)
                        changed = True

    return facts


def main() -> None:
    print("=== Practical 16: Semantic Network & Forward Chaining ===")
    base_edges = [
        ("ElectricSedan", "is_a", "Car"),
        ("Car", "is_a", "MotorVehicle"),
        ("MotorVehicle", "is_a", "Transport"),
        ("Transport", "used_for", "Mobility"),
        ("MotorVehicle", "has_part", "Wheels"),
        ("Car", "carries", "Passengers"),
        ("ElectricSedan", "powered_by", "BatteryPack"),
    ]

    all_facts = forward_chain_semantic_net(base_edges)
    inferred_only = sorted(all_facts - set(base_edges))

    print("Initial Semantic Network Triples:")
    for s, r, o in base_edges:
        print(f"  ({s}) --[{r}]--> ({o})")

    print(f"\nNewly Inferred Facts via Forward Chaining ({len(inferred_only)} derived):")
    for s, r, o in inferred_only:
        print(f"  + ({s}) --[{r}]--> ({o})")


if __name__ == "__main__":
    main()
