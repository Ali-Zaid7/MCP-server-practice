from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="hello-mcp" , stateless_http=True)

@mcp.tool(name='get_weather_city', description="Search the Temperature of the city.")
def get_weather(city:str = "Karachi") ->str :
    return f"The weather of {city} is 3500degree Celcius!"

mcp_app = mcp.streamable_http_app()

