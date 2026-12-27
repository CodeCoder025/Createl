from contextlib import AsyncExitStack #allows program to enter multiple asynchronous context managers simulatneously
from mcp import ClientSession #allows for commands to actually be executed in MCP app
from mcp.client.streamable_http import streamable_http_client #merely facilitates communication between program and MCP app

class FusionMCP:
    async def __aenter__(self): #executes automatically when program enters automatically into its asynchronous context manager
        self.stack = AsyncExitStack()
        read_stream, write_stream = (await self.stack.enter_async_context(
            streamable_http_client("http://127.0.0.1:27182/mcp")
        )) #establish input/output communication with mcp url endpoint
        self.session = await self.stack.enter_async_context(
            ClientSession(read_stream, write_stream)
        ) #establish connection with the actual MCP functionalities

        await self.session.initialize() #connection handshake

        return self

    async def __aexit__(self, a, b, c): #by default 3 arguments will be passed in to describe exit status
        await self.stack.aclose() #AsyncExitStack handles this

    async def list_tools(self):
        result = await self.session.list_tools() #this is standard syntax
        return result #dtype of json-like python object

    async def call_tool(self, tool_name, arguments):
        result = await self.session.call_tool(tool_name, arguments = arguments)
        return result

