# Stage Flags and Presets

Flags are optional user-payload inputs. Omitted values use defaults. Explicit values override preset defaults. Invalid values must be reported rather than silently triggering additional work.

| Flag | Type | Default | Behavior | Skip behavior |
| --- | --- | --- | --- | --- |
| `enable_intention` | boolean | `true` | Derive one concise method intention from evidence. | `false` skips intention generation; do not emit an empty or guessed sentence. A supplied intention may be reused. |
| `enable_scenarios` | boolean | `true` | Produce distinct scenarios for selected methods. | `false` skips scenario planning; use supplied scenarios if available and do not invent placeholders. |
| `enhancement_loops` | integer >= 0 | `1` | Maximum evaluation/refinement passes. | `0` skips evaluation and refinement entirely. |
| `max_corrections` | integer >= 0 | `3` | Maximum test correction attempts from actual build/runner errors. | `0` skips correction. Without actual errors, correction does not run regardless of the limit. |
| `preset` | string | omitted | Selects convenient defaults. | Omission means use flag defaults. Explicit flag values always take precedence. |

## Preset defaults

| Preset | Intention | Scenarios | Enhancement loops | Corrections | Use |
| --- | --- | --- | --- | --- | --- |
| `unit-fast` | `true` | `true` | `0` | `0` | Generate focused method tests without optional review/correction loops. |
| `unit-full` | `true` | `true` | `1` | `3` | Run the standard method-test workflow. |

## Execution discipline

Resolve flags before starting. A skipped stage consumes no unnecessary tokens, performs no unnecessary analysis, and produces no blank, placeholder, or invented output. Reuse supplied intentions/scenarios rather than regenerating them. Correction requires actual feedback, not anticipated errors.
