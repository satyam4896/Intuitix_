import unittest
from review_schema import parse_object, score, writeup_result, screening_result

class SchemaTests(unittest.TestCase):
    def test_scores(self):
        self.assertEqual(score(75), 75)
        for value in (True, -1, 101, "85", float("nan")):
            with self.assertRaises(ValueError):
                score(value)

    def test_reject_non_json(self):
        for value in ("some text", "[1]", "prefix {}"):
            with self.assertRaises(ValueError):
                parse_object(value)

    def test_no_unverified_sources(self):
        result = screening_result({"plagiarism_score": 80, "summary": "Check citations", "sources": [{"uri": "invented"}]})
        self.assertEqual(result["sources"], [])
        self.assertEqual(result["confidence"], "Unverified")

    def test_no_fallback_writeup_scores(self):
        with self.assertRaises(ValueError):
            writeup_result({"scores": {"grammar": 80}, "overall_feedback": "Test"})
