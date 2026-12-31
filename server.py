from mcp.server import MCPServer

mcp = MCPServer("ci-triage")


@mcp.tool()
def say_hello(name: str) -> str:
    """say hello to someone"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
