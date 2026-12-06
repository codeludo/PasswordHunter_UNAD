from abc import ABC, abstractmethod

class Cofre(ABC):

    @abstractmethod
    def open(self) -> int:
        pass
