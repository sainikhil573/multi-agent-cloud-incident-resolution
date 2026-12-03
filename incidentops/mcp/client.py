"""Local stdio MCP client. One session per read-only batch."""
import asyncio
import json
import logging
from time import monotonic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from .config import MCPConfig
from .exceptions import DiagnosticError, InvalidEvidence, ToolRejected, TransportFailure
from .registry import arguments, validate

logger = logging.getLogger("incidentops.mcp")

def decode(result):
    if result.isError:
        raise ToolRejected("Server rejected diagnostic call")
    payload = getattr(result, "structuredContent", None)
    if payload is None:
        try:
            if len(result.content) != 1 or result.content[0].type != "text":
                raise ValueError()
            payload = json.loads(result.content[0].text)
        except (ValueError, AttributeError, TypeError):
            raise InvalidEvidence("Malformed MCP response") from None
    return payload

class DiagnosticClient:
    def __init__(self, config=None):
        self.config = config or MCPConfig()

    async def _batch(self, requests):
        params = StdioServerParameters(command=self.config.command, args=list(self.config.args))
        async with asyncio.timeout(self.config.timeout):
            async with stdio_client(params) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    discovered = set()
                    page = await session.list_tools()
                    discovered.update(t.name for t in page.tools)
                    # Server has a small fixed catalog; unexpected pagination fails closed.
                    if getattr(page, "nextCursor", None):
                        raise ToolRejected("Unexpected paginated tool catalog")
                    if any(name not in discovered for name, _ in requests):
                        raise ToolRejected("Requested tool unavailable")
                    output = {}
                    for name, args in requests:
                        start = monotonic()
                        result = await session.call_tool(name, args)
                        output[name] = validate(name, decode(result), args)
                        logger.info("tool=%s outcome=success duration_ms=%.1f", name, (monotonic()-start)*1000)
                    return output

    async def acall_many(self, names, scenario):
        requests = [(name, arguments(name, {"scenario":scenario})) for name in names]
        if not requests or len({name for name,_ in requests}) != len(requests):
            raise ToolRejected("Empty or duplicate tool batch")
        for attempt in range(1, self.config.attempts+1):
            try:
                return await self._batch(requests)
            except DiagnosticError:
                raise
            except ExceptionGroup as exc:
                # AnyIO task groups can wrap exceptions raised inside a session.
                def find(group):
                    for error in group.exceptions:
                        if isinstance(error, DiagnosticError): return error
                        if isinstance(error, ExceptionGroup):
                            found = find(error)
                            if found: return found
                    return None
                failure = find(exc)
                if failure: raise failure from None
                logger.warning("MCP transport failure attempt=%d type=%s", attempt, type(exc).__name__)
            except Exception as exc:
                logger.warning("MCP transport failure attempt=%d type=%s", attempt, type(exc).__name__)
            if attempt < self.config.attempts:
                await asyncio.sleep(0.1 * attempt)
        raise TransportFailure("MCP diagnostic transport unavailable")

    def call_many(self, names, scenario):
        # Sync graph nodes execute in worker threads under FastAPI.
        # Async callers should use acall_many instead.
        return asyncio.run(self.acall_many(names, scenario))
