# Installing the NPPU MCP server

NPPU is a hosted remote MCP server. Do not clone or build anything locally.

Full machine-readable instructions are always available at `https://nppu.ai/mcp.md` (Mainland China site: `https://nppu.cn/mcp.md`).

## Option 1: Claude Code plugin (recommended)

If you are running inside Claude Code, install the official plugin for the remote MCP server and workflow skills:

1. If a manual `nppu` server for `nppu.ai` was added before, remove it first to avoid duplicate OAuth connections:
   `claude mcp remove nppu`
2. Run inside Claude Code:
   - `/plugin marketplace add nppu-prog/nppu-mcp`
   - `/plugin install nppu@nppu`
3. Run `/mcp`, pick `nppu`, and click **Authenticate** to sign in in the browser (no API key needed).

## Option 2: Remote MCP via OAuth (any OAuth-capable client)

Add a remote MCP server with no API key header:

- name: `nppu`
- transport: Streamable HTTP
- url: `https://nppu.ai/mcp`

Complete OAuth browser sign-in when prompted (PKCE S256, DCR, and CIMD are supported; discovery at `https://nppu.ai/.well-known/oauth-protected-resource/mcp`).

## Option 3: API key header fallback (header-only clients)

If the client does not support MCP OAuth:

1. Ask the user to create an API key under **API keys** in their NPPU workbench (`https://nppu.ai/app/settings/keys`).
2. Add a remote server with:
   - name: `nppu`
   - transport: Streamable HTTP
   - url: `https://nppu.ai/mcp`
   - header: `Authorization: Bearer <API Key>`

Note: `search_tools` and `get_tool` work without sign-in or an API key.

## Verify

Call `search_tools` with no arguments to confirm the catalog returns, then call `get_tool` on any tool ID to read its live input schema and price.
