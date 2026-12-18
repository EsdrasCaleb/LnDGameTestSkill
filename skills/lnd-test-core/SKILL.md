---
name: lnd-test-core
description: Generate, evaluate, refine, and correct tests for methods in a declared repository scope using a Harness Manifest and evidence-driven context reduction.
---

# LnD Test Core

Generate tests for methods listed in a Harness Manifest. Work across languages, engines, platforms, and test frameworks; the manifest's observed project conventions determine the concrete test format. Outputs are test artifacts and structured test-planning/review data only.

## Inputs

Use the canonical `harness-manifest.json` from `lnd-test-env-bootstrap` (or its exact JSON payload), plus mutable stage inputs as needed: `target_method`, `reduced_context`, `extended_context`, `usage_sites`, `harness_manifest`, `intention`, `test_scenarios`, `test_code`, and actual `errors`. Treat the manifest's paths, scope, limitations, and runner details as the handoff contract; if it is missing or stale, stop and request fresh bootstrap discovery.

## Method-driven workflow

1. **Select scope** — use an explicit method selection if supplied; otherwise process every method in the manifest's `method_inventory`. Do not silently skip methods. If inventory is incomplete or bounded, disclose the manifest's limitation.
2. **Reduce context** — start with the target method and the smallest containing class/module context. Use the manifest's existing summaries, definitions, and usage-site excerpts.
3. **Expand context on demand** — when reduced context cannot establish behavior, render [`../../assets/prompts/usage-context-user.md`](../../assets/prompts/usage-context-user.md) with `harness_manifest`, `target_method`, `reduced_context`, `usage_sites`, and available `extended_context`. Use its result to inspect only relevant callers, callees, direct usages, dependencies, and test examples from the manifest/search universe. Do not run this prompt when reduced context is sufficient; do not expand the entire repository by default.
4. **Intention** — if enabled and not already supplied, describe the method's observable functional intention in one concise technical sentence, based on source and relevant usage evidence rather than implementation speculation.
5. **Scenarios** — if enabled, create three to five distinct, independently verifiable test cases per selected method. Cover applicable happy paths, boundaries, state transitions, and failure modes without forcing irrelevant categories. Return only scenarios, not test code.
6. **Generation** — generate tests following the observed runner/framework and conventions in the manifest. Use Arrange/Act/Assert when it fits the framework. Implement only a supplied specific scenario when one is selected; otherwise cover the relevant scenarios. If scenario planning was skipped and none were supplied, generate directly from method evidence without creating intermediate scenario output. Do not invent APIs, use private methods, introduce fake production types, or modify product code.
7. **Evaluation** — when configured, review generated/existing test code against the method evidence, intention, scenarios, usage context, and harness conventions. Report real defects only; return the evaluation contract from `references/schemas.md`.
8. **Refinement** — apply only valid, material evaluation refinements, preserving valid assertions and intended behavior. Return the complete updated test artifact.
9. **Correction** — only with actual build/runner errors, make the smallest test-only correction using the supplied signatures and harness context. Preserve intent and assertions where possible; report unresolved blockers rather than guessing.

## Stage controls and boundaries

Use `enable_intention=true`, `enable_scenarios=true`, `enhancement_loops=1`, and `max_corrections=3` unless overridden. Optional presets are `unit-fast` and `unit-full`; explicit flags win. A false/zero setting skips that work entirely: no unnecessary analysis/tokens, no placeholder output, and no fabricated result. Do not correct without actual errors.

Never edit product code, project-wide configuration, or primary scene/level files. Harness discovery/provisioning belongs to `lnd-test-env-bootstrap`. Follow [`../../references/test-rules.md`](../../references/test-rules.md), [`../../references/stage-flags.md`](../../references/stage-flags.md), and the contracts in [`../../references/schemas.md`](../../references/schemas.md).
