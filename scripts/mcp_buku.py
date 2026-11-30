"""Read-only MCP tools for the local textbook page index (MCP SDK 2.x)."""
import asyncio
import json
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types
from indeks_buku import ROOT, search, page


async def list_tools(ctx, params):
    return types.ListToolsResult(tools=[
        types.Tool(name="search_book_pages", description="Cari teks lengkap buku Informatika VII–IX dan panduan; hasil memuat buku, halaman PDF, dan cuplikan. Pencarian kata BM25, bukan embedding.", input_schema={"type":"object","properties":{"query":{"type":"string"},"grade":{"type":"string"},"book":{"type":"string"},"limit":{"type":"integer","minimum":1,"maximum":50}},"required":["query"],"additionalProperties":False}),
        types.Tool(name="read_book_page", description="Baca teks satu halaman PDF dari buku yang diindeks. Periksa PDF asli untuk diagram/tabel dan nomor halaman tercetak.", input_schema={"type":"object","properties":{"book":{"type":"string"},"number":{"type":"integer","minimum":1}},"required":["book","number"],"additionalProperties":False}),
        types.Tool(name="book_index_status", description="Daftar sumber, jumlah halaman, halaman minim teks, dan status pembaruan graf konsep.", input_schema={"type":"object","properties":{},"additionalProperties":False})
    ])


async def call_tool(ctx, params):
    try:
        args = dict(params.arguments or {})
        if params.name == "search_book_pages":
            result = search(**args)
        elif params.name == "read_book_page":
            result = page(**args)
        elif params.name == "book_index_status":
            result = {"catalog": json.loads((ROOT / "katalog-buku.json").read_text(encoding="utf-8")),
                      "updates": json.loads((ROOT / "graphify-out/update-status.json").read_text(encoding="utf-8"))}
        else:
            raise ValueError("Unknown tool")
        return types.CallToolResult(content=[types.TextContent(type="text", text=json.dumps(result, ensure_ascii=False))])
    except (ValueError, TypeError, OSError) as error:
        return types.CallToolResult(content=[types.TextContent(type="text", text=str(error))], isError=True)


async def main():
    server = Server("spekat-buku", version="1.0.0", on_list_tools=list_tools, on_call_tool=call_tool)
    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
