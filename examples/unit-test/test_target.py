import unittest

from target import resolve_damage


class ResolveDamageTests(unittest.TestCase):
    def test_armor_reduces_damage(self):
        self.assertEqual(resolve_damage(10, 3), 7)

    def test_damage_is_clamped_at_zero(self):
        self.assertEqual(resolve_damage(3, 10), 0)


if __name__ == "__main__":
    unittest.main()
