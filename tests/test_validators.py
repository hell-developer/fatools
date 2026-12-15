from fatools.validators import (
    is_valid_bank_card,
    is_valid_mobile,
    is_valid_national_code,
    normalize_mobile,
)


def _make_national_code(base9: str) -> str:
    """Build a checksum-valid national code from its first 9 digits."""
    assert len(base9) == 9 and base9.isdigit()
    s = sum(int(base9[i]) * (10 - i) for i in range(9)) % 11
    check = s if s < 2 else 11 - s
    return base9 + str(check)


def _luhn_check_digit(prefix15: str) -> str:
    """Compute the Luhn check digit for a 15-digit card prefix."""
    assert len(prefix15) == 15 and prefix15.isdigit()
    total = 0
    for i, ch in enumerate(reversed(prefix15)):
        d = int(ch)
        if i % 2 == 0:  # positions doubled once the check digit is appended
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return str((10 - total % 10) % 10)


# --- national code -------------------------------------------------------


def test_national_code_valid():
    code = _make_national_code("049937089")
    assert is_valid_national_code(code) is True
    assert is_valid_national_code("0499370899") is True


def test_national_code_mutated_digit_invalid():
    code = _make_national_code("049937089")
    mutated = code[:-1] + str((int(code[-1]) + 1) % 10)
    assert is_valid_national_code(mutated) is False
    mutated_mid = code[:4] + str((int(code[4]) + 1) % 10) + code[5:]
    assert is_valid_national_code(mutated_mid) is False


def test_national_code_rejects_bad_shapes():
    assert is_valid_national_code("1111111111") is False  # all same digit
    assert is_valid_national_code("0000000000") is False
    assert is_valid_national_code("12345") is False
    assert is_valid_national_code("04993708999") is False  # 11 digits
    assert is_valid_national_code("04993708ab") is False
    assert is_valid_national_code("") is False


def test_national_code_accepts_persian_digits_and_separators():
    code = _make_national_code("049937089")
    persian = code.translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
    assert is_valid_national_code(persian) is True
    assert is_valid_national_code(code[:3] + "-" + code[3:]) is True


# --- mobile --------------------------------------------------------------


def test_mobile_normalization():
    assert normalize_mobile("09123456789") == "+989123456789"
    assert normalize_mobile("+98 912 345 6789") == "+989123456789"
    assert normalize_mobile("+989123456789") == "+989123456789"
    assert normalize_mobile("00989123456789") == "+989123456789"
    assert normalize_mobile("989123456789") == "+989123456789"
    assert normalize_mobile("9123456789") == "+989123456789"
    assert normalize_mobile("0912-345-6789") == "+989123456789"
    assert normalize_mobile("۰۹۱۲۳۴۵۶۷۸۹") == "+989123456789"


def test_mobile_validity():
    assert is_valid_mobile("09123456789") is True
    assert is_valid_mobile("+98 912 345 6789") is True
    assert is_valid_mobile("08123456789") is False  # landline-style prefix
    assert is_valid_mobile("0912345678") is False   # too short
    assert is_valid_mobile("091234567890") is False  # too long
    assert is_valid_mobile("+1 555 123 4567") is False
    assert is_valid_mobile("") is False
    assert normalize_mobile("08123456789") is None


# --- bank card -----------------------------------------------------------


def test_bank_card_valid():
    generated = "603799123456789" + _luhn_check_digit("603799123456789")
    assert is_valid_bank_card(generated) is True
    assert is_valid_bank_card("6037991234567893") is True  # Luhn-valid
    assert is_valid_bank_card("4242424242424242") is True
    assert is_valid_bank_card("6037 9912 3456 7893") is True
    assert is_valid_bank_card("6037-9912-3456-7893") is True


def test_bank_card_invalid():
    generated = "603799123456789" + _luhn_check_digit("603799123456789")
    mutated = generated[:-1] + str((int(generated[-1]) + 1) % 10)
    assert is_valid_bank_card(mutated) is False
    assert is_valid_bank_card("4242424242424241") is False
    assert is_valid_bank_card("603799123456789") is False   # 15 digits
    assert is_valid_bank_card("60379912345678933") is False  # 17 digits
    assert is_valid_bank_card("0000000000000000") is False
    assert is_valid_bank_card("") is False
