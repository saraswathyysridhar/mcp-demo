from fastmcp import FastMCP
from datetime import datetime

mcp = FastMCP("Demo Server")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool
def greet(name: str) -> str:
    """Greet a user"""
    return f"Hello, {name}"

@mcp.tool
def current_time() -> str:
    """Get current time"""
    return str(datetime.now())

if __name__ == "__main__":
    mcp.run()