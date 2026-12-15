"""Gregorian <-> Jalali (Persian) calendar conversion.

Implements the standard arithmetic Jalali algorithm (the 33-year-cycle
algorithm used by the well-known ``jalaali`` family of libraries), which is
exact for the full range of Jalali years from -61 to 3177.

All functions use plain ``(year, month, day)`` integer tuples.
"""

from __future__ import annotations

import datetime

__all__ = [
    "gregorian_to_jalali",
    "jalali_to_gregorian",
    "is_jalali_leap",
    "jalali_month_days",
    "jalali_str",
    "jalali_long_str",
    "MONTH_NAMES_FA",
]

# Break points of the Jalali 33-year cycles (from the jalaali algorithm).
_BREAKS = [
    -61, 9, 38, 199, 426, 686, 756, 818, 1111, 1181, 1210,
    1635, 2060, 2097, 2192, 2262, 2324, 2394, 2456, 3178,
]

MONTH_NAMES_FA = [
    "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
    "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند",
]

_PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"


def _div(a: int, b: int) -> int:
    """Integer division truncated toward zero (as in the reference algorithm)."""
    q = abs(a) // abs(b)
    return -q if (a < 0) != (b < 0) else q


def _mod(a: int, b: int) -> int:
    return a - _div(a, b) * b


def _jal_cal(jy: int) -> tuple[int, int, int]:
    """Return (leap, gregorian_year, march_day) for Jalali year ``jy``.

    ``leap`` is 0 when ``jy`` is a leap year, otherwise the number of years
    since the last leap year. ``march_day`` is the day in March of
    ``gregorian_year`` on which 1 Farvardin of ``jy`` falls.
    """
    if jy < _BREAKS[0] or jy >= _BREAKS[-1]:
        raise ValueError(f"Jalali year out of supported range: {jy}")

    gy = jy + 621
    leap_j = -14
    jp = _BREAKS[0]
    jump = 0
    for i in range(1, len(_BREAKS)):
        jm = _BREAKS[i]
        jump = jm - jp
        if jy < jm:
            break
        leap_j += _div(jump, 33) * 8 + _div(_mod(jump, 33), 4)
        jp = jm

    n = jy - jp
    leap_j += _div(n, 33) * 8 + _div(_mod(n, 33) + 3, 4)
    if _mod(jump, 33) == 4 and jump - n == 4:
        leap_j += 1

    leap_g = _div(gy, 4) - _div((_div(gy, 100) + 1) * 3, 4) - 150
    march = 20 + leap_j - leap_g

    if jump - n < 6:
        n = n - jump + _div(jump + 4, 33) * 33
    leap = _mod(_mod(n + 1, 33) - 1, 4)
    if leap == -1:
        leap = 4
    return leap, gy, march


def _g2d(gy: int, gm: int, gd: int) -> int:
    """Gregorian date -> Julian day number."""
    d = (
        _div((gy + _div(gm - 8, 6) + 100100) * 1461, 4)
        + _div(153 * _mod(gm + 9, 12) + 2, 5)
        + gd
        - 34840408
    )
    d = d - _div(_div(gy + 100100 + _div(gm - 8, 6), 100) * 3, 4) + 752
    return d


def _d2g(jdn: int) -> tuple[int, int, int]:
    """Julian day number -> Gregorian date."""
    j = 4 * jdn + 139361631
    j = j + _div(_div(4 * jdn + 183187720, 146097) * 3, 4) * 4 - 3908
    i = _div(_mod(j, 1461), 4) * 5 + 308
    gd = _div(_mod(i, 153), 5) + 1
    gm = _mod(_div(i, 153), 12) + 1
    gy = _div(j, 1461) - 100100 + _div(8 - gm, 6)
    return gy, gm, gd


def _j2d(jy: int, jm: int, jd: int) -> int:
    """Jalali date -> Julian day number."""
    _, gy, march = _jal_cal(jy)
    return _g2d(gy, 3, march) + (jm - 1) * 31 - _div(jm, 7) * (jm - 7) + jd - 1


def _d2j(jdn: int) -> tuple[int, int, int]:
    """Julian day number -> Jalali date."""
    gy, _, _ = _d2g(jdn)
    jy = gy - 621
    leap, _, march = _jal_cal(jy)
    jdn1f = _g2d(gy, 3, march)
    k = jdn - jdn1f
    if k >= 0:
        if k <= 185:
            return jy, 1 + _div(k, 31), _mod(k, 31) + 1
        k -= 186
    else:
        jy -= 1
        k += 179
        if leap == 1:
            k += 1
    return jy, 7 + _div(k, 30), _mod(k, 30) + 1


def is_jalali_leap(jy: int) -> bool:
    """Return True if Jalali year ``jy`` is a leap year (Esfand has 30 days)."""
    return _jal_cal(jy)[0] == 0


def jalali_month_days(jy: int, jm: int) -> int:
    """Return the number of days in Jalali month ``jm`` of year ``jy``."""
    if not 1 <= jm <= 12:
        raise ValueError(f"Jalali month out of range: {jm}")
    if jm <= 6:
        return 31
    if jm <= 11:
        return 30
    return 30 if is_jalali_leap(jy) else 29


def gregorian_to_jalali(y: int, m: int, d: int) -> tuple[int, int, int]:
    """Convert a Gregorian date to Jalali. Returns ``(jy, jm, jd)``."""
    datetime.date(y, m, d)  # raises ValueError for invalid Gregorian dates
    return _d2j(_g2d(y, m, d))


def jalali_to_gregorian(jy: int, jm: int, jd: int) -> tuple[int, int, int]:
    """Convert a Jalali date to Gregorian. Returns ``(y, m, d)``."""
    if not 1 <= jm <= 12:
        raise ValueError(f"Jalali month out of range: {jm}")
    if not 1 <= jd <= jalali_month_days(jy, jm):
        raise ValueError(f"Jalali day out of range: {jd} for {jy}/{jm}")
    return _d2g(_j2d(jy, jm, jd))


def _to_persian_digits(text: str) -> str:
    return "".join(_PERSIAN_DIGITS[int(ch)] if ch.isdigit() else ch for ch in text)


def jalali_str(
    jy: int,
    jm: int,
    jd: int,
    persian_digits: bool = False,
    separator: str = "/",
) -> str:
    """Format a Jalali date as ``"1403/01/01"`` (optionally with Persian digits)."""
    if not 1 <= jm <= 12:
        raise ValueError(f"Jalali month out of range: {jm}")
    if not 1 <= jd <= jalali_month_days(jy, jm):
        raise ValueError(f"Jalali day out of range: {jd} for {jy}/{jm}")
    text = f"{jy:04d}{separator}{jm:02d}{separator}{jd:02d}"
    return _to_persian_digits(text) if persian_digits else text


def jalali_long_str(jy: int, jm: int, jd: int, persian_digits: bool = True) -> str:
    """Format a Jalali date in long Persian form, e.g. ``"۱ فروردین ۱۴۰۳"``."""
    if not 1 <= jm <= 12:
        raise ValueError(f"Jalali month out of range: {jm}")
    if not 1 <= jd <= jalali_month_days(jy, jm):
        raise ValueError(f"Jalali day out of range: {jd} for {jy}/{jm}")
    text = f"{jd} {MONTH_NAMES_FA[jm - 1]} {jy}"
    return _to_persian_digits(text) if persian_digits else text
