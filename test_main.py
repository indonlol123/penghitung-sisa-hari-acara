import unittest
from datetime import date
from main import sisa_hari
class T(unittest.TestCase):
    def test_sisa(self): self.assertEqual(sisa_hari(date(2026,12,25),date(2026,12,17)),(8,"8 hari lagi"))
if __name__=="__main__": unittest.main()
