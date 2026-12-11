"""MCP visit lab server. Run from the repository root with Python."""

import tools.availability  # noqa: F401
import tools.reservations  # noqa: F401
import resources.reservations_resource  # noqa: F401
import prompts.visit_prompts  # noqa: F401
from app import mcp


if __name__ == "__main__":
    mcp.run()
