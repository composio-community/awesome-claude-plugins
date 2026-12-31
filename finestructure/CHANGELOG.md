# Changelog

## 0.2.0

### Added

- Setup guide for connecting any MCP client to the Fine Structure server, with exact Cline settings, browser sign-in, and a token for clients without OAuth.
- The skill now covers agents: creating them, giving them recurring work, reading their conversations, approvals, and WhatsApp to the owner.
- A troubleshooting table.

### Changed

- `/deploy` opens an empty app for a project that already has code, so porting it does not start an AI build or use build credits.
- The README and plugin descriptions start with agents.

### Fixed

- The skill named a tool that cannot restore an earlier version over MCP. It now uses `list_saved_versions`, `preview_saved_version` and `restore_file_from_version`.
- The skill no longer gives a tool count or lists media tools as always available. They appear only when the connection was given media permissions.

## 0.1.0

- First release: `/deploy`, `/fs-status`, `/fs-domain` and the Fine Structure skill.
