# Test Rules

These rules apply to every stage and output.

## Evidence and uncertainty

- Use only supplied target code, context, intent, scenario/mission data, and actual test-runner/compiler feedback.
- Never fabricate an API, object, component, runtime state, dependency, expected result, or error.
- When summarizing a scene, level, or entity excerpt, mark absent or ambiguous facts as `unknown` or `not in excerpt`. A summary is not permission to infer unseen state.
- Separate observed facts, caller-provided expectations, and assumptions. If evidence conflicts or is insufficient, report the limitation rather than resolving it by invention.

## Test quality

- Generate tests, not production-code changes. Keep each test tied to a target behavior and explicit expected outcome.
- Prefer focused scenarios, meaningful assertions, deterministic setup, and isolated state. Exercise relevant boundaries and failure behavior only when supported by the evidence.
- For integration missions, preserve the relationship and data flow among the participating entities. Prioritize target code and concise summaries/connections relevant to the mission; do not dump all methods of all participants by default.
- Avoid unnecessary mocks when the mission specifically concerns interaction. Use a mock only when it is supported by the supplied architecture and does not erase the behavior under test.
- Evaluation and refinement must identify evidence-based findings and make only material improvements. Do not rewrite tests merely to create activity.

## Scope, writes, and error correction

- The core skill may output test files and test-related data, but must not mutate production code, primary scene/level files, or environment configuration.
- Environment discovery/provisioning belongs to `lnd-test-env-bootstrap`. Discovery defaults to `dry_run`; `apply` requires explicit confirmation or authorized CI/CLI execution.
- Correct only from actual runner/compiler feedback, within `max_corrections`. Make minimal test-only changes, preserve intended assertions, and state unresolved errors.
- Never claim execution, setup, cleanup, or success unless it actually occurred.

## Payload separation and telemetry

Keep stable rules in system/reference files. Pass mutable `target`, `context`, `scene_excerpt`, `errors`, and other project inputs in user payloads. Telemetry, benchmark reports, prompt archives, and token counters are consumer-side integrations, not part of this skill's contract.
