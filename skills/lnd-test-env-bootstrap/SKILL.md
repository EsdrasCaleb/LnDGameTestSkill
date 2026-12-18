---
name: lnd-test-env-bootstrap
description: Discover a project's test harness and method/call-site context across languages and engines, then optionally provision isolated test setup when authorized.
---

# LnD Test Environment Bootstrap

Discover the existing harness and static-analysis context required by `lnd-test-core`. Work from the repository and requested source/test scope; do not build a scene-wide model or infer runtime state from unrelated project assets.

## Modes and authorization

- `dry_run` is the default. Inspect and report the existing harness, method definitions, call sites, runner conventions, test examples, search universe, gaps, and cleanup/teardown notes without writing.
- `apply` may create or update only isolated test harness artifacts after explicit user confirmation or an authorized CI/CLI invocation.
- If authorization is absent or ambiguous, stay in `dry_run`. Never report proposed artifacts as created.

## Discovery workflow

1. Determine the repository stack, source/test scope, and available static-analysis or symbol tools from inspected files and tool output.
2. Inventory methods in scope. For each, record its definition location and relevant call/usage sites (callers, callees, tests, and other direct references) with evidence excerpts. If exhaustive discovery is unavailable, state the bounded search and limitation.
3. Record execution parameters and observed runner conventions from configuration, scripts, and test files. Do not invent a command or silently substitute a familiar runner. Represent unknown runner, command, or location values explicitly.
4. Record existing test examples and the source/test search universe. Use concise excerpts and focused references, not a bulk dump of the repository.
5. Report harness gaps, discovery limitations, required setup, teardown, and cleanup. Any provisioning must be idempotent and isolated from production code and primary content.
6. Return the canonical JSON Harness Manifest described in [`../../references/harness-manifest.md`](../../references/harness-manifest.md) and [`../../references/schemas.md`](../../references/schemas.md). Its canonical filename is `harness-manifest.json`. In `dry_run`, return the JSON payload without writing it; in authorized `apply`, persist it at the caller-designated path (default `harness-manifest.json` in the requested workspace). Record mode/status and separate `proposed`, `created`, and `reused` artifacts in `provisioning`; distinguish observed and unknown values.

## Handoff to core

Give `lnd-test-core` the generated `harness-manifest.json` path or its exact JSON payload. If the file is absent, stale, or outside the declared search scope, rerun discovery rather than inventing a manifest. Core owns method selection and test generation; bootstrap owns harness discovery and authorized isolated setup.

## Provisioning boundary

Only provision a test harness required for `lnd-test-core`: isolated test fixtures, harness configuration, or setup/teardown hooks. Never alter product behavior or primary scene/level files. Preserve user data, avoid duplicate injection, and provide deterministic cleanup for anything created. If safe setup is blocked, report the blocker instead of fabricating substitutes.

This skill discovers method definitions and their usage sites; it does not watch, learn, or reverse-engineer an entire scene.
