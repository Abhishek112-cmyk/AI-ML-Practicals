#!/usr/bin/env python3
"""Unit 5 - Practical 26: Min-Max Scaling and Z-Score Standardization on Numerical Data."""

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler


def scale_and_standardize(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Apply Min-Max Scaling [0, 1] and Z-score Standardization (mean=0, std=1)."""
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    if not numeric_cols:
        raise ValueError("DataFrame must contain at least one numerical column.")

    mm_scaler = MinMaxScaler()
    std_scaler = StandardScaler()

    minmax_df = df.copy()
    standard_df = df.copy()

    minmax_df[numeric_cols] = mm_scaler.fit_transform(df[numeric_cols])
    standard_df[numeric_cols] = std_scaler.fit_transform(df[numeric_cols])

    return minmax_df, standard_df


def main() -> None:
    print("=== Practical 26: Min-Max Scaling & Standardization ===")
    raw_df = pd.DataFrame(
        {
            "Student": ["S1", "S2", "S3", "S4", "S5"],
            "Study_Hours": [2.0, 4.5, 6.0, 8.0, 10.0],
            "Attendance_Pct": [55.0, 68.0, 75.0, 88.0, 96.0],
            "Lab_Score": [35.0, 58.0, 72.0, 85.0, 95.0],
        }
    )

    minmax_df, standard_df = scale_and_standardize(raw_df)

    print("\n1. Original Numerical Data:")
    print(raw_df.to_string(index=False))

    print("\n2. After Min-Max Scaling [0, 1]:")
    print(minmax_df.round(4).to_string(index=False))

    print("\n3. After Z-Score Standardization (Mean=0, Std=1):")
    print(standard_df.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
