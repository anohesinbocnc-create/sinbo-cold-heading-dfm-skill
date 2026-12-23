"""Tests for scripts/sinbo_coldheading_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_coldheading_dfm as sch  # noqa: E402


class TestHeadBlows(unittest.TestCase):
    def test_head_ok(self):
        self.assertEqual(sch.head(5, 9)["warnings"], [])

    def test_head_too_big(self):
        self.assertTrue(sch.head(5, 12)["warnings"])

    def test_blows_1(self):
        self.assertEqual(sch.blows(5, 0.2)["verdict"], "1 blow")

    def test_blows_2(self):
        self.assertEqual(sch.blows(5, 0.4)["verdict"], "2 blows")

    def test_blows_3(self):
        r = sch.blows(5, 0.6)
        self.assertEqual(r["verdict"], "3+ blows")
        self.assertTrue(r["warnings"])


class TestThreadUndercut(unittest.TestCase):
    def test_thread(self):
        self.assertEqual(sch.thread("M5")["thread"], "M5")

    def test_thread_bad(self):
        with self.assertRaises(SystemExit):
            sch.thread("5mm")

    def test_undercut_ok(self):
        self.assertEqual(sch.undercut(5, 2)["verdict"], "ok")

    def test_undercut_too_deep(self):
        self.assertEqual(sch.undercut(5, 3)["verdict"], "too deep")


class TestCLI(unittest.TestCase):
    def test_head_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sch.main(["head", "--wire", "5", "--head-dia", "9", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["warnings"], [])

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sch.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("CH-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()