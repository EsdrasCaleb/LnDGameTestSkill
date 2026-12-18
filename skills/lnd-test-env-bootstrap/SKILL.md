---
name: lnd-test-env-bootstrap
description: Discovers test environment gaps and creates or injects minimal isolated test harnesses, fixtures, or setup/teardown hooks for game integration tests. Use only when explicitly requested or paired with lnd-test-core.
---

# LnD Test Env Bootstrap

Inspect a target and its available engine/project context, identify missing runtime prerequisites, and provision only the minimum isolated test environment needed to run tests.

## Modes

- `dry_run` (default for discovery): list missing dependencies, proposed artifacts, target paths, and cleanup strategy without writing files.
- `apply`: create/inject isolated test artifacts after explicit confirmation or authorized CI/CLI execution.

## Discovery & Provisioning Rules

1. **Inspect first**: map required entities, components/nodes, services, assets, and test runner hooks from existing project files or tools.
2. **Isolate writes**: place generated harnesses, test scenes/levels, and stubs in dedicated test/temp locations. Never overwrite production code or primary playable scenes.
3. **Idempotency & cleanup**: tag created artifacts clearly and provide deterministic setup/teardown or restoration so state does not leak across runs.
4. **Honest fallback**: if a dependency cannot be resolved safely, report the blocker instead of inventing fake world state that masks failures.

## Handoff to Core

Return a concise environment manifest (created/reused paths, required setup/teardown, remaining gaps) so `lnd-test-core` can generate or repair the tests.
