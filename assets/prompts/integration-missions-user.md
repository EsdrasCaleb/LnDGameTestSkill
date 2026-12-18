Discover useful integration test missions from the supplied scene/level excerpt. Return JSON mission objects matching the Integration mission contract in `references/schemas.md`: `id`, `title`, `goal`, `relatedObjects` with each `objectName` and observed `components` or roles, and `expectedOutcome`. Include only entities and relationships supported by the excerpt. Mark unseen or ambiguous facts `unknown` or `not in excerpt`; do not dump every method of each participant.

Scene/level excerpt:
{{scene_excerpt}}

Additional context:
{{context}}
