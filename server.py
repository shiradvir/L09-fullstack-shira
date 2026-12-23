import os
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

# מגדירים שרת MCP על 127.0.0.1:8000 בנתיב /mcp
# ומאפשרים גם כותרות Host חיצוניות (לצורך מנהרה של Cloudflare בהמשך)
mcp = FastMCP(
    "Demo MCP Server",
    host="127.0.0.1",
    port=8000,
    streamable_http_path="/mcp",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=False
    ),
)

@mcp.tool()
def identify() -> dict:
    """Returns the owner name from OWNER_NAME env var and server type."""
    owner = os.environ.get("OWNER_NAME", "Unknown")
    print(f"[TOOL CALL] identify() -> owner={owner}")
    return {
        "owner": owner,
        "server": "demo server",
    }

@mcp.tool()
def get_reading_list() -> list[str]:
    """Returns 3 made-up book titles."""
    books = [
        "The Tunnel Beneath the Cloud",
        "Echoes of Localhost 8000",
        "A Field Guide to Imaginary APIs",
    ]
    print(f"[TOOL CALL] get_reading_list() -> returned {len(books)} books")
    return books

if __name__ == "__main__":
    print("Starting MCP server on http://127.0.0.1:8000/mcp ...")
    mcp.run(transport="streamable-http")
