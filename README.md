# OpenClaw Skill Router

Runtime skill dispatch framework for OpenClaw agents.

This skill teaches an agent to route requests through OpenClaw's live `available_skills` registry instead of relying on ad-hoc tool use or static regex tables.

## What it does

- Uses OpenClaw's live skill registry as the source of truth
- Routes by semantic intent → best matching skill
- Loads exactly one matching `SKILL.md` before acting
- Falls back to direct tools only when no skill fits
- Supports chained workflows like `investigate → ship-pipeline → repo-publish`
- Includes an optional audit script to flag weak skill descriptions

## Install

Copy this repo as a skill folder:

```bash
mkdir -p ~/.openclaw/workspace/skills
cp -R openclaw-skill-router ~/.openclaw/workspace/skills/skill-router
```

Then restart or reload OpenClaw so the skill appears in `available_skills`.

## Usage

No command is needed. The skill is meant to be loaded by OpenClaw when routing decisions are needed.

For maintenance:

```bash
python3 ~/.openclaw/workspace/skills/skill-router/scripts/audit-skills.py
```

The audit script scans installed skills and reports weak or missing descriptions. Good descriptions are critical because OpenClaw uses skill metadata for routing.

## Philosophy

Do not maintain static dispatch tables.

OpenClaw already injects the live skill list every session. New skills become routable automatically once OpenClaw exposes them in `available_skills`.

## Files

```text
skill-router/
├── SKILL.md
└── scripts/
    └── audit-skills.py
```

## License

MIT
