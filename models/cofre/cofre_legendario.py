
from models.cofre import Cofre

class CofreLegendario(Cofre):

    def __init__(self):
        super().__init__()

    def open(self) -> int:
        return 50

    def describe(self) -> str:
        return "Legendario"
    