from models.cofre import Cofre

class CofreComun(Cofre):

    def __init__(self):
        super().__init__()

    def open(self) -> int:
        return 10

    def describe(self) -> str:
        return "Comun"