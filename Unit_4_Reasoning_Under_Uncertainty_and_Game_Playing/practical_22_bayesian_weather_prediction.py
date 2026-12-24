#!/usr/bin/env python3
"""Unit 4 - Practical 22: Probabilistic / Bayesian Weather Prediction from Observations."""

# Prior Weather Distribution P(Weather)
WEATHER_PRIORS = {
    "Sunny": 0.50,
    "Overcast": 0.25,
    "Rainy": 0.25,
}

# Conditional Likelihoods P(Temperature | Weather)
TEMP_LIKELIHOOD = {
    "Sunny": {"hot": 0.55, "mild": 0.35, "cool": 0.10},
    "Overcast": {"hot": 0.25, "mild": 0.50, "cool": 0.25},
    "Rainy": {"hot": 0.10, "mild": 0.35, "cool": 0.55},
}

# Conditional Likelihoods P(Humidity | Weather)
HUMIDITY_LIKELIHOOD = {
    "Sunny": {"high": 0.25, "normal": 0.75},
    "Overcast": {"high": 0.55, "normal": 0.45},
    "Rainy": {"high": 0.85, "normal": 0.15},
}


def predict_weather(temperature: str, humidity: str) -> dict[str, float]:
    """Compute posterior P(Weather | temperature, humidity) via Naive Bayesian inference."""
    temp_key = temperature.strip().lower()
    hum_key = humidity.strip().lower()

    unnormalized: dict[str, float] = {}
    for state, prior in WEATHER_PRIORS.items():
        if temp_key not in TEMP_LIKELIHOOD[state]:
            raise ValueError(f"Unsupported temperature '{temperature}'")
        if hum_key not in HUMIDITY_LIKELIHOOD[state]:
            raise ValueError(f"Unsupported humidity '{humidity}'")

        likelihood = TEMP_LIKELIHOOD[state][temp_key] * HUMIDITY_LIKELIHOOD[state][hum_key]
        unnormalized[state] = prior * likelihood

    evidence_prob = sum(unnormalized.values())
    return {state: val / evidence_prob for state, val in unnormalized.items()}


def main() -> None:
    print("=== Practical 22: Bayesian Weather Condition Predictor ===")
    observations = [
        ("hot", "normal"),
        ("mild", "high"),
        ("cool", "high"),
    ]

    for temp, hum in observations:
        posteriors = predict_weather(temp, hum)
        most_likely = max(posteriors, key=posteriors.get)
        formatted = ", ".join(f"{k}={v:.3f}" for k, v in posteriors.items())
        print(
            f"Observation (Temp={temp:4s}, Humidity={hum:6s}) -> "
            f"[{formatted}] => Predicted: {most_likely}"
        )


if __name__ == "__main__":
    main()
