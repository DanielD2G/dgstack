import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("COLUMNS", "80")

import gen_cli_docs  # noqa: E402


class CliDocsTests(unittest.TestCase):
    def test_docs_are_up_to_date(self):
        current = (ROOT / "docs" / "cli.md").read_text(encoding="utf-8")
        self.assertEqual(
            current,
            gen_cli_docs.render(),
            "docs/cli.md is stale: run python3 tools/gen_cli_docs.py",
        )


if __name__ == "__main__":
    unittest.main()
