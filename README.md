# Agent Skill Registry CLI

A tiny, local-first Python CLI for registering, tagging, searching, and
reusing AI agent skills. Skills are stored in a local JSON file — no
accounts, no API keys, no network required. Built and published by
[Asdale Dynamics, LLC](https://dylanasdale.github.io).

## Who this is for

Beginner AI users, authors, and small-business owners who paste the same
agent instructions into chat over and over and want one private, searchable
library of reusable skills instead of hunting through old chat windows or
scattered notes.

## Install

```bash
git clone <this-repo>
cd agent-skill-registry-cli
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

No external dependencies are required; the tool uses only the Python
standard library.

## Usage

Register a skill from text:

```bash
agent-skill-registry register "Chess opening explainer" \
  --content "Explain the Sicilian Defense in plain English for a beginner." \
  --tag chess --tag gaming
```

Register a skill from a file:

```bash
agent-skill-registry register "Budget checklist" --file notes.txt --tag money
```

List all skills:

```bash
agent-skill-registry list
```

List skills with one tag:

```bash
agent-skill-registry list --tag chess
```

Search by keyword (title, content, or tags):

```bash
agent-skill-registry search sicilian
```

Search with a tag filter:

```bash
agent-skill-registry search defense --tag chess
```

Show a skill's full content:

```bash
agent-skill-registry show <skill-id>
```

Add or remove tags:

```bash
agent-skill-registry tag <skill-id> --add beginner --remove gaming
```

Export all skills to JSON:

```bash
agent-skill-registry export --format json --output skills.json
```

Export all skills to Markdown:

```bash
agent-skill-registry export --format md --output skills.md
```

Use a custom store location:

```bash
AGENT_SKILL_REGISTRY_STORE=/tmp/my-skills.json agent-skill-registry list
```

## Run the tests

```bash
python3 -m pytest
```

## Credit

Built by Dylan Asdale, registered nurse turned AI author and founder of
**Asdale Dynamics, LLC** (Indiana, formed Oct 2026). Asdale Dynamics
publishes beginner-friendly AI education, books, guides, and practical
open-source tools. Learn more at https://dylanasdale.github.io

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
