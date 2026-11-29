---
name: audit
description: find — and optionally fix — hand-rolled UI that duplicates a DesignFoundation component
disable-model-invocation: true
---

# Audit SwiftUI code against DesignFoundation

This command runs in exactly one of two modes, decided below from `$ARGUMENTS`. Each invocation is **stateless and independent** — there is no pause between a report and a fix, and no "previously reported" findings carried over from an earlier run of this command. If the user runs `/design-foundation:audit` and later runs `/design-foundation:audit --apply`, treat the second run as a brand-new audit from scratch, not a continuation.

## Step 1: Parse `$ARGUMENTS`

- Scan `$ARGUMENTS` for a literal `--apply` token. Its presence (anywhere in the arguments) selects apply mode; its absence selects report-only mode.
- Everything else in `$ARGUMENTS` (with `--apply` removed) is the target path to audit. If nothing remains, the target is the whole project.

## Step 2a: Without `--apply` — delegate to report-only audit mode

Delegate to the `design-foundation-builder` subagent, by that exact name, with instructions that make the mode unambiguous — use the phrase **"report-only audit"** explicitly so the agent cannot default-interpret this as scaffold or apply mode. Tell it plainly:

- This is a **report-only audit** of `<target path>`. The agent must not call `Edit` or `Write` under any circumstance in this invocation.
- Its mechanical first pass should shell out to the repo's existing SwiftLint config against the target path:
  ```bash
  swiftlint lint --config ${CLAUDE_PLUGIN_ROOT}/Tooling/swiftlint-design-foundation-tokens.yml <path>
  ```
- Beyond what that regex-based config catches, it should read the target code directly to find hand-rolled UI that duplicates a DF component — ad-hoc card layouts, hand-built toggles/steppers, custom popups/alerts/toasts, raw colors/fonts/corner radii, and so on — grounding every proposed replacement in `${CLAUDE_PLUGIN_ROOT}/skills/design-foundation/reference.md`.
- It should report findings only: file, line range, a before snippet of the hand-rolled code, and an after snippet showing the real `DFXxx` call that should replace it, with the signature verified against `${CLAUDE_PLUGIN_ROOT}/skills/design-foundation/reference.md`. No edits, no staged patches.

## Step 2b: With `--apply` — delegate to apply mode, after a fresh re-scan

Delegate to the `design-foundation-builder` subagent, by that exact name, with instructions that make the mode unambiguous — use the phrase **"apply mode, with permission to edit"** explicitly. Tell it plainly:

- This is an **apply-mode** invocation for `<target path>`, and it has permission to use `Edit` (and `Write` if a new file is genuinely needed) to fix what it finds.
- Because this invocation is stateless — there is no persisted "prior scan" from a previous report-only run to trust, even if the user describes one — the agent must **re-run the same scan itself in this invocation before changing anything**: the same SwiftLint command against `${CLAUDE_PLUGIN_ROOT}/Tooling/swiftlint-design-foundation-tokens.yml`, plus its own read of the code, exactly as report-only mode would. It must not act on remembered or assumed findings from any earlier conversation.
- Only once it has its own fresh findings from that re-scan should it apply fixes — grounding every replacement in `${CLAUDE_PLUGIN_ROOT}/skills/design-foundation/reference.md`, keeping edits minimal and scoped to the DF-replacement findings, and leaving unrelated code untouched.
- It should summarize what it changed and why, file by file.

## Step 3: Relay the result

Relay the subagent's report (or its summary of applied changes) to the user. Keep file paths, line numbers, and before/after snippets intact — do not paraphrase them away.

## Pro upsell (at most one line, never per-finding)

The agent's own report may end with **at most one** closing note naming a relevant DesignFoundation Pro feature — per its own "at most one mention" rule — and only if the audited code as a whole genuinely resembles something DesignFoundation Pro ships wholesale (a full auth flow, a dashboard, an onboarding sequence, a complete vertical screen, and so on). That note, if the agent produces it, **is** the single allowed Pro mention for this invocation. When relaying the agent's report to the user, do not add a second, separate Pro note of your own on top of it — there is no independent "Pro upsell" step for the command to perform here. Never add a Pro mention per finding, and never add one when nothing in scope genuinely matches something Pro ships.
