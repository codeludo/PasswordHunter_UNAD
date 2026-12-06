import random
import string

from exceptions.errors import (
    CapitalLetterMissingError,
    LowercaseLetterMissingError,
    NumberMissingError,
    SpecialCharacterMissingError,
    CharacterRepetitionError,
    PasswordTooShortError,
    PasswordTooLongError,
)

class Contrasena:

    def generate_password(length=8, error_rate=0) -> str:

        if length > 79:
            raise PasswordTooLongError("Password length must not exceed 79 characters.")

        if length < 8:
            raise PasswordTooShortError(
                "Password length must be at least 8 characters."
            )

        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        special_chars = "¿¡?=)(/¨*+-%&$#!."

        if random.random() < error_rate:
            ...
        else:
            password = [
                random.choice(lowercase),
                random.choice(uppercase),
                random.choice(digits),
                random.choice(special_chars),
            ]

            all_chars = lowercase + uppercase + digits + special_chars
            while len(password) < length:
                char = random.choice(all_chars)
                if char not in password:
                    password.append(char)

            random.shuffle(password)
            return "".join(password)


    def password_strength_validator(password) -> bool:
        if len(password) < 8:
            raise PasswordTooShortError(f"The Password '{password}' is too short")
        if len(password) > 79:
            raise PasswordTooLongError(f"The Password '{password}' is too long")
        if not any(char.isupper() for char in password):
            raise CapitalLetterMissingError(
                f"The Password '{password}' is missing a capital letter"
            )
        if not any(char.islower() for char in password):
            raise LowercaseLetterMissingError(
                f"The Password '{password}' is missing a lowercase letter"
            )
        if not any(char.isdigit() for char in password):
            raise NumberMissingError(f"The Password '{password}' is missing a number")
        if not any(char in "¿¡?=)(/¨*+-%&$#!." for char in password):
            raise SpecialCharacterMissingError(
                f"The Password '{password}' is missing a special character"
            )
        for i in range(len(password)):
            for j in range(i + 1, len(password)):
                if password[i] == password[j]:
                    raise CharacterRepetitionError(
                        f"The Password '{password}' contains repeated characters"
                    )
        return True
