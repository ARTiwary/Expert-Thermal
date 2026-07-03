# -*- coding: utf-8 -*-
"""
ML Surrogate Model for Heat Sink Thermal Performance
Trains models to predict R_total_C_W and T_junction_C from
(TDP_W, V_air_m_s, k_tim_W_mK) using the swept dataset.

Models used:
  1. Linear Regression   - simple interpretable baseline
  2. Random Forest        - captures nonlinearity, incl. the laminar/turbulent
                             kink in Reynolds number that Linear Regression
                             cannot represent
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
import json
import os

RANDOM_STATE = 42
BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
RESULTS_DIR = os.path.join(BASE_DIR, "..", "results", "metrics")
os.makedirs(RESULTS_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------------------------
df = pd.read_csv(os.path.join(DATA_DIR, "heat_sink_dataset.csv"))

FEATURES = ["TDP_W", "V_air_m_s", "k_tim_W_mK"]
TARGETS = ["R_total_C_W", "T_junction_C"]

X = df[FEATURES]
results = {}

# ---------------------------------------------------------------------------
# 2. Train/evaluate a model per target
# ---------------------------------------------------------------------------
for target in TARGETS:
    y = df[target]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE
    )

    target_results = {}

    # --- Model 1: Linear Regression (with feature scaling) ---
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)

    lin_model = LinearRegression()
    lin_model.fit(X_train_s, y_train)
    y_pred_lin = lin_model.predict(X_test_s)

    target_results["LinearRegression"] = {
        "MAE": mean_absolute_error(y_test, y_pred_lin),
        "RMSE": np.sqrt(mean_squared_error(y_test, y_pred_lin)),
        "R2": r2_score(y_test, y_pred_lin),
        "coefficients": dict(zip(FEATURES, lin_model.coef_)),
    }

    # --- Model 2: Random Forest ---
    rf_model = RandomForestRegressor(
    n_estimators=100, max_depth=10, min_samples_split=5, random_state=RANDOM_STATE, n_jobs=-1
    )
    rf_model.fit(X_train, y_train)
    y_pred_rf = rf_model.predict(X_test)

    target_results["RandomForest"] = {
        "MAE": mean_absolute_error(y_test, y_pred_rf),
        "RMSE": np.sqrt(mean_squared_error(y_test, y_pred_rf)),
        "R2": r2_score(y_test, y_pred_rf),
        "feature_importances": dict(zip(FEATURES, rf_model.feature_importances_)),
    }

    results[target] = target_results

# ---------------------------------------------------------------------------
# 3. Correlation / sensitivity analysis
# ---------------------------------------------------------------------------
corr_matrix = df[FEATURES + TARGETS].corr()

# ---------------------------------------------------------------------------
# 4. Report results
# ---------------------------------------------------------------------------
print("=" * 70)
print("MODEL EVALUATION RESULTS")
print("=" * 70)
for target, model_results in results.items():
    print(f"\nTarget: {target}")
    for model_name, metrics in model_results.items():
        print(f"  {model_name}:")
        print(f"    MAE  = {metrics['MAE']:.6f}")
        print(f"    RMSE = {metrics['RMSE']:.6f}")
        print(f"    R2   = {metrics['R2']:.6f}")

print("\n" + "=" * 70)
print("RANDOM FOREST FEATURE IMPORTANCES (sensitivity indicator)")
print("=" * 70)
for target, model_results in results.items():
    print(f"\n{target}:")
    imp = model_results["RandomForest"]["feature_importances"]
    for feat, val in sorted(imp.items(), key=lambda x: -x[1]):
        print(f"  {feat:15s}: {val:.4f}")

print("\n" + "=" * 70)
print("CORRELATION MATRIX (Pearson)")
print("=" * 70)
print(corr_matrix.round(3))

# Save numeric results + correlation matrix for the report
with open(os.path.join(RESULTS_DIR, "ml_results_summary.json"), "w") as f:
    json.dump(
        {
            "metrics": {
                target: {
                    model: {k: v for k, v in m.items() if k not in ("coefficients", "feature_importances")}
                    for model, m in model_results.items()
                }
                for target, model_results in results.items()
            },
            "linear_coefficients": {
                target: results[target]["LinearRegression"]["coefficients"]
                for target in TARGETS
            },
            "rf_feature_importances": {
                target: results[target]["RandomForest"]["feature_importances"]
                for target in TARGETS
            },
        },
        f,
        indent=2,
    )

corr_matrix.to_csv(os.path.join(RESULTS_DIR, "correlation_matrix.csv"))
print(f"\nSaved: {RESULTS_DIR}/ml_results_summary.json, {RESULTS_DIR}/correlation_matrix.csv")
