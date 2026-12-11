"""List the lab capabilities and run the availability search shown in the portfolio."""

import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _text(result):
    chunks = []
    for block in getattr(result, "content", []) or []:
        chunks.append(getattr(block, "text", str(block)))
    return "\n".join(chunks)


async def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    server = os.path.join(root, "mcp-server", "server.py")
    parameters = StdioServerParameters(command=sys.executable, args=[server], env=os.environ.copy(), cwd=root)
    async with stdio_client(parameters) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            resources = await session.list_resources()
            prompts = await session.list_prompts()
            names = sorted(tool.name for tool in tools.tools)
            print("Tools:", ", ".join(names))
            print(f"Resources: {len(resources.resources)}")
            print(f"Prompts: {len(prompts.prompts)}")
            result = await session.call_tool("slots_for_date", {"date": "2026-06-14"})
            text = _text(result)
            print(text)
            compact = text.replace(" ", "")
            if '"seats_remaining":8' not in compact or '"seats_remaining":3' not in compact:
                print("Availability result did not match the demo dataset.", file=sys.stderr)
                sys.exit(1)
            required = {"list_open_days", "slots_for_date", "reservations_for_date", "reservation_counts"}
            if not required.issubset(names):
                print("Missing expected tools.", file=sys.stderr)
                sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
