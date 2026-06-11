from fastmcp import FastMCP
from datetime import datetime
import requests

mcp = FastMCP("Demo Server")


@mcp.tool
def add(a: int, b: int) -> int:
    return a + b


@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}"


@mcp.tool
def current_time() -> str:
    return str(datetime.now())


@mcp.tool
def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=12.97&longitude=77.59&current=temperature_2m,wind_speed_10m"

    response = requests.get(url)
    data = response.json()

    return {
        "temperature": data["current"]["temperature_2m"],
        "wind_speed": data["current"]["wind_speed_10m"]
    }


if __name__ == "__main__":
    mcp.run()