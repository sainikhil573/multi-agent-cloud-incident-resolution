from typing import Protocol

class Provider(Protocol):
    def diagnose(self, metrics: dict, logs: list[str]) -> dict: ...
