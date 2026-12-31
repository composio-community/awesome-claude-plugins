# SuperAgent-Claude

**A 2027 gift to humanity by Gökhan Çava.**

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

SuperAgent for **Claude Code** — a local-first memory and lossless archive plugin (MCP server + lifecycle hooks + skill) for Claude Code sessions.

- `memory` — store and curate durable facts, decisions, constraints, tasks and failed attempts with scope, trust/provenance, versions, pinning, dedupe, supersede/invalidate/archive.
- `memory_search` — full-text search (SQLite FTS5) over stored memory records.
- `history` — search and retrieve original archived messages and tool outputs losslessly.
- Hooks (`SessionStart`, `UserPromptSubmit`, `PostToolUse`, `Stop`, `SessionEnd`) journal prompts, inject a small project-scoped memory block, archive tool outputs, track touched files and verify memory on session end.
- A `superagent-memory` skill documents when to use the tools.

**No second LLM. No embeddings. No network calls. No telemetry. Zero runtime dependencies.** Data lives locally in SQLite under `~/.superagent/engine` (override with `ADAPTIVE_MEMORY_DIR` / `SUPERAGENT_DIR`).

Main project (OpenCode plugin + shared core): [byjameson/SuperAgent](https://github.com/byjameson/SuperAgent). DeepSeek Harness sibling: [byjameson/SuperAgent-DSH](https://github.com/byjameson/SuperAgent-DSH).

## Install

In Claude Code:

```text
/plugin marketplace add byjameson/SuperAgent-Claude
/plugin install superagent@superagent-marketplace
```

Or from the shell:

```sh
claude plugin install superagent --marketplace byjameson/SuperAgent-Claude
```

Or from a local clone / development checkout:

```sh
git clone https://github.com/byjameson/SuperAgent-Claude
claude --plugin-dir ./SuperAgent-Claude
```

Restart Claude Code or run `/reload-plugins` after installing. Review hooks/plugins with `/plugin` or `/hooks`.

## Layout

```text
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   marketplace catalog (plugin source "./")
.mcp.json                         stdio MCP server using ${CLAUDE_PLUGIN_ROOT}
hooks/hooks.json                  SessionStart, UserPromptSubmit, PostToolUse, Stop, SessionEnd
skills/superagent-memory/SKILL.md usage skill for the memory/history tools
dist/core/                        shared SuperAgent core (SQLite/FTS5 memory, archive, journal, checkpoints)
dist/adapters/claude/             Claude Code hook CLI + MCP stdio server
```

## Configuration

Configuration is read from `<dataDir>/config.json` (see the main repository's [`examples/config.json`](https://github.com/byjameson/SuperAgent/blob/main/examples/config.json)) or `ADAPTIVE_MEMORY_CONFIG`. Data dir defaults to `~/.superagent/engine`; set `ADAPTIVE_MEMORY_DIR` in the environment or in `.mcp.json`/hooks for a custom location.

## Limitations

- Claude Code hooks can add context but cannot rewrite the outgoing request or replace native compaction (unlike the OpenCode plugin's context compiler and deterministic compaction replacement). This adapter focuses on durable memory, lossless archive and recall.
- MCP tool calls use the latest hook session context stored in the shared database; concurrent Claude Code sessions can share it.
- Hook commands and the MCP server require `node` on `PATH` (Node.js >= 24 recommended; core uses `node:sqlite`). The bundled `dist/` is compiled JS — no build step is needed.

## Privacy and safety

- Local SQLite only; no network calls or telemetry from the core or adapter.
- Archive is lossless by default; enable `retention.redactSecrets` in config for pattern-based secret redaction at ingest.
- The database and plain backups are not encrypted; use OS disk encryption for at-rest protection.
- Memory/tool writes cannot self-assign user/project trust or pin records without grounding in an original user message or archived output.

## License

MIT — see [`LICENSE`](LICENSE).

**SuperAgent-Claude** — a 2027 gift to humanity by [Gökhan Çava](https://github.com/byjameson).
