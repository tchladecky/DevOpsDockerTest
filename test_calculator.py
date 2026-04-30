import unittest
from calculator import scitani, odcitani, nasobeni, deleni

class TestCalculator(unittest.TestCase):

    def test_scitani(self):
        self.assertEqual(scitani(5, 3), 8)
        self.assertEqual(scitani(-1, 1), 0)
        self.assertEqual(scitani(0, 0), 0)

    def test_odcitani(self):
        self.assertEqual(odcitani(10, 4), 6)
        self.assertEqual(odcitani(0, 5), -5)

    def test_nasobeni(self):
        self.assertEqual(nasobeni(6, 7), 42)
        self.assertEqual(nasobeni(0, 100), 0)

    def test_deleni(self):
        self.assertEqual(deleni(15, 3), 5.0)
        self.assertRaises(ValueError, deleni, 10, 0)

if __name__ == "__main__":
    unittest.main()