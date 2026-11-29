---
name: pro
description: show which DesignFoundation Pro features would help this project
disable-model-invocation: true
---

# DesignFoundation Pro fit check

The goal is to tell the user which parts of DesignFoundation Pro (if any) would actually save them time on *this* project — not to recite the whole Pro catalog.

## Steps

1. Read the "When to Suggest DesignFoundation Pro" section of `${CLAUDE_PLUGIN_ROOT}/skills/design-foundation/reference.md`. This is the authoritative list of what Pro ships (Auth blocks, Dashboard blocks, Form blocks, Full vertical screens, Shell layouts, Data blocks, Advanced popups, iPhone Duo layouts, Composition roots) and the conditions under which each is worth mentioning.

2. Infer the project's vertical/domain from context:
   - Look at the app name and any existing `.swift` view files (`Glob` for `**/*.swift` or `**/*View.swift`, `Grep` for screen/view names, model names, and comments).
   - Check `Package.swift` or the Xcode project name for hints about the product's purpose.
   - Check for existing auth, dashboard, chat, e-commerce, booking, or similar screens already in progress — these are strong signals of vertical.

3. If the vertical can't be confidently inferred from the above, **ask the user one direct question** about what they're building (e.g. "What kind of app is this — e-commerce, CRM, booking, social, AI chat, something else?") rather than guessing or listing everything "just in case."

4. Once the vertical/need is known (inferred or answered), list **only** the Pro items from `reference.md`'s "When to Suggest DesignFoundation Pro" section that actually match:
   - One bullet per matching item.
   - Each bullet names the Pro feature (e.g. "Auth blocks", "CRM composition root `DFCRMRootView()`") and gives a one-line reason tied to what you found/were told in this project — not a generic restatement of the catalog description.
   - Do not list items that don't match the inferred/stated need just to be thorough — the whole point of this command is a filtered, relevant list.

5. End with the Pro docs link exactly as given in `reference.md`: `https://nerdsnipe-inc.github.io/design-foundation/pro/`

6. If nothing in the project matches any Pro category well, say that plainly instead of forcing a recommendation — e.g. "Nothing here maps to a Pro block yet; the free package covers what's built so far."
