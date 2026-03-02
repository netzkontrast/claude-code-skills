import json
import os
import sys
import asyncio

def call_mcp_tool(server_command, server_args, server_env, tool_name, tool_arguments):
    """
    A basic synchronous client that invokes an MCP server with a specific tool call via stdin/stdout jsonrpc.
    """
    from mcp.client.stdio import stdio_client, StdioServerParameters
    from mcp.client.session import ClientSession

    async def _run():
        params = StdioServerParameters(
            command=server_command,
            args=server_args,
            env={**os.environ, **server_env}
        )
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.call_tool(tool_name, arguments=tool_arguments)
                return result

    return asyncio.run(_run())
