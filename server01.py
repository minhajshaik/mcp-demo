#
import logging
import sys

from mcp.server.mcpserver import MCPServer
from tools import math_tools, text_tools
from tools import weather_tools
from resources import greetings

#Logs go to stderr. Never log to stdout in a stdio server, because stdout carries the protocal.
logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("demo-server")

mcp = MCPServer("demo-server")

math_tools.register(mcp)
text_tools.register(mcp)
greetings.register(mcp)
weather_tools.register(mcp)
if __name__ == "__main__":
    mcp.run()