import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from fisa_dosar.cli import main


class CliBadInputTest(unittest.TestCase):
    def test_bad_input_exits_2(self):
        cases = ["{", json.dumps({"present": []})]
        for raw in cases:
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "bad.json"
                path.write_text(raw, encoding="utf-8")
                out = io.StringIO()
                err = io.StringIO()
                with redirect_stdout(out), redirect_stderr(err):
                    code = main([str(path)])
            self.assertEqual(code, 2)
            self.assertEqual(out.getvalue(), "")
            payload = json.loads(err.getvalue())
            self.assertIsInstance(payload.get("error"), str)
            self.assertTrue(payload["error"])
            self.assertNotIn("Traceback", err.getvalue())


if __name__ == "__main__":
    unittest.main()
