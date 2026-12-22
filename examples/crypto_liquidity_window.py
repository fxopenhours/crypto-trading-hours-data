#!/usr/bin/env python3
"""Label the current UTC crypto liquidity window. Spot itself stays 24/7."""

from __future__ import annotations

from datetime import datetime, timezone


def window_for(hour: int) -> str:
    if 0 <= hour < 7:
        return "lower — Asia overnight"
    if 7 <= hour < 13:
        return "building — Europe"
    if 13 <= hour < 21:
        return "highest — US / London overlap hours"
    return "fading — late US / early Asia"


def main() -> None:
    now = datetime.now(timezone.utc)
    weekend = now.weekday() >= 5
    print(f"UTC now: {now:%Y-%m-%d %H:%M}")
    print("Spot crypto: OPEN (24/7)")
    print("Liquidity window:", window_for(now.hour))
    if weekend:
        print("Weekend note: books are often thinner than on weekdays.")
    print("Live: https://fxopenhours.com/is-crypto-market-open")


if __name__ == "__main__":
    main()
