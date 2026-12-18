---
name: lnd-test-core
description: Engine-agnostic test generation, scenario/mission planning, review, refinement, and runner-error correction pipeline. Use for unit tests and mission-based scene/integration tests without mutating production code or scene files.
---

# LnD Test Core

Generate, evaluate, refine, and fix game tests across engines and runtimes. Treat all outputs strictly as tests (no engine-specific mode lock-in in the core contract).

## Inputs & Grounding

- Accept target code/symbol excerpts, optional intent, optional scenario/mission JSON, runner/compiler errors, and caller-provided scene/level context.
- Never fabricate APIs, entity names, components, or runtime state absent from the provided context.
- If a scene or snapshot excerpt is summarized directly by the model, flag uncertain or unseen fields as `unknown` / `not in excerpt`.

## Stage Flags & Defaults

| Stage | Flag | Default | Skip When |
| --- | --- | --- | --- |
| Intention | `enable_intention` | `true` | `false` or intent already supplied |
| Scenarios / Missions | `enable_scenarios` | `true` | `false` or explicit case/mission supplied |
| Enhancement | `enhancement_loops` | `1` | `0` (fast/draft mode) |
| Correction | `max_corrections` | `3` | `0` (static/dry-run mode) |

## Workflow

1. **Intention** (unless skipped): summarize the expected behavior of the target or mission.
2. **Scenarios / Missions** (unless skipped): produce structured JSON cases or behavior missions (participants, observed roles/components, goal, assertions).
3. **Generation**: write a self-contained test grounded in the provided context; for integration missions, model interaction across participating entities rather than over-mocking.
4. **Enhancement** (`enhancement_loops` times, unless `0`): critique gaps/fragility and refine only when material improvement is possible.
5. **Correction** (up to `max_corrections` times, unless `0`): apply minimal fixes from actual build/runner errors.

## Boundaries

- Do **not** create/modify scene files, harnesses, fixtures, or production code; delegate environment discovery and provisioning to `lnd-test-env-bootstrap`.
