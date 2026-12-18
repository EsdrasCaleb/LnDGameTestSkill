# Harness Manifest Contract

The **Harness Manifest** is the single canonical handoff from `lnd-test-env-bootstrap` to `lnd-test-core`. Its serialized format is JSON, using the Draft 2020-12 schema in [`schemas.md`](schemas.md). Do not produce parallel YAML variants.

## What it records

- `project`: repository root, observed stack, and engine/runtime when established; use `"unknown"` rather than guessing.
- `search_universe`: included source/test paths, exclusions, and how discovery was performed.
- `method_inventory`: every method found in the declared scope, with a stable `method_id`, signature, definition path/lines/excerpt, call/usage sites, and in-scope dependencies.
- `execution_parameters`: observed runner, commands, working directory, parameters, and conventions. Use `"unknown"` or JSON `null` if inspection cannot establish a value. Never fabricate a command.
- `existing_test_examples`: paths and observed framework/convention notes useful to generation.
- `gaps` and `limitations`: unresolved prerequisites, incomplete search, unavailable symbol/call graph support, and any reason the inventory is not exhaustive.
- `provisioning`: discovery mode and status, with separate `proposed`, `created`, and `reused` artifact lists plus blockers. A dry run never records proposed work as created.
- `cleanup`: setup, teardown, and cleanup notes for test harness resources, including whether cleanup is required.

## Method and usage-site semantics

`method_inventory` is exhaustive for the manifest's stated search universe, not necessarily for the entire repository. Unless the caller explicitly filters targets, core processes every inventory entry.

Each method's `usage_sites` describes direct relationships from that method's perspective:

- `caller`: a method that invokes this method.
- `callee`: a method invoked by this method.
- `test_reference`: a test/example that invokes or exercises this method.
- `other`: a relevant direct use that does not fit the above.

Every usage site records `method_id`, file path, line range, and a short evidence excerpt. Use `unknown` identifiers and null line values when identity/location is not established; explain the limitation in the manifest. Do not copy entire classes or method inventories into prompts when a concise excerpt and relationship is sufficient.

## Handoff workflow

Core begins with the selected method and reduced class/module context. It consults usage-site summaries and expands to caller/callee/dependency excerpts only when required to understand behavior, setup, or expected effects. A manifest is a navigational index, not permission to assume missing code or runtime state.

For `dry_run`, report discovered/reused resources and proposed setup without claiming writes. For authorized `apply`, record only artifacts actually created/reused and provide idempotent teardown/cleanup notes. See the bootstrap skill for authorization and write boundaries.
