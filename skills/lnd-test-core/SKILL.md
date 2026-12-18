---
name: lnd-test-core
description: Plan, generate, evaluate, refine, and correct engine-agnostic game tests from supplied code and project context. Use for unit tests and mission-based integration tests.
---

# LnD Test Core

Use this skill to turn supplied behavior and project evidence into useful tests. Outputs are tests and test-related structured data only. This skill never edits production code, primary scene/level files, or test-environment setup; use `lnd-test-env-bootstrap` for isolated test prerequisites.

## Inputs

Accept only the inputs provided by the caller: target code or symbols, context, optional intention, unit scenarios, integration missions, draft tests, stage flags/preset, and actual runner/compiler errors. `scene_excerpt` may be source text, structured data, or a caller/model summary. Mutable values belong in the user payload, not in static system/reference text.

## Workflow

1. **Intention** — when enabled and not already supplied, state the target behavior and boundaries using only the supplied evidence.
2. **Planning** — when enabled, produce unit scenarios for a unit target, or discover integration missions from scene/level context. Mission output is JSON with `id`, `title`, `goal`, `relatedObjects` (each with `objectName` and observed `components`/roles), and `expectedOutcome`.
3. **Generation** — generate a self-contained test for the supplied target and selected scenario/mission. Prefer the target code plus concise, relevant summaries and connections of participating entities. Do not dump every method of every participating object by default.
4. **Evaluation and enhancement** — for each configured loop, evaluate the test against evidence, coverage, isolation, determinism, and maintainability; apply only evidence-backed improvements. Stop early if no material improvement is justified.
5. **Correction** — only when actual runner/compiler feedback is supplied, make the smallest test-only correction that addresses it. Never guess at errors or silently change production behavior.

## Stage controls

Use `enable_intention` (default `true`), `enable_scenarios` (default `true`), `enhancement_loops` (default `1`), `max_corrections` (default `3`), and optional preset `unit-fast`, `unit-full`, or `integration-mission`. Explicit flag values override preset defaults. A zero loop/attempt count skips that stage entirely. A disabled stage must consume no unnecessary tokens and must not emit a placeholder result. Exact defaults and preset behavior are in [`../../references/stage-flags.md`](../../references/stage-flags.md).

## Grounding and safety

- Never fabricate APIs, objects, components, runtime state, expected behavior, or error details. Distinguish evidence from inference.
- In scene/level/entity summaries, mark unseen or ambiguous values `unknown` or `not in excerpt`; do not fill gaps with plausible guesses.
- Keep assertions traceable to target code, explicit intent, scenario/mission evidence, or stated expected outcomes. Call out contradictory or insufficient evidence.
- Keep generated artifacts focused on tests. Do not modify product code, main scene/level files, or project-wide configuration.
- Follow [`../../references/test-rules.md`](../../references/test-rules.md) and the relevant JSON contract in [`../../references/schemas.md`](../../references/schemas.md).
