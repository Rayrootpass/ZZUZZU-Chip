import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'simulation'))
from power_budget import path_power_uw

class TestPowerBudget(unittest.TestCase):
    def test_million(self):
        self.assertAlmostEqual(path_power_uw(1.0, 1_000_000, 10, 0.2), 0.63095734448, places=8)
    def test_split_scaling(self):
        self.assertAlmostEqual(path_power_uw(1, 16, 0, 0), 2*path_power_uw(1, 32, 0, 0))
    def test_zero_loss(self):
        self.assertEqual(path_power_uw(1, 1, 0, 0), 1_000_000)
    def test_negative_rejected(self):
        with self.assertRaises(ValueError): path_power_uw(1, -1, 10, .2)
    def test_zero_power(self):
        self.assertEqual(path_power_uw(0, 100, 10, .2), 0)

if __name__=='__main__': unittest.main()
