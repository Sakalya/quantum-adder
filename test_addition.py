import unittest
from addition import build, simulate


class TestAdder(unittest.TestCase):
    def test_all_inputs(self):
        for a in range(2):
            for b in range(2):
                with self.subTest(a=a, b=b):
                    self.assertEqual(simulate(build(a, b), 32), {format(a+b, '02b'): 32})

    def test_invalid(self):
        for pair in [(2, 1), (1, -1)]:
            with self.assertRaises(ValueError):
                build(*pair)
