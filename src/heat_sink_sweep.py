# -*- coding: utf-8 -*-
"""
Heat Sink Parameter Sweep
Base physics model adapted from Heat_Sink_calculation.py (Expert Thermal / XThermal)

This script wraps the original single-point heat-sink calculation into a
function of (TDP, V_air, k_tim), sweeps these three parameters over
specified ranges, and saves the resulting dataset to CSV for downstream
ML surrogate modeling.
"""
import numpy as np
import pandas as pd
import itertools

# ---------------------------------------------------------------------------
# Fixed geometry / material parameters (unchanged from the original script)
# ---------------------------------------------------------------------------
L_die = 0.0525          # Die length in m
W_die = 0.045           # Die width in m
Thickness_die = 0.0022  # Die thickness in m

T_ambient = 25           # Ambient temperature in Celsius
L = 90e-3                # Heat sink length in meters
W = 116e-3                # Heat sink width in meters
H = 27e-3                 # Heat sink height in meters
Fin_Thickness = 0.8e-3   # Fin thickness in meters
N_fins = 60               # Number of fins
Base_Thickness = 2.5e-3   # Base thickness in meters
t_tim = 0.1e-3             # TIM thickness in meters
R_jc = 0.2                 # Junction-to-case thermal resistance in degC/W
# NOTE: the report (Thermal_Reference.pdf) states R_jc = 0.1 degC/W while the
# provided .py script uses R_jc = 0.2 degC/W. We keep the script's value
# (0.2) for consistency with the base model we were told to use, and flag
# the discrepancy explicitly in the report/limitations section.

# Air properties at 25 degC (held fixed; only V_air is swept)
k_air = 0.0262      # Thermal conductivity of air (W/m.K)
nu_air = 1.57e-5    # Kinematic viscosity of air (m^2/s)
Pr_air = 0.71       # Prandtl number


def heat_sink_design(TDP, V_air, k_tim):
    """
    Computes thermal resistance network and junction temperature for a given
    TDP (W), air velocity (m/s) and TIM thermal conductivity (W/m.K).
    Returns a dict of intermediate and final results.
    """
    # Fin spacing
    s_f = (W - (N_fins * Fin_Thickness)) / (N_fins - 1)

    # Reynolds number
    Re = (V_air * s_f) / nu_air

    # Nusselt number (laminar vs turbulent)
    if Re < 2300:
        Nu = 1.86 * ((Re * Pr_air * (2 * s_f) / L) ** (1 / 3))
        flow_regime = "laminar"
    else:
        Nu = 0.023 * (Re ** 0.8) * (Pr_air ** 0.3)
        flow_regime = "turbulent"

    # Convective heat transfer coefficient
    h = (Nu * k_air) / (2 * s_f)

    # Fin height
    h_fin = H - Base_Thickness

    # Areas
    A_fin = N_fins * (2 * h_fin * L) + (s_f * L)
    A_Total_base = (L * W)
    A_base_convection = A_Total_base - (Fin_Thickness * N_fins * L)
    A_total = A_fin + A_base_convection

    # Convective resistance
    R_conv = 1 / (h * A_total)

    # TIM resistance
    A_die = L_die * W_die
    R_tim = t_tim / (k_tim * A_die)

    # Heat sink & total resistance
    R_hs = R_conv + R_tim
    R_total = R_jc + R_hs

    # Junction temperature
    T_j = T_ambient + (TDP * R_total)

    return {
        "TDP_W": TDP,
        "V_air_m_s": V_air,
        "k_tim_W_mK": k_tim,
        "Fin_spacing_m": s_f,
        "Reynolds_number": Re,
        "Flow_regime": flow_regime,
        "Nusselt_number": Nu,
        "h_conv_W_m2K": h,
        "A_total_m2": A_total,
        "R_conv_C_W": R_conv,
        "R_tim_C_W": R_tim,
        "R_hs_C_W": R_hs,
        "R_total_C_W": R_total,
        "T_junction_C": T_j,
    }


def run_sweep(
    tdp_range=(30, 250),
    tdp_n=25,
    vair_range=(0.5, 15),
    vair_n=25,
    ktim_range=(1, 12),
    ktim_n=6,
):
    """
    Full-factorial grid sweep over TDP, V_air, k_tim.
    Grid is chosen (25 x 25 x 6 = 3750 points) to give the ML models a dense,
    evenly-sampled, reproducible dataset -- large enough to learn the
    laminar/turbulent kink in Re, small enough to train instantly.
    """
    tdp_vals = np.linspace(tdp_range[0], tdp_range[1], tdp_n)
    vair_vals = np.linspace(vair_range[0], vair_range[1], vair_n)
    ktim_vals = np.linspace(ktim_range[0], ktim_range[1], ktim_n)

    records = []
    for TDP, V_air, k_tim in itertools.product(tdp_vals, vair_vals, ktim_vals):
        records.append(heat_sink_design(TDP, V_air, k_tim))

    df = pd.DataFrame.from_records(records)
    return df


if __name__ == "__main__":
    # Sanity check against the original single-point script (TDP=150, V=1, k_tim=4.0)
    base_case = heat_sink_design(150, 1, 4.0)
    print("Sanity check (should match original script's ~0.373 C/W, ~80.96 degC*):")
    print(f"  R_total = {base_case['R_total_C_W']:.6f} C/W")
    print(f"  T_j     = {base_case['T_junction_C']:.4f} C")
    print("  (*Excel reference used R_jc=0.1; script uses R_jc=0.2 -> ~0.05C/W higher R_total)")
    print()

    df = run_sweep()
    print(f"Generated dataset with {len(df)} rows and {len(df.columns)} columns.")
    print(df.head())

    import os
    out_path = os.path.join(os.path.dirname(__file__), "..", "data", "heat_sink_dataset.csv")
    df.to_csv(out_path, index=False)
    print(f"\nSaved dataset to {out_path}")
