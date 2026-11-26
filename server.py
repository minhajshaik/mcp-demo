
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("demo-server")

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two integers and return the result."""
    return a + b

if __name__ == "__main__":
    mcp.run()
