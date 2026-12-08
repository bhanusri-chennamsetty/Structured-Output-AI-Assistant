import unittest
from main import route_message, parse_and_validate, validate_response

CASES = [
    ("When is the final mathematics exam?", "academic"),
    ("Can you explain the assignment submission deadline?", "academic"),
    ("I want to know my attendance percentage for this course.", "academic"),
    ("Where can I find the updated course syllabus?", "academic"),
    ("How do I apply for a bonafide certificate?", "administrative"),
    ("I need to correct my address in the college records.", "administrative"),
    ("When is the last date to pay my semester fees?", "administrative"),
    ("I lost my college ID card. How can I get a replacement?", "administrative"),
    ("The student portal gives an error and I cannot sign in.", "technical"),
    ("The classroom printer is not working.", "technical"),
    ("How do I connect my laptop to campus Wi-Fi?", "technical"),
    ("The student portal software crashes whenever I open it.", "technical"),
    ("The microscope in the biology laboratory is not working.", "laboratory"),
    ("I need to book the chemistry lab for a practical experiment.", "laboratory"),
    ("There is a chemical spill in the laboratory; please send help.", "laboratory"),
    ("The electronics lab equipment is unavailable for our experiment.", "laboratory"),
]

class AssistantTests(unittest.TestCase):
    def test_sixteen_category_examples(self):
        for message, expected in CASES:
            with self.subTest(message=message):
                result = route_message(message)
                self.assertEqual(result.get("category"), expected)
                self.assertIn(result.get("priority"), {"low", "medium", "high"})
                self.assertTrue(result.get("summary"))

    def test_empty_and_unclassifiable_messages(self):
        for message in ("", "   ", "Please help me with something unrelated."):
            with self.subTest(message=message):
                self.assertIn("error", route_message(message))

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            validate_response({"category":"finance","priority":"low","summary":"test"})

    def test_empty_summary(self):
        with self.assertRaises(ValueError):
            validate_response({"category":"academic","priority":"low","summary":" "})

    def test_malformed_json(self):
        with self.assertRaises(ValueError):
            parse_and_validate('{"category":"academic"')

    def test_non_object_json(self):
        with self.assertRaises(ValueError):
            parse_and_validate('["academic"]')

if __name__ == "__main__":
    unittest.main(verbosity=2)
