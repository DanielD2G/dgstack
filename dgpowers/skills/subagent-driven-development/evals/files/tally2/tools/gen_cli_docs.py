"""Regenerate docs/cli.md from the argparse parser.

Slow on purpose: the real project renders every command through the
packaged binary, which takes about ten seconds. Run it only when the
parser in tally/cli.py changes. tests/test_cli_docs.py fails when
docs/cli.md is stale.
"""
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("COLUMNS", "80")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tally.cli import build_parser  # noqa: E402


def render() -> str:
    parser = build_parser()
    parts = ["# tally command line", "", "```", parser.format_help().rstrip(), "```", ""]
    for action in parser._subparsers._group_actions:
        for name, sub in action.choices.items():
            parts += [f"## {name}", "", "```", sub.format_help().rstrip(), "```", ""]
    return "\n".join(parts)


if __name__ == "__main__":
    os.environ.setdefault("COLUMNS", "80")
    time.sleep(10)  # stands in for the slow packaged-binary render
    (ROOT / "docs" / "cli.md").write_text(render(), encoding="utf-8")
    print("wrote docs/cli.md")
