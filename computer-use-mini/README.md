# Computer Use Mini

Official Claude plugin package for [Computer Use Mini](https://joenayer.github.io/computer-use-mini/) (`mini-mcpd`), a single-binary Rust Streamable HTTP MCP server for local computer use, signed-in Chrome automation, persistent terminals, atomic filesystem edits, and non-focus-stealing desktop control on Linux, Windows, and macOS.

## Install This Plugin

Install directly in Claude Code from the repository marketplace:

```text
/plugin install computer-use-mini --marketplace joenayer/computer-use-mini
```

## What This Plugin Includes

- **Skill (`skills/computer-use-mini/SKILL.md`)**: Teaches Claude how to operate the 21 `computer-use-mini` Streamable HTTP MCP tools efficiently, including incremental `browser_snapshot(since="latest")` diffs, `shell_exec` vs. persistent `pty_start` sessions, `desktop_observe`, and human takeover safety.

## Connecting Your Computer Use Mini Server

This directory plugin ships skills and guidance only and does not launch a local stdio process. To connect Claude to your own `mini-mcpd` instance over Streamable HTTP:

1. Install and initialize `mini-mcpd` on your host machine by following the official installation guide:
   https://github.com/joenayer/computer-use-mini#quick-start
2. Run the onboarding wizard (`mini-mcpd --init`) and copy your generated single-link Streamable HTTP MCP URL (`mini-mcpd --print-url`), or configure your client using the step-by-step Claude setup instructions:
   https://github.com/joenayer/computer-use-mini/blob/main/docs/CLIENTS.md
3. Add the Streamable HTTP URL as a custom MCP connector in Claude.ai, Claude Desktop, or Claude Code.

## Links

- Homepage: https://joenayer.github.io/computer-use-mini/
- Repository: https://github.com/joenayer/computer-use-mini
- Security & Threat Model: https://github.com/joenayer/computer-use-mini/blob/main/SECURITY.md
- License: MIT OR Apache-2.0
