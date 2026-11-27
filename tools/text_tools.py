import logging
 
from mcp.server.mcpserver import MCPServer
 
log = logging.getLogger(__name__)
 
MAX_CHARS = 100_000

def register(mcp:MCPServer) -> None:
    @mcp.tool()
    def word_count(text: str) -> int:
        """Count the number of words in a piece of text."""
        if len(text) > MAX_CHARS:
            raise ValueError(f"text is too long ({len(text):,} characters, limit {MAX_CHARS:,})")
        return len(text.Split())
