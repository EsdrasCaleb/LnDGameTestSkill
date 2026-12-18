---
name: lnd-test-env-bootstrap
description: Discover missing test-environment prerequisites and, when explicitly authorized, create isolated harnesses, fixtures, and setup/teardown hooks.
---

# LnD Test Environment Bootstrap

Discover whether the supplied target and tests have the prerequisites needed to run. When authorized, create only isolated test-environment artifacts; do not alter production behavior, product code, or primary scene/level files.

## Modes and authorization

- `dry_run` is the default for discovery. Report what is missing, what could be created or reused, proposed paths, setup/teardown, cleanup, and blockers without writing.
- `apply` may write only after explicit user confirmation or through an authorized CI/CLI invocation. A request to inspect or plan is not authorization to write.
- If authorization is absent or ambiguous, remain in `dry_run`. Never claim an artifact was created when it was only proposed.

## Discovery and apply workflow

1. Inspect supplied project files and test context. Identify only prerequisites justified by that evidence.
2. Report each prerequisite as present, missing, or unknown. Do not invent APIs, components, services, assets, runtime state, or project conventions.
3. In `dry_run`, return a manifest with proposed paths, changes, setup/teardown and cleanup steps, risks, and unresolved blockers.
4. In authorized `apply`, create the minimum necessary harness, fixture, or hook in a dedicated test/temp location. Avoid broad project changes and preserve existing user data.
5. Make operations idempotent: detect and reuse compatible artifacts, avoid duplicate injection, and never overwrite unrelated files. Provide deterministic teardown or cleanup for every created artifact.
6. Report actual created/reused paths and any failures or unresolved prerequisites honestly. Do not represent a partial apply as complete.

## Manifest and handoff

Return the environment-bootstrap manifest described in [`../../references/schemas.md`](../../references/schemas.md). Include mode, status, prerequisites, proposed/created/reused artifacts, setup, teardown, cleanup, and blockers. The core skill may then generate tests using the manifest as context; bootstrap does not generate or repair those tests.
