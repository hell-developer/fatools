"""Validators for common Iranian identifiers.

National code (کد ملی), mobile numbers, and bank card numbers (Luhn).
Persian/Arabic digits and common separators (spaces, dashes) are accepted
and normalized before validation.
"""

from __future__ import annotations

import re

from .numbers import to_english_digits

__all__ = [
    "is_valid_national_code",
    "normalize_mobile",
    "is_valid_mobile",
    "is_valid_bank_card",
]

_MOBILE_RE = re.compile(r"^(?:\+98|0098|98|0)?(9\d{9})$")


def _digits_only(value) -> str:
    """Convert Persian digits to ASCII and drop spaces/dashes/parentheses."""
    text = to_english_digits(str(value))
    return re.sub(r"[\s\-()]", "", text)


def is_valid_national_code(code) -> bool:
    """Validate an Iranian national code (10 digits with checksum).

    Rejects codes whose digits are all identical, then applies the
    standard weighted-mod-11 checksum.
    """
    digits = _digits_only(code)
    if len(digits) != 10 or not digits.isdigit():
        return False
    if len(set(digits)) == 1:
        return False
    nums = [int(ch) for ch in digits]
    checksum = sum(nums[i] * (10 - i) for i in range(9)) % 11
    check = nums[9]
    return check == checksum if checksum < 2 else check == 11 - checksum


def normalize_mobile(phone) -> str | None:
    """Normalize an Iranian mobile number to canonical ``+98`` form.

    Accepts ``09xxxxxxxxx``, ``+98...``, ``0098...``, ``98...`` and bare
    ``9xxxxxxxxx``, with spaces or dashes. Returns e.g.
    ``"+989123456789"``, or ``None`` when the number is not a valid
    Iranian mobile.
    """
    cleaned = _digits_only(phone)
    match = _MOBILE_RE.match(cleaned)
    if not match:
        return None
    return "+98" + match.group(1)


def is_valid_mobile(phone) -> bool:
    """Return True if ``phone`` is a valid Iranian mobile number."""
    return normalize_mobile(phone) is not None


def _luhn_ok(digits: str) -> bool:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def is_valid_bank_card(number) -> bool:
    """Validate a 16-digit bank card number with the Luhn checksum."""
    digits = _digits_only(number)
    if len(digits) != 16 or not digits.isdigit():
        return False
    if digits == "0" * 16:
        return False
    return _luhn_ok(digits)
