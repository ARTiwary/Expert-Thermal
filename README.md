# Heat Sink AI/ML Assessment — Expert Thermal / XThermal

This repository contains the full submission for the Expert Thermal / XThermal
AI/ML assessment (Tasks 1–4).

## Folder Structure

```
heatsink_ai_assessment/
│
├── README.md                              <- this file
├── requirements.txt                       <- Python dependencies
│
├── docs/
│   └── original_Heat_Sink_calculation.py  <- unmodified script as provided
│
├── src/                                   <- all executable code (Task 1)
│   ├── heat_sink_sweep.py                 <- refactored model + parameter sweep -> generates CSV
│   ├── ml_surrogate_model.py              <- trains/evaluates ML surrogate models
│   └── make_plots.py                      <- generates all report figures
│
├── data/
│   └── heat_sink_dataset.csv              <- 3,750-row parameter sweep dataset 
│
├── results/
│   ├── metrics/
│   │   ├── ml_results_summary.json        <- MAE/RMSE/R2, coefficients, feature importances
│   │   └── correlation_matrix.csv         <- Pearson correlation matrix
│   └── plots/
│       ├── plot_correlation_heatmap.png
│       ├── plot_feature_importance.png
│       └── plot_response_curves.png
│
└── reports/
    ├── Task1_Summary_Report.md            <- ML model & sensitivity analysis write-up
    ├── Task2_Agentic_AI_Understanding.md  <- written in own words, no AI assistance
    ├── Task3_AI_Use_Case_Evaluation.md    <- AI feature proposals for the platform
    └── Task4_Motivation_and_Ownership.md  <- written in own words
```

## How to Run

All scripts resolve their input/output paths relative to their own location,
so they work correctly no matter which directory you run them from.

```bash
cd src

# 1. Run the parameter sweep -> writes ../data/heat_sink_dataset.csv
python heat_sink_sweep.py

# 2. Train and evaluate the ML surrogate models -> writes ../results/metrics/
python ml_surrogate_model.py

# 3. Generate report figures -> writes ../results/plots/
python make_plots.py
```

Install dependencies first if needed:

```bash
pip install -r ../requirements.txt
```

## Task Summary

| Task | Deliverable | Location |
|---|---|---|
| 1 | Modified model + parameter sweep | `src/heat_sink_sweep.py` |
| 1 | CSV dataset | `data/heat_sink_dataset.csv` |
| 1 | ML surrogate models + evaluation | `src/ml_surrogate_model.py`, `results/metrics/` |
| 1 | Correlation / sensitivity analysis | `results/metrics/correlation_matrix.csv`, `results/plots/` |
| 1 | Summary report | `reports/Task1_Summary_Report.md` |
| 2 | Agentic AI / Workflow AI understanding | `reports/Task2_Agentic_AI_Understanding.md` |
| 3 | AI use case evaluation | `reports/Task3_AI_Use_Case_Evaluation.md` |
| 4 | Motivation & ownership | `reports/Task4_Motivation_and_Ownership.md` |