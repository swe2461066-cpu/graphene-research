---
name: karpathy-wiki
description: Maintain the project research wiki as a persistent, interlinked Markdown knowledge base (Karpathy "LLM Wiki" pattern) - ingest verified sources, answer queries from the wiki, and lint links and evidence. Obsidian-compatible.
---
# Karpathy Wiki Skill (local implementation)

This skill follows Andrej Karpathy's "LLM Wiki" pattern. The agent keeps a
Markdown wiki between the raw sources and the user. Raw sources stay
immutable. The wiki is a synthesized, cross-linked layer on top of them.
It is separate from the OpenClaw Memory Wiki.

## Layers

1. **Raw sources** (read only): the paper PDF and DOI, `references/`, QE inputs
   and outputs under `runs/`, and `results/`. Never edit these.
2. **Wiki** (`wiki/`): Markdown pages that the agent writes and maintains.
3. **Schema**: `wiki/WIKI-RULES.md` and `AGENTS.md`. Read them before every operation.

## Operations

### Ingest
1. Read the new source in full.
2. Summarise it on the relevant topic pages. Create a page only when no page covers the concept.
3. Add Obsidian wikilinks `[[page-name]]` between related concepts.
4. Record the DOI, figure and table numbers, file paths and hashes for every number.
5. Label each value as **literature value** or **own QE result**. Keep these separate.
6. Keep uncertainties and failed experiments. Never delete them.
7. Update `wiki/superconductivity/index.md` and add a line to the log section of the page.

### Query
1. Read `index.md` first, then only the linked pages that are relevant.
2. Answer from the wiki pages with citations to the page and its source.
3. If the wiki lacks the answer, say so. Do not invent values.

### Lint
Run:

```
python scripts/wiki_lint.py
```

It reports broken wikilinks, orphan pages, and pages without a source line.
Fix every reported problem before you publish to an Obsidian vault.

## Rules

- Only verified evidence goes into the wiki (AGENTS.md rule 10).
- Never present planned or not-run calculations as results. Write "Not calculated".
- Never modify raw calculation outputs.
- Copying to the Obsidian or iCloud vault needs explicit human approval.
