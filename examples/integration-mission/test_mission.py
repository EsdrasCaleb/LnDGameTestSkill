import unittest

from game import Bridge, PressurePlate


class PressurePlateMissionTests(unittest.TestCase):
    def test_activating_plate_opens_bridge_for_traversal(self):
        bridge = Bridge()
        plate = PressurePlate(bridge)

        self.assertFalse(bridge.allows_traversal())
        plate.activate()
        self.assertTrue(bridge.allows_traversal())


if __name__ == "__main__":
    unittest.main()
