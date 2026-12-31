import random
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

from main import BLESSINGS, format_countdown, greeting, next_new_year


class NewYearCountdownTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 31, 23, 30, tzinfo=ZoneInfo("Asia/Shanghai"))

    def test_next_new_year(self):
        self.assertEqual(
            next_new_year(self.now),
            datetime(2027, 1, 1, tzinfo=ZoneInfo("Asia/Shanghai")),
        )

    def test_format_countdown(self):
        self.assertEqual(
            format_countdown(self.now),
            "距离 2027 年还有 0 天 0 小时 30 分 0 秒。",
        )

    def test_greeting_contains_a_blessing(self):
        message = greeting("Qiu", self.now, rng=random.Random(1))
        self.assertIn("你好，Qiu！", message)
        self.assertTrue(any(blessing in message for blessing in BLESSINGS))


if __name__ == "__main__":
    unittest.main()
