## 1. Approach

The provided `Heat_Sink_calculation.py` script was refactored from a single-point
calculation into a function `heat_sink_design(TDP, V_air, k_tim)` returning the full
thermal-resistance network breakdown. All other geometry, material, and air-property
constants were kept fixed at their original values.

A full-factorial grid sweep was run over:

| Parameter | Range | Points |
|---|---|---|
| TDP | 30 – 250 W | 25 |
| Air velocity | 0.5 – 15 m/s | 25 |
| TIM conductivity (k_tim) | 1 – 12 W/m·K | 6 |

This produced **3,750 rows**, saved to `heat_sink_dataset.csv`, with 14 columns
covering inputs, intermediate values (Reynolds/Nusselt number, flow regime, h_conv),
and outputs (R_total, T_junction).

A grid (rather than pure random sampling) was chosen for reproducibility and to
guarantee even coverage of the laminar/turbulent transition at Re = 2300, which is
a discontinuity in the underlying physics that the ML model needs to learn.

## 2. Assumptions & Notes

- All geometry (fin count, spacing, base thickness, die area) and air properties
  (k_air, ν_air, Pr) were held fixed at the original script's values — only TDP,
  V_air, and k_tim were varied, per the assignment instructions.
- **Discrepancy found:** the provided Python script uses `R_jc = 0.2 °C/W`, while
  the reference report (`ET_Assessment/Thermal_Reference.pdf`) states `R_jc = 0.1 °C/W`.
  The script's value (0.2) was kept as the base model for consistency with the code
  we were asked to extend; this is flagged as a limitation below.
- The correlation model (Sieder-Tate / Dittus-Boelter) assumes fully-developed
  channel flow between parallel fins — reasonable given the problem framing, but an
  approximation of the true 3D flow field.

## 3. ML Surrogate Models

Two models were trained per target (R_total, T_junction), on an 80/20 train/test
split (random_state=42):

- **Linear Regression** (with standardized features) — simple, interpretable baseline.
  Chosen to test whether the relationship is well-approximated by a plane in
  (TDP, V_air, k_tim) space, and to give directly-interpretable coefficients.
- **Random Forest Regressor** (300 trees) — chosen specifically because the
  underlying physics has a **non-smooth kink at Re = 2300** (laminar→turbulent
  transition uses two different formulas) and a **1/h nonlinearity** in the
  convection term, neither of which a linear model can represent.

### Results

| Target | Model | MAE | RMSE | R² |
|---|---|---|---|---|
| R_total (°C/W) | Linear Regression | 0.0139 | 0.0193 | 0.690 |
| R_total (°C/W) | **Random Forest** | ~0.0000 | ~0.0000 | **1.000** |
| T_junction (°C) | Linear Regression | 2.501 | 3.409 | 0.973 |
| T_junction (°C) | **Random Forest** | 0.223 | 0.548 | **0.999** |

**Interpretation:** Random Forest essentially reproduces the deterministic physics
function exactly (as expected — the data has no noise, and RF can fit arbitrary
nonlinear/piecewise functions given enough samples). Linear Regression does
reasonably on T_junction (R²=0.97) because T_j is dominated by an almost-linear TDP
term, but performs noticeably worse on R_total (R²=0.69) because R_total depends on
V_air through a nonlinear inverse relationship (h ∝ Re^0.8 or Re^(1/3), then
R_conv ∝ 1/h) that a straight line cannot capture.

## 4. Correlation / Sensitivity Analysis

**Random Forest feature importances:**

| Feature | Importance for R_total | Importance for T_junction |
|---|---|---|
| TDP | ~0.00 | **0.935** |
| Air velocity | **0.842** | 0.055 |
| k_tim | 0.158 | 0.009 |

**Pearson correlation with outputs:**

| Feature | corr(R_total) | corr(T_junction) |
|---|---|---|
| TDP | 0.000 | **0.967** |
| Air velocity | **-0.770** | -0.177 |
| k_tim | -0.319 | -0.073 |

**Key findings:**
- **R_total is completely independent of TDP** (importance ≈ 0, correlation = 0) —
  this is physically correct: none of the resistance terms (R_jc, R_TIM, R_conv)
  depend on heat load in this model.
- **Air velocity is the dominant driver of R_total** (84% importance), consistent
  with convective resistance scaling as ~1/h, and h increasing with Re (hence V_air).
- **TDP is the dominant driver of T_junction** (93.5% importance) since
  `T_j = T_ambient + TDP × R_total` is directly proportional to TDP.
- **k_tim (TIM conductivity) has a smaller but non-trivial effect** on R_total
  (~16% importance) — diminishing returns are visible in the response curves,
  since R_TIM is usually much smaller than R_conv in this design.

See `plot_correlation_heatmap.png`, `plot_feature_importance.png`, and
`plot_response_curves.png` for visual confirmation.

## 5. Limitations

- The dataset is **noise-free** (deterministic physics), so R² values near 1.0 for
  Random Forest reflect interpolation accuracy within the sampled grid, not
  generalization to a physically noisy/measured dataset. Real sensor data would
  show lower achievable R².
- The model only varies 3 of many possible parameters — geometry (fin count,
  spacing, height), material choice, and ambient temperature are all held fixed.
  A more complete surrogate would sweep these too.
- The Nu correlations (Sieder-Tate / Dittus-Boelter) are themselves approximations;
  the ML surrogate can only be as accurate as the underlying physical model it's
  trained on ("garbage in, garbage out" — the surrogate learns the code's behavior,
  not ground-truth reality).
- R_jc discrepancy noted in Section 2 was not resolved — for a production system
  this should be confirmed against the actual processor datasheet.

## 6. Areas for Improvement / Optimization

- Extend the sweep to geometry parameters (fin count, fin height, base thickness)
  to build a true multi-variable design-optimization surrogate.
- Add measurement noise / uncertainty bands to simulate real validation data and
  get a more realistic accuracy benchmark.
- Try a **physics-informed model** (e.g., predicting the *residual* between a
  simplified analytical formula and the true value) to combine interpretability
  with accuracy — directly relevant to the "physics-aware AI" theme of this role.
- Use Bayesian optimization or gradient-based search on top of the surrogate to
  recommend optimal fin geometry/air velocity for a target T_junction, instead of
  just predicting outcomes.

## Deliverable Files
- `heat_sink_sweep.py` — refactored model + sweep generator
- `heat_sink_dataset.csv` — 3,750-row parameter sweep dataset
- `ml_surrogate_model.py` — model training/evaluation/sensitivity analysis
- `ml_results_summary.json`, `correlation_matrix.csv` — numeric results
- `plot_correlation_heatmap.png`, `plot_feature_importance.png`, `plot_response_curves.png`
