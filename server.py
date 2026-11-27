
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("demo-server")

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two integers and return the result."""
    return a + b

@mcp.tool()
def word_count(text: str) -> int:
    """Count the number of words in a given text."""
    return len(text.split())

@mcp.tool()
def reverse_string(s: str) -> str:
    """Reverse the given string."""
    return s[::-1]

@mcp.resource("greeting://{name}")
def greet(name: str) -> str:    
    """Return a greeting message for the given name."""
    return f"Hello, {name}! Welcome to the demo server."


if __name__ == "__main__":
    mcp.run()
