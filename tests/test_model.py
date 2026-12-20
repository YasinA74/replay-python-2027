import unittest
import numpy as np
from model_utils import get_splits, make_model, predict_digit

class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = get_splits()
        cls.model = make_model().fit(cls.s["X_train"], cls.s["y_train"])

    def test_sizes(self):
        self.assertEqual(sum(len(self.s[k]) for k in ("y_train", "y_val", "y_test")), 1797)

    def test_prediction(self):
        label, distribution = predict_digit(self.model, self.s["X_val"][0])
        self.assertIn(label, range(10))
        self.assertAlmostEqual(sum(distribution.values()), 1.0)

    def test_shape_and_range(self):
        for array in [np.zeros(63), np.full(64, -1), np.full(64, 17), np.full(64, np.nan)]:
            with self.assertRaises(ValueError):
                predict_digit(self.model, array)

    def test_validation_baseline(self):
        self.assertGreater(self.model.score(self.s["X_val"], self.s["y_val"]), 0.80)

if __name__ == "__main__":
    unittest.main()
