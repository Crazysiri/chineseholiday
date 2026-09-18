"""Schedule daily events using China Standard Time."""

from collections.abc import Sequence
from datetime import datetime, time, timedelta, timezone

CHINA_STANDARD_TIME = timezone(timedelta(hours=8))


def next_china_time(now: datetime, times: Sequence[time]) -> datetime:
    """Return the next matching time of day as a timezone-aware datetime."""
    if now.utcoffset() is None:
        raise ValueError("now must include a timezone")
    if not times:
        raise ValueError("times must not be empty")

    today = now.astimezone(CHINA_STANDARD_TIME).date()
    candidates = [
        datetime.combine(today, at, tzinfo=CHINA_STANDARD_TIME) for at in times
    ]
    return min(
        (candidate for candidate in candidates if candidate > now),
        default=min(candidates) + timedelta(days=1),
    )
