from models.cofre import Cofre


class CofreRaro(Cofre):

    def __init__(self):
        super().__init__()

    def open(self) -> int:
        return 25

    def describe(self):
        return "Raro"
