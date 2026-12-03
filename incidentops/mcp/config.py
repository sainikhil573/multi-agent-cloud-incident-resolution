from dataclasses import dataclass
import sys

@dataclass(frozen=True)
class MCPConfig:
    command: str = sys.executable
    args: tuple[str, ...] = ("-m", "incidentops.mcp.server")
    timeout: float = 10.0
    attempts: int = 2

    def __post_init__(self):
        if not 0 < self.timeout <= 60 or not 1 <= self.attempts <= 3:
            raise ValueError("Invalid MCP retry or timeout configuration")
