from mcp.server.mcpserver import MCPServer
 
 
def register(mcp: MCPServer) -> None:
    @mcp.resource("greeting://{name}")
    def get_greeting(name: str) -> str:
        """Return a friendly greeting for the given name."""
        name = name.strip()
        if not name:
            raise ValueError("name must not be empty")
        return f"Hello, {name}! Welcome to the MCP demo server."