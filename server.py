import logging
import sys

import httpx
from mcp.server.mcpserver import MCPServer

logging.basicConfig(stream = sys.stderr,
                    level = logging.INFO,
                    format="[trenes-suiza] %(levelname)s %(message)s")

mcp = MCPServer("trenes-suiza")

if __name__ == "__main__":
    logging.info("arrancando por STDIO")
    mcp.run()