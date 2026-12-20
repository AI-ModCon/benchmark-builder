"""Regression tests for expected_calibration_error."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from metrics import expected_calibration_error


class ExpectedCalibrationErrorTests(unittest.TestCase):
    def test_empty_arrays_are_rejected(self):
        with self.assertRaises(ValueError):
            expected_calibration_error([], [])

    def test_mismatched_lengths_are_rejected(self):
        with self.assertRaises(ValueError):
            expected_calibration_error([0, 1], [0.2])

    def test_same_size_different_shapes_are_rejected(self):
        with self.assertRaises(ValueError):
            expected_calibration_error(
                np.array([0.0, 1.0]),
                np.array([[0.2], [0.8]]),
            )

    def test_probability_one_is_counted(self):
        result = expected_calibration_error([0, 1], [1.0, 1.0])
        self.assertAlmostEqual(result["ece"], 0.5)
        self.assertAlmostEqual(result["mce"], 0.5)

    def test_ordinary_case_is_unchanged(self):
        result = expected_calibration_error([1], [0.9])
        self.assertAlmostEqual(result["ece"], 0.1)
        self.assertAlmostEqual(result["mce"], 0.1)


if __name__ == "__main__":
    unittest.main()
