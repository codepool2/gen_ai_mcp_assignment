from langchain_core.messages import AIMessage
from langchain_core.tools import BaseTool
from langchain_mcp_adapters.resources import load_mcp_resources
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
import asyncio
from mcp.client.sse import sse_client

from client.get_llm_client import client


async def load_tools() -> ClientSession:
    async with sse_client("http://localhost:8000/sse") as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            return session


async def load_langchain_tools() -> list[BaseTool]:
    async with sse_client("http://localhost:8000/sse") as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            return tools


async def query(query_input: str):
    async with sse_client("http://localhost:8000/sse") as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            our_tools = {item.name: item for item in tools}
            llm_with_tools = client.bind_tools(tools)
            messages: AIMessage = llm_with_tools.invoke(query_input)
            for each_tool in messages.tool_calls:
                tool_to_invoke = our_tools[each_tool["name"]]
                args = each_tool["args"]
                result = await tool_to_invoke.ainvoke(args)
                return result

# async def get_file_content_from_repo(input_query:str):
#     async with sse_client("http://localhost:8000/sse") as (read, write):
#         async with ClientSession(read, write) as session:
#             await session.initialize()
#             tools = await load_mcp_tools(session)
#             our_tools = {item.name: item for item in tools}
#             llm_with_tools = client.bind_tools(tools)
#             messages: AIMessage = llm_with_tools.invoke(input_query)
#             for each_tool in messages.tool_calls:
#                 tool_to_invoke = our_tools[each_tool["name"]]
#                 args = each_tool["args"]
#                 result = await tool_to_invoke.ainvoke(args)
#                 print(result)
#                 return result
