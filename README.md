# fatools

**Persian (Farsi) utilities for Python** — Jalali calendar conversion, Persian digits and number words, and validators for Iranian national codes, mobile numbers, and bank cards. Pure standard library, zero dependencies.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Version](https://img.shields.io/badge/version-0.1.0-orange)

## Installation

```bash
pip install .
```

Or install directly from GitHub:

```bash
pip install git+https://github.com/hell-developer/fatools.git
```

## Usage

### Jalali calendar — `fatools.jalali`

```python
from fatools import gregorian_to_jalali, jalali_to_gregorian, is_jalali_leap, jalali_str, jalali_long_str

gregorian_to_jalali(2024, 3, 20)     # (1403, 1, 1)  — Nowruz 1403
gregorian_to_jalali(2000, 1, 1)      # (1378, 10, 11)
jalali_to_gregorian(1403, 1, 1)      # (2024, 3, 20)
is_jalali_leap(1403)                 # True
is_jalali_leap(1402)                 # False
jalali_str(1403, 1, 1)                       # "1403/01/01"
jalali_str(1403, 1, 1, persian_digits=True)  # "۱۴۰۳/۰۱/۰۱"
jalali_long_str(1403, 1, 1)                  # "۱ فروردین ۱۴۰۳"
```

Conversion uses the standard arithmetic Jalali algorithm (33-year cycles) and is exact for Jalali years −61 to 3177.

### Numbers — `fatools.numbers`

```python
from fatools import number_to_persian_words, to_persian_digits, to_english_digits, format_thousands

number_to_persian_words(123)        # "یکصد و بیست و سه"
number_to_persian_words(1_234_567)  # "یک میلیون و دویست و سی و چهار هزار و پانصد و شصت و هفت"
number_to_persian_words(-5)         # "منفی پنج"
to_persian_digits("Year 1403")      # "Year ۱۴۰۳"
to_english_digits("۱۴۰۳/۰۱/۰۱")     # "1403/01/01"
format_thousands(1234567)                    # "1,234,567"
format_thousands(1234567, persian_digits=True)  # "۱٬۲۳۴٬۵۶۷"
```

`number_to_persian_words` handles zero, negatives, and magnitudes up to trillions.

### Validators — `fatools.validators`

```python
from fatools import is_valid_national_code, normalize_mobile, is_valid_mobile, is_valid_bank_card

is_valid_national_code("0499370899")   # True
is_valid_national_code("1111111111")   # False (all same digit)
normalize_mobile("09123456789")        # "+989123456789"
normalize_mobile("+98 912 345 6789")   # "+989123456789"
normalize_mobile("08123456789")        # None (not a mobile)
is_valid_mobile("09123456789")         # True
is_valid_bank_card("6037991234567893") # True (Luhn checksum)
```

Persian digits and separators (spaces, dashes) are accepted in all validators.

## API summary

| Module | Function | Description |
| --- | --- | --- |
| `jalali` | `gregorian_to_jalali(y, m, d)` | Gregorian → Jalali `(jy, jm, jd)` |
| `jalali` | `jalali_to_gregorian(jy, jm, jd)` | Jalali → Gregorian `(y, m, d)` |
| `jalali` | `is_jalali_leap(jy)` | True if the Jalali year is leap |
| `jalali` | `jalali_month_days(jy, jm)` | Days in a Jalali month |
| `jalali` | `jalali_str(jy, jm, jd, persian_digits=False)` | `"1403/01/01"` |
| `jalali` | `jalali_long_str(jy, jm, jd)` | `"۱ فروردین ۱۴۰۳"` |
| `numbers` | `number_to_persian_words(n)` | Integer → Persian words |
| `numbers` | `to_persian_digits(s)` | ASCII digits → ۰۱۲۳۴۵۶۷۸۹ |
| `numbers` | `to_english_digits(s)` | Persian digits → 0123456789 |
| `numbers` | `format_thousands(n, persian_digits=False)` | Thousands separators |
| `validators` | `is_valid_national_code(code)` | Iranian national code checksum |
| `validators` | `normalize_mobile(phone)` | Canonical `+98...` or `None` |
| `validators` | `is_valid_mobile(phone)` | Iranian mobile check |
| `validators` | `is_valid_bank_card(number)` | 16 digits + Luhn |

## Running the tests

```bash
pip install pytest
python -m pytest
```

## درباره fatools

**fatools** یک کتابخانه سبک و بدون وابستگی برای کار با زبان فارسی در پایتون است:

- **تبدیل تاریخ:** تبدیل دقیق تاریخ میلادی به شمسی و برعکس، با الگوریتم استاندارد جلالی
- **اعداد فارسی:** تبدیل ارقام انگلیسی و فارسی، جداکننده هزارگان، و تبدیل عدد به حروف فارسی (مثلاً ۱۲۳ ← «یکصد و بیست و سه»)
- **اعتبارسنجی:** کد ملی با رقم کنترل، شماره موبایل ایران با نرمال‌سازی به فرم ‎+98‎، و شماره کارت بانکی با الگوریتم لون

نصب:

```bash
pip install .
```

## License

MIT © 2026 [Hell Developer](https://github.com/hell-developer)
