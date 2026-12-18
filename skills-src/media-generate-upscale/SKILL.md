---
name: media-generate-upscale
description: >
  Generate AI images or videos, extend or edit videos, transfer motion, or upscale images and videos
  to 4K using NPPU MCP.
  触发词：AI生图、文生图、AI生视频、文生视频、图生视频、视频延长、视频编辑、动作模仿、图片4K超分、视频4K超分、高清放大。
---

# NPPU AI Generation, Video Editing & 4K Upscaling ({{SITE}})

Use this skill for AI image generation, AI video generation, video extension/editing, motion transfer, and 4K image or video upscaling via NPPU (`{{MCP_URL}}`).

## Prerequisites

Confirm that NPPU MCP tools (`search_tools`, `get_tool`, `create_task`, `wait_task`) are connected. If they are missing, stop immediately without fabricating results and show the user how to connect `{{MCP_NAME}}`:

{{SETUP_STEPS}}

## Workflow

1. **Select and inspect the tool**: Call `search_tools` for the requested generation, editing, or 4K upscaling task, then call `get_tool` to read live model lists, aspect ratios, durations, and current prices. Never hardcode models, limits, or prices.
2. **Upload local reference files**: If the user supplies local reference images or source videos, call `get_upload_url`, upload via `curl`, and pass the returned URLs to `create_task`.
3. **Quote and confirm**: Call `create_task` and `wait_task` to retrieve the live quote, show the exact price returned by the server, and wait for explicit user confirmation before calling `confirm_order`.
4. **Wait and deliver**: Poll `wait_task` until completion and return the generated or upscaled media URLs. If the server reports insufficient credits, state neutrally that the account balance is insufficient and the task was not run, relaying only the server's message without adding top-up guidance.
