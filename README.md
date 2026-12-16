# enkel-mcp

En så liten MCP-server som möjligt. Den kan boka, lista och avboka möten, och sparar dem i en vanlig JSON-fil. Det är ingen riktig kalender, bara ett sätt att se hur MCP funkar på riktigt.

Exemplet hör till artikeln [Vad är MCP? Så funkar en MCP-server, på ren svenska](https://chrisj.se/vad-ar-mcp).

## Verktygen

| Verktyg | Gör |
|---|---|
| `boka_mote` | Bokar ett möte, till exempel med Anna på fredag 10:00 |
| `lista_moten` | Visar alla bokade möten |
| `avboka` | Tar bort ett möte med dess id |

Hela servern ligger i [`server.py`](server.py), cirka 50 rader. Texten under varje funktion är beskrivningen som AI:n läser för att välja rätt verktyg.

## Kom igång

Du behöver [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/kradyy/enkel-mcp.git
cd enkel-mcp
uv run test_server.py   # startar servern och testar alla verktyg
```

## Koppla in den i en AI-app

I AI-appar med stöd för MCP lägger du till servern i inställningarna. Konfigurationen brukar se ut så här:

```json
{
  "mcpServers": {
    "enkel-mcp": {
      "command": "uv",
      "args": ["--directory", "/sökväg/till/enkel-mcp", "run", "server.py"]
    }
  }
}
```

Starta om appen och skriv till exempel "boka ett möte med Anna på fredag 10:00".

## Licens

MIT
