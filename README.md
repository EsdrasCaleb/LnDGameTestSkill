# LnD Game Test Skills

Two composable, engine-agnostic skills for method-driven game test work. The environment skill discovers a test harness and emits a canonical JSON Harness Manifest; the core skill consumes that manifest to generate tests across the methods in the declared repository scope. There is no scene-wide reverse-engineering or scene-learning harness.

## Repository map

- [`skills/lnd-test-env-bootstrap/SKILL.md`](skills/lnd-test-env-bootstrap/SKILL.md) — discover or, when explicitly authorized, provision a test harness and report its evidence and limitations.
- [`skills/lnd-test-core/SKILL.md`](skills/lnd-test-core/SKILL.md) — inventory-driven intention, scenarios, generation, evaluation, refinement, and correction.
- [`references/harness-manifest.md`](references/harness-manifest.md) — canonical Harness Manifest contract and method/usage-site semantics.
- [`references/stage-flags.md`](references/stage-flags.md) and [`references/test-rules.md`](references/test-rules.md) — stage controls and shared grounding/safety rules.
- [`references/schemas.md`](references/schemas.md) — Draft 2020-12 JSON Schemas and payload examples.
- [`assets/prompts/`](assets/prompts/) — source-workflow-aligned system and user templates with neutral `{{...}}` placeholders.
- [`examples/`](examples/) — C# and TypeScript method inventories with call-site expansion and harness manifests.
- [`scripts/validate_repo.py`](scripts/validate_repo.py) — repository/schema lint tool for maintainers. Python 3 is only the implementation language of this lint script; it is not a target-stack runtime dependency, harness prerequisite, or project test runner.

## Adoption

1. Pin to a reviewed Git tag/release (for example, `v1.0.0`) rather than consuming the moving default branch in production.
2. Package both skills with `references/` and `assets/prompts/`. Keep the system rules static; pass project-specific values in stage user payloads.
3. Run `lnd-test-env-bootstrap` first when a Harness Manifest is missing or stale. Use `dry_run` for discovery. Use `apply` only after explicit confirmation or through an authorized CI/CLI invocation.
4. Give `lnd-test-core` the manifest and target scope. Unless filtered by an explicit target selection, it processes each method in `method_inventory`; it first uses reduced class/context and expands to callers, callees, usage sites, or dependencies only when required to understand behavior or write a grounded test.
5. Let the manifest's observed runner and conventions determine test syntax and execution commands. Unknown values stay unknown; these skills do not supply a default runner.
6. For repository maintenance, run the schema/repository lint with `python3 scripts/validate_repo.py`. Do not add this script or its interpreter to a target project's runtime or test dependencies.

The templates use simple `{{placeholder}}` substitutions and keep the same stage sequence as the source workflow in [`laundryndishes/Editor/Templates`](https://github.com/EsdrasCaleb/laundryndishes/tree/main/Editor/Templates). A Scriban adapter may map source values such as `sut_class`, `enhanced_context`, and `current_test_case` to the neutral inputs used here; conditional rendering belongs in that adapter, not in static rules.

## Stage controls

| Input | Default | Meaning |
| --- | --- | --- |
| `enable_intention` | `true` | Summarize the target method's functional intention. |
| `enable_scenarios` | `true` | Produce distinct method-focused test scenarios. |
| `enhancement_loops` | `1` | Maximum evaluation/refinement loops; `0` skips both. |
| `max_corrections` | `3` | Maximum corrections from actual build/runner errors; `0` skips correction. |
| `preset` | none | Optional `unit-fast` or `unit-full`; explicit flags override preset values. |

Skipped stages consume no unnecessary tokens and produce no empty or invented placeholder outputs. See [`references/stage-flags.md`](references/stage-flags.md).

## Examples

The [`csharp-method`](examples/csharp-method/) and [`typescript-method`](examples/typescript-method/) examples show how a target expands to relevant callers, callees, and test usage sites. They intentionally leave execution commands unset where no project runner configuration is present; these are manifest/context fixtures, not runnable test projects. [`correction-cycle`](examples/correction-cycle/) is a separate minimal executable example of one actual test failure and its one-attempt minimal correction.

## License

This repository is licensed under the [MIT License](LICENSE).
