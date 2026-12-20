import asyncio
from MCP_Client.mcp_connection import FusionMCP

async def test():
    async with FusionMCP() as fusion:
        tools = await fusion.list_tools()
        print(tools)

asyncio.run(test())