import unittest
from calculations import add,divide
class TestCalculations(unittest.TestCase):
    def test_add(self): self.assertEqual(add(2,3),5)
    def test_add_negative(self): self.assertEqual(add(-2,3),1)
    def test_add_zero(self): self.assertEqual(add(0,0),0)
    def test_divide(self): self.assertEqual(divide(10,2),5)
    def test_divide_decimal(self): self.assertEqual(divide(5,2),2.5)
    def test_divide_zero(self):
        with self.assertRaises(ValueError): divide(1,0)
if __name__ == '__main__': unittest.main()
