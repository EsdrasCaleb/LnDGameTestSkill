# Stage Flags and Presets

Flags are optional user-payload inputs. Omitted values use the defaults below. Values explicitly supplied by the caller take precedence over a preset. Invalid values should be reported and must not silently trigger extra stages.

| Flag | Type | Default | Behavior when enabled | Skip behavior |
| --- | --- | --- | --- | --- |
| `enable_intention` | boolean | `true` | Summarize target/mission intent from supplied evidence. | `false` skips intention analysis; do not emit an empty or guessed intention. A supplied explicit intention can be used without re-deriving it. |
| `enable_scenarios` | boolean | `true` | Plan unit scenarios or discover integration missions, as appropriate to the target. | `false` skips planning/discovery. Use caller-supplied scenarios/missions if present; do not fabricate replacement or placeholder output. |
| `enhancement_loops` | integer, 0 or greater | `1` | Maximum evaluation/refinement passes after initial test generation. | `0` skips evaluation/refinement entirely. |
| `max_corrections` | integer, 0 or greater | `3` | Maximum test correction attempts based on actual runner/compiler feedback. | `0` skips correction. Without actual errors, do not run this stage regardless of the limit. |
| `preset` | string | omitted | Supplies convenient defaults for a common workflow. | Omission means use the flag defaults. Explicit flags override preset values. |

## Preset defaults

These are defaults, not mandates; explicit flags always win.

| Preset | `enable_intention` | `enable_scenarios` | `enhancement_loops` | `max_corrections` | Intended use |
| --- | --- | --- | --- | --- | --- |
| `unit-fast` | `true` | `true` | `0` | `0` | Plan and generate a focused unit test without optional review loops. |
| `unit-full` | `true` | `true` | `1` | `3` | Complete unit-test workflow. |
| `integration-mission` | `true` | `true` | `1` | `3` | Discover and test a scene/level interaction mission. |

## Token and output discipline

Determine enabled stages before processing. A skipped stage must consume no unnecessary tokens, perform no unnecessary analysis, and produce no empty, placeholder, or invented output. A supplied intent or scenario/mission can be passed directly to later enabled stages without redundantly regenerating it.
