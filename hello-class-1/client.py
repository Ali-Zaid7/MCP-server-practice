import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


URL = 'http://localhost:8000/mcp'

async def main():
    async with streamable_http_client(URL) as (read_stream, write_stream):
        async with ClientSession(read_stream,write_stream) as client_session:
            await client_session.initialize()
            toools = await client_session.list_tools()
            print(tools)

    print("-"*75)

    async with streamable_http_client(URL) as (read_stream , write_stream,_):
        async with ClientSession(read_stream, write_stream) as client_session:
            await client_session.initialize()
            tools=await client_session.call_tool('get_weather', {"city": "Karachi"})
            print(tools)

asyncio.run(main())