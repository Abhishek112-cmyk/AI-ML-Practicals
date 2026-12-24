#!/usr/bin/env python3
"""Unit 5 - Practical 25: Naive Bayes Classifier on a Small Categorical Dataset."""

import numpy as np
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import OrdinalEncoder

# Classic 14-instance Play-Sport dataset: [Outlook, Temperature, Humidity, Windy] -> Play
DATASET = [
    ("Sunny", "Hot", "High", "False", "No"),
    ("Sunny", "Hot", "High", "True", "No"),
    ("Overcast", "Hot", "High", "False", "Yes"),
    ("Rain", "Mild", "High", "False", "Yes"),
    ("Rain", "Cool", "Normal", "False", "Yes"),
    ("Rain", "Cool", "Normal", "True", "No"),
    ("Overcast", "Cool", "Normal", "True", "Yes"),
    ("Sunny", "Mild", "High", "False", "No"),
    ("Sunny", "Cool", "Normal", "False", "Yes"),
    ("Rain", "Mild", "Normal", "False", "Yes"),
    ("Sunny", "Mild", "Normal", "True", "Yes"),
    ("Overcast", "Mild", "High", "True", "Yes"),
    ("Overcast", "Hot", "Normal", "False", "Yes"),
    ("Rain", "Mild", "High", "True", "No"),
]


def manual_naive_bayes_proba(
    X_raw: list[tuple[str, ...]],
    y_raw: list[str],
    query: tuple[str, ...],
    alpha: float = 1.0,
) -> dict[str, float]:
    """Compute Laplace-smoothed Naive Bayes posterior probabilities using NumPy."""
    classes = sorted(set(y_raw))
    n_samples = len(y_raw)
    n_features = len(X_raw[0])
    distinct_per_feat = [len({row[f] for row in X_raw}) for f in range(n_features)]

    scores: dict[str, float] = {}
    for cls in classes:
        cls_rows = [row for row, label in zip(X_raw, y_raw) if label == cls]
        cls_count = len(cls_rows)
        # Prior with Laplace smoothing matching scikit-learn CategoricalNB class empirical prior
        prior = cls_count / n_samples
        cond_prod = 1.0
        for f_idx, val in enumerate(query):
            matches = sum(1 for row in cls_rows if row[f_idx] == val)
            cond = (matches + alpha) / (cls_count + alpha * distinct_per_feat[f_idx])
            cond_prod *= cond
        scores[cls] = float(np.float64(prior * cond_prod))

    total = sum(scores.values())
    return {cls: scores[cls] / total for cls in classes}


def train_and_predict_naive_bayes() -> dict:
    X_raw = [row[:4] for row in DATASET]
    y_raw = [row[4] for row in DATASET]

    encoder = OrdinalEncoder()
    X_enc = encoder.fit_transform(X_raw)
    classes = ["No", "Yes"]
    y_enc = np.array([classes.index(lbl) for lbl in y_raw])

    clf = CategoricalNB(alpha=1.0)
    clf.fit(X_enc, y_enc)

    train_preds = clf.predict(X_enc)
    accuracy = float(np.mean(train_preds == y_enc))

    query = ("Sunny", "Cool", "High", "True")
    manual_post = manual_naive_bayes_proba(X_raw, y_raw, query, alpha=1.0)
    sk_probs = clf.predict_proba(encoder.transform([query]))[0]
    sk_post = {"No": float(sk_probs[0]), "Yes": float(sk_probs[1])}

    matches = all(np.isclose(manual_post[c], sk_post[c], atol=1e-6) for c in classes)
    return {
        "accuracy": accuracy,
        "query": query,
        "manual_posterior": manual_post,
        "sklearn_posterior": sk_post,
        "manual_matches_sklearn": bool(matches),
    }


def main() -> None:
    print("=== Practical 25: Naive Bayes Classifier (NumPy + scikit-learn) ===")
    res = train_and_predict_naive_bayes()
    print(f"Dataset Size          : {len(DATASET)} samples, 4 categorical features")
    print(f"Training Accuracy     : {res['accuracy']*100:.2f}%")
    print(f"Query Observation     : {res['query']}")
    print(f"Manual NB Posterior   : { {k: round(v, 4) for k, v in res['manual_posterior'].items()} }")
    print(f"Sklearn NB Posterior  : { {k: round(v, 4) for k, v in res['sklearn_posterior'].items()} }")
    predicted = max(res["manual_posterior"], key=res["manual_posterior"].get)
    print(f"Predicted Class       : {predicted} (Exact match verified: {res['manual_matches_sklearn']})")


if __name__ == "__main__":
    main()
