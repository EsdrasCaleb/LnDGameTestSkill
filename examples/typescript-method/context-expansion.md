# TypeScript method-to-usage expansion

For `PotionAction.apply`, begin with the method definition in `src/potion-action.ts:9-13`. Its direct callee, `consumeItem`, delegates to `isAvailable` and mutates the inventory; the test reference demonstrates the observable action and inventory result. Expand along those links only if needed to establish item-consumption behavior or setup. Do not search unrelated modules by default.

The manifest records Vitest from the test import but leaves executable commands unknown because no package manifest or runner configuration is present. Do not infer a command from the import alone.
