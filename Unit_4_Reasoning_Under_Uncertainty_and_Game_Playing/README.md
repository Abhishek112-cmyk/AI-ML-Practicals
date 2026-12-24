# Unit 4: Reasoning Under Uncertainty and Game Playing

All 6 practicals for **Unit 4** are implemented in **Python 3 (`.py`)** with deterministic, self-contained outputs.

## Practicals Overview

| Practical | File | Topic | Run Command |
|---|---|---|---|
| Practical 19 | `practical_19_bayes_theorem_diagnostics.py` | Conditional, marginal, and posterior probabilities via Bayes' Theorem | `python3 practical_19_bayes_theorem_diagnostics.py` |
| Practical 20 | `practical_20_bayesian_network_burglary_alarm.py` | Burglary-Alarm Bayesian Network joint & posterior inference by enumeration | `python3 practical_20_bayesian_network_burglary_alarm.py` |
| Practical 21 | `practical_21_uncertain_reasoning_confidence_factors.py` | MYCIN-style Confidence Factors (`CF`) and rule-weight combination | `python3 practical_21_uncertain_reasoning_confidence_factors.py` |
| Practical 22 | `practical_22_bayesian_weather_prediction.py` | Bayesian Weather Predictor given temperature and humidity observations | `python3 practical_22_bayesian_weather_prediction.py` |
| Practical 23 | `practical_23_tic_tac_toe_minmax.py` | 3x3 Tic-Tac-Toe adversarial agent using Min-Max game-tree search | `python3 practical_23_tic_tac_toe_minmax.py` |
| Practical 24 | `practical_24_alpha_beta_pruning.py` | Alpha-Beta Pruning vs. plain Min-Max node-evaluation comparison | `python3 practical_24_alpha_beta_pruning.py` |

## Highlights
- **Practicals 19 & 20:** Compute exact Bayesian posteriors, including Russell & Norvig's benchmark `P(Burglary=True | JohnCalls=True, MaryCalls=True) = 0.28417`.
- **Practicals 21 & 22:** Combine positive and negative certainty factors within `[-1, 1]` and infer normalized weather distributions from sensory evidence.
- **Practicals 23 & 24:** Demonstrate unbeatable 3x3 Tic-Tac-Toe play and measure leaf-evaluation savings achieved by Alpha-Beta cutoffs without changing the minimax decision.
