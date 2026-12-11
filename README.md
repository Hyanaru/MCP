# MCP visit lab

Public Model Context Protocol lab with its own fictional visit calendar. It does not connect to a booking product.

The demo date is **14 June 2026**: the morning slot has 8 places left out of 12, and the afternoon slot has 3 left out of 12.

## Start from an empty database

```powershell
docker compose down -v
docker compose up -d
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python mcp-client\client.py
```

The client lists the tools and calls `slots_for_date`. Database defaults are host `127.0.0.1`, port `3307`, database `visit_lab`, user `visitlab`, password `visitlab-demo`. Override them with `MCP_DB_HOST`, `MCP_DB_PORT`, `MCP_DB_NAME`, `MCP_DB_USER`, and `MCP_DB_PASSWORD`.

The server exposes `list_open_days`, `slots_for_date`, `reservations_for_date`, `reservation_counts`, the resource `reservations://latest`, and the prompt `visit_summary`. It does not read arbitrary files.

## Inspector

From the repository root, with the database running:

```powershell
npx @modelcontextprotocol/inspector .\.venv\Scripts\python mcp-server\server.py
```
