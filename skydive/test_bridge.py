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
