from mcp.server.fastmcp import FastMCP
from .core import evidence
server=FastMCP('incident-diagnostics')
@server.tool()
def get_metrics(scenario: str) -> dict:
    return evidence(scenario)['metrics']
@server.tool()
def get_logs(scenario: str) -> list[str]:
    return evidence(scenario)['logs']
if __name__=='__main__': server.run(transport='stdio')
