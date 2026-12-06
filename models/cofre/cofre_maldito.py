from models.cofre import Cofre


class CofreMaldito(Cofre):
    def open(self) -> int:
        return -20