#!/usr/bin/env python3
"""Unit 5 - Practical 29: Classifier Accuracy from Confusion Matrix (TP, TN, FP, FN)."""


def compute_confusion_metrics(y_true: list[int], y_pred: list[int]) -> dict[str, int | float]:
    """Compute TP, TN, FP, FN, and Accuracy (%) for binary labels {0, 1}."""
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have equal length.")

    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)

    total = len(y_true)
    accuracy_pct = ((tp + tn) / total) * 100.0 if total > 0 else 0.0

    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "total": total,
        "accuracy_pct": accuracy_pct,
    }


def main() -> None:
    print("=== Practical 29: Confusion Matrix & Classifier Accuracy ===")
    y_actual = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0]
    y_predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0]

    cm = compute_confusion_metrics(y_actual, y_predicted)
    print("2x2 Confusion Matrix:")
    print(f"                  Predicted Positive (1) | Predicted Negative (0)")
    print(f"  Actual Pos (1): TP = {cm['TP']:2d}                | FN = {cm['FN']:2d}")
    print(f"  Actual Neg (0): FP = {cm['FP']:2d}                | TN = {cm['TN']:2d}")
    print(f"\nTotal Samples       : {cm['total']}")
    print(f"Classifier Accuracy : ({cm['TP']} + {cm['TN']}) / {cm['total']} = {cm['accuracy_pct']:.2f}%")


if __name__ == "__main__":
    main()
