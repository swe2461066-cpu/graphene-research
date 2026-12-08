# Research Plan — LiC6 Superconductivity

## Research questions
1. Why is phonon-mediated superconductivity hard in pristine graphene?
2. Why can Li-decorated graphene superconduct?
3. Why does monolayer LiC6 have a higher predicted Tc than bulk LiC6?

## Cognitive discovery (own answers before using AI)
- Dirac point of pristine graphene is at K; E_F sits exactly there, so N(E_F) ≈ 0.
- Adding Li donates electrons and adds a new (interlayer) band.
- Stacking layers (bulk) confines the interlayer state and pushes it up.

## Hypotheses
- **H1** Li deposition introduces different electronic states near E_F.
- **H2** The interlayer state is lower in monolayer than bulk LiC6 and crosses E_F.
- **H3** Monolayer LiC6 has stronger λ and higher Tc than bulk LiC6.

## Methods
| Step | Tool | Status |
|---|---|---|
| Structures (C6Li, hollow site, √3×√3 R30°) | `scripts/prepare_lic6.py`, pymatgen check | Done |
| SCF / bands / DOS / projwfc | pw.x, bands.x, dos.x, projwfc.x | Inputs ready, **not run** |
| Γ phonons | ph.x | Input ready, **not run** |
| Tc (Level 1) | `scripts/calculate_tc.py` | Done |

## Calculation manifest (awaiting human approval — not executed)
| Dir | Order |
|---|---|
| runs/superconductivity/mono-lic6 | scf → bands → bands_pp → proj → nscf → dos |
| runs/superconductivity/bulk-lic6 | scf → bands → bands_pp → nscf → dos |
| runs/superconductivity/mono-phonon | scf → ph (Γ) |
