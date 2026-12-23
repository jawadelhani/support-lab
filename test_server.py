import json, os, tempfile, unittest
import server

class ServerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        server.DB = os.path.join(self.tmp.name, "test.db")
        server.embed = lambda text: [1.0, float("A101" in text)]
        server.analyse = lambda message: (message[:120], False)

    def tearDown(self):
        self.tmp.cleanup()

    def test_order_isolation(self):
        self.assertEqual(server.get_order_status("A", "A101"), "Shipped, ETA two days")
        self.assertEqual(server.get_order_status("B", "A101"), "Unavailable")
        self.assertEqual(server.get_order_status("B", "B202"), "Processing")
        self.assertEqual(server.query("SELECT COUNT(*) FROM orders")[0][0], 2)

    def test_memory_isolation_and_duplicates(self):
        server.remember("A", "e1", "Where is A101?", "Shipped")
        server.remember("A", "e1", "Where is A101?", "Shipped")
        self.assertEqual(len(json.loads(server.recall("A", "A101"))), 1)
        self.assertEqual(server.recall("B", "A101"), "[]")

    def test_case_reference_is_stable(self):
        first = server.request_review("A", "r1", "Refund A101")
        self.assertEqual(first, server.request_review("A", "r1", "Refund A101"))
        self.assertNotEqual(first, server.request_review("A", "r2", "Refund A101"))

    def test_policy(self):
        self.assertIn("30 days", server.policy("returns"))
        self.assertEqual(server.policy("weather"), "Unknown topic")

if __name__ == "__main__":
    unittest.main()
