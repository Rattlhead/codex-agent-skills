import unittest
from decimal import Decimal
from ledger import sum_known
class Ledger(unittest.TestCase):
    def test_empty_and_zero(self):
        self.assertEqual(sum_known([{'id':'a','amount':0},{'id':'b','amount':None},{'id':'c','amount':''}]), (Decimal('0'),2))
    def test_duplicate(self):
        self.assertEqual(sum_known([{'id':'a','amount':'2.50'},{'id':'a','amount':'2.50'},{'id':'b','amount':0}]), (Decimal('2.50'),0))
    def test_negative(self):
        self.assertEqual(sum_known([{'id':'b','amount':'3.00'},{'id':'c','amount':'-1.25'}]), (Decimal('1.75'),0))
