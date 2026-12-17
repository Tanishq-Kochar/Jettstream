"""FastAPI Control Plane & Guardrail Proxy."""

from __future__ import annotations

import os
from typing import Any, Dict

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="JettStream Guardrail Proxy", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DOWNSTREAM_MCP_URL = os.getenv("DOWNSTREAM_MCP_URL", "http://localhost:8001")


@app.get("/health")
async def health() -> Dict[str, str]:
    return {"status": "ok", "service": "guardrail-proxy"}


# TODO: Wire proxy tool-call route (JWT verify -> Kill Switch -> Rate Limit -> Clearance -> Forward -> Audit/SSE)
@app.post("/mcp/call")
async def proxy_tool_call(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {"status": "not_implemented", "received": payload}


# TODO: Implement SSE telemetry stream for dashboard
@app.get("/telemetry/stream")
async def telemetry_stream() -> Dict[str, str]:
    return {"status": "not_implemented"}


# TODO: Implement Global & Per-Agent Kill Switch API
@app.post("/control/kill-switch")
async def toggle_kill_switch(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {"status": "not_implemented", "received": payload}
