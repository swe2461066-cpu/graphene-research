"""Plot band structure + DOS for pristine graphene, bulk LiC6 and monolayer LiC6.

Uses only actual QE output files. A system whose outputs are missing is
reported as "Not calculated" and drawn as an empty panel. Nothing is invented.

Pristine graphene uses the textbook reference outputs shipped with QE-SSP
(references/QE-SSP/gr/*/reference), which are labelled as such.
"""

import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"
REF = ROOT / "references" / "QE-SSP" / "gr"
RESULTS = ROOT / "results" / "superconductivity"

SYSTEMS = [
    # label, scf.out, bands .gnu, dos file, source tag
    ("Pristine graphene", REF / "bands" / "reference" / "scf.out",
     REF / "bands" / "reference" / "gr.bands.gnu", REF / "edos" / "reference" / "gr.dos",
     "QE-SSP textbook reference output (PBE)"),
    ("Bulk LiC6", BASE / "bulk-lic6" / "scf.out",
     BASE / "bulk-lic6" / "lic6.bands.dat.gnu", BASE / "bulk-lic6" / "lic6.dos.dat",
     "own QE calculation"),
    ("Monolayer LiC6", BASE / "mono-lic6" / "scf.out",
     BASE / "mono-lic6" / "lic6.bands.dat.gnu", BASE / "mono-lic6" / "lic6.dos.dat",
     "own QE calculation"),
]


def fermi_energy(scf_out):
    matches = re.findall(r"the Fermi energy is\s+([-+\d.]+)", scf_out.read_text(errors="ignore"))
    if not matches:
        raise ValueError(f"No Fermi energy in {scf_out}")
    return float(matches[-1])


def read_gnu(path):
    """Return list of (k, E) arrays, one per band (blocks separated by blank lines)."""
    bands, cur = [], []
    for line in path.read_text().splitlines():
        if not line.strip():
            if cur:
                bands.append(np.array(cur))
                cur = []
            continue
        cur.append([float(v) for v in line.split()[:2]])
    if cur:
        bands.append(np.array(cur))
    return bands


def read_dos(path):
    data = np.loadtxt(path, comments="#")
    return data[:, 0], data[:, 1]


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(len(SYSTEMS), 2, figsize=(10, 4 * len(SYSTEMS)),
                             gridspec_kw={"width_ratios": [3, 1]}, sharey=True)
    status = []
    for row, (label, scf, gnu, dos, source) in enumerate(SYSTEMS):
        ax_b, ax_d = axes[row]
        if not (scf.exists() and gnu.exists() and dos.exists()):
            for ax in (ax_b, ax_d):
                ax.text(0.5, 0.5, "Not calculated", ha="center", va="center",
                        transform=ax.transAxes, color="gray")
            ax_b.set_title(f"{label} — Not calculated")
            status.append(f"{label}: Not calculated (missing QE outputs)")
            continue
        ef = fermi_energy(scf)
        for band in read_gnu(gnu):
            ax_b.plot(band[:, 0], band[:, 1] - ef, color="tab:blue", lw=1)
        e, d = read_dos(dos)
        ax_d.plot(d, e - ef, color="tab:red", lw=1)
        for ax in (ax_b, ax_d):
            ax.axhline(0, color="k", ls="--", lw=0.8)
        ax_b.set_title(f"{label} ({source})")
        ax_b.set_ylabel("E − E_F (eV)")
        ax_d.set_xlabel("DOS (states/eV)")
        status.append(f"{label}: plotted, E_F = {ef:.4f} eV ({source})")
    axes[0][0].set_ylim(-4, 4)
    fig.tight_layout()
    out = RESULTS / "lic6-band-dos.png"
    fig.savefig(out, dpi=150)
    print("\n".join(status))
    print(f"Saved: {out}")


if __name__ == "__main__":
    main()
