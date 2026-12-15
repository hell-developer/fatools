"""fatools — Persian (Farsi) utilities for Python.

Jalali calendar conversion, Persian digits and number words, and
validators for Iranian national codes, mobile numbers, and bank cards.

Author: Hell Developer
License: MIT
"""

from .jalali import (
    MONTH_NAMES_FA,
    gregorian_to_jalali,
    is_jalali_leap,
    jalali_long_str,
    jalali_month_days,
    jalali_str,
    jalali_to_gregorian,
)
from .numbers import (
    format_thousands,
    number_to_persian_words,
    to_english_digits,
    to_persian_digits,
)
from .validators import (
    is_valid_bank_card,
    is_valid_mobile,
    is_valid_national_code,
    normalize_mobile,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    # jalali
    "gregorian_to_jalali",
    "jalali_to_gregorian",
    "is_jalali_leap",
    "jalali_month_days",
    "jalali_str",
    "jalali_long_str",
    "MONTH_NAMES_FA",
    # numbers
    "number_to_persian_words",
    "to_persian_digits",
    "to_english_digits",
    "format_thousands",
    # validators
    "is_valid_national_code",
    "normalize_mobile",
    "is_valid_mobile",
    "is_valid_bank_card",
]
