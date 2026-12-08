# Research proposal

## Question
Can an AI-managed QE workflow reproduce graphene's K-point Dirac crossing and a DOS minimum near E_F, and later extend to Li-decorated graphene (LiC6) superconductivity?

## Problem to solve
DFT studies are easy to get wrong silently: wrong pseudopotential, unconverged cutoffs, results copied from papers and presented as own work. Students need a workflow where an AI agent prepares inputs and analysis, but every calculation is traceable (hashes, manifests) and gated by human approval.

## Users
- **Student researcher** — defines hypotheses, approves runs, interprets results.
- **Instructor / reviewer** — audits inputs, outputs and the report.
- **AI agent (OpenClaw `graphene`)** — prepares inputs, checks environment, drafts wiki pages; never runs QE without approval.

## User Story
As a student researcher, I want the agent to prepare and validate QE inputs and show me a calculation manifest before anything runs, so that I can approve exactly what is executed and trust that every plotted number comes from a real QE output.

## Acceptance Criteria
1. Given the QE-SSP graphene example, when inputs are prepared, then the manifest lists every input with its SHA-256 and status `NOT_RUN`.
2. Given no human approval, when the agent is asked to calculate, then no `pw.x` / `ph.x` process is started.
3. Given a missing output file, when plots or reports are generated, then the value is shown as "Not calculated" and is never filled in.
4. Given the pseudopotential file, when the project is set up, then its SHA-256 is stored in `docs/pseudopotential-sha256.txt`.
5. Given a push to GitHub, when the repository is inspected, then no token, `.env`, `references/` or QE scratch data is present.

## Study structure
Reference: QE-SSP `gr/bands/scf.in` — ibrav 4, a = 2.4639055825 Å, c = 15.0 Å, 2 C atoms at (1/3, 2/3, 0.5) and (2/3, 1/3, 0.5), ecutwfc 40 Ry, K_POINTS 12×12×1 (DOS NSCF 48×48×1).
PP: `C.pbe-n-rrkjus_psl.0.1.UPF`, SHA-256 `5ffbd092e06b9de3b1d916a2019f0685d746c88f639ab85b484089a4fff8b427`.

## Implementation scope
- Lab 0: environment, project skeleton, skills, agent, GitHub (no calculations).
- Lab 1: LiC6 inputs, band/DOS plots from real outputs, Allen–Dynes Tc calculator with tests, wiki and report.

## Individual software engineering extension
**Automated "no-fabrication" guard:** plotting/report scripts only read numbers from QE output files and label each value with its provenance (Paper / Reference output / Own calc / Repro / Not calculated). Implemented in `scripts/plot_lic6.py` and backed by unit tests for the Tc calculator (`tests/test_tc.py`).

## Evidence-based success criteria
- [x] Original structure and PP are traceable
- [ ] SCF job terminates with JOB DONE and energy is recorded
- [ ] Cutoff/k-grid convergence tables with fixed other settings (inputs prepared, NOT_RUN)
- [ ] Band diagram on Γ–K–M–Γ from original QE data
- [ ] DOS on dense uniform mesh from original QE data
- [x] Report links inputs, outputs, figures, and literature
- [x] All agent shell executions require researcher approval

## Out of scope
No claim of new material discovery; no artificial bandgap for pristine graphene; no unverified reproduction of experimental ARPES overlay.
