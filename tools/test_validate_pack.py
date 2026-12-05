import unittest
from pathlib import Path

from tools.validate_pack import Validator


def make_final_exam(count: int = 100) -> dict:
    return {
        "id": "sample_program_test_en",
        "title": "Sample final exam",
        "questions": [
            {
                "id": f"sample_q{number}",
                "topicId": "sample_topic_en",
                "type": "multiple_choice",
                "prompt": f"Question {number}?",
                "options": ["Choice A", "Choice B", "Choice C"],
                "answer": "Choice A",
                "explanation": "Choice A is correct for this example.",
            }
            for number in range(count)
        ],
    }


class FinalExamValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.validator = Validator(Path.cwd())

    def test_accepts_exactly_100_questions_with_valid_topic_references(self) -> None:
        self.validator.validate_test(
            "courses/sample/en/tests/sample_program_test_en.json",
            make_final_exam(),
            None,
            is_final_test=True,
            valid_topic_ids={"sample_topic_en"},
        )

        self.assertEqual(self.validator.errors, [])

    def test_rejects_wrong_count_duplicate_ids_prompts_and_unknown_topics(self) -> None:
        exam = make_final_exam(99)
        exam["questions"][1]["id"] = exam["questions"][0]["id"]
        exam["questions"][1]["prompt"] = exam["questions"][0]["prompt"]
        exam["questions"][1]["topicId"] = "missing_topic_en"

        self.validator.validate_test(
            "courses/sample/en/tests/sample_program_test_en.json",
            exam,
            None,
            is_final_test=True,
            valid_topic_ids={"sample_topic_en"},
        )

        self.assertTrue(any("exactly 100 questions" in error for error in self.validator.errors))
        self.assertTrue(any("duplicate final-exam question id" in error for error in self.validator.errors))
        self.assertTrue(any("duplicate final-exam prompt" in error for error in self.validator.errors))
        self.assertTrue(any("does not reference a course topic" in error for error in self.validator.errors))

    def test_rejects_case_insensitive_duplicate_options(self) -> None:
        exam = make_final_exam()
        exam["questions"][0]["options"] = ["Choice A", "choice a", "Choice C"]

        self.validator.validate_test(
            "courses/sample/en/tests/sample_program_test_en.json",
            exam,
            None,
            is_final_test=True,
            valid_topic_ids={"sample_topic_en"},
        )

        self.assertTrue(
            any("case-insensitive duplicates" in error for error in self.validator.errors)
        )


if __name__ == "__main__":
    unittest.main()
