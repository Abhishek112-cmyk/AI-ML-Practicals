#!/usr/bin/env python3
"""Unit 5 - Practical 30: Distance-Based & Rule-Based Loan Approval Classifier (Precision, Recall, F1)."""

import numpy as np

# Features: [Annual_Income_Lakhs, Credit_Score, Debt_To_Income_Ratio], Label: 1=Approved, 0=Rejected
TRAIN_LOANS = [
    ([12.0, 780.0, 0.20], 1),
    ([15.0, 810.0, 0.18], 1),
    ([9.5, 740.0, 0.28], 1),
    ([11.0, 715.0, 0.31], 1),
    ([8.0, 705.0, 0.25], 1),
    ([4.0, 580.0, 0.52], 0),
    ([5.5, 610.0, 0.48], 0),
    ([3.5, 540.0, 0.60], 0),
    ([6.0, 625.0, 0.45], 0),
    ([4.8, 595.0, 0.50], 0),
]

TEST_LOANS = [
    ([13.0, 770.0, 0.22], 1),
    ([10.0, 725.0, 0.29], 1),
    ([7.5, 690.0, 0.34], 1),
    ([8.2, 645.0, 0.39], 0),
    ([5.0, 600.0, 0.49], 0),
    ([3.8, 560.0, 0.55], 0),
    ([7.8, 665.0, 0.36], 1),
    ([6.5, 655.0, 0.37], 0),
]


def knn_loan_predict(
    train_data: list[tuple[list[float], int]],
    test_features: list[list[float]],
    k: int = 3,
) -> list[int]:
    """Distance-based k-NN classifier using Euclidean distance on Min-Max normalized features."""
    X_train = np.array([f for f, _ in train_data], dtype=float)
    y_train = np.array([lbl for _, lbl in train_data], dtype=int)
    X_test = np.array(test_features, dtype=float)

    mins = X_train.min(axis=0)
    ranges = np.where((X_train.max(axis=0) - mins) == 0, 1.0, X_train.max(axis=0) - mins)

    X_train_norm = (X_train - mins) / ranges
    X_test_norm = (X_test - mins) / ranges

    predictions: list[int] = []
    for x in X_test_norm:
        dists = np.linalg.norm(X_train_norm - x, axis=1)
        nearest_idx = np.argsort(dists)[:k]
        votes = y_train[nearest_idx].sum()
        predictions.append(1 if votes > (k / 2.0) else 0)
    return predictions


def rule_based_loan_predict(test_features: list[list[float]]) -> list[int]:
    """Rule-based baseline: approve iff Credit >= 680, Income >= 7.0L, and DTI <= 0.35."""
    return [
        1 if (inc >= 7.0 and credit >= 680.0 and dti <= 0.35) else 0
        for inc, credit, dti in test_features
    ]


def evaluate_classification(y_true: list[int], y_pred: list[int]) -> dict[str, float]:
    """Compute Accuracy, Precision, Recall, and F1-score with zero-denominator safety."""
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have matching lengths.")

    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)

    total = len(y_true)
    accuracy = (tp + tn) / total if total > 0 else 0.0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1_score = (
        (2.0 * precision * recall) / (precision + recall)
        if (precision + recall) > 0
        else 0.0
    )

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score,
    }


def main() -> None:
    print("=== Practical 30: Loan Approval Classifier (Precision, Recall & F1-Score) ===")
    X_test = [f for f, _ in TEST_LOANS]
    y_test = [lbl for _, lbl in TEST_LOANS]

    knn_preds = knn_loan_predict(TRAIN_LOANS, X_test, k=3)
    rule_preds = rule_based_loan_predict(X_test)

    for label, preds in [("Distance-Based (3-NN)", knn_preds), ("Rule-Based Baseline", rule_preds)]:
        m = evaluate_classification(y_test, preds)
        print(f"\n{label}:")
        print(f"  Actual Labels    : {y_test}")
        print(f"  Predicted Labels : {preds}")
        print(
            f"  Accuracy={m['accuracy']:.3f} | Precision={m['precision']:.3f} | "
            f"Recall={m['recall']:.3f} | F1-Score={m['f1_score']:.3f}"
        )


if __name__ == "__main__":
    main()
