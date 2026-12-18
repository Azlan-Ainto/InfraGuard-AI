import unittest

from src.infraguard.main import SAMPLE, add_server, inventory, servers


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.db = inventory()
        self.addCleanup(self.db.close)

    def test_create_and_list(self):
        for i, record in enumerate(SAMPLE, 1):
            self.assertEqual(add_server(self.db, *record), i)
        self.assertEqual(servers(self.db), [
            (i, *record, "unknown") for i, record in enumerate(SAMPLE, 1)
        ])

    def test_duplicate_does_not_change_inventory(self):
        add_server(self.db, *SAMPLE[0])
        for host, ip in [(" WEB-DEMO-01 ", "192.0.2.50"), ("other", "192.0.2.10")]:
            with self.assertRaises(ValueError):
                add_server(self.db, host, ip, "Linux")
        self.assertEqual(len(servers(self.db)), 1)

    def test_invalid_values(self):
        for row in [("-bad", "192.0.2.1", "OS"), ("a", "invalid", "OS"),
                    ("b", "192.0.2.2", "   ")]:
            with self.assertRaises(ValueError):
                add_server(self.db, *row)
        self.assertEqual(servers(self.db), [])

    def test_ipv6_and_apostrophe(self):
        add_server(self.db, " DEMO ", "2001:db8:0::1", "O'Brien Linux")
        self.assertEqual(servers(self.db)[0][1:4], ("demo", "2001:db8::1", "O'Brien Linux"))
