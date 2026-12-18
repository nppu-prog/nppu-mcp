# NPPU MCP Server & Claude Code Plugin

[NPPU](https://nppu.ai/?utm_source=github&utm_medium=readme&utm_campaign=nppu-mcp) is a hosted remote MCP server that gives your AI agent pay-per-use AI image and video tools: image generation, video generation, white-background product images, e-commerce image sets, background swap, virtual try-on, text watermark and caption removal, 4K upscaling, subtitles, video translation, lip sync, motion transfer, and more.

- **MCP URL:** `https://nppu.ai/mcp` (Streamable HTTP)
- **Auth:** OAuth 2.1 browser sign-in (no API key needed). API key header (`Authorization: Bearer <API key>`) is also supported as a fallback. `search_tools` and `get_tool` work without sign-in.
- **Pricing:** pay per task, quoted before every run via `get_tool`. No subscription. Failed or timed-out tasks are refunded automatically.
- **Registry:** [`ai.nppu/mcp`](https://registry.modelcontextprotocol.io/v0/servers?search=ai.nppu/mcp) in the official MCP Registry
- **Docs:** [nppu.ai/agents](https://nppu.ai/agents?utm_source=github&utm_medium=readme&utm_campaign=nppu-mcp) · Machine-readable setup: [nppu.ai/mcp.md](https://nppu.ai/mcp.md)

This repository holds the Claude Code plugin marketplace (`nppu` and `nppu-cn`), workflow skills, client setup instructions, config examples, and the Registry `server.json`. The MCP server is hosted — there is nothing to build or run locally.

## Quick start

### Claude Code (recommended)

Install the official plugin to add the remote MCP server together with built-in workflow skills:

```text
/plugin marketplace add nppu-prog/nppu-mcp
/plugin install nppu@nppu
```

Or add the remote MCP server without the plugin:

```bash
claude mcp add --transport http nppu https://nppu.ai/mcp
```

Then run `/mcp`, select `nppu`, and click **Authenticate** to sign in with your NPPU account in the browser.

> **Avoid duplicate connections:** If you previously ran `claude mcp add` for `nppu.ai`, run `claude mcp remove nppu` before installing the plugin to prevent OAuth registration conflicts.

### Claude (claude.ai & Claude Desktop)

1. Open the prefilled link: [Add NPPU to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=NPPU&connectorUrl=https%3A%2F%2Fnppu.ai%2Fmcp) — or go to **Settings → Connectors → Add custom connector** and enter `https://nppu.ai/mcp`.
2. Click **Add**, then **Connect** to sign in with your NPPU account in the browser.

Free plans include 1 custom connector. Team and Enterprise admins add custom connectors in organization settings.

### Cursor

Add to `.cursor/mcp.json` in your project, or `~/.cursor/mcp.json` globally — see [examples/cursor.json](examples/cursor.json):

```json
{
  "mcpServers": {
    "nppu": {
      "url": "https://nppu.ai/mcp"
    }
  }
}
```

Save and follow the OAuth sign-in prompt. For older versions that only accept request headers, create an API key in your [NPPU workbench](https://nppu.ai/app/settings/keys?utm_source=github&utm_medium=readme&utm_campaign=nppu-mcp) and add `"headers": { "Authorization": "Bearer YOUR_API_KEY" }`.

### Codex

```bash
codex mcp add nppu --url https://nppu.ai/mcp
codex mcp login nppu
```

Or configure `~/.codex/config.toml` — see [examples/codex.toml](examples/codex.toml) (includes an API key environment variable fallback).

### Gemini CLI

```bash
gemini mcp add --transport http nppu https://nppu.ai/mcp
```

### VS Code

```bash
code --add-mcp '{"name":"nppu","type":"http","url":"https://nppu.ai/mcp"}'
```

Authorize via OAuth on your first tool call.

### Other apps (Streamable HTTP & API key fallback)

Any client that supports Streamable HTTP (MCP 2025-03-26 or later) works with `https://nppu.ai/mcp`. Use OAuth if supported; otherwise create an API key under **API keys** in your [NPPU workbench](https://nppu.ai/app/settings/keys?utm_source=github&utm_medium=readme&utm_campaign=nppu-mcp) and send `Authorization: Bearer YOUR_API_KEY`:

```bash
curl -s https://nppu.ai/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## Mainland China (`nppu.cn`)

> 国内站（`https://nppu.cn`）与国际站账号及余额独立，使用手机号登录与人民币体系。

- **MCP 地址**：`https://nppu.cn/mcp`（接入页：[nppu.cn/agents](https://nppu.cn/agents)，机器可读说明：[nppu.cn/mcp.md](https://nppu.cn/mcp.md)）
- **Claude Code**：
  - 方式 A（直接添加 MCP 服务，无需拉取 GitHub 仓库）：
    ```bash
    claude mcp add --transport http nppu-cn https://nppu.cn/mcp
    ```
  - 方式 B（安装国内站插件，内置工作流 Skill）：
    ```text
    /plugin marketplace add nppu-prog/nppu-mcp
    /plugin install nppu-cn@nppu
    ```
  - 添加后运行 `/mcp`，选中 `nppu-cn` 点击 **Authenticate**，使用 NPPU 手机号登录授权。
  - **避坑提示**：如此前手动添加过 `nppu.cn` 连接，装插件前请先执行 `claude mcp remove nppu-cn`（如曾用 `nppu` 添加过也一并移除），避免双连接冲突。
- **Cursor / Codex / Gemini CLI / VS Code / TRAE / CodeBuddy**：将服务器名设为 `nppu-cn`、地址设为 `https://nppu.cn/mcp`；仅支持请求头的客户端可在 `https://nppu.cn/app/settings/keys` 生成 API Key 并携带 `Authorization: Bearer YOUR_API_KEY`。

## Included workflow skills

The `nppu` and `nppu-cn` Claude Code plugins bundle five thin skills that always fetch live schemas and prices from the server before running:

| Skill | Covers |
|---|---|
| `nppu` | General routing, live tool discovery, local file upload, quote confirmation, and async polling |
| `product-images` | White-background product shots, background replacement, virtual try-on, e-commerce image sets |
| `watermark-removal` | Image and video text watermark and burned-in caption removal (owned or authorized media only; brand logos excluded) |
| `video-subtitles-translate` | Video subtitles, video translation with dubbing, and lip sync |
| `media-generate-upscale` | AI image generation, AI video generation/editing/extension/motion transfer, and 4K upscaling |

## Try it

Ask your agent in plain language:

> Remove the background from this product photo, place it on pure white with a natural shadow, and return a clean high-res image.

Your agent searches the catalog, checks the live quote via `get_tool`, asks you to confirm before running, waits for the result, and returns the files.

## MCP tools

| Tool | What it does | Auth required |
|---|---|---|
| `search_tools` | Search NPPU's AI tools; returns IDs, summaries, and live prices | No |
| `get_tool` | Input format, supported options, and live price of one tool | No |
| `get_balance` | Check your NPPU credit balance | Yes |
| `get_upload_url` | Get an upload URL and `curl` command for a local file | Yes |
| `create_task` | Place an order; returns `preparing` right away | Yes |
| `confirm_order` | Confirm and pay a quoted order from your NPPU credits | Yes |
| `wait_task` | Wait for the quote, payment confirmation, and final result | Yes |
| `pay_order` | Get a fresh payment link for an API-key order when payment is needed | Yes |
| `list_orders` | List recent orders | Yes |
| `list_entitlements` | List paid tasks that have not run yet | Yes |
| `use_entitlement` | Run a paid entitlement without paying again | Yes |

Every response includes a `next` field telling the agent what to do next.

## AI tools available

Live pricing for every tool is returned by `get_tool` and `search_tools` (no hardcoded prices in this table).

| Tool ID | Title |
|---|---|
| `image-generate` | AI Image Generator |
| `video-generate` | AI Video Generator |
| `product-white-bg` | White Background Product Image |
| `ecommerce-image-set` | E-commerce Image Set |
| `image-background-replace` | Product Background Replacement |
| `image-virtual-try-on` | Virtual Try-On |
| `image-character-swap` | Image Model Swap |
| `event-poster` | Event Poster Maker |
| `image-watermark-remove` | Image Text Watermark Remover |
| `image-upscale-4k` | Image 4K Upscale |
| `image-layer-split` | Image Layer Splitter |
| `video-extend` | AI Video Extender |
| `video-edit` | AI Video Editor |
| `video-background-replace` | Video Background Replacement |
| `product-link-video-ad` | Product Link to Video |
| `photo-lipsync` | Talking Photo (Lip Sync) |
| `video-motion-control` | Motion Transfer |
| `video-character-swap` | Video Character Swap |
| `video-translate` | Video Translation & Dubbing |
| `video-subtitle` | Add Subtitles to Video |
| `video-watermark-remove` | Video Text Watermark & Caption Remover |
| `video-upscale-4k` | Video 4K Upscale |

The catalog grows over time; call `search_tools` for the latest list. New tools appear automatically without reinstalling.

## Billing, safety and refunds

- Every task is quoted before it runs.
- **OAuth connections:** Orders placed by an authorized AI assistant are paid from your NPPU credits only. Your card is never charged and no other payment is started; if you don't have enough credits, the task does not run.
- **API key fallback:** If your account has enough credits, they are deducted directly; otherwise the assistant receives a payment link or QR code and the task runs only after you pay.
- **Automatic refunds:** Failed or timed-out tasks are refunded automatically.
- **Revoke anytime:** Disconnect any assistant at any time under **Authorized apps** in your [NPPU workbench](https://nppu.ai/app/settings/apps?utm_source=github&utm_medium=readme&utm_campaign=nppu-mcp).

## Support

- Website: [nppu.ai](https://nppu.ai/?utm_source=github&utm_medium=readme&utm_campaign=nppu-mcp)
- Email: support@nppu.ai
- Issues: open one in this repository
