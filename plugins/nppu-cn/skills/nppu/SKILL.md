---
name: nppu
description: >
  Use NPPU remote MCP tools for pay-per-use AI image and video processing: product white background,
  e-commerce image sets, background swap, virtual try-on, text watermark and caption removal,
  subtitles, video translation, lip sync, AI image/video generation, and 4K upscaling.
  触发词：NPPU、AI修图、白底主图、电商套图、商品换背景、虚拟试穿、去文字水印、去硬字幕、视频加字幕、视频翻译配音、对口型、AI生图、AI生视频、4K超分。
---

# NPPU Remote MCP Workflow (nppu.cn)

Follow this workflow whenever the user asks for AI image or video processing with NPPU (`https://nppu.cn/mcp`).

## 1. Check MCP availability first

Verify that NPPU MCP tools (`search_tools`, `get_tool`, `create_task`, `wait_task`) are available in the current session.

If NPPU tools are **not** available, stop immediately. Do not fabricate outputs or pretend the task ran. Give the user these setup steps:

1. Add the MCP server: claude mcp add --transport http nppu-cn https://nppu.cn/mcp (or install the plugin: /plugin marketplace add nppu-prog/nppu-mcp then /plugin install nppu-cn@nppu; if you previously added nppu.cn manually, run claude mcp remove nppu-cn first).
2. Run /mcp, select nppu-cn, and click Authenticate to sign in with your NPPU phone account.

## 2. Always fetch live tool specs and prices

Never hardcode tool parameters, duration limits, or prices. Always:

1. Call `search_tools` with a concise query matching the user's goal.
2. Call `get_tool` on the chosen tool ID to read the current input schema, supported options, and live price.

## 3. Handle local files before creating a task

If the user provides a local file path instead of a public URL:

1. Call `get_upload_url`.
2. Upload the file using the returned `curl` command.
3. Pass the resulting file URL into `create_task`.

## 4. Quote and confirm before paying

1. Call `create_task` with validated inputs, then call `wait_task` to retrieve the live quote.
2. Present the server's exact quoted price to the user and wait for explicit confirmation before proceeding.
3. Once the user confirms, follow the `next` field returned by the server (call `confirm_order` for credit-paid orders, then continue polling with `wait_task` until the task finishes).

## 5. Insufficient credits and errors

- If the server reports insufficient credits, state neutrally that the account balance is not enough and the task was not run, relaying the server's message as-is. Do not add recharge instructions or payment links.
- Never retry a failed paid call silently; relay the server's status and refund note from `wait_task` or `list_orders`.
- If the user has an unused paid entitlement, check `list_entitlements` and use `use_entitlement` rather than creating a duplicate paid order.
