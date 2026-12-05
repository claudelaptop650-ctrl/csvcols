import unittest

from csvcols import cli, guess_type, profile


class TestCsvcols(unittest.TestCase):
    def test_guess_types(self):
        self.assertEqual(guess_type(["1", "-2", "30"]), "int")
        self.assertEqual(guess_type(["1.5", "2"]), "float")
        self.assertEqual(guess_type(["2026-01-02", "2025-12-31"]), "date")
        self.assertEqual(guess_type(["a", "1"]), "text")
        self.assertEqual(guess_type([]), "empty")

    def test_profile_counts(self):
        rows = [["id", "name"], ["1", "Ann"], ["2", ""], ["2", "Bo"]]
        cols = profile(rows)
        self.assertEqual(cols[0]["type"], "int")
        self.assertEqual(cols[0]["unique"], 2)
        self.assertEqual(cols[1]["blank"], 1)
        self.assertEqual(cols[1]["shortest"], "Bo")
        self.assertEqual(cols[1]["longest"], "Ann")

    def test_short_rows_and_unnamed_columns(self):
        rows = [["a", ""], ["1"], ["2", "x"]]
        cols = profile(rows)
        self.assertEqual(cols[1]["name"], "column_2")
        self.assertEqual(cols[1]["blank"], 1)

    def test_empty_file(self):
        self.assertEqual(profile([]), [])

    def test_cli_missing_file(self):
        self.assertEqual(cli(["does_not_exist.csv"]), 1)

    def test_cli_json_output(self):
        import contextlib
        import io
        import json
        import os
        import tempfile

        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("id,name\n1,Ann\n2,\n")
            path = f.name
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(cli([path, "--json"]), 0)
            data = json.loads(buf.getvalue())
            self.assertEqual(data[0]["name"], "id")
            self.assertEqual(data[0]["type"], "int")
            self.assertEqual(data[1]["blank"], 1)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
