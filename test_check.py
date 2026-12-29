import unittest

from check import probe, settings


class LabTest(unittest.TestCase):
    def test_ssh_destination(self):
        config = settings()
        self.assertEqual(config["hostname"], "127.0.0.1")
        self.assertEqual(config["port"], "2222")
        self.assertIn(config["stricthostkeychecking"], ("true", "yes"))
        self.assertIn(config["forwardagent"], ("false", "no"))

    def test_forward(self):
        forward = settings()["localforward"].replace("[", "").replace("]", "")
        self.assertEqual(forward, "127.0.0.1:18080 127.0.0.1:8080")

    def test_ready(self):
        self.assertEqual(probe("/health"), (200, {"ready": True}))

    def test_typo(self):
        self.assertEqual(probe("/wrong"), (404, {"ready": False}))
