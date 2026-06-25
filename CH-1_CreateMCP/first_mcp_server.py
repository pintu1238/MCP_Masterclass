# This mcp server will run locally by using stdio

from fastmcp import FastMCP

# create an instace of fastmcp
mcp= FastMCP()


@mcp.tool()
# create the function
def fetch():
  # '''Use this tool to fetch data from a source'''
  # simulate fetching data from a source
  # you can make some api callls
  return {"data": "Hello, MCP!"}

@mcp.tool()
def process():
  # '''Use this tool to fetch data from a source'''
  # simulate processing the fetched data
  
  # You can perform some data transformation here..
  return {"preprossed_data": "data has been processed"}


if __name__ == "__main__":
  mcp.run(transport="stdio")



