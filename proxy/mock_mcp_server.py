"""Simulated FS + SQL MCP server for local testing."""

from __future__ import annotations

from typing import Any, Dict

from fastapi import FastAPI

app = FastAPI(title="Mock Downstream MCP Server", version="0.1.0")


@app.get("/health")
async def health() -> Dict[str, str]:
    return {"status": "ok", "service": "mock-mcp-server"}


# TODO: Implement simulated FS, SQL, and HTTP MCP tool handlers
@app.post("/tools/{tool_name}")
async def execute_tool(tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "tool": tool_name,
        "status": "stub_executed",
        "arguments": arguments,
    }
