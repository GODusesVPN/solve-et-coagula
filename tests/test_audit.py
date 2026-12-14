import unittest
from collections import Counter
from psyche.audit import audit, universe


class TestReturn(unittest.TestCase):
    def test_reversal(self):
        xor = [(0,0,0), (0,1,1), (1,0,1), (1,1,0)]
        a = [(x,y,x) for x,y,_ in xor]
        self.assertEqual(audit(xor, xor), (['XOR'], 2))
        self.assertEqual(audit(xor, a), (['XOR'], -2))

    def test_grid(self):
        counts = Counter(audit(a,b)[1] for a in universe() for b in universe())
        self.assertEqual(counts, {-2:52, -1:64, 0:112, 1:16, 2:12})
