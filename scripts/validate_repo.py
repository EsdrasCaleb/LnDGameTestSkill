#!/usr/bin/env python3
"""Check manifest/schema examples and core repository conventions."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_SECTIONS = ("Harness Manifest", "Test scenarios", "Evaluation")
SCHEMA_TYPES = {"object", "array", "string", "integer", "number", "boolean", "null"}
ENGINE_LOCK_IN = re.compile(r"\b(Unity|EditMode|PlayMode|MonoBehaviour|Prefab)\b", re.I)
PYTHON_RUNNER_LOCK_IN = re.compile(r"\b(Python|pytest|unittest)\b", re.I)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def resolve_pointer(root: dict, reference: str):
    if not reference.startswith("#/"):
        raise ValueError(f"unsupported schema reference {reference!r}")
    value = root
    for token in reference[2:].split("/"):
        value = value[token.replace("~1", "/").replace("~0", "~")]
    return value


def schema_types(value):
    if isinstance(value, str):
        return [value]
    return value if isinstance(value, list) else []


def validate_schema_shape(schema, root, location, errors):
    if not isinstance(schema, dict):
        fail(errors, f"{location}: schema node must be an object")
        return
    if "$ref" in schema:
        try:
            resolve_pointer(root, schema["$ref"])
        except (KeyError, TypeError, ValueError) as error:
            fail(errors, f"{location}: invalid $ref: {error}")
    if "type" in schema:
        types = schema_types(schema["type"])
        if not types or any(value not in SCHEMA_TYPES for value in types):
            fail(errors, f"{location}: invalid schema type {schema['type']!r}")
    if "required" in schema:
        required = schema["required"]
        if not isinstance(required, list) or not all(isinstance(item, str) for item in required):
            fail(errors, f"{location}: required must be an array of strings")
        elif set(required) - set(schema.get("properties", {})):
            fail(errors, f"{location}: required names missing from properties")
    for key in ("properties", "$defs"):
        if key in schema:
            children = schema[key]
            if not isinstance(children, dict):
                fail(errors, f"{location}: {key} must be an object")
            else:
                for name, child in children.items():
                    validate_schema_shape(child, root, f"{location}.{key}.{name}", errors)
    if "items" in schema:
        validate_schema_shape(schema["items"], root, f"{location}[]", errors)
    additional = schema.get("additionalProperties", True)
    if not isinstance(additional, bool):
        validate_schema_shape(additional, root, f"{location}.additionalProperties", errors)
    for key in ("minItems", "minLength"):
        if key in schema and (
            not isinstance(schema[key], int) or isinstance(schema[key], bool) or schema[key] < 0
        ):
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


def validate_instance(value, schema, root, location, errors):
    if "$ref" in schema:
        try:
            schema = resolve_pointer(root, schema["$ref"])
        except (KeyError, TypeError, ValueError) as error:
            fail(errors, f"{location}: invalid schema reference: {error}")
            return
    expected_types = schema_types(schema.get("type"))
    if expected_types and not any(matches_type(value, expected) for expected in expected_types):
        fail(errors, f"{location}: expected {' or '.join(expected_types)}")
        return
    if "enum" in schema and value not in schema["enum"]:
        fail(errors, f"{location}: value is not one of {schema['enum']}")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                fail(errors, f"{location}: missing required property {key!r}")
        properties = schema.get("properties", {})
        for key, child in value.items():
            if key in properties:
                validate_instance(child, properties[key], root, f"{location}.{key}", errors)
            elif schema.get("additionalProperties") is False:
                fail(errors, f"{location}: unexpected property {key!r}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            fail(errors, f"{location}: expected at least {schema['minItems']} item(s)")
        if "items" in schema:
            for index, child in enumerate(value):
                validate_instance(child, schema["items"], root, f"{location}[{index}]", errors)
    if isinstance(value, str) and len(value) < schema.get("minLength", 0):
        fail(errors, f"{location}: expected at least {schema['minLength']} character(s)")


def parse_schema_document(errors):
    path = ROOT / "references/schemas.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    sections = {}
    section = None
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            section = line[3:].strip()
            sections.setdefault(section, [])
        if section in SCHEMA_SECTIONS and line.strip() == "```json":
            start = index + 1
            end = start
            while end < len(lines) and lines[end].strip() != "```":
                end += 1
            if end == len(lines):
                fail(errors, f"references/schemas.md:{index + 1}: unclosed JSON fence")
                break
            try:
                sections[section].append(json.loads("\n".join(lines[start:end])))
            except json.JSONDecodeError as error:
                fail(errors, f"references/schemas.md:{start + 1}: invalid JSON: {error}")
            index = end
        index += 1

    schemas = {}
    for name in SCHEMA_SECTIONS:
        blocks = sections.get(name, [])
        schema = next((block for block in blocks if isinstance(block, dict) and "$schema" in block), None)
        if not isinstance(schema, dict):
            fail(errors, f"references/schemas.md: missing JSON Schema for {name}")
            continue
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            fail(errors, f"references/schemas.md: {name} must use Draft 2020-12")
        validate_schema_shape(schema, schema, name, errors)
        schemas[name] = schema
        examples = [block for block in blocks if block is not schema]
        if name != "Harness Manifest":
            if not examples:
                fail(errors, f"references/schemas.md: missing JSON example for {name}")
            for example_index, example in enumerate(examples, start=1):
                validate_instance(example, schema, schema, f"{name} example {example_index}", errors)
    return schemas


def load_json(path, errors):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(errors, f"{path.relative_to(ROOT)}: invalid JSON: {error}")
        return None


def line_range_is_valid(path, start, end, errors, label):
    if not path.is_file():
        fail(errors, f"{label}: referenced file does not exist: {path.relative_to(ROOT)}")
        return
    line_count = len(path.read_text(encoding="utf-8").splitlines())
    for label_name, number in (("start_line", start), ("end_line", end)):
        if number is not None and (
            not isinstance(number, int) or isinstance(number, bool) or number < 1 or number > line_count
        ):
            fail(errors, f"{label}: {label_name} {number!r} is outside {path.relative_to(ROOT)}")
    if start is not None and end is not None and start > end:
        fail(errors, f"{label}: start_line is after end_line")


def excerpt_is_grounded(path, start, end, excerpt, errors, label):
    if start is None or end is None or not path.is_file():
        return
    lines = path.read_text(encoding="utf-8").splitlines()
    if start < 1 or end > len(lines):
        return
    normalize = lambda text: re.sub(r"\s+", " ", text).strip()
    if normalize(excerpt) not in normalize("\n".join(lines[start - 1 : end])):
        fail(errors, f"{label}: excerpt does not match the referenced source lines")


def validate_manifest_sources(manifest, relative, errors):
    project_root = (ROOT / manifest["project"]["repository_root"]).resolve()
    if not project_root.is_dir():
        fail(errors, f"{relative}: project.repository_root is not a directory")
        return
    methods = manifest["method_inventory"]
    method_ids = [method["method_id"] for method in methods]
    if len(method_ids) != len(set(method_ids)):
        fail(errors, f"{relative}: method_id values must be unique")
    known_ids = set(method_ids)
    for method in methods:
        location = method["definition"]
        path = (project_root / location["path"]).resolve()
        line_range_is_valid(
            path, location["start_line"], location["end_line"], errors,
            f"{relative}:{method['method_id']} definition",
        )
        excerpt_is_grounded(
            path, location["start_line"], location["end_line"], location["excerpt"], errors,
            f"{relative}:{method['method_id']} definition",
        )
        for site in method["usage_sites"]:
            site_location = site["location"]
            site_path = (project_root / site_location["path"]).resolve()
            line_range_is_valid(
                site_path, site_location["start_line"], site_location["end_line"], errors,
                f"{relative}:{method['method_id']} usage site",
            )
            excerpt_is_grounded(
                site_path, site_location["start_line"], site_location["end_line"], site["excerpt"], errors,
                f"{relative}:{method['method_id']} usage site",
            )
            if site["relationship"] in ("caller", "callee") and site["method_id"] not in known_ids:
                fail(errors, f"{relative}: unresolved {site['relationship']} method {site['method_id']!r}")
        for dependency in method["dependencies"]:
            if dependency not in known_ids:
                fail(errors, f"{relative}: dependency {dependency!r} is absent from method_inventory")
    for example in manifest["existing_test_examples"]:
        path = (project_root / example["path"]).resolve()
        if not path.is_file():
            fail(errors, f"{relative}: existing test example not found: {example['path']}")


def validate_manifests(schema, errors):
    paths = sorted((ROOT / "examples").rglob("harness-manifest.json"))
    if not paths:
        fail(errors, "examples: no Harness Manifest examples found")
    for path in paths:
        relative = str(path.relative_to(ROOT))
        manifest = load_json(path, errors)
        if manifest is None:
            continue
        validate_instance(manifest, schema, schema, relative, errors)
        validate_manifest_sources(manifest, relative, errors)


def validate_correction_fixture(errors):
    base = ROOT / "examples/correction-cycle"
    case = load_json(base / "correction-case.json", errors)
    if case is None:
        return
    if case.get("flags", {}).get("max_corrections") != 1:
        fail(errors, "examples/correction-cycle: expected max_corrections=1")
    if case.get("runner_exit_code") != 1:
        fail(errors, "examples/correction-cycle: draft runner failure must be recorded")
    for key in ("draft_test", "expected_patch", "corrected_test", "harness_manifest", "runner_output"):
        if not (base / case.get(key, "")).is_file():
            fail(errors, f"examples/correction-cycle: missing {key} fixture")
    draft = (base / case["draft_test"]).read_text(encoding="utf-8")
    corrected = (base / case["corrected_test"]).read_text(encoding="utf-8")
    patch = (base / case["expected_patch"]).read_text(encoding="utf-8")
    if "resolveDamage(10, 3), 8" not in draft or "resolveDamage(10, 3), 7" not in corrected:
        fail(errors, "examples/correction-cycle: expected one assertion correction from 8 to 7")
    if "-  assert.equal(resolveDamage(10, 3), 8);" not in patch:
        fail(errors, "examples/correction-cycle: patch does not contain the failing assertion")
    if "+  assert.equal(resolveDamage(10, 3), 7);" not in patch:
        fail(errors, "examples/correction-cycle: patch does not contain the corrected assertion")
    output = re.sub(r"\s+", " ", (base / case["runner_output"]).read_text(encoding="utf-8")).strip()
    excerpt = re.sub(r"\s+", " ", case.get("error_excerpt", "")).strip()
    if not excerpt or excerpt not in output:
        fail(errors, "examples/correction-cycle: captured runner output does not match error_excerpt")


def validate_frontmatter(errors):
    expected = {
        "skills/lnd-test-core/SKILL.md": "lnd-test-core",
        "skills/lnd-test-env-bootstrap/SKILL.md": "lnd-test-env-bootstrap",
    }
    for relative, expected_name in expected.items():
        path = ROOT / relative
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines or lines[0] != "---":
            fail(errors, f"{relative}: missing frontmatter opener")
            continue
        try:
            end = lines.index("---", 1)
        except ValueError:
            fail(errors, f"{relative}: missing frontmatter closer")
            continue
        fields = {}
        for line in lines[1:end]:
            match = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
            if not match:
                fail(errors, f"{relative}: malformed frontmatter {line!r}")
                continue
            fields[match.group(1)] = match.group(2)
        if fields.get("name") != expected_name:
            fail(errors, f"{relative}: expected name {expected_name!r}")
        if not fields.get("description"):
            fail(errors, f"{relative}: description must not be empty")


def validate_links(errors):
    pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for destination in pattern.findall(path.read_text(encoding="utf-8")):
            destination = destination.strip().split()[0].strip("<>")
            parsed = urlparse(destination)
            if parsed.scheme or destination.startswith("#"):
                continue
            target = (path.parent / parsed.path).resolve()
            if not target.exists():
                fail(errors, f"{path.relative_to(ROOT)}: broken local link {destination!r}")


def validate_core_specs(errors):
    paths = [
        *sorted((ROOT / "skills").rglob("*.md")),
        *sorted((ROOT / "references").rglob("*.md")),
        *sorted((ROOT / "assets/prompts").rglob("*.md")),
    ]
    for path in paths:
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        if ENGINE_LOCK_IN.search(text):
            fail(errors, f"{relative}: engine-specific lock-in term found")
        if PYTHON_RUNNER_LOCK_IN.search(text):
            fail(errors, f"{relative}: Python-only runner assumption found in a core spec")
    for path in (ROOT / "assets/prompts").glob("*.md"):
        if path.name == "system.md":
            continue
        text = path.read_text(encoding="utf-8")
        if not re.search(r"\{\{[a-z][a-z0-9_]*\}\}", text):
            fail(errors, f"{path.relative_to(ROOT)}: expected neutral placeholders")
        if re.search(r"\{\{|\}\}", re.sub(r"\{\{[^{}]+\}\}", "", text)):
            fail(errors, f"{path.relative_to(ROOT)}: malformed placeholder braces")
    flags = (ROOT / "references/stage-flags.md").read_text(encoding="utf-8")
    for name in ("enable_intention", "enable_scenarios", "enhancement_loops", "max_corrections"):
        if f"`{name}`" not in flags:
            fail(errors, f"references/stage-flags.md: missing flag {name}")
    env_skill = (ROOT / "skills/lnd-test-env-bootstrap/SKILL.md").read_text(encoding="utf-8")
    core_skill = (ROOT / "skills/lnd-test-core/SKILL.md").read_text(encoding="utf-8")
    if "harness-manifest.json" not in env_skill or "harness-manifest.json" not in core_skill:
        fail(errors, "skills: bootstrap/core handoff must name harness-manifest.json")
    if "usage-context-user.md" not in core_skill:
        fail(errors, "lnd-test-core: missing usage-context-user.md expansion handoff")
    if not (ROOT / "assets/prompts/usage-context-user.md").is_file():
        fail(errors, "assets/prompts: usage-context-user.md is missing")
    readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
    if "not a target-stack runtime dependency" not in readme:
        fail(errors, "README.md: clarify validator is not a target runtime dependency")


def main():
    errors = []
    schemas = parse_schema_document(errors)
    validate_frontmatter(errors)
    validate_links(errors)
    validate_core_specs(errors)
    manifest_schema = schemas.get("Harness Manifest")
    if manifest_schema:
        validate_manifests(manifest_schema, errors)
    validate_correction_fixture(errors)
    if errors:
        print("\n".join(f"FAIL: {error}" for error in errors), file=sys.stderr)
        print(f"{len(errors)} validation error(s)", file=sys.stderr)
        return 1
    print("Repository validation passed: schemas, examples/manifests, paths, frontmatter, links, prompts, and core neutrality.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
