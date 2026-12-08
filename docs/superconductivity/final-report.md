# Graphene Superconductivity Research

## 1. Research Question
Why can lithium deposition make graphene a phonon-mediated superconductor, and why is monolayer LiC6 (Tc 8.1 K) predicted to beat bulk LiC6 (0.9 K)?

## 2. Reference Paper
G. Profeta, M. Calandra, F. Mauri, "Phonon-mediated superconductivity in graphene by lithium deposition", *Nature Physics* 8, 131–134 (2012). DOI 10.1038/nphys2181.

## 3. Human Hypotheses
- H1: Li adds new electronic states near E_F.
- H2: Weaker quantum confinement lowers the interlayer state in the monolayer so it crosses E_F.
- H3: The monolayer has stronger electron–phonon coupling and higher Tc.

First intuition was "more electrons → superconductivity". The paper changed that view: the *kind* and *location* of the new state, and its coupling to soft Li / C-out-of-plane phonons, matter more than electron count.

## 4. Computational Methods
- DFT, LDA, norm-conserving HGH pseudopotentials (`C.pz-hgh.UPF`, `Li.pz-hgh.UPF`; exact paper files unspecified → candidates).
- ecutwfc 65 Ry (paper), ecutrho 260 Ry, MV smearing 0.02 Ry, nbnd 24 (educational, unconverged).
- SCF grids: mono 14×14×1 (paper), bulk 12×12×10 (paper). DOS grids: 36×36×1 / 24×24×20 (educational).
- Band path Γ–M–K–Γ.
- Tc: simplified Allen–Dynes (f1 = f2 = 1), μ* = 0.115.

Pseudopotential SHA-256:
- `C.pz-hgh.UPF` ed4e55f52d86573c4d561fd4e477adbd810c4dae97cc477b7ccd7c0b30285874
- `Li.pz-hgh.UPF` fa53753eb363e1c20168f4ed6e40dc05cb949f02b9a72941c73e0f3437555843

## 5. Crystal Structures
| | Bulk LiC6 | Monolayer LiC6 |
|---|---|---|
| a (Å) | 4.29 | 4.26 |
| h (Å) | 1.83 | 1.83 |
| c (Å) | 3.66 (= 2h, αα) | 20.0 (vacuum) |
| Atoms | 6 C + 1 Li | 6 C + 1 Li |
| C–C (pymatgen check) | 1.430 Å | 1.420 Å |
| Li–C | 2.322 Å | 2.316 Å |

## 6. Electronic Band Structure
Pristine graphene: plotted from QE-SSP textbook reference outputs (not my own run) — Dirac cone at K, E_F = −1.6767 eV.
Bulk / monolayer LiC6: **Not calculated**. Quantum ESPRESSO is not installed (Windows laptop, no WSL); inputs are ready.
Note: the √3×√3 cell folds the K-point Dirac cone to Γ, so graphene and LiC6 bands cannot be compared directly.

## 7. Density of States
Pristine graphene: N(E_F) ≈ 0 (reference output). LiC6: **Not calculated**.

## 8. Phonon Analysis
LiC6 has 21 modes per q (3 × 7). Γ-point `ph.in` prepared; **Not calculated**. Paper (Fig. 4): Li and C out-of-plane modes soften in the monolayer.

## 9. Electron–Phonon Coupling
Paper values only: bulk λ = 0.33, monolayer λ = 0.61 (+85 %). CaC6 shows the opposite trend (0.68 → 0.40), so thinning is not universally beneficial.

## 10. Critical Temperature Calculation
| Material | λ | ω_log (cm⁻¹) | Paper Tc | Python Tc* |
|---|---|---|---|---|
| Bulk CaC6 | 0.68 | 284.3 | 11.5 K | 11.57 K |
| Mono CaC6 | 0.40 | 309.9 | 1.4 K | 1.27 K |
| Bulk LiC6 | 0.33 | 715.7 | 0.9 K | 0.63 K |
| Mono LiC6 | 0.61 | 277.8 | 8.1 K | 8.17 K |

\* Numerical reproduction using the paper's λ and ω_log — not an independent EPC result.
λ sweep (ω_log fixed): λ = 0.8 → 16.9 K, λ = 1.0 → 25.9 K. The growth is non-linear (exponential in λ).
`pytest tests/test_tc.py` → 10 passed.

## 11. Comparison with the Reference Paper
| Parameter | Bulk Paper | Bulk Calc | Mono Paper | Mono Calc |
|---|---|---|---|---|
| a (Å) | 4.29 | input only | 4.26 | input only |
| h (Å) | 1.83 | input only | 1.83 | input only |
| λ | 0.33 | Not calculated | 0.61 | Not calculated |
| ω_log (cm⁻¹) | 715.7 | Not calculated | 277.8 | Not calculated |
| Tc (K) | 0.9 | 0.63* | 8.1 | 8.17* |

## 12. Limitations
- No QE runs on this machine → Level 2 and 3 not done.
- Educational ecutrho, nbnd, smearing, DOS grids and 20 Å vacuum are unconverged.
- HGH pseudopotentials may differ from the paper's.
- Simplified Allen–Dynes (no f1·f2) explains part of the bulk LiC6 gap (0.63 vs 0.9 K); not investigated further.

## 13. Human-AI Discovery Process
Human: formed H1–H3, chose the bulk-vs-monolayer comparison, judged every result.
AI: extracted parameters from the paper, generated inputs/scripts/tests, drafted wiki pages.
Every number is tagged as Paper, Reference output, Repro, or Not calculated.
Tooling: the OpenClaw agent `graphene` is reachable through the Telegram bot `@graphene_research_ireedui_bot`. The `karpathy-wiki` skill maintains `wiki/superconductivity/` as Obsidian-linked pages. `python scripts/wiki_lint.py` checks links and sources and reports OK for 13 pages.

## 14. Future Research
Run the prepared inputs on Linux/HPC; C6 control supercell; double-sided Li2C6 (paper: λ ≈ 1, Tc 17–18 K); full DFPT/EPC (Level 3).

## 15. Conclusion
Level 1 reproduction confirms the paper's key trend: monolayer LiC6 (8.17 K) far exceeds bulk LiC6 (0.63 K) because λ nearly doubles while ω_log drops. The mechanism (reduced confinement → interlayer state at E_F → stronger EPC) is taken from the paper; my own DFT check of H1/H2 is still pending.

## References
1. Profeta, Calandra, Mauri, Nat. Phys. 8, 131 (2012), doi:10.1038/nphys2181.
2. Nguyen et al., QE-SSP textbook examples, https://github.com/nguyen-group/QE-SSP.
3. Allen & Dynes, Phys. Rev. B 12, 905 (1975).
