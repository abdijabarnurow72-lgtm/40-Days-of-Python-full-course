import unittest
class BrokenTests(unittest.TestCase):
    def test_missing(self): self.assertEqual(1,2)
