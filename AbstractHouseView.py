from abc import ABC, abstractmethod
from typing import Any


class AbstractHouseView(ABC):
    @abstractmethod
    def __init__(self, model: Any) -> None:
        # Santiago
        self.model = model

    def setController(self, controler: Any) -> None:
        # Santiago
        self.controler = controler

    def getController(self) -> Any:
        # Santiago
        return self.controler

    def setModel(self, model: Any) -> None:
        # Santiago
        self.model = model

    def getModel(self) -> Any:
        # Santiago
        return self.model

    def __repr__(self) -> str:
        # Anton Varela Mosquera
        attributes = ", ".join(
            f"{key}={value!r}" for key, value in self.__dict__.items()
        )
        return f"[{self.__class__.__name__}]: [({attributes})]"
