# C# method-to-usage expansion

For `DamageService.ApplyDamage`, begin with its definition at `src/DamageFlow.cs:9-13`. Its manifest links only the relevant direct context: `ArmorCalculator.ReduceDamage` is a callee, `PlayerController.ReceiveHit` is a caller, and `DamageFlowTests.ReceiveHit_ReducesHealthByArmoredAmount` exercises the public call path. The unit test can therefore use the existing caller path and verify the resulting `Health` without expanding unrelated repository code.

The manifest records NUnit from the test source but leaves executable commands unknown because this fixture has no project or runner configuration. Do not invent a command.
