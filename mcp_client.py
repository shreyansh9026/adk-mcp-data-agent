import sys
import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def fetch_tool_result(tool_name: str, args_str: str) -> str:
    # Parse arguments
    args = json.loads(args_str)
    
    # Connect to local python MCP server running via stdio
    server_params = StdioServerParameters(
        command="python",
        args=["mcp_server.py"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize connection to the server
            await session.initialize()
            
            # Call the desired tool over MCP
            result = await session.call_tool(tool_name, arguments=args)
            
            # The result from mcp format should only contain one text block currently
            return result.content[0].text

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python mcp_client.py <tool_name> <json_args>")
        sys.exit(1)
        
    tool_name = sys.argv[1]
    args_str = sys.argv[2]
    
    # Run loop and print out exactly what came back from MCP for the stdout capture
    try:
        output = asyncio.run(fetch_tool_result(tool_name, args_str))
        print(output)
    except Exception as e:
        print(f"Error calling MCP Tool: {e}")
        sys.exit(1)
