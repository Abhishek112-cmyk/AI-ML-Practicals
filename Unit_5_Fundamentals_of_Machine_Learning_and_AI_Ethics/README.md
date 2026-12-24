# Unit 5: Fundamentals of Machine Learning and AI Ethics

All 6 practicals for **Unit 5** are implemented in **Python 3 (`.py`)** using `numpy`, `pandas`, and `scikit-learn`.

## Practicals Overview

| Practical | File | Topic | Run Command |
|---|---|---|---|
| Practical 25 | `practical_25_naive_bayes_classifier.py` | Naive Bayes Classifier (manual Laplace-smoothed probabilities + `scikit-learn` check) | `python3 practical_25_naive_bayes_classifier.py` |
| Practical 26 | `practical_26_scaling_standardization.py` | Numerical feature normalization via Min-Max Scaling and Z-score Standardization | `python3 practical_26_scaling_standardization.py` |
| Practical 27 | `practical_27_exam_outcome_prediction.py` | Student Exam Performance Prediction from attendance (%) and internal marks | `python3 practical_27_exam_outcome_prediction.py` |
| Practical 28 | `practical_28_bias_variance_tradeoff.py` | Bias-Variance Tradeoff across Decision Tree complexity (`max_depth` constraints) | `python3 practical_28_bias_variance_tradeoff.py` |
| Practical 29 | `practical_29_confusion_matrix_accuracy.py` | 2x2 Confusion Matrix (`TP`, `TN`, `FP`, `FN`) and Classifier Accuracy (%) | `python3 practical_29_confusion_matrix_accuracy.py` |
| Practical 30 | `practical_30_loan_approval_classifier.py` | Distance-based (k-NN) & Rule-based Loan Approval evaluated with Precision, Recall, and F1 | `python3 practical_30_loan_approval_classifier.py` |

## Highlights
- **Practical 25:** Verifies exact equivalence between manual Laplace-smoothed Naive Bayes posteriors and `CategoricalNB`.
- **Practical 26:** Displays side-by-side raw, `[0, 1]` Min-Max scaled, and zero-mean unit-variance standardized DataFrames.
- **Practicals 27 & 28:** Predict student pass/fail probabilities and demonstrate how low tree depth causes high bias (underfitting) while unconstrained depth causes high variance (overfitting).
- **Practicals 29 & 30:** Compute complete binary classification metrics (`TP`, `TN`, `FP`, `FN`, Accuracy %, Precision, Recall, F1-score) on realistic diagnostic and loan-approval benchmarks.
