from abc import ABC, abstractmethod
from app.core.models import AgentFinding

class Agent(ABC):
    name: str

    @abstractmethod
    def run(self, context: dict) -> list[AgentFinding]:
        raise NotImplementedError
