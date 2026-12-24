#!/usr/bin/env python3
"""Unit 3 - Practical 13: Classic AI Blocks World State Representation & Validation."""


def validate_blocks_state(
    blocks: set[str],
    on: dict[str, str],
    on_table: set[str],
    clear: set[str],
) -> tuple[bool, list[str]]:
    """Check whether a Blocks World configuration satisfies physical & logical axioms."""
    errors: list[str] = []

    if not blocks:
        return False, ["Block universe cannot be empty."]

    referenced = set(on.keys()) | set(on.values()) | on_table | clear
    unknown = referenced - blocks
    if unknown:
        errors.append(f"Unknown blocks referenced outside universe: {sorted(unknown)}")

    # 1. Placement uniqueness: every block is either on_table or on(block, other), never both/neither.
    for b in sorted(blocks):
        in_table = b in on_table
        in_on = b in on
        if in_table and in_on:
            errors.append(f"Block '{b}' cannot be both on_table and on('{on[b]}').")
        elif not in_table and not in_on:
            errors.append(f"Block '{b}' is floating (neither on_table nor on another block).")
        elif in_on and on[b] == b:
            errors.append(f"Block '{b}' cannot rest on itself.")

    # 2. Single block directly supported by any underlying block.
    supported_counts: dict[str, list[str]] = {}
    for top, bottom in on.items():
        supported_counts.setdefault(bottom, []).append(top)
    for bottom, tops in sorted(supported_counts.items()):
        if len(tops) > 1:
            errors.append(f"Block '{bottom}' supports multiple blocks simultaneously: {sorted(tops)}.")

    # 3. Grounding / acyclicity: every support chain must terminate on the table.
    for b in sorted(blocks):
        seen: set[str] = set()
        curr = b
        while curr in on:
            if curr in seen:
                errors.append(f"Support cycle detected involving block '{b}'.")
                break
            seen.add(curr)
            curr = on[curr]

    # 4. Exact consistency of clear(X): X is clear iff nothing rests on X.
    expected_clear = blocks - set(on.values())
    if clear != expected_clear:
        errors.append(
            f"Inconsistent clear set: declared {sorted(clear)}, expected {sorted(expected_clear)}."
        )

    return len(errors) == 0, errors


def main() -> None:
    print("=== Practical 13: Blocks World State Validation ===")
    scenarios = [
        (
            "Valid Tower (C on B on A, D on table)",
            {"A", "B", "C", "D"},
            {"C": "B", "B": "A"},
            {"A", "D"},
            {"C", "D"},
        ),
        (
            "Invalid Cyclic State (A on B and B on A)",
            {"A", "B"},
            {"A": "B", "B": "A"},
            set(),
            set(),
        ),
        (
            "Invalid Double Stack & Wrong Clear (B and C both on A)",
            {"A", "B", "C"},
            {"B": "A", "C": "A"},
            {"A"},
            {"C"},
        ),
    ]

    for title, blocks, on, on_table, clear in scenarios:
        valid, errs = validate_blocks_state(blocks, on, on_table, clear)
        status = "VALID" if valid else "INVALID"
        print(f"\n[{status}] {title}")
        print(f"  on={on}, on_table={sorted(on_table)}, clear={sorted(clear)}")
        for err in errs:
            print(f"  - Error: {err}")


if __name__ == "__main__":
    main()
