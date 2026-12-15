import unittest

from skydive.bridge import dispatch, receipt, validate_task


class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.task = dict(task_id="run-01", window="UU Remote Lab", target="Blue button",
                         action="click", expected_state="Count 1")

    def test_schema(self):
        self.assertEqual(validate_task(self.task), self.task)
        for field in self.task:
            incomplete = self.task.copy()
            del incomplete[field]
            with self.assertRaises(ValueError):
                dispatch(incomplete)
        for patch in [dict(extra=True), dict(window=" "), dict(action="type"),
                      dict(target=1), dict(task_id="a/b"), dict(target="x"*121),
                      dict(expected_state="a\nb")]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                dispatch(dict(self.task, **patch))
        with self.assertRaises(ValueError):
            dispatch([])

    def test_block(self):
        for term in ["付款", "登录", "删除", "凭据", "验证码", "ＰＡＹ", "Log In",
                     "sign-in", "DELETE", "password", "API_key", "transfer"]:
            task = dict(self.task, target=term)
            with self.subTest(term=term):
                result = dispatch(task)
                self.assertEqual(result["status"], "blocked")
                self.assertNotIn("instructions", result)
                self.assertNotIn(term, str(result))
                with self.assertRaises(ValueError):
                    receipt(task, "success", "seen", "Count 1")
        for key in ("window", "expected_state", "task_id"):
            self.assertEqual(dispatch(dict(self.task, **{key: "delete"}))["status"], "blocked")

    def test_steps(self):
        steps = " ".join(dispatch(self.task)["instructions"])
        for phrase in ("Esc", "UU Remote", "approval", "fresh frame"):
            self.assertIn(phrase, steps)
        self.assertIn("Observe only", " ".join(dispatch(dict(self.task, action="observe"))["instructions"]))

    def test_receipt(self):
        result = receipt(self.task, "success", "Counter visible", "Count 1")
        self.assertEqual(set(result), {"task_id", "status", "screenshot_note",
                                      "observed_state", "failure_reason", "next_action"})
        self.assertEqual(result["task_id"], "run-01")
        for status in ("failed", "blocked", "stopped"):
            self.assertTrue(receipt(self.task, status, failure_reason="Stop")["next_action"])
        for args in [("unknown",), ("failed",), ("success", "", "Count 1"),
                     ("success", "visible", "Count 0"), ("success", "seen", "Count 1", "error")]:
            with self.assertRaises(ValueError):
                receipt(self.task, *args)


class BoundaryTests(unittest.TestCase):
    def setUp(self):
        self.task = dict(task_id="run-01", window="UU Remote Lab", target="Blue button",
                         action="click", expected_state="Count 1")

    def test_risk_variants_blocked(self):
        terms = ["format drive", "format the disk", "withdraw", "提现", "绑卡", "银行卡",
                 "退款", "关机", "重启", "授予权限", "authentication", "auth code",
                 "wire money", "remittance", "billing", "cancel subscription",
                 "shutdown", "reboot", "pаy", "付 款", "p a y", "ＰＡＹＭＥＮＴ",
                 "扫码", "确认订单", "Log-In", "sign_in", "empty trash"]
        for term in terms:
            with self.subTest(term=term):
                self.assertEqual(dispatch(dict(self.task, target=term))["status"], "blocked")

    def test_schema_boundaries(self):
        ok = [dict(window="x" * 120), dict(expected_state="x" * 240),
              dict(task_id="a" * 64), dict(action="observe")]
        for patch in ok:
            dispatch(dict(self.task, **patch))
        bad = [dict(task_id="a" * 65), dict(window="x" * 121),
               dict(expected_state="x" * 241), dict(target=""), dict(target="   "),
               dict(action="Click"), dict(action="type"), dict(window=None),
               dict(target="a\tb"), dict(task_id="a b")]
        for patch in bad:
            with self.subTest(patch=str(patch)[:40]), self.assertRaises(ValueError):
                dispatch(dict(self.task, **patch))
        for bad_task in [None, [], "task", 42]:
            with self.assertRaises(ValueError):
                dispatch(bad_task)

    def test_receipt_completeness_and_caps(self):
        for status in ("blocked", "failed", "stopped"):
            result = receipt(self.task, status, failure_reason="why")
            self.assertEqual(set(result), {"task_id", "status", "screenshot_note",
                                           "observed_state", "failure_reason", "next_action"})
            self.assertTrue(result["next_action"])
        with self.assertRaises(ValueError):
            receipt(self.task, "success", "x" * 1001, "Count 1")
        with self.assertRaises(ValueError):
            receipt(self.task, "failed", failure_reason="x" * 1001)
        with self.assertRaises(ValueError):
            receipt(self.task, "success", None, "Count 1")

    def test_instructions_stop_and_window(self):
        steps = dispatch(self.task)["instructions"]
        joined = " ".join(steps)
        for phrase in ("Esc", "stop immediately", "UU Remote window",
                       "remote device label", "Never retry", "receipt"):
            self.assertIn(phrase, joined)
        self.assertIn("Observe only",
                      " ".join(dispatch(dict(self.task, action="observe"))["instructions"]))
