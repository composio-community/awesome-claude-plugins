---
name: superagent-memory
description: Use SuperAgent's local memory and lossless archive tools (memory, memory_search, history) to persist durable facts and recover archived details.
---

# SuperAgent memory

SuperAgent exposes three MCP tools in this plugin:

- `memory` — store and curate durable facts, decisions, constraints, tasks and failed attempts (insert/update/merge/invalidate/archive/supersede/retrieve).
- `memory_search` — full-text search over stored memory records.
- `history` — search and retrieve original archived messages and tool outputs losslessly.

Use `memory` to keep Goals, In Progress tasks (with a stable `task_id`), user constraints and key decisions current.
Use `memory_search` for records not already in the injected memory block, and `history` when an old tool output was compressed to an archive note.
Memory and archive data stay local in SQLite; no network calls or telemetry are made.
