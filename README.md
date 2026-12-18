# LnD Game Test Skills

Composable, engine-agnostic skills and prompt assets for planning, generating, reviewing, refining, and correcting game tests. The contract treats every generated artifact as a test; it does not prescribe an engine, runtime, editor, agent, or IDE.

## Repository map

- [`skills/lnd-test-core/SKILL.md`](skills/lnd-test-core/SKILL.md) — intention, scenario and mission planning, test generation, evaluation, enhancement, and correction from actual runner/compiler feedback.
- [`skills/lnd-test-env-bootstrap/SKILL.md`](skills/lnd-test-env-bootstrap/SKILL.md) — discovery and explicitly authorized creation of isolated test prerequisites.
- [`references/test-rules.md`](references/test-rules.md) and [`references/stage-flags.md`](references/stage-flags.md) — shared grounding, safety, and pipeline contracts.
- [`references/schemas.md`](references/schemas.md) — JSON Schemas and representative payloads.
- [`assets/prompts/`](assets/prompts/) — static system guidance and stage-specific user templates using `{{...}}` placeholders.
- [`examples/`](examples/) — runnable, self-contained Python examples; Python is an example format, not a core requirement.
- [`scripts/validate_repo.py`](scripts/validate_repo.py) — standard-library validation for schemas/examples, skill frontmatter, local links, and engine-neutral core files.

## Adopt with Copilot, agents, or your own tooling

1. Pin this repository to a reviewed Git tag or release (for example, `v1.0.0`); do not consume a moving default branch in production automation.
2. Copy or reference the core skill and its `references/` and `assets/prompts/` alongside your chosen agent. Include the environment-bootstrap skill only when setup discovery or isolated provisioning is needed.
3. Pass mutable project inputs in the user payload: `target`, `context`, `scene_excerpt`, `errors`, and any explicit intent, scenarios, missions, tests, and stage flags. Keep the system prompt and references as static rules.
4. Map generated tests to your own test runner. For CI/CLI, authorize bootstrap `apply` only through an explicit confirmation or an authorized invocation; otherwise use `dry_run`. Treat telemetry, benchmark files, prompt archives, and token counters as consumer-side integrations, never as core skill outputs.
5. Run `python3 scripts/validate_repo.py` after updating this repository or adapting its schemas/templates.

Agent packaging varies. If an agent expects a particular discovery filename or install layout, adapt only the packaging wrapper; preserve the engine-neutral contract, flag semantics, and grounding rules in these files.

## Pipeline controls

| Input | Default | Meaning |
| --- | --- | --- |
| `enable_intention` | `true` | Derive a concise behavior intention before planning. |
| `enable_scenarios` | `true` | Plan unit scenarios or discover integration missions. |
| `enhancement_loops` | `1` | Number of optional test evaluation/refinement passes; `0` skips them. |
| `max_corrections` | `3` | Maximum correction attempts using actual runner/compiler errors; `0` skips correction. |
| `preset` | none | Optional `unit-fast`, `unit-full`, or `integration-mission` defaults. |

Explicit flags override preset defaults. Skipped stages must consume no unnecessary tokens and must not produce placeholder outputs. See [`references/stage-flags.md`](references/stage-flags.md) for exact behavior.

## Examples

The unit fixture can be run with `python3 -m unittest discover -s examples/unit-test -p 'test_*.py'`. The mission fixture can be run with `python3 -m unittest discover -s examples/integration-mission -p 'test_*.py'`. Both use only Python's standard library and illustrate one possible implementation, not a required test format.

## License

This repository is licensed under the [MIT License](LICENSE).
