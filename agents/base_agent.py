from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.memory = []

    @abstractmethod
    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        pass

    def log(self, message: str):
        self.memory.append(message)
        print(f"[{self.name}] {message}")
