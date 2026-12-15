import datetime

import pytest

from fatools.jalali import (
    gregorian_to_jalali,
    is_jalali_leap,
    jalali_long_str,
    jalali_month_days,
    jalali_str,
    jalali_to_gregorian,
)


@pytest.mark.parametrize(
    "gregorian,jalali",
    [
        ((2024, 3, 20), (1403, 1, 1)),   # Nowruz 1403
        ((2025, 3, 21), (1404, 1, 1)),   # Nowruz 1404
        ((2000, 1, 1), (1378, 10, 11)),
        ((1979, 2, 11), (1357, 11, 22)),
        ((2024, 3, 19), (1402, 12, 29)),  # last day of 1402 (not leap)
        ((2025, 3, 20), (1403, 12, 30)),  # last day of 1403 (leap)
    ],
)
def test_known_dates(gregorian, jalali):
    assert gregorian_to_jalali(*gregorian) == jalali
    assert jalali_to_gregorian(*jalali) == gregorian


def test_round_trip_gregorian_range():
    day = datetime.date(1995, 1, 1)
    end = datetime.date(2035, 12, 31)
    while day <= end:
        jy, jm, jd = gregorian_to_jalali(day.year, day.month, day.day)
        assert jalali_to_gregorian(jy, jm, jd) == (day.year, day.month, day.day)
        day += datetime.timedelta(days=37)  # sample across months/years


def test_round_trip_jalali_range():
    for jy in range(1350, 1451):
        for jm in range(1, 13):
            for jd in (1, 15, jalali_month_days(jy, jm)):
                gy, gm, gd = jalali_to_gregorian(jy, jm, jd)
                assert gregorian_to_jalali(gy, gm, gd) == (jy, jm, jd)


@pytest.mark.parametrize("jy", [1399, 1403, 1408])
def test_leap_years(jy):
    assert is_jalali_leap(jy) is True
    assert jalali_month_days(jy, 12) == 30


@pytest.mark.parametrize("jy", [1400, 1401, 1402, 1404])
def test_non_leap_years(jy):
    assert is_jalali_leap(jy) is False
    assert jalali_month_days(jy, 12) == 29


def test_month_lengths():
    assert [jalali_month_days(1403, m) for m in range(1, 7)] == [31] * 6
    assert [jalali_month_days(1403, m) for m in range(7, 12)] == [30] * 5


def test_invalid_dates_raise():
    with pytest.raises(ValueError):
        gregorian_to_jalali(2024, 2, 30)
    with pytest.raises(ValueError):
        jalali_to_gregorian(1402, 12, 30)  # 1402 is not leap
    with pytest.raises(ValueError):
        jalali_to_gregorian(1403, 13, 1)
    with pytest.raises(ValueError):
        jalali_month_days(1403, 0)


def test_jalali_str():
    assert jalali_str(1403, 1, 1) == "1403/01/01"
    assert jalali_str(1403, 1, 1, persian_digits=True) == "۱۴۰۳/۰۱/۰۱"
    assert jalali_str(1403, 12, 30, separator="-") == "1403-12-30"


def test_jalali_long_str():
    assert jalali_long_str(1403, 1, 1) == "۱ فروردین ۱۴۰۳"
    assert jalali_long_str(1403, 7, 15, persian_digits=False) == "15 مهر 1403"
