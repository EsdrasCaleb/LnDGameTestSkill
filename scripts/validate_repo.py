#!/usr/bin/env python3
"""Validate the repository's documented JSON contracts and core conventions."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_SECTIONS = {
    "Unit scenarios": "unit scenario",
    "Evaluation and refinement": "evaluation/refinement",
    "Integration missions": "integration mission",
    "Environment-bootstrap manifests": "environment-bootstrap manifest",
}
SCHEMA_TYPES = {"object", "array", "string", "integer", "number", "boolean", "null"}
ENGINE_LOCK_IN = re.compile(
    r"\b(Unity|EditMode|PlayMode|MonoBehaviour|Prefab)\b", re.IGNORECASE
)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def resolve_pointer(root: dict, reference: str):
    if not reference.startswith("#/"):
        raise ValueError(f"unsupported schema reference {reference!r}")
    value = root
    for token in reference[2:].split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[token]
    return value


def check_schema_definition(schema, root, location, errors):
    if not isinstance(schema, dict):
        fail(errors, f"{location}: schema node must be an object")
        return
    if "$ref" in schema:
        try:
            resolve_pointer(root, schema["$ref"])
        except (KeyError, TypeError, ValueError) as error:
            fail(errors, f"{location}: invalid $ref: {error}")
    if "type" in schema and schema["type"] not in SCHEMA_TYPES:
        fail(errors, f"{location}: unsupported schema type {schema['type']!r}")
    if "required" in schema:
        required = schema["required"]
        if not isinstance(required, list) or not all(isinstance(item, str) for item in required):
            fail(errors, f"{location}: required must be an array of strings")
        elif set(required) - set(schema.get("properties", {})):
            fail(errors, f"{location}: required names missing from properties")
    if "properties" in schema:
        properties = schema["properties"]
        if not isinstance(properties, dict):
            fail(errors, f"{location}: properties must be an object")
        else:
            for name, child in properties.items():
                check_schema_definition(child, root, f"{location}.{name}", errors)
    if "$defs" in schema:
        definitions = schema["$defs"]
        if not isinstance(definitions, dict):
            fail(errors, f"{location}: $defs must be an object")
        else:
            for name, child in definitions.items():
                check_schema_definition(child, root, f"{location}.$defs.{name}", errors)
    if "items" in schema:
        check_schema_definition(schema["items"], root, f"{location}[]", errors)
    if isinstance(schema.get("additionalProperties"), dict):
        check_schema_definition(
            schema["additionalProperties"], root, f"{location} additionalProperties", errors
        )
    for key in ("minItems", "minLength"):
        if key in schema and (not isinstance(schema[key], int) or schema[key] < 0):
            fail(errors, f"{location}: {key} must be a non-negative integer")
    if "enum" in schema and (
        not isinstance(schema["enum"], list) or not schema["enum"]
    ):
        fail(errors, f"{location}: enum must be a non-empty array")


def matches_type(value, expected):
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    return False


def validate_data(data, schema, root, location, errors):
    if "$ref" in schema:
        try:
            schema = resolve_pointer(root, schema["$ref"])
        except (KeyError, TypeError, ValueError) as error:
            fail(errors, f"{location}: cannot resolve $ref: {error}")
            return
    expected = schema.get("type")
    if expected and not matches_type(data, expected):
        fail(errors, f"{location}: expected {expected}")
        return
    if "enum" in schema and data not in schema["enum"]:
        fail(errors, f"{location}: value is not one of {schema['enum']}")
    if isinstance(data, dict):
        for key in schema.get("required", []):
            if key not in data:
                fail(errors, f"{location}: missing required property {key!r}")
        properties = schema.get("properties", {})
        for key, value in data.items():
            if key in properties:
                validate_data(value, properties[key], root, f"{location}.{key}", errors)
            elif schema.get("additionalProperties") is False:
                fail(errors, f"{location}: unexpected property {key!r}")
    if isinstance(data, list):
        if len(data) < schema.get("minItems", 0):
            fail(errors, f"{location}: needs at least {schema['minItems']} item(s)")
        if "items" in schema:
            for index, value in enumerate(data):
                validate_data(value, schema["items"], root, f"{location}[{index}]", errors)
    if isinstance(data, str) and len(data) < schema.get("minLength", 0):
        fail(errors, f"{location}: needs at least {schema['minLength']} character(s)")


def load_json(path, errors):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(errors, f"{path.relative_to(ROOT)}: invalid JSON: {error}")
        return None


def validate_documented_schemas(errors):
    path = ROOT / "references/schemas.md"
    text = path.read_text(encoding="utf-8")
    current_section = None
    current_kind = None
    found = {}
    for line_number, line in enumerate(text.splitlines(), start=1):
        if line.startswith("## "):
            current_section = line[3:].strip()
            current_kind = None
        elif line.startswith("### "):
            current_kind = line[4:].strip().lower()
        elif line.strip() == "```json":
            payload = []
            start = line_number
            for line in text.splitlines()[line_number:]:
                if line.strip() == "```":
                    break
                payload.append(line)
            try:
                parsed = json.loads("\n".join(payload))
            except json.JSONDecodeError as error:
                fail(errors, f"references/schemas.md:{start}: invalid JSON block: {error}")
                continue
            if current_section not in SCHEMA_SECTIONS:
                fail(errors, f"references/schemas.md:{start}: JSON block outside a schema section")
                continue
            record = found.setdefault(current_section, {})
            if current_kind in ("schema", "example"):
                if current_kind in record:
                    fail(errors, f"references/schemas.md:{start}: duplicate {current_kind}")
                record[current_kind] = parsed
    for section, label in SCHEMA_SECTIONS.items():
        record = found.get(section, {})
        schema = record.get("schema")
        example = record.get("example")
        if not isinstance(schema, dict) or not isinstance(example, dict):
            fail(errors, f"references/schemas.md: missing schema/example for {label}")
            continue
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            fail(errors, f"references/schemas.md: {label} must declare Draft 2020-12")
        if schema.get("type") != "object":
            fail(errors, f"references/schemas.md: {label} schema root must be an object")
        check_schema_definition(schema, schema, label, errors)
        validate_data(example, schema, schema, f"{label} example", errors)


def validate_fixture_json(errors):
    fixtures = {
        "examples/unit-test/scenario.json": "Unit scenarios",
        "examples/integration-mission/mission.json": "Integration missions",
        "examples/integration-mission/bootstrap-manifest.json": "Environment-bootstrap manifests",
    }
    doc = (ROOT / "references/schemas.md").read_text(encoding="utf-8")
    schema_by_section = {}
    current_section = None
    lines = doc.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("## "):
            current_section = line[3:].strip()
        if line.strip() == "### Schema" and current_section in SCHEMA_SECTIONS:
            start = next(
                (n for n in range(index + 1, len(lines)) if lines[n].strip() == "```json"),
                None,
            )
            if start is not None:
                end = next(
                    (n for n in range(start + 1, len(lines)) if lines[n].strip() == "```"),
                    None,
                )
                if end is not None:
                    schema_by_section[current_section] = json.loads("\n".join(lines[start + 1 : end]))
    for relative, section in fixtures.items():
        value = load_json(ROOT / relative, errors)
        schema = schema_by_section.get(section)
        if value is not None and schema is not None:
            validate_data(value, schema, schema, relative, errors)


def validate_frontmatter(errors):
    expected = {
        "skills/lnd-test-core/SKILL.md": "lnd-test-core",
        "skills/lnd-test-env-bootstrap/SKILL.md": "lnd-test-env-bootstrap",
    }
    for relative, expected_name in expected.items():
        path = ROOT / relative
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines or lines[0] != "---":
            fail(errors, f"{relative}: missing YAML frontmatter opener")
            continue
        try:
            closing = lines.index("---", 1)
        except ValueError:
            fail(errors, f"{relative}: missing YAML frontmatter closer")
            continue
        fields = {}
        for line in lines[1:closing]:
            match = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
            if not match:
                fail(errors, f"{relative}: malformed frontmatter line {line!r}")
                continue
            fields[match.group(1)] = match.group(2)
        if fields.get("name") != expected_name:
            fail(errors, f"{relative}: expected frontmatter name {expected_name!r}")
        if not fields.get("description"):
            fail(errors, f"{relative}: frontmatter description must not be empty")


def validate_links(errors):
    link_pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for destination in link_pattern.findall(text):
            destination = destination.strip().split()[0].strip("<>")
            parsed = urlparse(destination)
            if parsed.scheme or destination.startswith("#"):
                continue
            target = (path.parent / parsed.path).resolve()
            if not target.exists():
                fail(
                    errors,
                    f"{path.relative_to(ROOT)}: broken local link {destination!r}",
                )


def validate_core_neutrality(errors):
    paths = [
        ROOT / "README.md",
        *sorted((ROOT / "skills").rglob("*.md")),
        *sorted((ROOT / "references").rglob("*.md")),
        *sorted((ROOT / "assets/prompts").rglob("*.md")),
    ]
    for path in paths:
        text = path.read_text(encoding="utf-8")
        if ENGINE_LOCK_IN.search(text):
            fail(errors, f"{path.relative_to(ROOT)}: engine-specific lock-in term found")
    for path in sorted((ROOT / "assets/prompts").glob("*.md")):
        if path.name == "system.md":
            continue
        text = path.read_text(encoding="utf-8")
        placeholders = re.findall(r"\{\{([^{}]+)\}\}", text)
        if not placeholders:
            fail(errors, f"{path.relative_to(ROOT)}: expected neutral user-input placeholders")
        if re.search(r"\{\{|\}\}", re.sub(r"\{\{[^{}]+\}\}", "", text)):
            fail(errors, f"{path.relative_to(ROOT)}: malformed placeholder braces")


def main():
    errors = []
    validate_documented_schemas(errors)
    validate_fixture_json(errors)
    validate_frontmatter(errors)
    validate_links(errors)
    validate_core_neutrality(errors)
    if errors:
        print("\n".join(f"FAIL: {error}" for error in errors), file=sys.stderr)
        print(f"{len(errors)} validation error(s)", file=sys.stderr)
        return 1
    print("Repository validation passed: schemas/examples, frontmatter, links, prompts, and core neutrality.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
