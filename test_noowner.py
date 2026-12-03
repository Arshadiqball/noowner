import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import noowner as gate


class GateTests(unittest.TestCase):
    def test_keeps(self):
        with tempfile.TemporaryDirectory() as folder:
            items = [
                {"kind": "decisions", "text": "renew in March", "timestamp": 1},
                {"kind": "owners", "text": "Ada", "timestamp": 2},
            ]
            self.assertTrue(gate.ship(folder, items)["saved"])
    def test_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            items = [{"kind": "decisions", "text": "renew in March", "timestamp": 1}]
            result = gate.ship(folder, items)
            self.assertFalse(result["saved"])
            self.assertFalse((Path(folder) / "kept.txt").exists())


if __name__ == "__main__":
    unittest.main()
