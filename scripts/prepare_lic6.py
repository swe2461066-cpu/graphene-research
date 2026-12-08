"""Generate Quantum ESPRESSO inputs for bulk and monolayer LiC6.

Reference: Profeta, Calandra & Mauri, Nature Physics 8, 131 (2012),
DOI 10.1038/nphys2181.

Structural values (a, h) come from Table 1 of the paper.
ecutrho, nbnd, smearing and the NSCF/DOS grids are initial educational
settings. Their convergence must be verified before scientific use.
This script only writes input files. It never runs QE.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"

# sqrt(3) x sqrt(3) R30 cell: six carbons form a hexagon around the origin.
# Lithium sits at the origin, above the hexagon centre (hollow site).
CARBON = [
    (1 / 3, 0.0),
    (1 / 3, 1 / 3),
    (0.0, 1 / 3),
    (2 / 3, 0.0),
    (2 / 3, 2 / 3),
    (0.0, 2 / 3),
]

PSEUDO = {"C": ("12.0107", "C.pz-hgh.UPF"), "Li": ("6.941", "Li.pz-hgh.UPF")}

ECUTWFC = 65.0   # Ry, paper Methods section
ECUTRHO = 260.0  # Ry, 4 x ecutwfc for norm-conserving PPs (educational)
NBND = 24        # 27 valence electrons -> ~14 occupied bands + empty bands
DEGAUSS = 0.02   # Ry, Marzari-Vanderbilt smearing (educational)

# Gamma - M - K - Gamma for the hexagonal (ibrav = 4) Brillouin zone.
BAND_PATH = """K_POINTS (crystal_b)
4
0.0000000000 0.0000000000 0.0 40 ! G
0.5000000000 0.0000000000 0.0 25 ! M
0.3333333333 0.3333333333 0.0 45 ! K
0.0000000000 0.0000000000 0.0 1  ! G
"""

SYSTEMS = {
    # name: a (A), c (A), h (A), SCF grid, NSCF/DOS grid
    "mono-lic6": dict(a=4.26, c=20.0, h=1.83, scf=(14, 14, 1), dos=(36, 36, 1)),
    "bulk-lic6": dict(a=4.29, c=3.66, h=1.83, scf=(12, 12, 10), dos=(24, 24, 20)),
}


def pw_input(calculation, a, c, positions, kpoints, nbnd=None, nosym=False):
    extra = ""
    if nbnd:
        extra += f"  nbnd = {nbnd},\n"
    if nosym:
        extra += "  nosym = .true.,\n"
    occupations = "  occupations = 'smearing', smearing = 'mv', degauss = {:.3f},\n".format(DEGAUSS)
    if calculation == "nscf":
        occupations = "  occupations = 'tetrahedra_opt',\n"
    species = "".join(f"{el} {m} {pp}\n" for el, (m, pp) in PSEUDO.items())
    return f"""&CONTROL
  calculation = '{calculation}',
  prefix = 'lic6',
  outdir = './tmp',
  pseudo_dir = '../pseudo',
  verbosity = 'high',
/
&SYSTEM
  ibrav = 4,
  A = {a:.6f},
  C = {c:.6f},
  nat = 7,
  ntyp = 2,
  ecutwfc = {ECUTWFC},
  ecutrho = {ECUTRHO},
{occupations}{extra}/
&ELECTRONS
  conv_thr = 1.0d-9,
  mixing_beta = 0.4,
/
ATOMIC_SPECIES
{species}ATOMIC_POSITIONS (crystal)
{positions}{kpoints}"""


def grid(k):
    return "K_POINTS (automatic)\n{} {} {} 0 0 0\n".format(*k)


def prepare(name, a, c, h, scf, dos):
    folder = BASE / name
    (folder / "tmp").mkdir(parents=True, exist_ok=True)

    z_c = 0.5
    z_li = (z_c + h / c) % 1.0
    positions = "".join(f"C  {x:.10f} {y:.10f} {z_c:.10f}\n" for x, y in CARBON)
    positions += f"Li 0.0000000000 0.0000000000 {z_li:.10f}\n"

    files = {
        "scf.in": pw_input("scf", a, c, positions, grid(scf)),
        "bands.in": pw_input("bands", a, c, positions, BAND_PATH, nbnd=NBND),
        "nscf.in": pw_input("nscf", a, c, positions, grid(dos), nbnd=NBND),
        "bands_pp.in": "&BANDS\n  prefix = 'lic6',\n  outdir = './tmp',\n"
                       "  filband = 'lic6.bands.dat',\n  lsym = .false.,\n/\n",
        "dos.in": "&DOS\n  prefix = 'lic6',\n  outdir = './tmp',\n"
                  "  fildos = 'lic6.dos.dat',\n  DeltaE = 0.01,\n/\n",
        "proj.in": "&PROJWFC\n  prefix = 'lic6',\n  outdir = './tmp',\n"
                   "  lsym = .false.,\n  filproj = 'lic6.proj',\n/\n",
    }
    for fname, text in files.items():
        (folder / fname).write_text(text, encoding="utf-8", newline="\n")
    print(f"Prepared: {folder}")


def prepare_phonon():
    folder = BASE / "mono-phonon"
    (folder / "tmp").mkdir(parents=True, exist_ok=True)
    (folder / "scf.in").write_text((BASE / "mono-lic6" / "scf.in").read_text(encoding="utf-8"),
                                   encoding="utf-8", newline="\n")
    (folder / "ph.in").write_text(
        "LiC6 monolayer Gamma-point phonons\n&INPUTPH\n  prefix = 'lic6',\n"
        "  outdir = './tmp',\n  tr2_ph = 1.0d-14,\n  ldisp = .false.,\n"
        "  fildyn = 'lic6.gamma.dyn',\n/\n0.0 0.0 0.0\n",
        encoding="utf-8", newline="\n")
    print(f"Prepared: {folder}")


if __name__ == "__main__":
    for name, params in SYSTEMS.items():
        prepare(name, **params)
    prepare_phonon()
    print("NO CALCULATIONS EXECUTED.")
