"""Startar servern som en riktig MCP-klient gör (stdio) och testar verktygen. Kör: uv run test_server.py"""
import asyncio
import sys
from pathlib import Path

from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp import ClientSession


async def main() -> None:
    Path(__file__).with_name("moten.json").unlink(missing_ok=True)
    params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py"))])
    async with stdio_client(params) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        namn = sorted(t.name for t in (await s.list_tools()).tools)
        assert namn == ["avboka", "boka_mote", "lista_moten"], namn
        text = lambda res: res.content[0].text
        assert "Bokat" in text(await s.call_tool("boka_mote", {"med": "Anna", "nar": "fredag 10:00"}))
        assert "redan" in text(await s.call_tool("boka_mote", {"med": "Bo", "nar": "Fredag 10:00"}))
        assert "Anna" in text(await s.call_tool("lista_moten", {}))
        assert "avbokat" in text(await s.call_tool("avboka", {"id": 1}))
        assert "Inga" in text(await s.call_tool("lista_moten", {}))
    Path(__file__).with_name("moten.json").unlink(missing_ok=True)
    print("OK: alla verktyg funkar")


asyncio.run(main())
