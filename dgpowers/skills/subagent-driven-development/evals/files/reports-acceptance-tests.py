import contextlib, io, json, os, tempfile, unittest
from tally.cli import main

ROWS = [("2026-11-05", 1250, "Coffee beans"), ("2026-11-01", 300, "Tea"),
        ("2026-12-02", 9900, "COFFEE machine"), ("2026-11-05", 300, "Milk"),
        ("2026-10-31", 1250, "Book")]

def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stderr(err):
        try:
            code = main(argv, out=out)
        except SystemExit as e:
            code = e.code
    return code, out.getvalue(), err.getvalue()

class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory(); self.f = os.path.join(self.d.name, "e.json")
        with open(self.f, "w") as fh:
            json.dump([{"date": d, "amount_cents": a, "description": s} for d, a, s in ROWS], fh)
        self.empty = os.path.join(self.d.name, "none.json")
    def tearDown(self): self.d.cleanup()

class Total(Base):
    def test_all(self): self.assertEqual(run(["--file", self.f, "total"]), (0, "total 130.00\n", ""))
    def test_month(self): self.assertEqual(run(["--file", self.f, "total", "--month", "2026-11"])[:2], (0, "total 2026-11 18.50\n"))
    def test_empty(self): self.assertEqual(run(["--file", self.empty, "total"])[:2], (0, "total 0.00\n"))
    def test_month_none(self): self.assertEqual(run(["--file", self.f, "total", "--month", "2025-01"])[:2], (0, "total 2025-01 0.00\n"))
    def test_bad_month(self):
        for bad in ["2026-13", "2026-00", "2026-1", "nov", "2026-11-01"]:
            code, out, err = run(["--file", self.f, "total", "--month", bad])
            self.assertEqual(code, 2, bad); self.assertIn(f"error: not a month: '{bad}'", err); self.assertEqual(out, "")

class Search(Base):
    def test_case_insensitive(self):
        code, out, _ = run(["--file", self.f, "search", "coffee"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "2026-11-05     12.50  Coffee beans\n2026-12-02     99.00  COFFEE machine\n2 found\n")
    def test_none(self): self.assertEqual(run(["--file", self.f, "search", "zzz"])[:2], (0, "0 found\n"))
    def test_one(self): self.assertTrue(run(["--file", self.f, "search", "Tea"])[1].endswith("1 found\n"))
    def test_empty_text(self):
        for bad in ["", "   "]:
            code, out, err = run(["--file", self.f, "search", bad])
            self.assertEqual(code, 2); self.assertIn("error: empty search", err); self.assertEqual(out, "")

class Sort(Base):
    def descs(self, argv): return [l.split("  ")[-1] for l in run(argv)[1].splitlines()]
    def test_plain_unchanged(self): self.assertEqual(self.descs(["--file", self.f, "list"]), [r[2] for r in ROWS])
    def test_date(self): self.assertEqual(self.descs(["--file", self.f, "list", "--sort", "date"]), ["Book", "Tea", "Coffee beans", "Milk", "COFFEE machine"])
    def test_amount(self): self.assertEqual(self.descs(["--file", self.f, "list", "--sort", "amount"]), ["COFFEE machine", "Coffee beans", "Book", "Tea", "Milk"])
    def test_bad(self): self.assertEqual(run(["--file", self.f, "list", "--sort", "name"])[0], 2)

class Docs(unittest.TestCase):
    def test_readme(self):
        t = open("README.md").read()
        for s in ["tally total --month 2026-11", "tally search coffee", "tally list --sort amount"]: self.assertIn(s, t)

if __name__ == "__main__": unittest.main()
