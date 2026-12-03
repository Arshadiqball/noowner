import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import meetingfossil

class MeetingFossilTests(unittest.TestCase):
    def test_sorts_three_lists(self):
        notes = meetingfossil.compile_notes([
            {"kind": "decisions", "text": "Ship Friday", "timestamp": 12.5},
            {"kind": "owners", "text": "Ada", "timestamp": 13},
            {"kind": "open_questions", "text": "Which flag", "timestamp": 40},
        ])
        self.assertEqual(notes["decisions"][0]["timestamp"], 12.5)
        self.assertEqual(notes["owners"][0]["text"], "Ada")
        self.assertEqual(notes["open_questions"][0]["text"], "Which flag")

    def test_unknown_kind_rejected(self):
        with self.assertRaises(ValueError):
            meetingfossil.compile_notes([{"kind": "joke", "text": "x", "timestamp": 1}])

    def test_negative_timestamp_rejected(self):
        with self.assertRaises(ValueError):
            meetingfossil.compile_notes([{"kind": "decisions", "text": "x", "timestamp": -1}])

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            meetingfossil.compile_notes([])

if __name__ == "__main__":
    unittest.main()
