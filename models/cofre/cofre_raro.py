from models.cofre import Cofre


class CofreRaro(Cofre):
    def open(self) -> int:
        return 25
