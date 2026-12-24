#!/usr/bin/env python3
"""Unit 5 - Practical 28: Demonstrating the Bias-Variance Tradeoff Across Model Complexity."""

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def evaluate_complexity_tradeoff() -> list[dict]:
    """Evaluate DecisionTreeClassifier across depth constraints to show U-shaped test error."""
    X, y = make_moons(n_samples=300, noise=0.38, random_state=4)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.40, random_state=4, stratify=y
    )

    depth_settings = [1, 3, 5, 8, None]
    rows: list[dict] = []

    for depth in depth_settings:
        clf = DecisionTreeClassifier(max_depth=depth, random_state=42)
        clf.fit(X_train, y_train)

        train_err = 1.0 - float(clf.score(X_train, y_train))
        test_err = 1.0 - float(clf.score(X_test, y_test))
        rows.append(
            {
                "max_depth": str(depth),
                "train_error": train_err,
                "test_error": test_err,
                "gap": test_err - train_err,
            }
        )

    best_idx = min(range(len(rows)), key=lambda i: rows[i]["test_error"])
    for idx, row in enumerate(rows):
        if idx < best_idx:
            row["regime"] = "High Bias (Underfitting)"
        elif idx == best_idx:
            row["regime"] = "Balanced Bias-Variance (Optimal)"
        else:
            row["regime"] = "High Variance (Overfitting)"

    return rows


def main() -> None:
    print("=== Practical 28: Bias-Variance Tradeoff (Decision Tree Max-Depth) ===")
    rows = evaluate_complexity_tradeoff()
    print(f"{'Max Depth':10s} | {'Train Error':11s} | {'Test Error':10s} | {'Gen. Gap':9s} | Regime")
    print("-" * 80)
    for r in rows:
        print(
            f"{r['max_depth']:10s} | {r['train_error']:11.4f} | {r['test_error']:10.4f} | "
            f"{r['gap']:+9.4f} | {r['regime']}"
        )


if __name__ == "__main__":
    main()
