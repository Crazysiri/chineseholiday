"""Regression checks for scheduling outside China Standard Time."""

import sys
from datetime import datetime, time, timedelta, timezone
from pathlib import Path
import unittest

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "custom_components/chineseholiday")
)
from calendar_time import CHINA_STANDARD_TIME, next_china_time

UTC_PLUS_11 = timezone(timedelta(hours=11))


class ChinaTimeTests(unittest.TestCase):
    def test_midnight_is_future_for_utc_plus_11(self):
        now = datetime(2026, 1, 1, 0, 1, tzinfo=UTC_PLUS_11)
        scheduled = next_china_time(now, (time(0, 0, 15),))

        self.assertEqual(
            scheduled, datetime(2026, 1, 1, 0, 0, 15, tzinfo=CHINA_STANDARD_TIME)
        )
        self.assertGreater(scheduled, now)

    def test_rolls_to_next_day_after_china_midnight(self):
        now = datetime(2026, 1, 1, 3, 1, tzinfo=UTC_PLUS_11)
        scheduled = next_china_time(now, (time(0, 0, 15),))

        self.assertEqual(
            scheduled, datetime(2026, 1, 2, 0, 0, 15, tzinfo=CHINA_STANDARD_TIME)
        )

    def test_notification_uses_china_time_and_earliest_slot(self):
        now = datetime(2026, 1, 1, 11, 0, tzinfo=UTC_PLUS_11)
        scheduled = next_china_time(now, (time(13), time(9)))

        self.assertEqual(
            scheduled, datetime(2026, 1, 1, 9, 0, tzinfo=CHINA_STANDARD_TIME)
        )


if __name__ == "__main__":
    unittest.main()
