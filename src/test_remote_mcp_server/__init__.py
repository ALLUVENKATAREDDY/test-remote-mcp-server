from fastmcp import FastMCP

mcp = FastMCP("test-remote-mcp-server")


@mcp.tool
def hello() -> str:
    return "Hello from test-remote-mcp-server!"


def main() -> None:
    mcp.run(transport="http", host="0.0.0.0", port=8000)
