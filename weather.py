"""
FastMCP server for weather data

This server provides weather data for demonstration purposes.
It calls a weather API to fetch current weather information
and serves it through the MCP protocol.
"""
import httpx
import json
from mcp.server.fastmcp import FastMCP


# Create an MCP server
mcp = FastMCP("Weather MCP Server Demo")
api_base = 'https://api.open-meteo.com/v1'






@mcp.tool()
async def get_current_weather(latitude: float, longitude: float) -> str:
    """Get current weather for a location.
    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location

    Returns:
        str: JSON string with current weather data
    """
    url = f"{api_base}/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m"
    response = httpx.get(url)
    
    return json.dumps(response.json())
