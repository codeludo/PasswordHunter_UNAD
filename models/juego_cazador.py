import random

from models.cofre.cofre import Cofre
from exceptions.errors import PasswordTooShortError, PasswordTooLongError, CapitalLetterMissingError, LowercaseLetterMissingError, NumberMissingError, SpecialCharacterMissingError, CharacterRepetitionError, NotNumericalDataError

from models.cofre.cofre_comun import CofreComun
from models.cofre.cofre_legendario import CofreLegendario
from models.cofre.cofre_raro import CofreRaro
from models.contrasena import Contrasena as Password
from models.cofre.cofre_maldito import CofreMaldito

class JuegoCazador:

    cofre_type = {
        "comun": CofreComun,
        "raro": CofreRaro,
        "legendario": CofreLegendario,
        "maldito": CofreMaldito
    }

    cofres_score = {
        "comun": 10,
        "raro": 25,
        "legendario": 50,
        "maldito": -20
    }

    def __init__(self):
        self.gameOn = True
        self.score = 0
        self.rounds = 0
        self.cofres = []

    def process_password(self, password) -> Cofre:
        try:
            Password.password_strength_validator(password)
            cofres = list(self.cofre_type.keys())
            cofres.remove("maldito")
            cofre = self.cofre_type[random.choice(cofres)]()
            # Add the cofre to the list of cofres and update the score
            self.cofres.append(cofre)
            self.score += cofre.open()
            return cofre
        except (PasswordTooShortError, PasswordTooLongError, CapitalLetterMissingError, LowercaseLetterMissingError, NumberMissingError, SpecialCharacterMissingError, CharacterRepetitionError):
            cofre_maldito = self.cofre_type["maldito"]()
            self.score += cofre_maldito.open()
            self.cofres.append(cofre_maldito)
            return cofre_maldito


    def get_length(self) -> int:
        try:
            return int(input("Please enter the password's length. [8 - 79]"))

        except ValueError as exc:
            raise NotNumericalDataError("Not a number received") from exc


    def game(self):
        while self.gameOn:

            try:
                length = self.get_length()
                password = Password.generate_password(length)

            except (NotNumericalDataError, PasswordTooLongError, PasswordTooShortError):
                continue

            cofre = self.process_password(password)

            self.rounds += 1
            print(f"Password: {password}")
            print(f"trunk: {cofre.describe()}")
            print(f"score: {self.score}")

            try:
                game_continue = str(input("Keep playing [y/n]"))
            except ValueError as exc:
                continue

            if game_continue == "n":
                self.gameOn = False
            elif game_continue == "y":
                continue
            


            


