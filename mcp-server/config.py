"""Local demo database settings. Override with MCP_DB_* if needed."""

import os

DB_HOST = os.environ.get("MCP_DB_HOST", "127.0.0.1")
DB_PORT = int(os.environ.get("MCP_DB_PORT", "3307"))
DB_NAME = os.environ.get("MCP_DB_NAME", "visit_lab")
DB_USER = os.environ.get("MCP_DB_USER", "visitlab")
DB_PASSWORD = os.environ.get("MCP_DB_PASSWORD", "visitlab-demo")
