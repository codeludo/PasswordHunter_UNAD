import pytest
from models.contrasena import Contrasena as Password
from exceptions.errors import (
    CapitalLetterMissingError,
    LowercaseLetterMissingError,
    NumberMissingError,
    SpecialCharacterMissingError,
    CharacterRepetitionError,
    PasswordTooShortError,
    PasswordTooLongError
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
        ("a" * 80, PasswordTooLongError),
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
    with pytest.raises(PasswordTooLongError):
        Password.password_strength_validator("a" * 80)


def test_password_char_repetition():
    with pytest.raises(CharacterRepetitionError):
        Password.password_strength_validator("abc123A8?A")

def test_generate_password_length_max():
    with pytest.raises(PasswordTooLongError):
        password = Password.generate_password(80)
        Password.password_strength_validator(password)


def test_generate_password_length_min():
    password = Password.generate_password(8)
    assert Password.password_strength_validator(password) == True, "Generated password should be valid"
    print(f"Generated password: {password}")
    assert len(password) == 8, "Generated password should have the specified length"