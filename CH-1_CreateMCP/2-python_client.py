import os
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client
import asyncio
import os

mcp_server_script = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "first_mcp_server.py"
)
print(f"Starting MCP server from script: {mcp_server_script}")

server_params= StdioServerParameters(
  command="python",
  args=[str(mcp_server_script)],
  env= {}
)

# create the mcp_client session
async def main():
  async with stdio_client(server_params) as (read, write):
    async with ClientSession(read, write) as session:
      await session.initialize()

      # fetch the toool
      tools= await session.list_tools()
      print("available tools:", tools)


if __name__ == "__main__":
  asyncio.run(main())
