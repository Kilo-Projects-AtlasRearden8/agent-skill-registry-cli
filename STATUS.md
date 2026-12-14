# STATUS

## What was built

A local-first Python CLI for registering, tagging, searching, updating, and
exporting reusable AI agent skills. Skills live in a plain JSON file on your
own computer — no accounts, no API keys, no internet. Commands:
`register`, `list`, `search`, `show`, `update`, `tag`, `export` (JSON or
Markdown). Package `agent-skill-registry` with console script
`agent-skill-registry`. Tests cover tag matching/search logic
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
agent-skill-registry update <id> "New title" --content "New text"
agent-skill-registry export --format json --output skills.json
```

Custom store: `AGENT_SKILL_REGISTRY_STORE=/path/to/skills.json` (now honored)
or `--store <path>`. Default store: `~/.agent_skill_registry/skills.json`.

## Verification results

- `python3 -m pytest -q`: 13 passed (10 tag/search tests, 3 storage tests).
- Full CLI smoke test: register, list, search, show, update, tag add/remove,
  JSON export, Markdown export, custom `--store`, and `AGENT_SKILL_REGISTRY_STORE`
  all ran successfully. A fresh store starts empty.
- No stubs, TODOs, or placeholder content.
- LICENSE line 3 is exactly `Copyright (c) 2026 Asdale Dynamics, LLC`.
- README credits Asdale Dynamics, LLC and includes a copy-paste-ready Usage section.

## Known gaps

- Default store lives under `~/.agent_skill_registry/skills.json`; no built-in
  store migration or sync between locations.
- `update` replaces tags wholesale when `--tag` is given (use `tag` for
  incremental add/remove).
- Export to an existing output file is silently overwritten.

## Files

- `idea.md` - quality-gate idea record (VERDICT: BUILD)
- `LICENSE` - MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `README.md` - usage with copy-paste commands; credits Asdale Dynamics, LLC
- `pyproject.toml` - packaging and `agent-skill-registry` entry point
- `agent_skill_registry/` - package (cli, models, storage, search)
- `tests/test_search.py`, `tests/test_storage.py` - automated tests
- `.gitignore` - excludes build artifacts and venv
- `STATUS.md` - this file
