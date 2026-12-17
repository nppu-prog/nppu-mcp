---
name: product-images
description: >
  Process e-commerce and product photos with NPPU MCP: pure white background product shots,
  background replacement, virtual try-on, model swap, and multi-angle e-commerce image sets.
  触发词：商品白底主图、抠图白底、商品图换背景、场景换背景、虚拟试穿、模特换装、AI换模特、电商套图、商品展示图。
---

# NPPU Product Images (nppu.cn)

Use this skill for product photography, catalog visuals, white-background cutouts, background swaps, virtual try-on, and e-commerce image sets via NPPU (`https://nppu.cn/mcp`).

## Prerequisites

Confirm that NPPU MCP tools (`search_tools`, `get_tool`, `create_task`, `wait_task`) are connected. If they are missing, stop immediately without fabricating results and show the user how to connect `nppu-cn`:

1. Add the MCP server: claude mcp add --transport http nppu-cn https://nppu.cn/mcp (or install the plugin: /plugin marketplace add nppu-prog/nppu-mcp then /plugin install nppu-cn@nppu; if you previously added nppu.cn manually, run claude mcp remove nppu-cn first).
2. Run /mcp, select nppu-cn, and click Authenticate to sign in with your NPPU phone account.

## Workflow

1. **Discover the right tool**: Call `search_tools` (for example: white background, background replace, virtual try-on, or e-commerce image set), then call `get_tool` to inspect live parameters, aspect/size options, and current price. Never guess parameter names or prices.
2. **Upload local images**: If the user gives local image paths, call `get_upload_url`, upload via `curl`, and use the returned URLs.
3. **Clarify missing inputs**: Ask only for required fields from `get_tool` (such as target scene description, garment image, or model photo) that the user has not provided.
4. **Quote and confirm**: Call `create_task` and `wait_task` to obtain the live quote, report the exact price returned by the server, and wait for the user's explicit confirmation before calling `confirm_order`.
5. **Deliver results**: Poll `wait_task` until completion and return the output image URLs. If the server reports insufficient credits, inform the user neutrally that the current balance is insufficient and the task was not run, following the server response without adding top-up guidance.
