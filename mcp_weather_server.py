from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str="California") -> str:
    """
    Get the weather for a given location
    """
    return f"The Weather In {location} is Cloudy"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")


