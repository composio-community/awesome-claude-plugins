---
name: computer-use-mini
description: Operate a connected Computer Use Mini (mini-mcpd) Streamable HTTP MCP server efficiently across signed-in Chrome, shell, persistent PTYs, atomic filesystem tools, and non-focus-stealing desktop GUI automation with safe human takeover.
---

# Computer Use Mini Workflow

Use this skill whenever the `computer-use-mini` Streamable HTTP MCP server is connected and you need to inspect or control the user's browser, files, terminal, or desktop.

## 1. Orient Once Per Host

- Call `about_this_machine` first on an unfamiliar host to learn the OS, available tool groups, and protected-infrastructure guardrails.
- Use `system_info` when you need live CPU, RAM, disk, listening ports, services, or container state.
- Combine independent read calls or multi-step pipelines with `batch` to minimize round-trips.

## 2. Signed-In Chrome Automation (Fast & Low-Token)

- List or open tabs with `browser_tabs` before interacting. Agent tabs run inside isolated color-coded Tab Groups without stealing window focus.
- Capture page state with `browser_snapshot` (ARIA + DOM semantic refs `[N]` and cross-origin iframe refs `[f<id>:<N>]`).
- **Always use incremental diffs after the first snapshot**: pass `since="latest"` to `browser_snapshot(since="latest")` after clicks, fills, or navigations. This returns only what changed (~65 tokens) instead of re-sending the entire DOM.
- Prefer semantic refs in `browser_act` (`click`, `fill`, `select`, `press_key`, `wait_for`) over raw coordinates. Fall back to `browser_snapshot(mode="hybrid")` (Set-of-Mark screenshot) only when visual layout or canvas elements require pixel inspection.
- Use `browser_inspect` for clean page text, `fast_fetch`, console/network logs, or cookies, and `browser_eval` for async JavaScript or authenticated same-session fetches.

## 3. Shell vs. Persistent PTYs

- Use `shell_exec` for stateless, short-lived commands (builds, tests, git, package checks, one-shot scripts).
- Use `pty_start`, `pty_io`, and `pty_manage` for interactive or long-running processes: SSH sessions, REPLs (`python3`, `psql`), TUIs, or dev servers that must stay alive across tool calls.
- Prefer `fs_read`, `fs_edit`, `fs_write`, `fs_search`, and `fs_list` over shell `cat`/`sed`/`grep`. `fs_edit` performs atomic search-and-replace with a unified diff and `rollback_id` for safe undo.

## 4. Non-Focus-Stealing Desktop Automation

- Inspect native windows and controls with `desktop_observe` (`windows`, `apps`, `window`, `hybrid`, `zoom`, `screen`) before clicking or typing.
- Execute UI interactions with `desktop_act` (single action or `steps[]` with observation) so background automation does not hijack the user's active window.
- Use `desktop_clipboard` for clean multi-line paste transfers instead of slow character-by-character typing.

## 5. Human Takeover & Double-Escape Safety

- **Never guess credentials, bypass CAPTCHAs, or auto-approve irreversible actions** (payments, account deletions, destructive infra commands).
- Whenever a page hits 2FA, a login screen, a CAPTCHA, or a human-only confirmation, call `browser_act(action="ask_user", message="...")` with a clear explanation of what the user should complete.
- Respect user takeover immediately:
  - In Chrome, the user can click **Take control** on the floating Control Pill to pause automation and click **Done** when ready to hand back.
  - Across desktop and browser sessions, pressing **Escape twice** acts as an immediate safety abort/pause for the user.
- After any human takeover or pause, never reuse stale refs—call `browser_snapshot` (or `desktop_observe`) fresh to re-sync with the current state before taking the next action.
