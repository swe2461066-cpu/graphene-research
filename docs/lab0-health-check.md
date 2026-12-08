# Lab 0 — Environment Health Check (2026-12-08)

Machine: Windows 11 laptop (the lab guide assumes macOS). Output below is real command output.

| Item | Result |
|---|---|
| git | git version 2.56.0.windows.1 |
| Python | 3.12.10 (numpy, matplotlib, pandas, pytest, pymatgen OK) |
| OpenClaw | 2026.10.6 (fe06181) |
| GitHub CLI | gh 2.104.0, authenticated |
| Conda / Miniforge | **Not installed** |
| pw.x / bands.x / dos.x / ph.x | **NOT FOUND**: conda-forge `qe` has no native Windows build. It needs WSL or Linux. |

## Project files
README.md OK · AGENTS.md OK · runs/graphene/bands/scf.in OK · runs/graphene/edos/nscf.in OK · C.pbe-n-rrkjus_psl.0.1.UPF OK

Pseudopotential SHA-256: see `docs/pseudopotential-sha256.txt`.
Graphene SCF check: ibrav 4, a 2.4639055825, c 15.0, nat 2, ecutwfc 40, K_POINTS 12 12 1; DOS NSCF 48 48 1.

## OpenClaw
- Agent `graphene` created, workspace `~/Projects/graphene-research`.
- Skills ready for `graphene`: `dft-qe`, `pymatgen-structure`, `graphene-research`.
- Karpathy Wiki Skill: **not installed** on this machine.
- Telegram bot: **not yet connected**. The student must create it with @BotFather, then run `openclaw channels add --channel telegram` (account `graphene`), `openclaw agents bind --agent graphene --bind telegram:graphene` and approve pairing.

## Optional exercise
`python scripts/prepare_convergence.py --root runs/graphene --output experiments/convergence` prepared 8 inputs, all `NOT_RUN`.
Patched the script for Windows paths: the `re.sub` replacement now uses `pseudo.as_posix()`.

## Missing requirements
1. Quantum ESPRESSO, which needs WSL/Linux or the lab Mac.
2. Telegram bot and pairing.
3. Karpathy Wiki Skill.
