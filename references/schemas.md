# JSON Schemas and Examples

All schemas use JSON Schema Draft 2020-12. These contracts describe payloads and test-related outputs; they do not prescribe a runner or implementation language. Unseen facts must still be represented as `unknown` or `not in excerpt` where applicable. Static rules are in [`test-rules.md`](test-rules.md); mutable project inputs belong in user payloads.

## Unit scenarios

One scenario represents one behavior-focused unit-test case.

### Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.invalid/lnd-test/unit-scenario.schema.json",
  "title": "Unit test scenario",
  "type": "object",
  "additionalProperties": false,
  "required": ["id", "title", "goal", "target", "setup", "actions", "assertions", "cleanup"],
  "properties": {
    "id": { "type": "string", "minLength": 1 },
    "title": { "type": "string", "minLength": 1 },
    "goal": { "type": "string", "minLength": 1 },
    "target": { "type": "string", "minLength": 1 },
    "setup": { "type": "array", "items": { "type": "string" } },
    "actions": { "type": "array", "minItems": 1, "items": { "type": "string" } },
    "assertions": { "type": "array", "minItems": 1, "items": { "type": "string" } },
    "cleanup": { "type": "array", "items": { "type": "string" } },
    "evidence": { "type": "array", "items": { "type": "string" } }
  }
}
```

### Example

```json
{
  "id": "damage-respects-armor",
  "title": "Armor reduces incoming damage",
  "goal": "Verify that positive armor reduces, but does not make negative, the resolved damage.",
  "target": "resolve_damage(raw_damage, armor)",
  "setup": ["Use raw_damage=10 and armor=3."],
  "actions": ["Call resolve_damage with the supplied values."],
  "assertions": ["The result is 7.", "The result is not negative."],
  "cleanup": [],
  "evidence": ["The supplied target excerpt defines damage as max(0, raw_damage - armor)."]
}
```

## Evaluation and refinement

The evaluation records concrete findings; refinement describes only changes actually made or explicitly recommends that no change is warranted.

### Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.invalid/lnd-test/evaluation-refinement.schema.json",
  "title": "Test evaluation and refinement",
  "type": "object",
  "additionalProperties": false,
  "required": ["evaluation", "refinement"],
  "properties": {
    "evaluation": {
      "type": "object",
      "additionalProperties": false,
      "required": ["verdict", "findings"],
      "properties": {
        "verdict": { "type": "string", "enum": ["pass", "needs_revision", "blocked"] },
        "findings": {
          "type": "array",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": ["severity", "category", "evidence", "recommendation"],
            "properties": {
              "severity": { "type": "string", "enum": ["info", "low", "medium", "high"] },
              "category": { "type": "string", "enum": ["grounding", "coverage", "assertion", "isolation", "determinism", "maintainability", "other"] },
              "evidence": { "type": "string" },
              "recommendation": { "type": "string" }
            }
          }
        }
      }
    },
    "refinement": {
      "type": "object",
      "additionalProperties": false,
      "required": ["changes", "rationale"],
      "properties": {
        "changes": { "type": "array", "items": { "type": "string" } },
        "rationale": { "type": "string" },
        "unchanged_behavior": { "type": "array", "items": { "type": "string" } }
      }
    }
  }
}
```

### Example

```json
{
  "evaluation": {
    "verdict": "needs_revision",
    "findings": [
      {
        "severity": "medium",
        "category": "coverage",
        "evidence": "The target clamps damage at zero, but the draft only checks positive output.",
        "recommendation": "Add a case where armor exceeds raw damage and assert a zero result."
      }
    ]
  },
  "refinement": {
    "changes": ["Added an assertion for the zero-damage boundary."],
    "rationale": "The boundary behavior is explicit in the supplied target code.",
    "unchanged_behavior": ["The positive-damage assertion remains unchanged."]
  }
}
```

## Integration missions

Discover missions from supplied scene/level context. `components` lists only observed component names or concise observed roles; it may be empty when none are in evidence.

### Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.invalid/lnd-test/integration-mission.schema.json",
  "title": "Integration test mission",
  "type": "object",
  "additionalProperties": false,
  "required": ["id", "title", "goal", "relatedObjects", "expectedOutcome"],
  "properties": {
    "id": { "type": "string", "minLength": 1 },
    "title": { "type": "string", "minLength": 1 },
    "goal": { "type": "string", "minLength": 1 },
    "relatedObjects": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["objectName", "components"],
        "properties": {
          "objectName": { "type": "string", "minLength": 1 },
          "components": { "type": "array", "items": { "type": "string" } }
        }
      }
    },
    "expectedOutcome": { "type": "string", "minLength": 1 },
    "evidence": { "type": "array", "items": { "type": "string" } }
  }
}
```

### Example

```json
{
  "id": "plate-opens-bridge",
  "title": "Pressure plate opens the bridge",
  "goal": "Verify the plate-to-bridge interaction from activation through traversal readiness.",
  "relatedObjects": [
    { "objectName": "PressurePlate", "components": ["plate input role"] },
    { "objectName": "Bridge", "components": ["bridge gate role"] }
  ],
  "expectedOutcome": "After the plate is activated, the bridge reports that traversal is allowed.",
  "evidence": ["The supplied excerpt connects PressurePlate activation to Bridge.open()."]
}
```

## Environment-bootstrap manifests

Manifests report proposals and real outcomes separately. `created` is for artifacts actually created; a dry run must not claim creations.

### Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.invalid/lnd-test/env-bootstrap-manifest.schema.json",
  "title": "Environment bootstrap manifest",
  "type": "object",
  "additionalProperties": false,
  "required": ["mode", "status", "prerequisites", "proposed", "created", "reused", "setup", "teardown", "cleanup", "blockers"],
  "properties": {
    "mode": { "type": "string", "enum": ["dry_run", "apply"] },
    "status": { "type": "string", "enum": ["ready", "planned", "applied", "blocked", "partial"] },
    "prerequisites": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["name", "state", "evidence"],
        "properties": {
          "name": { "type": "string", "minLength": 1 },
          "state": { "type": "string", "enum": ["present", "missing", "unknown"] },
          "evidence": { "type": "string" }
        }
      }
    },
    "proposed": { "type": "array", "items": { "$ref": "#/$defs/artifact" } },
    "created": { "type": "array", "items": { "$ref": "#/$defs/artifact" } },
    "reused": { "type": "array", "items": { "$ref": "#/$defs/artifact" } },
    "setup": { "type": "array", "items": { "type": "string" } },
    "teardown": { "type": "array", "items": { "type": "string" } },
    "cleanup": { "type": "array", "items": { "type": "string" } },
    "blockers": { "type": "array", "items": { "type": "string" } }
  },
  "$defs": {
    "artifact": {
      "type": "object",
      "additionalProperties": false,
      "required": ["path", "purpose"],
      "properties": {
        "path": { "type": "string", "minLength": 1 },
        "purpose": { "type": "string", "minLength": 1 }
      }
    }
  }
}
```

### Example

```json
{
  "mode": "dry_run",
  "status": "planned",
  "prerequisites": [
    { "name": "Python standard-library unittest", "state": "present", "evidence": "The fixture uses unittest and the target has no external imports." }
  ],
  "proposed": [
    { "path": "tests/isolated/mission_harness.py", "purpose": "Hold test-only mission setup and teardown." }
  ],
  "created": [],
  "reused": [],
  "setup": ["Construct isolated test entities from the supplied fixture."],
  "teardown": ["Release test-only entities after each test."],
  "cleanup": ["Remove the isolated harness only if it was created by this authorized apply."],
  "blockers": []
}
```
