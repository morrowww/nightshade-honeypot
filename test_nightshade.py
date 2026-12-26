import unittest

from nightshade import NightshadeDeceptionEngine, build_demo_engine


class TestNightshadeHoneypot(unittest.TestCase):
    def test_canary_watermark_verification(self):
        eng = NightshadeDeceptionEngine(master_key=b"unit-test-key")
        tok = eng.mint_canary("HONEY_TOKEN", "/tmp/decoy")
        self.assertTrue(eng.verify_canary(tok))
        tok.decoy_path = "/tmp/tampered"
        self.assertFalse(eng.verify_canary(tok))

    def test_demo_telemetry_snapshot(self):
        snap = build_demo_engine().telemetry_snapshot()
        self.assertEqual(len(snap["active_canaries"]), 3)
        self.assertEqual(len(snap["trip_events"]), 3)
        self.assertGreaterEqual(snap["max_risk"], 90)


if __name__ == "__main__":
    unittest.main()
