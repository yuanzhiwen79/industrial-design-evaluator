import unittest
from score import score, WEIGHTS


class ScoreTest(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(sum(WEIGHTS), 100)
        self.assertEqual(score("10 0 0 0 0 0".split()), "2.0 / 10")
        self.assertEqual(score("0 0 0 0 0 10".split()), "1.5 / 10")

    def test_readme_rounding(self):
        self.assertEqual(score("8 9 7 8 9 7".split()), "8.1 / 10")

    def test_boundaries(self):
        for value in ["0", "6.5", "10"]:
            self.assertEqual(score([value] * 6), f"{float(value):.1f} / 10")

    def test_missing(self):
        self.assertEqual(score("8 - 7 8 9 -".split()), "暂不计总分，待验证项目为功能、生产工艺")

    def test_bad_values(self):
        for bad in ["11", "-1", "NaN", "abc", "10.1", "1e2"]:
            with self.assertRaises(ValueError):
                score(["-", bad, "1", "1", "1", "1"])

    def test_length(self):
        with self.assertRaises(ValueError):
            score(["1"] * 5)


if __name__ == "__main__":
    unittest.main()
