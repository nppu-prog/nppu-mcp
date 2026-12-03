# Installing the NPPU MCP server

NPPU is a hosted remote MCP server. Do not clone or build anything.

1. Ask the user for their NPPU API key (created at https://nppu.ai/app/). If they have none, `search_tools` and `get_tool` still work without it.
2. Add a remote server to the MCP settings:
   - name: `nppu`
   - transport: Streamable HTTP
   - url: `https://nppu.ai/mcp`
   - header: `Authorization: Bearer <API key>`
3. Verify by calling `search_tools` with no arguments; it should return the list of tools with prices.
