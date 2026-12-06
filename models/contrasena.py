import random
import string

from itertools import product
from exceptions.errors import (
    CapitalLetterMissingError,
    LowercaseLetterMissingError,
    NumberMissingError,
    SpecialCharacterMissingError,
    CharacterRepetitionError,
    PasswordTooShortError,
    InvalidConditionsValuesError,
    ImpossibleConditionsError,
)

_SPECIAL_CHARACTERS = "¿¡?=)(/¨*+-%&$#!."


class Contrasena:

    @classmethod
    def generate_password(cls, length=8, error_rate=0) -> str:

        if length < 8:
            raise PasswordTooShortError(
                "Password length must be at least 8 characters."
            )

        if not 0 <= error_rate <= 1:
            raise ValueError("error_rate must be between 0 and 1.")

        # The raffle decides if generates invalid passwords ~50% for large number of rounds :)
        if random.random() < error_rate:
            invalid_conditions = [
                conditions
                for conditions in product((True, False), repeat=5)
                if not all(conditions) and cls._positive_conditions(length, conditions)
            ]

            if not invalid_conditions:
                raise InvalidConditionsValuesError(
                    "No valid conditions are possible for this length"
                )

            conditions = random.choice(invalid_conditions)
        else:

            conditions = (True, True, True, True, True)

            # for only 79 different characters, if length is 80, it should repeat instead trigger an error
            # all passwords since length=80 produce CofreMaldito
            if length > 79:
                conditions = (True, True, True, True, False)
                return cls._generate_with_conditions(length, conditions)

        return cls._generate_with_conditions(length, conditions)

    @staticmethod
    def _character_pools():
        return (
            string.ascii_lowercase,
            string.ascii_uppercase,
            string.digits,
            _SPECIAL_CHARACTERS,
        )

    @classmethod
    def _positive_conditions(cls, length, conditions):
        available_pools = [
            pool
            for include_condition, pool in zip(conditions[:4], cls._character_pools())
            if include_condition
        ]

        if not available_pools:
            return False

        if conditions[4]:
            available_characters = set("".join(available_pools))
            return length <= len(available_characters)

        return True

    @classmethod
    def _generate_with_conditions(cls, length, conditions):

        if len(conditions) != 5 or any(
            type(condition) is not bool for condition in conditions
        ):
            raise InvalidConditionsValuesError(
                "conditions must contain exactly 5 boolean values"
            )

        if not cls._positive_conditions(length, conditions):
            raise ImpossibleConditionsError(
                "Requested conditions are not possible with the length"
            )

        available_pools = [
            pool
            for include_condition, pool in zip(conditions[:4], cls._character_pools())
            if include_condition
        ]

        available_characters = "".join(available_pools)
        password = [random.choice(pool) for pool in available_pools]

        if conditions[4]:
            unused_characters = [
                character
                for character in available_characters
                if character not in password
            ]

            password.extend(random.sample(unused_characters, length - len(password)))
        else:
            password.append(random.choice(password))

            while len(password) < length:
                password.append(random.choice(available_characters))

        random.shuffle(password)
        return "".join(password)

    @staticmethod
    def password_strength_validator(password) -> bool:
        if len(password) < 8:
            raise PasswordTooShortError(f"The Password '{password}' is too short")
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
        if not any(char in _SPECIAL_CHARACTERS for char in password):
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
