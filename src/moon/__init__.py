"""The moon's phase, from the date alone: no network."""
import math
from datetime import datetime, timedelta, timezone

SYNODIC_MONTH = 29.530588853  # Days from new moon to new moon, on average.
KNOWN_NEW_MOON = datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)

PHASES = [  # (name, SF Symbol), each an eighth of the month around its middle.
    ("New Moon", "moonphase.new.moon"),
    ("Waxing Crescent", "moonphase.waxing.crescent"),
    ("First Quarter", "moonphase.first.quarter"),
    ("Waxing Gibbous", "moonphase.waxing.gibbous"),
    ("Full Moon", "moonphase.full.moon"),
    ("Waning Gibbous", "moonphase.waning.gibbous"),
    ("Last Quarter", "moonphase.last.quarter"),
    ("Waning Crescent", "moonphase.waning.crescent"),
]


def age(when: datetime) -> float:
    """Days since the last new moon."""
    return ((when - KNOWN_NEW_MOON).total_seconds() / 86400) % SYNODIC_MONTH


def illumination(when: datetime) -> float:
    """The lit fraction of the disc, 0 to 1."""
    return (1 - math.cos(2 * math.pi * age(when) / SYNODIC_MONTH)) / 2


def phase(when: datetime) -> tuple[str, str]:
    """The phase's name and its SF Symbol."""
    return PHASES[round(age(when) / SYNODIC_MONTH * 8) % 8]


def next_full_moon(when: datetime) -> datetime:
    days = (SYNODIC_MONTH / 2 - age(when)) % SYNODIC_MONTH
    return when + timedelta(days=days)
