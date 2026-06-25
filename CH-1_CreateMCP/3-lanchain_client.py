from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def main():


  # create an instance of multiserverclinet
  client = MultiServerMCPClient(
{
    "data_fetch_mcp_stdio": {
        "transport": "stdio",
        "command": r"E:\AIML\MCP_Masterclass\.venv\Scripts\python.exe",
        "args": [
            r"E:\AIML\MCP_Masterclass\CH-1_CreateMCP\first_mcp_server.py"
        ]
    }
}
)

  # list the tools
  tools= await client.get_tools()
  print("available tools:", tools)


if __name__ == "__main__":
  asyncio.run(main())
