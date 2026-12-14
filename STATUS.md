# STATUS

## What was built

A local-first Python CLI for registering, tagging, searching, and exporting
reusable AI agent skills. Skills live in a local JSON store (no accounts, no
API keys, no network). Commands: `register`, `list`, `search`, `show`, `tag`,
`export` (JSON or Markdown). Package: `agent-skill-registry` with console
script `agent-skill-registry`. Tests cover tag matching and search logic
(`tests/test_search.py`) and the JSON storage backend
(`tests/test_storage.py`).

## How to run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
agent-skill-registry register "Chess opening explainer" \
  --content "Explain the Sicilian Defense in plain English." --tag chess
agent-skill-registry list
agent-skill-registry search sicilian
agent-skill-registry export --format json --output skills.json
```

Custom store location: `AGENT_SKILL_REGISTRY_STORE=/path/to/skills.json`.

## Verification results

- `python3 -m pytest -q`: 13 passed (10 tag/search tests, 3 storage tests).
- CLI smoke test: register, list, search, show, tag add/remove, and JSON/Markdown export all ran successfully against a temp store.

## Known gaps

- No content-update command (use `register` again; explicit `--id` overwrites an existing skill).
- Default store lives under `~/.agent_skill_registry/skills.json`; there is no built-in store migration or sync.
- Export to an existing output file is silently overwritten.

## Files

- `idea.md` - quality-gate idea record (VERDICT: BUILD)
- `LICENSE` - MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `README.md` - usage with copy-paste commands; credits Asdale Dynamics, LLC
- `pyproject.toml` - packaging and `agent-skill-registry` entry point
- `agent_skill_registry/` - package (cli, models, storage, search)
- `tests/test_search.py`, `tests/test_storage.py` - automated tests
- `.gitignore` - excludes build artifacts and venv
