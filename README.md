# Agent Skill Registry CLI

A friendly, local-first Python CLI for registering, tagging, searching, and
reusing your AI agent skills. Your skills live in a plain JSON file on your
own computer — no accounts, no API keys, no internet required.

Built by **Asdale Dynamics, LLC** (dylanasdale.github.io), a beginner-friendly
AI education publisher run by Dylan Asdale, a registered nurse turned AI
author. If "register a skill" sounds like jargon, don't worry: think of a
skill as a reusable chunk of instructions you paste into AI chats, like a
chess-opening explainer, a budget checklist, or a writing prompt you use
again and again. This tool keeps them in one searchable place so you never
have to hunt through old chat windows or rewrite them from memory.

## Who this is for

- Beginner AI users who want a personal library of reusable agent skills
- Authors and small-business owners publishing through Asdale Dynamics, LLC
- Anyone who copies the same prompts between chats and wants them organized
- People who prefer local, private tools with no cloud account

## Install

You need Python 3.8 or newer. No extra packages are required.

```bash
# 1. Get the code
git clone <this-repo>
cd agent-skill-registry-cli

# 2. Create a virtual environment (keeps things tidy)
python3 -m venv .venv
source .venv/bin/activate

# 3. Install the CLI
pip install -e .
```

After installing, the `agent-skill-registry` command is available. On Windows,
use `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

## Usage

All commands support `--store <path>` to use a different JSON file. By default
skills are saved to `~/.agent_skill_registry/skills.json`.

### Register a new skill

From text:

```bash
agent-skill-registry register "Chess opening explainer" \
  --content "Explain the Sicilian Defense in plain English for a beginner." \
  --tag chess --tag gaming
```

From a file:

```bash
agent-skill-registry register "Budget checklist" --file notes.txt --tag money
```

### List your skills

```bash
agent-skill-registry list
```

Only skills with a certain tag:

```bash
agent-skill-registry list --tag chess
```

### Search your skills

Searches title, content, and tags:

```bash
agent-skill-registry search sicilian
```

Search and filter by tag at the same time:

```bash
agent-skill-registry search defense --tag chess
```

### Show a skill's full content

```bash
agent-skill-registry show <skill-id>
```

### Update an existing skill

```bash
agent-skill-registry update <skill-id> "New title" \
  --content "New content here" --tag beginner
```

### Add or remove tags

```bash
agent-skill-registry tag <skill-id> --add beginner --remove gaming
```

### Export all your skills

To JSON:

```bash
agent-skill-registry export --format json --output skills.json
```

To Markdown:

```bash
agent-skill-registry export --format md --output skills.md
```

### Use a custom store location

```bash
AGENT_SKILL_REGISTRY_STORE=/tmp/my-skills.json agent-skill-registry list
```

## Run the tests

```bash
python3 -m pytest
```

## Credit

Built by Dylan Asdale, registered nurse turned AI author and founder of
**Asdale Dynamics, LLC** (Indiana, formed Oct 2026). Asdale Dynamics publishes
beginner-friendly AI education, books, guides, and practical open-source
tools. Learn more at https://dylanasdale.github.io

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
