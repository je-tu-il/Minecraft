import unittest
from core_engine import parse_tps_and_memory

class TestMinecraft(unittest.TestCase):
    def test_tps(self):
        log = "[Server thread/INFO]: Current TPS: 19.85\n[Server thread/INFO]: Memory: 2048 MB"
        res = parse_tps_and_memory(log)
        self.assertEqual(res["server_health"], "OPTIMAL")

if __name__ == "__main__":
    unittest.main()
