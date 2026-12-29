
import asyncio
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


PROJECT_ROOT = Path(__file__).resolve().parent

server_params = StdioServerParameters(
    command=str(PROJECT_ROOT / "venv" / "Scripts" / "python.exe"),
    args=["-m", "src.server"],
    env={"PYTHONPATH": str(PROJECT_ROOT)}
)


async def main():

    print("\nConnecting to Cityflo MCP server...\n")

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("MCP CONNECTION: SUCCESS\n")

            response = await session.list_tools()

            print("AVAILABLE TOOLS:")

            for tool in response.tools:
                print(f"- {tool.name}")

            tool_names = [
                "get_data_quality_report",
                "get_otp_summary",
                "get_route_performance",
                "get_delay_analysis",
                "get_occupancy_analysis"
            ]

            print("\nTESTING ALL FIVE TOOLS:\n")

            for name in tool_names:

                try:
                    result = await session.call_tool(name, {})

                    print(f"\n{name}: MCP RESPONSE RECEIVED")

                    print(result.model_dump())

                except Exception as error:

                    print(f"\n{name}: FAILED")
                    print(type(error).__name__, str(error))

                print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())
