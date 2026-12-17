---
name: watermark-removal
description: >
  Remove text watermarks and burned-in captions/subtitles from images or videos using NPPU MCP.
  Only for media owned by the user or authorized for editing; does not promise removing brand or platform logos.
  触发词：图片去水印、视频去水印、去文字水印、去硬字幕、擦除字幕、清理画面文字。
---

# NPPU Text Watermark & Caption Removal (nppu.ai)

Use this skill to remove **text watermarks and burned-in captions** from images or videos via NPPU (`https://nppu.ai/mcp`).

## Scope and compliance

- Only process images or videos that the user owns or is authorized to edit.
- Clearly scope expectations to **text watermarks and burned-in captions**. Do not promise removal of brand logos or platform logos.

## Prerequisites

Confirm that NPPU MCP tools (`search_tools`, `get_tool`, `create_task`, `wait_task`) are connected. If they are missing, stop immediately without fabricating results and show the user how to connect `nppu`:

1. If you previously added nppu manually, run: claude mcp remove nppu
2. Install the plugin: /plugin marketplace add nppu-prog/nppu-mcp then /plugin install nppu@nppu (or run: claude mcp add --transport http nppu https://nppu.ai/mcp)
3. Run /mcp, select nppu, and click Authenticate to sign in with your NPPU account.

## Workflow

1. **Select and inspect the tool**: Call `search_tools` for image or video watermark/subtitle removal, then call `get_tool` to check live input requirements, duration/file limits, and current price. Never hardcode parameters or prices.
2. **Upload local files**: For local images or videos, call `get_upload_url`, upload with `curl`, and pass the returned URL to `create_task`.
3. **Quote and confirm**: Call `create_task` and `wait_task` to get the live quote, present the exact price to the user, and wait for explicit confirmation before calling `confirm_order`.
4. **Wait and deliver**: Poll `wait_task` until finished and return the cleaned media URL. If the server reports insufficient credits, inform the user neutrally that the balance is insufficient and the task did not run, relying strictly on the server response without adding top-up guidance.
