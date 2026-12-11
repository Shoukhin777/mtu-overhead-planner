# Created and owned by Shoukhin.
import unittest
from tool import plan
def layers(*sizes):
    return [{"name":str(i),"bytes":n} for i,n in enumerate(sizes)]
class Tests(unittest.TestCase):
    def test_ipv4(self):
        r=plan(1500,layers(40,8,32),4,0,12)
        self.assertEqual((r["inner_mtu"],r["base_tcp_mss"],r["tcp_data_budget"]),(1420,1380,1368))
    def test_ipv6(self):
        r=plan(1500,layers(80),6,8,12)
        self.assertEqual(r["tcp_data_budget"],1340)
    def test_ipv6_minimum(self):
        self.assertTrue(plan(1280,layers(80),6)["below_ip_minimum"])
    def test_no_overhead(self):
        self.assertEqual(plan(1500,[])["base_tcp_mss"],1460)
    def test_exact(self):
        self.assertEqual(plan(100,layers(60))["tcp_data_budget"],0)
    def test_invalid(self):
        for args in [(1500,layers(-1)),(1500,layers(True)),(1500,layers(1490)),(1500,[],5),(1500,[],4,3),(1500,[],4,0,42),(1500,[{"name":"x","bytes":1}]*2)]:
            with self.assertRaises(ValueError): plan(*args)
