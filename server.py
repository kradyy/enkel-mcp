"""enkel-mcp: en liten MCP-server som bokar möten i en lokal JSON-fil.

Exempel till artikeln "Vad är MCP?" på chrisj.se. Kör: uv run server.py
"""
import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer

FIL = Path(__file__).with_name("moten.json")  # ponytail: en JSON-fil räcker som kalender för ett exempel
server = MCPServer("enkel-mcp")


def las() -> list[dict]:
    return json.loads(FIL.read_text()) if FIL.exists() else []


def spara(moten: list[dict]) -> None:
    FIL.write_text(json.dumps(moten, ensure_ascii=False, indent=2))


@server.tool()
def boka_mote(med: str, nar: str) -> str:
    """Boka ett möte. 'med' är vem mötet är med, 'nar' är dag och tid, till exempel 'fredag 10:00'."""
    moten = las()
    if any(m["nar"].lower() == nar.lower() for m in moten):
        return f"Det finns redan ett möte {nar}. Välj en annan tid."
    nytt = {"id": max((m["id"] for m in moten), default=0) + 1, "med": med, "nar": nar}
    spara(moten + [nytt])
    return f"Bokat: möte med {med} {nar} (id {nytt['id']})."


@server.tool()
def lista_moten() -> str:
    """Visa alla bokade möten."""
    moten = las()
    if not moten:
        return "Inga möten bokade."
    return "\n".join(f"{m['id']}: {m['med']}, {m['nar']}" for m in moten)


@server.tool()
def avboka(id: int) -> str:
    """Avboka ett möte med dess id (se lista_moten)."""
    moten = las()
    kvar = [m for m in moten if m["id"] != id]
    if len(kvar) == len(moten):
        return f"Hittade inget möte med id {id}."
    spara(kvar)
    return f"Möte {id} är avbokat."


if __name__ == "__main__":
    server.run()  # stdio: AI-appen startar servern och pratar med den via in- och utdata
