#!/usr/bin/env python3
"""Unit 5 - Practical 27: Student Exam Outcome Prediction from Attendance & Internal Marks."""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# Historical training records: (Attendance_%, Internal_Assessment_Marks_out_of_100, Outcome_1_Pass_0_Fail)
TRAINING_RECORDS = [
    (95.0, 88.0, 1),
    (89.0, 76.0, 1),
    (82.0, 71.0, 1),
    (78.0, 64.0, 1),
    (76.0, 55.0, 1),
    (74.0, 48.0, 1),
    (68.0, 62.0, 1),
    (65.0, 38.0, 0),
    (60.0, 42.0, 0),
    (58.0, 35.0, 0),
    (52.0, 30.0, 0),
    (45.0, 28.0, 0),
    (40.0, 22.0, 0),
    (72.0, 33.0, 0),
]


def build_exam_model() -> tuple[StandardScaler, LogisticRegression, float]:
    X_train = np.array([[att, score] for att, score, _ in TRAINING_RECORDS], dtype=float)
    y_train = np.array([label for _, _, label in TRAINING_RECORDS], dtype=int)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_train)

    clf = LogisticRegression(random_state=42)
    clf.fit(X_scaled, y_train)
    train_acc = float(clf.score(X_scaled, y_train))
    return scaler, clf, train_acc


def predict_exam_outcomes(samples: list[tuple[float, float]]) -> list[str]:
    """Predict 'Pass' or 'Fail' for a list of (attendance_pct, internal_marks) pairs."""
    scaler, clf, _ = build_exam_model()
    X_new = scaler.transform(np.array(samples, dtype=float))
    preds = clf.predict(X_new)
    return ["Pass" if int(p) == 1 else "Fail" for p in preds]


def main() -> None:
    print("=== Practical 27: Student Exam Outcome Prediction ===")
    scaler, clf, train_acc = build_exam_model()
    print(f"Trained Logistic Regression Classifier (Training Accuracy: {train_acc*100:.2f}%)")

    test_students = [
        ("Aarav", 92.0, 85.0),
        ("Sneha", 77.0, 58.0),
        ("Kabir", 62.0, 39.0),
        ("Ananya", 42.0, 25.0),
    ]
    coords = [(att, marks) for _, att, marks in test_students]
    outcomes = predict_exam_outcomes(coords)
    probs = clf.predict_proba(scaler.transform(np.array(coords, dtype=float)))[:, 1]

    print("\nPredictions for New Students:")
    for (name, att, marks), outcome, p_pass in zip(test_students, outcomes, probs):
        print(
            f"  {name:8s} | Attendance={att:5.1f}%, Internal={marks:5.1f} "
            f"-> Predicted: {outcome:4s} (P(Pass)={p_pass:.3f})"
        )


if __name__ == "__main__":
    main()
