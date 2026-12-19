import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import target_binding as t

class TargetBinding(unittest.TestCase):
    def test_current_receipt(self):
        with patch.dict(os.environ, {"REDOWN_BUILD_RECEIPT": ""}):
            self.assertEqual(t.metadata()["version"], "0.1.18.43")
            self.assertEqual(len(t.metadata()["members"]), 89)
    def test_external_requires_hash(self):
        with patch.dict(os.environ, {"REDOWN_BUILD_RECEIPT": str(t.DEFAULT_RECEIPT), "REDOWN_BUILD_RECEIPT_SHA256": ""}):
            with self.assertRaisesRegex(ValueError, "EXPLICIT_RECEIPT_SHA256_REQUIRED"):
                t.metadata()
    def test_alternate_target_and_bad_member(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "build-receipt.json"
            data = json.loads(t.DEFAULT_RECEIPT.read_bytes())
            data["version"] = "0.1.99"
            p.write_text(json.dumps(data))
            with patch.dict(os.environ, {"REDOWN_BUILD_RECEIPT": str(p), "REDOWN_BUILD_RECEIPT_SHA256": t.digest(p)}):
                self.assertEqual(t.metadata()["version"], "0.1.99")
                data["members"][0]["path"] = "../unsafe"
                p.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, "RECEIPT_HASH_MISMATCH"):
                    t.metadata()
                os.environ["REDOWN_BUILD_RECEIPT_SHA256"] = t.digest(p)
                with self.assertRaisesRegex(ValueError, "BAD_RECEIPT_MEMBER"):
                    t.metadata()
    def test_exact_runtime(self):
        if not os.getenv("REDOWN_RUNTIME_DIR"):
            self.skipTest("Set REDOWN_RUNTIME_DIR to the 0.1.18.43 unpacked extension")
        self.assertEqual(t.verify_runtime()["version"], "0.1.18.43")

class QuickSmoke(unittest.TestCase):
    def test_gui_preset_and_cancel(self):
        from unittest.mock import Mock
        import launcher, campaigns
        view = launcher.Launcher.__new__(launcher.Launcher)
        view.running = view.busy = False
        view.issue = Mock()
        with patch("launcher.messagebox.askyesno", return_value=False):
            view.release_smoke()
        view.issue.assert_not_called()
        with patch("launcher.messagebox.askyesno", return_value=True):
            view.release_smoke()
        args = view.issue.call_args.args[0]
        plan = campaigns.parse(args)
        self.assertEqual(plan["planned"], 8)
        self.assertEqual(plan["totalSeconds"], 360)
        self.assertEqual({lane["provider"] for lane in plan["lanes"]}, {"google", "dropbox", "onedrive", "local"})
        self.assertTrue(all(lane["count"] == 1 and lane["max_attempts"] == 1 for lane in plan["lanes"]))
