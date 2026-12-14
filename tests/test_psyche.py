import unittest
from psyche import relax, compare


class TestPsyche(unittest.TestCase):
    def test_relax(self):
        self.assertEqual(relax({'A': 9, 'B': 1, 'C': 0}), {'A': .75, 'B': .25, 'C': 0})
        with self.assertRaises(ValueError):
            relax({'A': 0})

    def test_rules(self):
        rows = [(0,0,0), (0,1,1), (1,0,1), (1,1,0)]
        self.assertEqual(compare(rows), dict(A=2, B=2))
        self.assertEqual(compare(rows, True), dict(A=2, B=2, XOR=0, AND=3, OR=1))
        with self.assertRaises(ValueError):
            compare([(0,1,2)])
