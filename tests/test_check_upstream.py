import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import check_upstream as cu


class ReadingTheEntry(unittest.TestCase):
    def test_kind_of_reads_the_same_words_check_py_reads(self):
        self.assertEqual(cu.kind_of("fixed, merged 22 Dec 2026 via PR 18, merge commit 4b26337"), "merged")
        self.assertEqual(cu.kind_of("open 21 Dec 2026"), "open")
        self.assertEqual(cu.kind_of("closed as a duplicate on 15 Dec 2026"), "duplicate")
        self.assertEqual(cu.kind_of("closed on 15 Dec 2026, not planned"), "ruled")
        self.assertEqual(cu.kind_of("withdrawn 16 Dec 2026"), "withdrawn")
        self.assertEqual(cu.kind_of("reproduced, not filed"), "not_filed")

    def test_state_names_the_report_it_is_about(self):
        self.assertEqual({int(n) for n in cu.NAMED.findall("fixed, merged 22 Dec 2026 via PR 18")}, {18})
        self.assertEqual({int(n) for n in cu.NAMED.findall("merged 16 Dec 2026, as pull request 251")}, {251})
        self.assertEqual({int(n) for n in cu.NAMED.findall("open 21 Dec 2026: reported as issue 17")}, {17})
        # a merge commit is not a report
        self.assertEqual(cu.NAMED.findall("merged 21 Dec 2026 via PR 32, merge commit 19961ca1"), ["32"])

    def test_links_ignore_our_own_repo_and_keep_order(self):
        body = ("[a](https://github.com/FekyBaz/Tathabbut/pull/38) "
                "[b](https://github.com/muradpasha2003/arabic-text-defects/blob/main/x.md) "
                "[c](https://github.com/soimy/arabic-persian-reshaper/issues/17) "
                "[a again](https://github.com/FekyBaz/Tathabbut/pull/38)")
        self.assertEqual(
            cu.upstream_refs(body),
            [("FekyBaz", "Tathabbut", "pull", 38), ("soimy", "arabic-persian-reshaper", "issue", 17)],
        )


class ComparingWithUpstream(unittest.TestCase):
    def setUp(self):
        self.fetched = []
        self.statuses = {}
        self._real_fetch = cu.fetch
        self._real_listdir = cu.entry_files

        def fake_fetch(ref, token, cache):
            self.fetched.append(ref)
            return {"status": self.statuses[ref], "when": "2026-12-22T11:02:00Z", "title": ""}

        cu.fetch = fake_fetch

    def tearDown(self):
        cu.fetch = self._real_fetch
        cu.entry_files = self._real_listdir

    def run_with(self, entry):
        import tempfile
        directory = tempfile.mkdtemp()
        with open(os.path.join(directory, "99-example.md"), "w", encoding="utf-8") as handle:
            handle.write(entry)
        cu.ROOT = directory
        return cu.main()

    def test_a_named_report_that_moved_on_is_drift(self):
        self.statuses[("o", "r", "pull", 5)] = "merged"
        code = self.run_with("**State** open 1 Dec 2026 via PR 5\n\nhttps://github.com/o/r/pull/5\n")
        self.assertEqual(code, 1)

    def test_context_links_that_are_still_open_are_not_drift(self):
        # A duplicate entry points at the report we filed and at the duplicates it was closed against.
        self.statuses[("o", "r", "pull", 5)] = "closed"
        self.statuses[("o", "r", "pull", 6)] = "open"
        code = self.run_with("**State** closed as a duplicate on 1 Dec 2026 via PR 5\n\n"
                             "https://github.com/o/r/pull/5\nhttps://github.com/o/r/pull/6\n")
        self.assertEqual(code, 0)
        self.assertEqual(self.fetched, [("o", "r", "pull", 5)])

    def test_an_unnamed_report_needs_one_link_to_agree(self):
        self.statuses[("o", "r", "pull", 5)] = "open"
        self.statuses[("o", "r", "pull", 6)] = "merged"
        code = self.run_with("**State** fixed, merged 1 Dec 2026\n\n"
                             "https://github.com/o/r/pull/5\nhttps://github.com/o/r/pull/6\n")
        self.assertEqual(code, 0)

    def test_not_filed_entries_are_skipped(self):
        code = self.run_with("**State** reproduced, not filed\n\nhttps://github.com/o/r/pull/5\n")
        self.assertEqual(code, 0)
        self.assertEqual(self.fetched, [])


if __name__ == "__main__":
    unittest.main()
