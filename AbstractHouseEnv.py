from abc import ABC, abstractmethod
from typing import Any


class AbstractHouseEnv(ABC):
    @abstractmethod
    def __init__(self, model: Any) -> None:
        self.model = model

    def setView(self, view: Any) -> None:
        # Santiago
        self.view = view

    def getView(self) -> Any:
        # Santiago
        return self.view

    def setModel(self, model: Any) -> None:
        # Santiago
        self.model = model

    def getModel(self) -> Any:
        # Santiago
        return self.model

    def __repr__(self) -> str:
        # Santiago
        attributes = ", ".join(
            f"{key}={value!r}" for key, value in self.__dict__.items()
        )
        return f"{self.__class__.__name__}({attributes})"
