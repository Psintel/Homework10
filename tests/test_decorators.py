import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from cookingcli.decorators import count_calls, log_calls, retry


class TestDecorators(unittest.TestCase):
    def test_log_calls_returns_result(self):
        @log_calls
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)

    def test_count_calls(self):
        @count_calls
        def double(x):
            return x * 2

        double(1)
        double(2)
        double(3)
        self.assertEqual(double.call_count, 3)

    def test_retry_succeeds_after_failures(self):
        calls = {"n": 0}

        @retry((ValueError,), times=3)
        def flaky():
            calls["n"] += 1
            if calls["n"] < 3:
                raise ValueError("boom")
            return "ok"

        self.assertEqual(flaky(), "ok")
        self.assertEqual(calls["n"], 3)

    def test_retry_reraises_after_exhaustion(self):
        @retry((ValueError,), times=2)
        def always_fail():
            raise ValueError("nope")

        with self.assertRaises(ValueError):
            always_fail()


if __name__ == "__main__":
    unittest.main()