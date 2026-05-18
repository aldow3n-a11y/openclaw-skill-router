---
name: skill-router
description: >
  Runtime skill dispatch framework. Use at the START of every response to route the
  request to the best matching skill from the live OpenClaw available_skills registry.
  Avoids static dispatch tables and prevents ad-hoc tool use when a structured skill exists.
---

# Skill Router — Runtime Dispatch

Do **not** maintain a static routing table. The source of truth is the live `<available_skills>` registry injected by OpenClaw every session.

When a new skill is installed and becomes available to OpenClaw, it is automatically eligible for routing because its `name`, `description`, and `location` appear in `<available_skills>`.

## Routing Protocol

For every user request:

1. **Read the live skill registry already in context** — use `<available_skills>` descriptions, not a hardcoded table.
2. **Classify intent** — what outcome does the user want?
3. **Match by description** — choose the most specific skill whose description directly covers the request.
4. **Load exactly one skill** — read that skill’s SKILL.md from its provided `location`.
5. **Follow the skill workflow**.
6. **If no skill matches**, use direct tools.
7. **Answer directly only when no skill or tool applies.**

## Matching Rules

Prefer, in order:

1. **Exact product/domain match** — e.g. Supabase → `supabase`, GitHub → `github`, Telegram file send → `telegram-send-file`.
2. **Workflow match** — debug → `investigate`, ship/push/deploy → `ship-pipeline`, publish public repo → `repo-publish`.
3. **Artifact match** — frontend page → `elite-frontend-design`, video → `remotion-video-toolkit`/`klingai`, PDF → `nano-pdf`.
4. **Meta-work match** — create/edit skills → `skill-creator`, orchestrate agents → `agent-orchestrator`.
5. **Fallback to tools** — exec/read/write/web/cron/etc.

If multiple skills match, choose the most specific one. Example: “send this file to Telegram” → `telegram-send-file`, not generic `telegram-send-direct` unless the user needs the Bot API bypass.

## Skill Chains

Some tasks naturally chain skills:

| Scenario | Chain |
|----------|-------|
| Bug → fix → ship | `investigate` → `ship-pipeline` |
| Idea → validate → build | `office-hours` → frontend/build skill |
| Internal code → public repo | implementation → `repo-publish` |
| Multi-agent complex task | `prompt-library-deploy` → `agent-orchestrator` |
| Research → durable memory | `research-scout` → `learnings` |

Only load the next skill when the previous phase completes or the user asks to continue.

## No Regex Chat Scanning

Do not regex all chat to route skills. Routing is semantic and registry-based:

- Skill descriptions are the trigger surface.
- OpenClaw provides the live list every session.
- Installing/removing skills changes the registry automatically.
- No weekly table regeneration required for normal operation.

## Optional Audit

Use `scripts/audit-skills.py` only for maintenance reports, not runtime routing. It can list installed skills and flag weak descriptions, but routing should remain live-registry based.