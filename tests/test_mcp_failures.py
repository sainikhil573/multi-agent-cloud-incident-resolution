import asyncio
import pytest
from incidentops.mcp.client import DiagnosticClient
from incidentops.mcp.config import MCPConfig
from incidentops.mcp.exceptions import TransportFailure, ToolRejected
from incidentops.graph import build_graph

def test_retry_exhaustion(monkeypatch):
    client=DiagnosticClient(MCPConfig(attempts=2))
    calls=[]
    async def fail(requests):
        calls.append(1)
        raise TimeoutError()
    monkeypatch.setattr(client,"_batch",fail)
    with pytest.raises(TransportFailure):
        client.call_many(("get_cpu_metrics",),"cpu")
    assert len(calls)==2

def test_nonretryable(monkeypatch):
    client=DiagnosticClient()
    calls=[]
    async def fail(requests):
        calls.append(1)
        raise ToolRejected("Unavailable")
    monkeypatch.setattr(client,"_batch",fail)
    with pytest.raises(ToolRejected):
        client.call_many(("get_cpu_metrics",),"cpu")
    assert len(calls)==1

def test_real_connection_failure():
    client=DiagnosticClient(MCPConfig(command="incidentops-no-such-executable",attempts=1,timeout=2))
    with pytest.raises(TransportFailure):
        client.call_many(("get_cpu_metrics",),"cpu")

def test_failure_escalates():
    class Broken:
        def call_many(self,names,scenario):
            raise TransportFailure("offline")
    result=build_graph(diagnostic_client=Broken()).invoke({"scenario":"memory"})
    assert result["escalated"] and result["action"]=="escalate"
    assert result["diagnostic_errors"]==["TransportFailure","TransportFailure"]
