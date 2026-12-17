import unittest
from matscreen.screener import screen_materials


class TestMatScreen(unittest.TestCase):
    def test_screen_materials(self):
        cands = [
            {"name": "Recycled-Al-6061", "strength_mpa": 310.0, "co2_per_kg": 1.8},
            {"name": "Virgin-Steel", "strength_mpa": 400.0, "co2_per_kg": 3.2},
        ]
        self.assertEqual(screen_materials(cands, 250.0, 2.0), ["Recycled-Al-6061"])


if __name__ == "__main__":
    unittest.main()
