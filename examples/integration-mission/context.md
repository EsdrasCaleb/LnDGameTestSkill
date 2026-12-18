# Mission fixture context

The supplied project excerpt for this example is represented by `game.py`:

- `PressurePlate.activate()` invokes `Bridge.open()`.
- `Bridge.open()` sets the bridge's `is_open` state to true.
- `Bridge.allows_traversal()` reports that state.

No other entities or runtime state are assumed. The integration test constructs the two participants locally and checks their observed connection through the public behavior shown in the fixture.
