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
- Skills ready for `graphene`: `dft-qe`, `pymatgen-structure`, `graphene-research`, `karpathy-wiki`.
- Karpathy Wiki Skill: no course copy was installed on this machine, so `skills/karpathy-wiki/SKILL.md` implements Karpathy's "LLM Wiki" pattern locally (ingest / query / lint). Lint: `python scripts/wiki_lint.py` reports `Checked 13 pages. OK`.
- Model: `openai/gpt-6-luna`. The earlier default `gpt-6-astra` is not available with a ChatGPT account.
- Telegram: bot `@graphene_research_ireedui_bot`, account `graphene`, bound to agent `graphene` (`openclaw agents bind --agent graphene --bind telegram:graphene`). Owner pairing approved with `openclaw pairing approve`. The bot token is kept only in `~/.openclaw/openclaw.json`, not in this repository.
- Telegram test: "Hello. Please identify your research project." The bot answered "My research project is Graphene Band Structure and DOS Research."
- Fixes during setup: `openclaw doctor --fix` repaired the graphene agent database (backup at `~/.openclaw/agents/graphene/agent.bak-20261208`). The gateway runs in the foreground with `openclaw gateway run`, because no Windows Scheduled Task service is installed.

## Agent health-check answer (read-only prompt from the lab guide)
- Agent: graphene. Workspace: `C:\Users\user\Projects\graphene-research`.
- `README.md` and `AGENTS.md` exist.
- Skills: `dft-qe`, `pymatgen-structure`, `graphene-research`, `karpathy-wiki`, each with a `SKILL.md`.
- QE-SSP reference (`pseudo`, `bands`, `edos`) and `runs/graphene` inputs are present.
- `pw.x`, `bands.x` and `dos.x` are not on PATH.
- Git: on `main`, tracking `origin/main`.
- The agent modified no files, ran no calculations, downloaded nothing, and did not commit.

## Optional exercise
`python scripts/prepare_convergence.py --root runs/graphene --output experiments/convergence` prepared 8 inputs, all `NOT_RUN`.
Patched the script for Windows paths: the `re.sub` replacement now uses `pseudo.as_posix()`.

## Missing requirements
1. Quantum ESPRESSO, which needs WSL/Linux or the lab Mac. All QE outputs are therefore marked "Not calculated".

Telegram and the Karpathy Wiki Skill are now done.
