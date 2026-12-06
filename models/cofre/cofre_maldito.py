from models.cofre import Cofre


class CofreMaldito(Cofre):

    def __init__(self):
        super().__init__()

    def open(self) -> int:
        return -20

    def describe(self):
        return "Maldito"
    