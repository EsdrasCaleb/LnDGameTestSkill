# LnD Game Test Skill

Engine-agnostic, platform-independent skill for generating, reviewing, refining, and fixing unit tests and scene/mission integration tests across game engines and runtimes.

Tests are treated simply as tests — no engine-specific execution modes or vendor lock-in in the core contract.

## What's Inside

- `SKILL.md` — Workflow routing, stage-skipping rules, and mission-based integration guidance.
- `references/` — Neutral testing rules, stage flags, and JSON schemas.
- `assets/prompts/` — Reusable prompt templates with generic placeholders.
- `examples/` — Minimal unit and integration-mission examples.

## Scene & Snapshot Handling

Rather than hardcoding a rigid scene/snapshot schema for one engine, the skill expects callers to pass whatever context is available (code excerpts, entity lists, level/scene files, or tool output). If the model summarizes a scene directly, it must stay grounded in the provided text and flag unknowns instead of inventing engine state.

## Stage Toggles

| Stage | Flag | Skip Condition |
| --- | --- | --- |
| Intention | `enable_intention: false` | Intent is already given or unnecessary |
| Scenarios | `enable_scenarios: false` | Single explicit case or mission provided |
| Enhancement | `enhancement_loops: 0` | Draft/fast mode |
| Correction | `max_corrections: 0` | No compiler/runner feedback loop |

## Usage

Vendor or clone into your agent/Copilot/CI setup, pin a Git tag, and map your project's test runner and context files to the skill's inputs.
