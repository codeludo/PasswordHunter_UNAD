from abc import ABC, abstractmethod

class Cofre(ABC):

    def __init__(self):
        super().__init__()

    @abstractmethod
    def open(self) -> int:
        pass

    @abstractmethod
    def describe(self) -> str:
        """Every entity describe itself."""
        pass

    def __str__(self) -> str:
        return self.describe()
