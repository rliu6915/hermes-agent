---
name: analyze-codebase
description: "Structured codebase analysis with ranked features."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [codebase, architecture, onboarding, analysis, documentation]
    related_skills: [codebase-inspection, hermes-agent, plan]
---

# Analyze Codebase

Produce a readable codebase analysis for onboarding, review, or architecture
discussions. Optimized for Hermes Agent itself when run in this repo; the
same skeleton works for any repository.

## When to Use

- User asks to analyze, review, or explain a codebase
- Onboarding to a new repo or subsystem
- Preparing a technical overview before contributing
- Comparing architecture layers or finding entry points

Do not use for LOC-only metrics — use the `codebase-inspection` skill with
`pygount` instead.

## How to Run

1. Read `AGENTS.md` or `README.md` if present (project rules beat guesses).
2. Map top-level directories and load-bearing entry points (`main.py`,
   `run_agent.py`, `package.json`, etc.).
3. Gather scale signals (file counts, test layout, major languages) via
   `terminal` or `search_files` — do not invent numbers.
4. Trace the primary runtime path (user input → core loop → persistence).
5. Write the report using the output template below.
6. End with a short "where to start" table keyed to the user's likely goal.

**Done when:** every section is filled, numbers are verified or omitted, and
highlights are exactly two items.

## Output Template

Use this section order. Write in the user's language when they used a
non-English query.

### 1. 项目功能

Split capabilities into **核心功能（主）** and **扩展功能（次）**. Use a
table: 功能 | 做什么 | 主要代码/路径.

**核心（主）** — defines what the system is; highest coupling and code mass:
conversation/runtime loop, primary I/O surfaces, state persistence, tool or
API execution layer.

**扩展（次）** — important but not required for a minimal mental model:
plugins, scheduling, skills, admin UI, optional integrations.

For non-Hermes repos, infer the same split from directory names and import
graphs instead of copying Hermes labels.

### 2. 规模概览

Table of verified metrics: languages, approximate LOC, test count, major
package boundaries. Skip rows you cannot verify.

### 3. 架构总览

One mermaid `flowchart TB` (or ascii if mermaid is unsuitable) showing layers:
surfaces → core → tools/extensions → infrastructure.

### 4. 核心模块

Numbered subsections for each major area. Include one-line dependency chains
where they explain import direction (e.g. registry ← tools ← model_tools ←
run_agent).

### 5. 设计原则

Bullet list of load-bearing invariants read from `AGENTS.md`, `CONTRIBUTING.md`,
or code comments — not generic best practices.

### 6. 关键数据流

Two short flows: primary request path and one secondary path (e.g. gateway,
batch, background job).

### 7. 测试

How to run tests, isolation strategy, what directories map to what behavior.

### 8. 技术栈

Compact table: layer → technologies.

### 9. 适合从哪里入手

Goal → entry file table (4–6 rows).

### 10. 总结

Three to five sentences. No engagement bait.

### 亮点（固定两点）

List **exactly two** engineering highlights — the constraints that most explain
why the code is shaped this way. Not a feature marketing list.

**Hermes Agent defaults (use unless evidence contradicts):**

1. **窄 core + 宽边缘** — model tools ship on every API call; new capability
   should climb the Footprint Ladder (extend → CLI+skill → gated tool →
   plugin → MCP → core tool). Most growth lives in `plugins/`, `skills/`,
   and CLI subcommands, not `tools/` + `toolsets.py`.
2. **Prompt 缓存是硬约束** — per-conversation prefix caching is sacred; do
   not mutate past context, swap toolsets, or rebuild the system prompt
   mid-conversation (context compression is the exception).

For other repos, pick the two invariants that would surprise a new contributor
(e.g. "single write path", "event-sourced state", "plugin-only extensions").

## Hermes Quick Reference

When analyzing **this** repository, these paths are canonical:

| Area | Path |
|------|------|
| Agent loop | `run_agent.py`, `agent/conversation_loop.py` |
| Tools | `tools/registry.py`, `model_tools.py`, `toolsets.py` |
| CLI | `cli.py`, `hermes_cli/main.py`, `hermes_cli/commands.py` |
| Gateway | `gateway/run.py`, `plugins/platforms/` |
| TUI / Desktop | `ui-tui/`, `tui_gateway/`, `apps/desktop/` |
| Sessions | `hermes_state.py` |
| Config | `hermes_cli/config.py` |
| Tests | `scripts/run_tests.sh`, `tests/` |
| Dev guide | `AGENTS.md` |

Full Hermes-specific report skeleton:
`references/hermes-report-template.md`.

## Procedure

### Step 1 — Orient (5–10 min equivalent)

- `read_file` on `README.md` and `AGENTS.md` (or repo equivalent).
- `search_files` or `terminal` `ls` on repo root; note god-files (>10k LOC).

### Step 2 — Classify features

- Mark **主**: files that appear on every user-facing path.
- Mark **次**: optional subsystems (cron, plugins, dashboards).
- Avoid listing every folder; group by responsibility.

### Step 3 — Verify scale

Prefer:

```bash
find . -name '*.py' -not -path './.git/*' | wc -l
find tests -name 'test_*.py' 2>/dev/null | wc -l
```

Or `pygount` via `codebase-inspection` for language breakdown.

### Step 4 — Draft architecture diagram

Top-down: entry surfaces → single core (if any) → registries/plugins → storage.

### Step 5 — Write highlights (two only)

Ask: "What design choice would a PR violate?" For Hermes, that is narrow core
and prompt caching. Drop product differentiators unless the user asked for a
pitch deck.

### Step 6 — Entry-point table

Map goals ("add a tool", "fix gateway", "change TUI") to 1–3 files each.

## Pitfalls

1. **Copying README marketing copy** — translate into 功能 tables with paths.
2. **More than two highlights** — dilutes the engineering story; merge or cut.
3. **Unverified LOC** — run a command or omit the row.
4. **Flat module list** — group by layer and data flow, not alphabetically.
5. **Ignoring `AGENTS.md` on Hermes** — it documents intentional design, not
   gaps.

## Verification

- [ ] Section order matches the output template
- [ ] 项目功能 split into 主 and 次 with path column
- [ ] Exactly **two** 亮点, engineering-focused
- [ ] Mermaid or ascii architecture diagram present
- [ ] Scale numbers verified or omitted
- [ ] "适合从哪里入手" table included
- [ ] Language matches user query (e.g. 中文 when user writes 中文)
