# AI/ML Methodology

## Current implementation
- Deterministic dashboard, risk, demand, anomaly, and recommendation logic.
- A rule-based assistant fallback.
- Transparent stress and intervention formulas in FutureSim.
- The assistant can use a configured live LLM grounded in the demonstration records, with a deterministic fallback when live AI is not configured or available.

## Explainability
Each important FutureSim output identifies assumptions and a formula notice. Nearby results separate GPS, environmental model, and simulated neighborhood data.

## Validation status
No longitudinal labeled dataset or holdout test proves real-world accuracy. Therefore, the project has no claim of trained-model performance. Suitable future metrics include MAE/RMSE for demand, precision/recall for anomaly detection, calibration error for risk probability, and scenario back-testing against observed demand/supply.
