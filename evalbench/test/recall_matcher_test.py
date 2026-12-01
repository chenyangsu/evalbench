import unittest
from scorers.recallmatcher import RecallMatcher


def _compare(matcher, golden, generated):
    return matcher.compare(None, None, None, golden, None, None, None, generated, None, None)


class TestRecallMatcher(unittest.TestCase):

    def test_exact_match(self):
        score, _ = _compare(RecallMatcher({}), [{"a": 1}, {"a": 2}], [{"a": 1}, {"a": 2}])
        self.assertEqual(score, 100)

    def test_ignores_order_with_duplicate_rows(self):
        golden = [{"a": 1}, {"a": 1}, {"a": 2}]
        generated = [{"a": 2}, {"a": 1}, {"a": 1}]
        for score_type in ("recall", "precision"):
            score, _ = _compare(RecallMatcher({"score_type": score_type}), golden, generated)
            self.assertEqual(score, 100, score_type)

    def test_ignores_extra_duplicate_rows(self):
        golden = [{"a": 1}, {"a": 2}]
        generated = [{"a": 1}, {"a": 1}, {"a": 2}]
        for score_type in ("recall", "precision"):
            score, _ = _compare(RecallMatcher({"score_type": score_type}), golden, generated)
            self.assertEqual(score, 100, score_type)
            score, _ = _compare(RecallMatcher({"score_type": score_type}), generated, golden)
            self.assertEqual(score, 100, score_type)

    def test_partial_overlap(self):
        golden = [{"a": 1}, {"a": 2}]
        generated = [{"a": 1}, {"a": 3}]
        for score_type in ("recall", "precision"):
            score, _ = _compare(RecallMatcher({"score_type": score_type}), golden, generated)
            self.assertEqual(score, 50, score_type)

    def test_ignores_none_rows(self):
        score, _ = _compare(RecallMatcher({}), [{"a": 1}, None], [{"a": 1}])
        self.assertEqual(score, 100)

    def test_empty_generated(self):
        score, _ = _compare(RecallMatcher({}), [{"a": 1}], [])
        self.assertEqual(score, 0)


if __name__ == "__main__":
    unittest.main()
