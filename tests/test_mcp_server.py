import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from incidentops.mcp.config import MCPConfig
from incidentops.mcp.registry import TOOLS

def test_discovery_and_invalid_arguments():
    async def run():
        config=MCPConfig()
        async with stdio_client(StdioServerParameters(command=config.command,args=list(config.args))) as (r,w):
            async with ClientSession(r,w) as session:
                await session.initialize()
                assert {t.name for t in (await session.list_tools()).tools} == TOOLS
                assert (await session.call_tool("get_cpu_metrics", {"scenario":"invalid"})).isError
    asyncio.run(run())
