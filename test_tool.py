# Created and owned by Shoukhin.
import unittest
from tool import forecast
def s(*pairs):
    return [{"at":x,"used_bytes":y} for x,y in pairs]
class Tests(unittest.TestCase):
    def test_linear(self):
        r=forecast(1000,s((0,200),(10,300),(20,400)))
        self.assertAlmostEqual(r["seconds_until_full"],60)
        self.assertAlmostEqual(r["growth_bytes_per_day"],864000)
    def test_decline(self):
        self.assertIsNone(forecast(1000,s((0,500),(10,400)))["seconds_until_full"])
    def test_flat(self):
        self.assertIsNone(forecast(1000,s((0,500),(10,500)))["seconds_until_full"])
    def test_full(self):
        self.assertEqual(forecast(1000,s((0,1100),(10,1000)))["seconds_until_full"],0)
    def test_irregular(self):
        r=forecast(200,s((100,10),(103,16),(110,30)))
        self.assertAlmostEqual(r["seconds_until_full"],85)
    def test_large_offset(self):
        r=forecast(2**63-1,s((10**12-1,2**63-10),(10**12,2**63-9)))
        self.assertAlmostEqual(r["seconds_until_full"],8)
    def test_invalid(self):
        for samples in ([],s((0,1)),s((0,1),(0,2)),s((0,True),(1,2)),s((0,1),(1,-1))):
            with self.assertRaises(ValueError): forecast(100,samples)
        with self.assertRaises(ValueError): forecast(0,s((0,1),(1,2)))
