# JettStream Mini — Agentic Guardrail Proxy & Control Plane

Initial project scaffold for the JettStream Security guardrail proxy, mock MCP server, adversarial red-team harness, and Next.js control plane dashboard.

## Architecture

```text
+-------------------+       1. Tool Call + Short-Lived JWT       +---------------------------------------+
|  AI Agent / MCP   | -----------------------------------------> |      FastAPI Guardrail Proxy          |
|      Client       |                                            |  - Verify Agentic JWT & Scopes        |
+-------------------+                                            |  - Check Global/Agent Kill Switch     |
                                                                 |  - Sliding-Window Rate Limit (429)    |
+-------------------+       4. SSE Telemetry Stream              |  - Pydantic Clearance & Arg Guard     |
| Next.js Dashboard | <----------------------------------------- |  - Blueprint Drift & FinOps Meter     |
| (Blueprints, Logs,|                                            +---------------------------------------+
|  Kill Switch)     |                                                   |                         |
+-------------------+                                    2. Verified    |                         | 3. Blocked
                                                            Forward     v                         v (403/429)
                                                            +-----------------------+   +-------------------+
                                                            | Downstream MCP Server |   | Structured Audit  |
                                                            | (SQL, FS, HTTP Tools) |   | Log (SQLite/PG)   |
                                                            +-----------------------+   +-------------------+
```

## Structure

- `proxy/` — FastAPI guardrail proxy, identity, clearance engine, telemetry, and mock MCP server
- `redteam/` — Pytest adversarial agent harness
- `dashboard/` — Next.js + TypeScript + Tailwind control plane UI
- `docker-compose.yml` — Local multi-service orchestration
