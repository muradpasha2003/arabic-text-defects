"""The log's counts are written in English and in Arabic, and both are checked.

Only the English sentence was compared with the entries, so the Arabic one could fall behind
and CI stayed green: it said 19 defects where the log had 20. The Arabic sentence was also
located by its closing words, so when those words were rewritten the rewrite stopped matching
and `check.py --write` silently did nothing.

Run: python3 -m unittest discover -s tests -v
"""

import importlib.util
import io
import os
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(path):
    spec = importlib.util.spec_from_file_location("check", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Counts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.repo = os.path.join(self.tmp, "repo")
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns(".git", "tests", "__pycache__"))
        self.page = os.path.join(self.repo, "index.html")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_check(self, path, argv):
        mod = load(path)
        mod.ROOT = self.repo
        out = io.StringIO()
        old = sys.argv
        sys.argv = ["check.py"] + argv
        try:
            with redirect_stdout(out):
                code = mod.main()
        finally:
            sys.argv = old
        return code, out.getvalue()

    def current_arabic(self):
        """The Arabic count sentence as the log currently writes it.

        Read from the page instead of hardcoding it: a hardcoded sentence makes every new entry
        turn CI red for a reason that has nothing to do with the entry.
        """
        with open(self.page, encoding="utf-8") as f:
            s = f.read()
        match = re.search(r"\d+ عيب\. \d+ منهم", s)
        self.assertIsNotNone(match, "the Arabic count sentence is missing from index.html")
        return match.group(0)

    def stale(self):
        current = self.current_arabic()
        total = int(current.split(" ")[0])
        with open(self.page, encoding="utf-8") as f:
            s = f.read()
        s = s.replace(current, current.replace(str(total), str(total - 1), 1), 1)
        with open(self.page, "w", encoding="utf-8") as f:
            f.write(s)
        return current

    def test_a_correct_log_passes(self):
        code, out = self.run_check(os.path.join(ROOT, "check.py"), [])
        self.assertEqual(code, 0, out)

    def test_a_stale_arabic_count_fails(self):
        self.stale()
        code, out = self.run_check(os.path.join(ROOT, "check.py"), [])
        self.assertEqual(code, 1)
        self.assertIn("Arabic count sentence does not match", out)

    def test_write_repairs_it_and_the_next_run_is_clean(self):
        self.stale()
        self.run_check(os.path.join(ROOT, "check.py"), ["--write"])
        code, out = self.run_check(os.path.join(ROOT, "check.py"), [])
        self.assertEqual(code, 0, out)
        with open(self.page, encoding="utf-8") as f:
            self.assertIn(self.current_arabic(), f.read())


if __name__ == "__main__":
    unittest.main()
