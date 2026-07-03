import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import os

BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
METRICS_DIR = os.path.join(BASE_DIR, "..", "results", "metrics")
PLOTS_DIR = os.path.join(BASE_DIR, "..", "results", "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

df = pd.read_csv(os.path.join(DATA_DIR, "heat_sink_dataset.csv"))
FEATURES = ["TDP_W", "V_air_m_s", "k_tim_W_mK"]

# --- 1. Correlation heatmap ---
corr = pd.read_csv(os.path.join(METRICS_DIR, "correlation_matrix.csv"), index_col=0)
fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr.columns)))
ax.set_yticks(range(len(corr.columns)))
ax.set_xticklabels(corr.columns, rotation=45, ha="right")
ax.set_yticklabels(corr.columns)
for i in range(len(corr.columns)):
    for j in range(len(corr.columns)):
        ax.text(j, i, f"{corr.values[i,j]:.2f}", ha="center", va="center", fontsize=8)
plt.colorbar(im, label="Pearson correlation")
plt.title("Correlation Matrix: Inputs vs Outputs")
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "plot_correlation_heatmap.png"), dpi=140)
plt.close()

# --- 2. Feature importance bar chart (Random Forest) ---
y_r = df["R_total_C_W"]
y_t = df["T_junction_C"]
X = df[FEATURES]

rf_r = RandomForestRegressor(n_estimators=300, random_state=42, n_jobs=-1).fit(X, y_r)
rf_t = RandomForestRegressor(n_estimators=300, random_state=42, n_jobs=-1).fit(X, y_t)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(FEATURES, rf_r.feature_importances_, color="#4C72B0")
axes[0].set_title("Feature Importance: R_total")
axes[0].set_ylabel("Importance")
axes[1].bar(FEATURES, rf_t.feature_importances_, color="#DD8452")
axes[1].set_title("Feature Importance: T_junction")
plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "plot_feature_importance.png"), dpi=140)
plt.close()

# --- 3. Response surfaces: R_total vs V_air (for a few k_tim), T_j vs TDP (for a few V_air) ---
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

sub = df[np.isclose(df["k_tim_W_mK"], df["k_tim_W_mK"].unique()[0])]
for ktim in [1.0, df["k_tim_W_mK"].unique()[2], 12.0]:
    s = df[np.isclose(df["k_tim_W_mK"], ktim, atol=0.5)]
    s = s[np.isclose(s["TDP_W"], 150, atol=15)].sort_values("V_air_m_s")
    axes[0].plot(s["V_air_m_s"], s["R_total_C_W"], marker="o", ms=3, label=f"k_tim≈{ktim:.1f}")
axes[0].set_xlabel("Air velocity (m/s)")
axes[0].set_ylabel("R_total (°C/W)")
axes[0].set_title("R_total vs Air Velocity")
axes[0].legend()
axes[0].grid(alpha=0.3)

for vair in [0.5, 7.5, 15.0]:
    s = df[np.isclose(df["V_air_m_s"], vair, atol=0.5)]
    s = s[np.isclose(s["k_tim_W_mK"], 4.0, atol=1.5)].sort_values("TDP_W")
    axes[1].plot(s["TDP_W"], s["T_junction_C"], marker="o", ms=3, label=f"V_air≈{vair}")
axes[1].set_xlabel("TDP (W)")
axes[1].set_ylabel("T_junction (°C)")
axes[1].set_title("T_junction vs TDP")
axes[1].legend()
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(PLOTS_DIR, "plot_response_curves.png"), dpi=140)
plt.close()

print("Saved: plot_correlation_heatmap.png, plot_feature_importance.png, plot_response_curves.png")
