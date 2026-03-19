# betttinglab (horse racing + MiroFish)

A sandbox to explore using MiroFish-style agent simulations to inform horse racing betting models.

## Goals
- Ingest race data and market odds.
- Run agentic simulations (MiroFish-style) to produce scenario consensus and rationales.
- Compare agent consensus vs. market odds to flag edges.
- Iterate quickly with configs and reports.

## Proposed structure
- `data/` — raw/cached race cards, odds, and agent outputs
- `sims/mirofish/` — MiroFish integration (agent configs, scenario runner)
- `research/` — feature builders and consensus-vs-odds comparison
- `configs/` — YAML configs for scenarios and runs
- `reports/` — run outputs (JSON/CSV), metrics, and summaries

## Setup
- Python (uv or pip)
- Node (if upstream MiroFish requires it) — we’ll vendor or submodule as needed

## Next steps
- Add basic Python harness for scenarios (CLI) that calls a MiroFish-like agent loop.
- Add example config for a race scenario (field, odds, conditions) and generate consensus JSON.
- Add a simple comparison script: agent consensus vs. implied odds.
