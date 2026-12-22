import importlib.util
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location(
    "entry_main", os.path.join(HERE, "main.py")
)
entry_main = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(entry_main)


class EntryTest(unittest.TestCase):
    def test_line_passes_gate(self):
        text = entry_main.validate(entry_main.LINE)
        self.assertTrue(1 <= len(text) <= 200)
        self.assertTrue(text.strip())

    def test_line_is_single_line_grandpa_text(self):
        self.assertNotIn("\n", entry_main.LINE)
        self.assertIn("Grandpa", entry_main.LINE)

    def test_write_entry_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "nested", "entry.txt")
            written = entry_main.write_entry(path)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), written + "\n")

    def test_validate_rejects_bad_text(self):
        for bad in ("", "   ", "x" * 201, "one\ntwo"):
            with self.assertRaises(ValueError):
                entry_main.validate(bad)


if __name__ == "__main__":
    unittest.main()
