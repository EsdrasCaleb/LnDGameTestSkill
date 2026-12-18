---
name: game-testing
description: Generate, review, refine, and fix unit tests and scene- or mission-level integration tests for games. Adapt to the repository's engine, runtime, language, test framework, and target platform instead of assuming a particular stack.
---

# Game testing

Help create reliable, useful automated tests for game code and gameplay flows.
First discover the project's actual tools and conventions; do not assume an
engine, runtime, programming language, test framework, editor, or platform.

## Start with the project

1. Inspect the relevant production code, existing tests, project manifests,
   test configuration, and applicable contributor instructions.
2. Identify the engine/runtime and version only when the repository makes
   them evident. Find the established test framework, test locations, fixture
   conventions, asset-loading approach, and commands for running relevant
   tests. Prefer existing project documentation and scripts over guessed
   commands.
3. Determine whether the request concerns a unit, scene integration, mission
   integration, or a mix. Keep each test at the narrowest level that proves the
   requested behavior.
4. If essential details or runnable tooling are absent, state the uncertainty
   and ask for the missing information rather than inventing engine APIs or
   claiming tests passed.

## Generate or refine unit tests

- Derive cases from observable behavior, boundaries, invariants, and reported
  defects. Include representative success, failure, and edge cases that are
  relevant to the code under test.
- Keep each test focused and name it for the behavior and condition it
  verifies. Assert externally meaningful results, state changes, or emitted
  events, not incidental implementation details.
- Isolate the unit from unrelated systems using the project's established
  seams and test doubles. Do not mock the behavior the test is meant to verify.
- Set up only required state and dependencies. Reset or release mutable state,
  resources, subscriptions, timers, and other owned resources using the
  framework's lifecycle conventions.
- Make randomness, time, input, and other nondeterministic dependencies
  controllable where practical. Avoid order dependence and shared mutable
  fixtures unless the existing framework requires them.

## Generate or refine scene and mission integration tests

- Exercise meaningful gameplay behavior through the actual integration
  boundary: load or instantiate the relevant scene/mission, provide the
  necessary inputs, and observe player-visible or system-level outcomes.
- Cover relevant lifecycle and state transitions, such as initialization,
  entry, progression, completion, failure, and exit. Choose only the
  transitions required by the requested behavior.
- Use real components and resources when their interaction is under test.
  Replace only unrelated external dependencies, and make any test-specific
  configuration explicit.
- Synchronize with the engine/runtime's lifecycle, event, or async facilities.
  Prefer condition-based waits with a meaningful timeout to arbitrary sleeps;
  do not rely on frame counts or timing assumptions unless the behavior
  specifically depends on them.
- Control or observe physics, animation, input, audio, networking, and other
  time-dependent systems using supported test facilities. Avoid asserting
  exact timing or visual details when a stable gameplay outcome is sufficient.
- Clean up loaded scenes, spawned entities, temporary assets, and global state
  so tests can run repeatedly and in any order.

## Review and fix tests

When reviewing existing tests, check that they:

- fail for the defect or behavior they claim to cover and pass for the correct
  behavior;
- exercise the intended unit or integration boundary, with assertions that
  would detect a meaningful regression;
- avoid accidental dependence on test order, machine-specific paths, display
  hardware, wall-clock timing, network access, or unavailable platform
  features;
- synchronize and clean up correctly, and produce useful failure diagnostics.

When a test fails, reproduce it with the narrowest established test command,
inspect the failure and relevant implementation, and distinguish a product bug
from a test setup, environment, or flakiness issue. Make the smallest change
that addresses the cause. Do not weaken assertions, skip coverage, or alter
production behavior merely to make a test pass. Change production code only
when the requested fix requires it.

## Validate and report

1. Run the narrowest relevant test command discovered in the project. Run
   broader tests only when appropriate and practical.
2. Report the exact commands run and their outcomes. Clearly distinguish tests
   that passed, failed, were not run, or could not run because tooling or
   runtime requirements were unavailable.
3. Summarize the behaviors covered, important limitations, and any remaining
   risks. Never claim execution, engine compatibility, or platform coverage
   that was not verified.
