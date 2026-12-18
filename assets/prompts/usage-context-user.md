Reduce context for the target method, then expand only along relevant call/usage relationships when the reduced excerpt is insufficient to establish behavior or valid test setup. Use the Harness Manifest as a scoped index, not as evidence for details it does not contain. Preserve paths, line ranges, and short excerpts. Mark unresolved facts `unknown` or `not in excerpt`. Do not dump whole classes or all repository methods.

Harness Manifest:
{{harness_manifest}}

Target method:
{{target_method}}

Reduced context:
{{reduced_context}}

Usage sites:
{{usage_sites}}

Extended context available for selective expansion:
{{extended_context}}
