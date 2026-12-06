import pytest
from itertools import product
from models.contrasena import Contrasena as Password
from exceptions.errors import (
    Error,
    CapitalLetterMissingError,
    LowercaseLetterMissingError,
    NumberMissingError,
    SpecialCharacterMissingError,
    CharacterRepetitionError,
    PasswordTooShortError,
    NotPossibleConditiosForPassword
)


@pytest.mark.parametrize(
    "password, exception",
    [
        ("abc123A8?", None),
        ("abcdefghi", CapitalLetterMissingError),
        ("ABCDEFGHI", LowercaseLetterMissingError),
        ("abcABCD?", NumberMissingError),
        ("abc123ABC", SpecialCharacterMissingError),
        ("abc123A8?A", CharacterRepetitionError),
        ("abc", PasswordTooShortError),
    ],
)  
def test_password_strength_validator(password, exception):
    if exception is None:
        assert Password.password_strength_validator(password) == True
    else:
        with pytest.raises(exception):
            Password.password_strength_validator(password)


def test_password_without_mayus():
    with pytest.raises(CapitalLetterMissingError):
        Password.password_strength_validator("¨abc123a8?")


def test_password_without_minus():
    with pytest.raises(LowercaseLetterMissingError):
        Password.password_strength_validator("ABC123A8?")


def test_password_without_digit():
    with pytest.raises(NumberMissingError):
        Password.password_strength_validator("abcABC?)(.")

def test_password_without_special_char():
    with pytest.raises(SpecialCharacterMissingError):
        Password.password_strength_validator("abc123ABC")

def test_password_length():
    with pytest.raises(PasswordTooShortError):
        Password.password_strength_validator("abc123A")


def test_password_char_repetition():
    with pytest.raises(CharacterRepetitionError):
        Password.password_strength_validator("abc123A8?A")

def test_generate_password_length_min():
    password = Password.generate_password(8)
    assert Password.password_strength_validator(password) == True, "Generated password should be valid"
    assert len(password) == 8, "Generated password should have the specified length"

# conditions:
# capital, lowerletter, number, special, repetition
@pytest.mark.parametrize(
    "length, conditions, expected_result",
    [
        (8, (False, False, False, False, True), False),
        (8, (False, False, False, False, False), False),
        (18, (False, False, False, True, True), False),
        (27, (True, False, False, False, True), False),
        (27, (False, True, False, False, True), False),
        (11, (False, False, True, False, True), False),
        (53, (True, True, False, False, True), False),
        (29, (True, True, False, False, True), True),
        (100, (True, True, False, False, False), True),
        (80, (True, True, True, True, True), False),
        (79, (True, True, True, True, True), True),
    ],
)
def test_positive_conditions(length, conditions, expected_result):
    assert Password._positive_conditions(length, conditions) == expected_result

# conditions that invalidate possible generation scenarios
@pytest.mark.parametrize(
    "length, conditions",
    [
        (18, (False, False, False, True, True)),
        (27, (True, False, False, False, True)),
        (27, (False, True, False, False, True)),
        (11, (False, False, True, False, True)),
        (53, (True, True, False, False, True)),
        (29, (True, True, True, False, True)),
        (100, (True, True, False, False, False)),
        (80, (True, True, True, True, False)),
        (80, (True, True, True, True, True)),
    ],
)
def test_generate_with_invalid_conditions(length, conditions):
    with pytest.raises(Error):
        Password.password_strength_validator(Password._generate_with_conditions(length, conditions)) 
    
@pytest.mark.parametrize(
    "length, conditions",
    [
        (8, (True, True, True, True, True)),
        (79, (True, True, True, True, True)),
    ],
)
def test_generate_with_conditions(length, conditions):
        assert Password.password_strength_validator(Password._generate_with_conditions(length, conditions)) == True

@pytest.mark.parametrize("error_rate", [-0.1, 1.1])
def test_generate_password_rejects_invalid_error_rate(error_rate):
    with pytest.raises(ValueError):
        Password.generate_password(12, error_rate=error_rate)


def test_error_rate_cero():
    for _ in range(200):
        pwd = Password.generate_password(12, error_rate=0)
        assert Password.password_strength_validator(pwd) == True

def test_error_rate_one():
    for _ in range(200):
        pwd = Password.generate_password(12, error_rate=1)
        with pytest.raises(Error):
            Password.password_strength_validator(pwd)


def test_error_rate_one_at_max_length():
    password = Password.generate_password(79, error_rate=1)
    with pytest.raises(Error):
        Password.password_strength_validator(password)

@pytest.mark.parametrize(
    "conditions",
    [
        conditions
        for conditions in product((False, True), repeat=5)
        if any(conditions[:4])
    ],
)
def test_generate_password_with_conditions(conditions):
    password = Password._generate_with_conditions(8, conditions)
    actual_conditions = (
        any(character.islower() for character in password),
        any(character.isupper() for character in password),
        any(character.isdigit() for character in password),
        any(character in '¿¡?=)(/¨*+-%&$#!.' for character in password),
        len(password) == len(set(password)),
    )

    assert actual_conditions == conditions
    assert 8 <= len(password) <= 79
