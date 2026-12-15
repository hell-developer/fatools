import pytest

from fatools.numbers import (
    format_thousands,
    number_to_persian_words,
    to_english_digits,
    to_persian_digits,
)


@pytest.mark.parametrize(
    "n,words",
    [
        (0, "صفر"),
        (5, "پنج"),
        (9, "نه"),
        (10, "ده"),
        (11, "یازده"),
        (19, "نوزده"),
        (21, "بیست و یک"),
        (42, "چهل و دو"),
        (100, "یکصد"),
        (123, "یکصد و بیست و سه"),
        (999, "نهصد و نود و نه"),
        (1000, "یک هزار"),
        (2024, "دو هزار و بیست و چهار"),
        (100000, "یکصد هزار"),
        (1_000_000, "یک میلیون"),
        (1_234_567, "یک میلیون و دویست و سی و چهار هزار و پانصد و شصت و هفت"),
        (1_000_000_000, "یک میلیارد"),
        (-1, "منفی یک"),
        (-123, "منفی یکصد و بیست و سه"),
    ],
)
def test_number_to_persian_words(n, words):
    assert number_to_persian_words(n) == words


def test_number_words_rejects_non_int():
    with pytest.raises(TypeError):
        number_to_persian_words(1.5)
    with pytest.raises(TypeError):
        number_to_persian_words("123")
    with pytest.raises(ValueError):
        number_to_persian_words(10 ** 15)


def test_to_persian_digits():
    assert to_persian_digits("0123456789") == "۰۱۲۳۴۵۶۷۸۹"
    assert to_persian_digits("سال 1403") == "سال ۱۴۰۳"
    assert to_persian_digits(42) == "۴۲"
    assert to_persian_digits("no digits") == "no digits"


def test_to_english_digits():
    assert to_english_digits("۰۱۲۳۴۵۶۷۸۹") == "0123456789"
    assert to_english_digits("۱۴۰۳/۰۱/۰۱") == "1403/01/01"
    assert to_english_digits("٠١٢٣") == "0123"  # Arabic-Indic digits too


def test_digits_round_trip():
    text = "Order 12345, year 1403"
    assert to_english_digits(to_persian_digits(text)) == text


def test_format_thousands():
    assert format_thousands(0) == "0"
    assert format_thousands(999) == "999"
    assert format_thousands(1000) == "1,000"
    assert format_thousands(1234567) == "1,234,567"
    assert format_thousands(-1234567) == "-1,234,567"
    assert format_thousands(1234567, persian_digits=True) == "۱٬۲۳۴٬۵۶۷"
    assert format_thousands(1234.5) == "1,234.5"
    with pytest.raises(TypeError):
        format_thousands("1234")
