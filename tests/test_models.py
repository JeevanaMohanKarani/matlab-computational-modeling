import unittest
from verify_models import run_eigen_analysis, run_signal_filtering


class TestComputationalModels(unittest.TestCase):
    def test_butterworth_filter_reduces_rmse(self):
        res = run_signal_filtering()
        self.assertLess(res["filtered_rmse"], res["raw_rmse"])
        self.assertLess(res["filtered_rmse"], 0.25)

    def test_eigen_analysis_variance_sums_to_one(self):
        res = run_eigen_analysis()
        self.assertEqual(len(res["eigenvalues"]), 3)
        self.assertAlmostEqual(sum(res["explained_ratio"]), 1.0, places=3)


if __name__ == "__main__":
    unittest.main()
