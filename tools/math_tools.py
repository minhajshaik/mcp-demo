import logging
 
from mcp.server.mcpserver import MCPServer
 
log = logging.getLogger(__name__)
 
MAX_ABS_VALUE = 1_000_000_000
 
 
def register(mcp: MCPServer) -> None:
    @mcp.tool()
    def add_numbers(a: int, b: int) -> int:
        """Add two integers and return the result."""
        for name, value in (("a", a), ("b", b)):
            if abs(value) > MAX_ABS_VALUE:
                raise ValueError(f"{name} is too large (limit is {MAX_ABS_VALUE:,})")
        log.debug("add_numbers called with a=%s, b=%s", a, b)
        return a + b
 
    @mcp.tool()
    def divide_numbers(a: float, b: float) -> float:
        """Divide a by b. Returns an error if b is zero."""
        if b == 0:
            raise ValueError("Cannot divide by zero. Choose a non-zero value for b.")
        return a / b