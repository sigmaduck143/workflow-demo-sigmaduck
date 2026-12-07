import unittest

import dedupe


class TestDedupe(unittest.TestCase):
    def check(self, items, expected):
        funcs = {"shipped": dedupe.dedupe}
        funcs.update(dedupe.CANDIDATES)
        for name, func in funcs.items():
            with self.subTest(implementation=name):
                self.assertEqual(func(list(items)), expected)

    def test_removes_duplicates(self):
        self.check([1, 2, 2, 3, 1], [1, 2, 3])

    def test_keeps_first_seen_order(self):
        self.check([3, 1, 3, 2, 1], [3, 1, 2])

    def test_empty(self):
        self.check([], [])
