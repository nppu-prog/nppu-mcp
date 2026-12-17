---
name: video-subtitles-translate
description: >
  Add subtitles to videos, translate videos with dubbed audio, or generate talking-photo lip sync
  using NPPU MCP.
  触发词：视频加字幕、压制字幕、视频翻译、视频配音、多语言配音、照片说话、对口型、口型同步。
---

# NPPU Video Subtitles, Translation & Lip Sync (nppu.ai)

Use this skill for adding subtitles, translating videos with dubbing, and lip-sync generation via NPPU (`https://nppu.ai/mcp`).

## Prerequisites

Confirm that NPPU MCP tools (`search_tools`, `get_tool`, `create_task`, `wait_task`) are connected. If they are missing, stop immediately without fabricating results and show the user how to connect `nppu`:

1. If you previously added nppu manually, run: claude mcp remove nppu
2. Install the plugin: /plugin marketplace add nppu-prog/nppu-mcp then /plugin install nppu@nppu (or run: claude mcp add --transport http nppu https://nppu.ai/mcp)
3. Run /mcp, select nppu, and click Authenticate to sign in with your NPPU account.

## Workflow

1. **Select and inspect the tool**: Call `search_tools` for video subtitles, video translation, or lip sync, then call `get_tool` to check live supported languages, audio/video constraints, and current price. Never hardcode parameters or prices.
2. **Upload local files**: For local video, audio, or portrait files, call `get_upload_url`, upload with `curl`, and pass the returned URLs to `create_task`.
3. **Confirm key options**: Confirm target language or subtitle preferences if required by `get_tool` and not yet specified.
4. **Quote and confirm**: Call `create_task` and `wait_task` to get the live quote, report the exact price returned by the server, and wait for explicit user confirmation before calling `confirm_order`.
5. **Wait and deliver**: Poll `wait_task` until done and return the output video URL. If the server reports insufficient credits, state neutrally that the balance is insufficient and the task did not run, relaying only the server's response without adding top-up guidance.
