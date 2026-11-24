from mcp.server import MCPServer

# Initialize MCPServer
mcp = MCPServer("fontys-mcp")


if __name__ == "__main__":
    # Start the server on http://localhost:8000/mcp
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
