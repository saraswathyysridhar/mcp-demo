import asyncio
from fastmcp import Client

async def main():
    async with Client("server.py") as client:

        result1 = await client.call_tool(
            "add",
            {"a": 5, "b": 10}
        )
        print(result1.data)

        result2 = await client.call_tool(
            "greet",
            {"name": "Sara"}
        )
        print(result2.data)

        result3 = await client.call_tool(
            "current_time",
            {}
        )
        print(result3.data)

        result4 = await client.call_tool(
            "get_weather",
            {}
        )
        print(result4.data)

asyncio.run(main())