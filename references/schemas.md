# JSON Schemas

Schemas use JSON Schema Draft 2020-12. The canonical harness payload is JSON as defined in [`harness-manifest.md`](harness-manifest.md). Stage output schemas preserve the source template workflow while removing language- and engine-specific assumptions.

## Harness Manifest

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "urn:lnd-test:harness-manifest.schema",
  "title": "LnD Harness Manifest",
  "type": "object",
  "additionalProperties": false,
  "required": ["manifest_version", "project", "search_universe", "method_inventory", "execution_parameters", "existing_test_examples", "gaps", "limitations", "provisioning", "cleanup"],
  "properties": {
    "manifest_version": { "type": "string", "enum": ["1.0"] },
    "project": {
      "type": "object",
      "additionalProperties": false,
      "required": ["repository_root", "stack", "engine"],
      "properties": {
        "repository_root": { "type": "string" },
        "stack": { "type": "string" },
        "engine": { "type": "string" }
      }
    },
    "search_universe": {
      "type": "object",
      "additionalProperties": false,
      "required": ["source_paths", "test_paths", "excluded_paths", "discovery_notes"],
      "properties": {
        "source_paths": { "type": "array", "items": { "type": "string" } },
        "test_paths": { "type": "array", "items": { "type": "string" } },
        "excluded_paths": { "type": "array", "items": { "type": "string" } },
        "discovery_notes": { "type": "array", "items": { "type": "string" } }
      }
    },
    "method_inventory": { "type": "array", "items": { "$ref": "#/$defs/method" } },
    "execution_parameters": {
      "type": "object",
      "additionalProperties": false,
      "required": ["runner", "test_command", "build_command", "working_directory", "parameters", "conventions"],
      "properties": {
        "runner": { "type": "string" },
        "test_command": { "type": ["string", "null"] },
        "build_command": { "type": ["string", "null"] },
        "working_directory": { "type": "string" },
        "parameters": { "type": "array", "items": { "type": "string" } },
        "conventions": { "type": "array", "items": { "type": "string" } }
      }
    },
    "existing_test_examples": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["path", "framework", "notes"],
        "properties": {
          "path": { "type": "string" },
          "framework": { "type": "string" },
          "notes": { "type": "array", "items": { "type": "string" } }
        }
      }
    },
    "gaps": { "type": "array", "items": { "type": "string" } },
    "limitations": { "type": "array", "items": { "type": "string" } },
    "provisioning": {
      "type": "object",
      "additionalProperties": false,
      "required": ["mode", "status", "proposed", "created", "reused", "blockers"],
      "properties": {
        "mode": { "type": "string", "enum": ["dry_run", "apply"] },
        "status": { "type": "string", "enum": ["not_required", "planned", "applied", "partial", "blocked"] },
        "proposed": { "type": "array", "items": { "$ref": "#/$defs/artifact" } },
        "created": { "type": "array", "items": { "$ref": "#/$defs/artifact" } },
        "reused": { "type": "array", "items": { "$ref": "#/$defs/artifact" } },
        "blockers": { "type": "array", "items": { "type": "string" } }
      }
    },
    "cleanup": {
      "type": "object",
      "additionalProperties": false,
      "required": ["required", "setup", "teardown", "notes"],
      "properties": {
        "required": { "type": "boolean" },
        "setup": { "type": "array", "items": { "type": "string" } },
        "teardown": { "type": "array", "items": { "type": "string" } },
        "notes": { "type": "array", "items": { "type": "string" } }
      }
    }
  },
  "$defs": {
    "artifact": {
      "type": "object",
      "additionalProperties": false,
      "required": ["path", "purpose"],
      "properties": {
        "path": { "type": "string" },
        "purpose": { "type": "string" }
      }
    },
    "location": {
      "type": "object",
      "additionalProperties": false,
      "required": ["path", "start_line", "end_line"],
      "properties": {
        "path": { "type": "string" },
        "start_line": { "type": ["integer", "null"] },
        "end_line": { "type": ["integer", "null"] }
      }
    },
    "usage_site": {
      "type": "object",
      "additionalProperties": false,
      "required": ["relationship", "method_id", "location", "excerpt"],
      "properties": {
        "relationship": { "type": "string", "enum": ["caller", "callee", "test_reference", "other"] },
        "method_id": { "type": "string" },
        "location": { "$ref": "#/$defs/location" },
        "excerpt": { "type": "string" }
      }
    },
    "method": {
      "type": "object",
      "additionalProperties": false,
      "required": ["method_id", "signature", "definition", "usage_sites", "dependencies"],
      "properties": {
        "method_id": { "type": "string" },
        "signature": { "type": "string" },
        "definition": {
          "type": "object",
          "additionalProperties": false,
          "required": ["path", "start_line", "end_line", "excerpt"],
          "properties": {
            "path": { "type": "string" },
            "start_line": { "type": ["integer", "null"] },
            "end_line": { "type": ["integer", "null"] },
            "excerpt": { "type": "string" }
          }
        },
        "usage_sites": { "type": "array", "items": { "$ref": "#/$defs/usage_site" } },
        "dependencies": { "type": "array", "items": { "type": "string" } }
      }
    }
  }
}
```

## Test scenarios

The scenario contract mirrors the source workflow's `testCases` payload. It contains planning data only, not test code.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "urn:lnd-test:test-scenarios.schema",
  "title": "Method test scenarios",
  "type": "object",
  "additionalProperties": false,
  "required": ["testCases"],
  "properties": {
    "testCases": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["id", "title", "category", "preconditions", "actions", "expected_outcome"],
        "properties": {
          "id": { "type": "string", "minLength": 1 },
          "title": { "type": "string", "minLength": 1 },
          "category": { "type": "string", "enum": ["HappyPath", "EdgeCase", "Boundary", "FailureMode"] },
          "preconditions": { "type": "array", "items": { "type": "string" } },
          "actions": { "type": "array", "minItems": 1, "items": { "type": "string" } },
          "expected_outcome": { "type": "array", "minItems": 1, "items": { "type": "string" } }
        }
      }
    }
  }
}
```

Example:

```json
{
  "testCases": [
    {
      "id": "TC01",
      "title": "Damage is reduced by armor",
      "category": "HappyPath",
      "preconditions": ["The manifest identifies ApplyDamage(amount, armor) and its call to ReduceDamage."],
      "actions": ["Invoke the public ApplyDamage path with amount 10 and armor 3."],
      "expected_outcome": ["The observed health state decreases by 7."]
    }
  ]
}
```

## Evaluation

This matches the source workflow's concise refinement recommendation contract. Evaluation does not emit rewritten test code.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "urn:lnd-test:evaluation.schema",
  "title": "Test evaluation",
  "type": "object",
  "additionalProperties": false,
  "required": ["status", "refinements"],
  "properties": {
    "status": { "type": "string", "enum": ["NO_IMPROVEMENT_NEEDED", "NEEDS_IMPROVEMENT"] },
    "refinements": { "type": "array", "items": { "type": "string" } }
  }
}
```

Example:

```json
{
  "status": "NEEDS_IMPROVEMENT",
  "refinements": ["Add an assertion for the observed lower-bound behavior when armor exceeds incoming damage."]
}
```
