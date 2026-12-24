#!/usr/bin/env python3
"""Unit 4 - Practical 24: Alpha-Beta Pruning vs. Plain Min-Max Efficiency on a Game Tree."""

import math
from typing import Any

# Depth-3 branching game tree (MAX -> MIN -> MAX -> Leaf Utilities)
SAMPLE_GAME_TREE = [
    [[3, 12, 8], [2, 4, 6], [14, 5, 2]],
    [[5, 2, 7], [1, 0, 9], [6, 11, 3]],
    [[2, 1, 4], [8, 15, 6], [7, 3, 9]],
]


def plain_minimax(node: Any, depth: int, is_max: bool, stats: dict[str, int]) -> int:
    """Evaluate every node in the game tree without pruning."""
    if isinstance(node, int):
        stats["leaves"] = stats.get("leaves", 0) + 1
        return node

    if is_max:
        best = -math.inf
        for child in node:
            best = max(best, plain_minimax(child, depth + 1, False, stats))
        return int(best)

    best = math.inf
    for child in node:
        best = min(best, plain_minimax(child, depth + 1, True, stats))
    return int(best)


def alpha_beta(
    node: Any,
    depth: int,
    alpha: float,
    beta: float,
    is_max: bool,
    stats: dict[str, int],
) -> int:
    """Evaluate game tree using Alpha-Beta cutoffs (beta <= alpha)."""
    if isinstance(node, int):
        stats["leaves"] = stats.get("leaves", 0) + 1
        return node

    if is_max:
        value = -math.inf
        for idx, child in enumerate(node):
            value = max(value, alpha_beta(child, depth + 1, alpha, beta, False, stats))
            alpha = max(alpha, value)
            if beta <= alpha and idx < len(node) - 1:
                stats["pruned"] = stats.get("pruned", 0) + (len(node) - 1 - idx)
                break
        return int(value)

    value = math.inf
    for idx, child in enumerate(node):
        value = min(value, alpha_beta(child, depth + 1, alpha, beta, True, stats))
        beta = min(beta, value)
        if beta <= alpha and idx < len(node) - 1:
            stats["pruned"] = stats.get("pruned", 0) + (len(node) - 1 - idx)
            break
    return int(value)


def main() -> None:
    print("=== Practical 24: Alpha-Beta Pruning vs. Plain Min-Max ===")
    mm_stats = {"leaves": 0}
    ab_stats = {"leaves": 0, "pruned": 0}

    mm_value = plain_minimax(SAMPLE_GAME_TREE, 0, True, mm_stats)
    ab_value = alpha_beta(SAMPLE_GAME_TREE, 0, -math.inf, math.inf, True, ab_stats)

    reduction = (1.0 - ab_stats["leaves"] / mm_stats["leaves"]) * 100.0
    print(f"Plain Min-Max  -> Optimal Value = {mm_value}, Leaf Evaluations = {mm_stats['leaves']}")
    print(
        f"Alpha-Beta     -> Optimal Value = {ab_value}, Leaf Evaluations = {ab_stats['leaves']}, "
        f"Subtrees Pruned = {ab_stats['pruned']}"
    )
    print(f"Efficiency Gain -> {reduction:.1f}% fewer leaf evaluations with identical optimal decision.")


if __name__ == "__main__":
    main()
