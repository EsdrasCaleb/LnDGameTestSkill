# Test Rules

These rules apply across all stages, languages, engines, and runners.

## Evidence and scope

- Treat the Harness Manifest as a scoped evidence index, not proof that undiscovered code or call sites do not exist. Preserve its recorded gaps and limitations.
- Generate tests for every method in scope unless the caller explicitly selects a subset. Never silently omit a manifest method.
- Start from reduced method/class context. Expand to callers, callees, usage sites, dependencies, or examples only when needed to establish observable behavior or valid test setup.
- Cite paths and excerpts from the supplied source/context for non-obvious behavior. Never fabricate methods, fields, dependencies, call relationships, runtime facts, or runner behavior.
- Unknown runner details and unavailable execution state remain unknown; do not supply a familiar default or claim a test ran.

## Test design

- Scenarios are distinct, independently verifiable and method-focused. Cover applicable behavior and edge conditions without forcing irrelevant categories.
- Generate tests using the observed test framework, runner conventions, and actual signatures in the manifest/context. Keep assertions observable, deterministic, and traceable to evidence.
- Do not call inaccessible/private methods or introduce fake production classes to bypass dependencies. Use relevant existing usage sites and test examples to determine valid setup.
- Evaluate only concrete defects. Refine only when the evidence supports a material improvement; preserve valid coverage and intent.
- Correction is limited to actual supplied build/runner errors and changes test artifacts only.

## Harness and mutation boundaries

- The core skill produces tests and test-related structured data. It does not modify production code, project-wide configuration, or primary scene/level files.
- Bootstrap discovery defaults to `dry_run`; `apply` requires explicit confirmation or authorized CI/CLI execution.
- Harness artifacts must be isolated, idempotent, and have explicit setup, teardown, cleanup, and honest partial/blocker reporting.
- The architecture is method/call-site based. It does not require scene-wide observation, scene learning, or rigid engine snapshots.

## Static rules and mutable inputs

Keep stable instructions in system/reference files. Pass mutable `target_method`, `reduced_context`, `extended_context`, `usage_sites`, `harness_manifest`, and `errors` through user payloads. Metrics, prompt archives, and token counters are consumer-side integrations, not core outputs.
