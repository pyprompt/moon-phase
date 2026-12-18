from datetime import datetime, timezone

from views import HStack, Image, Text, VStack, View

from moon import illumination, next_full_moon, phase


def widget() -> View:
    now = datetime.now(timezone.utc)
    name, symbol = phase(now)
    full = next_full_moon(now).astimezone()
    return HStack(
        Image.system(symbol, fit=True),
        VStack(
            Text(name).font("headline"),
            Text(f"{illumination(now):.0%} lit"),
            Text(f"Full moon {full:%b %-d}").font("caption"),
        ),
    )
