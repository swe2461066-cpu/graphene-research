"""Numerical reproduction (Level 1) of Tc with the simplified Allen-Dynes formula.

lambda and omega_log come from Table 1 of Profeta, Calandra & Mauri,
Nature Physics 8, 131 (2012), DOI 10.1038/nphys2181.
These are NOT independent electron-phonon calculations.

Tc = omega_log / 1.2 * exp[-1.04 (1 + lambda) / (lambda - mu* (1 + 0.62 lambda))]
with the strong-coupling corrections f1 = f2 = 1.
"""

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "superconductivity"

CM_TO_K = 1.438776877  # 1 cm^-1 = hc/k_B Kelvin
MU_STAR = 0.115        # Coulomb pseudopotential used in the paper

# (name, lambda, omega_log [cm^-1], paper Tc [K]) from Table 1 of the paper.
MATERIALS = [
    ("Bulk CaC6", 0.68, 284.3, 11.5),
    ("Mono CaC6", 0.40, 309.9, 1.4),
    ("Bulk LiC6", 0.33, 715.7, 0.9),
    ("Mono LiC6", 0.61, 277.8, 8.1),
]


def calculate_tc(lam, omega_cm, mu=MU_STAR):
    """Return Tc in Kelvin for coupling lam and omega_log in cm^-1."""
    if lam <= 0 or omega_cm <= 0:
        raise ValueError("Invalid physical parameters")
    denominator = lam - mu * (1 + 0.62 * lam)
    if denominator <= 0:
        raise ValueError("Formula outside valid domain")
    omega_kelvin = omega_cm * CM_TO_K
    exponent = -1.04 * (1 + lam) / denominator
    return omega_kelvin / 1.2 * math.exp(exponent)


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import pandas as pd

    RESULTS.mkdir(parents=True, exist_ok=True)

    rows = []
    for name, lam, omega, paper in MATERIALS:
        tc = calculate_tc(lam, omega)
        rows.append({
            "material": name,
            "lambda": lam,
            "omega_log_cm-1": omega,
            "omega_log_K": round(omega * CM_TO_K, 2),
            "paper_Tc_K": paper,
            "python_Tc_K": round(tc, 2),
            "abs_diff_K": round(abs(tc - paper), 2),
        })
    table = pd.DataFrame(rows)
    table.to_csv(RESULTS / "tc-comparison.csv", index=False)
    print(table.to_string(index=False))

    # Paper vs Python bar chart.
    fig, ax = plt.subplots(figsize=(7, 4))
    x = range(len(table))
    ax.bar([i - 0.2 for i in x], table["paper_Tc_K"], width=0.4, label="Paper (Table 1)")
    ax.bar([i + 0.2 for i in x], table["python_Tc_K"], width=0.4, label="Python (Allen-Dynes)")
    ax.set_xticks(list(x), table["material"])
    ax.set_ylabel("Tc (K)")
    ax.set_title("Superconducting Tc: paper vs numerical reproduction")
    ax.legend()
    fig.tight_layout()
    fig.savefig(RESULTS / "tc-comparison.png", dpi=150)
    plt.close(fig)

    # Step 7: lambda sweep with omega_log and mu* fixed at monolayer LiC6 values.
    sweep = []
    lam = 0.20
    while lam <= 1.5001:
        try:
            sweep.append((round(lam, 2), calculate_tc(lam, 277.8)))
        except ValueError:
            pass
        lam += 0.01
    pd.DataFrame(sweep, columns=["lambda", "Tc_K"]).to_csv(RESULTS / "tc-lambda-sweep.csv", index=False)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot([s[0] for s in sweep], [s[1] for s in sweep])
    for lam_mark in (0.61, 0.8, 1.0):
        tc = calculate_tc(lam_mark, 277.8)
        ax.plot(lam_mark, tc, "o")
        ax.annotate(f"λ={lam_mark}: {tc:.1f} K", (lam_mark, tc), textcoords="offset points", xytext=(5, -12))
    ax.set_xlabel("Electron-phonon coupling λ")
    ax.set_ylabel("Tc (K)")
    ax.set_title("Tc vs λ (ω_log = 277.8 cm⁻¹, μ* = 0.115)")
    fig.tight_layout()
    fig.savefig(RESULTS / "tc-lambda-sweep.png", dpi=150)
    plt.close(fig)

    for lam_mark in (0.61, 0.8, 1.0):
        print(f"lambda={lam_mark}: Tc={calculate_tc(lam_mark, 277.8):.2f} K")
    print(f"Saved results to {RESULTS}")


if __name__ == "__main__":
    main()
