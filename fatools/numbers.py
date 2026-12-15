"""Persian number utilities: digits, thousands formatting, number words."""

from __future__ import annotations

__all__ = [
    "number_to_persian_words",
    "to_persian_digits",
    "to_english_digits",
    "format_thousands",
]

_PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
_ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"

_TO_PERSIAN = {str(i): _PERSIAN_DIGITS[i] for i in range(10)}
_TO_PERSIAN.update({_ARABIC_DIGITS[i]: _PERSIAN_DIGITS[i] for i in range(10)})

_TO_ENGLISH = {_PERSIAN_DIGITS[i]: str(i) for i in range(10)}
_TO_ENGLISH.update({_ARABIC_DIGITS[i]: str(i) for i in range(10)})

_ONES = ["", "یک", "دو", "سه", "چهار", "پنج", "شش", "هفت", "هشت", "نه"]
_TEENS = [
    "ده", "یازده", "دوازده", "سیزده", "چهارده",
    "پانزده", "شانزده", "هفده", "هجده", "نوزده",
]
_TENS = ["", "", "بیست", "سی", "چهل", "پنجاه", "شصت", "هفتاد", "هشتاد", "نود"]
_HUNDREDS = [
    "", "یکصد", "دویست", "سیصد", "چهارصد",
    "پانصد", "ششصد", "هفتصد", "هشتصد", "نهصد",
]
_SCALES = ["", "هزار", "میلیون", "میلیارد", "تریلیون"]


def to_persian_digits(s) -> str:
    """Convert ASCII (and Arabic-Indic) digits in ``s`` to Persian digits ۰-۹."""
    return "".join(_TO_PERSIAN.get(ch, ch) for ch in str(s))


def to_english_digits(s) -> str:
    """Convert Persian (and Arabic-Indic) digits in ``s`` to ASCII digits 0-9."""
    return "".join(_TO_ENGLISH.get(ch, ch) for ch in str(s))


def _words_under_1000(n: int) -> str:
    """Persian words for 1 <= n <= 999."""
    parts = []
    hundreds, rest = divmod(n, 100)
    if hundreds:
        parts.append(_HUNDREDS[hundreds])
    if rest:
        if rest < 10:
            parts.append(_ONES[rest])
        elif rest < 20:
            parts.append(_TEENS[rest - 10])
        else:
            tens, ones = divmod(rest, 10)
            parts.append(_TENS[tens])
            if ones:
                parts.append(_ONES[ones])
    return " و ".join(parts)


def number_to_persian_words(n: int) -> str:
    """Return the Persian (Farsi) words for integer ``n``.

    Supports zero, negatives, and magnitudes up to trillions
    (``abs(n) < 10**15``). Examples: ``123 -> "یکصد و بیست و سه"``,
    ``1000 -> "یک هزار"``, ``-5 -> "منفی پنج"``.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"expected int, got {type(n).__name__}")
    if n == 0:
        return "صفر"
    if n < 0:
        return "منفی " + number_to_persian_words(-n)
    if n >= 10 ** 15:
        raise ValueError("number too large (supported range: abs(n) < 10**15)")

    chunks = []
    scale = 0
    while n:
        n, chunk = divmod(n, 1000)
        if chunk:
            words = _words_under_1000(chunk)
            if _SCALES[scale]:
                words = f"{words} {_SCALES[scale]}"
            chunks.append(words)
        scale += 1
    return " و ".join(reversed(chunks))


def format_thousands(n, persian_digits: bool = False) -> str:
    """Format ``n`` with thousands separators.

    ``format_thousands(1234567) -> "1,234,567"``;
    with ``persian_digits=True`` -> ``"۱٬۲۳۴٬۵۶۷"`` (Persian digits and
    the Persian thousands separator U+066C).
    """
    if isinstance(n, bool) or not isinstance(n, (int, float)):
        raise TypeError(f"expected int or float, got {type(n).__name__}")
    sign = "-" if n < 0 else ""
    n = abs(n)
    if isinstance(n, float):
        int_part = int(n)
        frac = f"{n - int_part:.10f}"[2:].rstrip("0")
    else:
        int_part, frac = n, ""
    grouped = f"{int_part:,}"
    text = sign + grouped + (f".{frac}" if frac else "")
    if persian_digits:
        text = to_persian_digits(text).replace(",", "٬").replace(".", "٫")
    return text
