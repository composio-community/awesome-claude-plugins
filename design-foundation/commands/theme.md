---
name: theme
description: apply or explore a DesignFoundation theme preset
disable-model-invocation: true
---

# DesignFoundation theme

The user wants to explore or apply a DesignFoundation theme preset. The preset name (if any) is in `$ARGUMENTS`.

Read `${CLAUDE_PLUGIN_ROOT}/skills/design-foundation/reference.md`'s "Theming" section before doing anything else — it has the preset list, the exact modifiers (`.dfThemePreset(_:)`, `.dfTheme(_:)`), and the "Build a theme from tokens" example. Use that text verbatim for any code you write or quote; do not recall SwiftUI theming APIs from memory.

## Case 1: `$ARGUMENTS` is empty

List the 8 shipped presets with their one-line character, exactly as `reference.md` describes them (don't invent new descriptions):

- `.slate`
- `.aurora`
- `.copper`
- `.sage`
- `.garnet`
- `.midnight` — dark-mode-native teal preset (true-black/OLED-tuned dark variant)
- `.neumorph` — soft neumorphic indigo preset (low-contrast surfaces, large radii, diffuse shadows)
- `.ember` — bold energetic orange-red preset (tight radii, punchy shadows)

(`reference.md` doesn't spell out a one-line character for `.slate`, `.aurora`, `.copper`, `.sage`, or `.garnet` beyond the preset list itself — say so rather than inventing a description, and ask the user to pick based on name/vibe or by trying one with `.dfThemePreset(...)`.)

Then ask which fits the app, or offer to build a custom `DFTheme` from tokens instead.

## Case 2: `$ARGUMENTS` names one of the 8 presets

1. Find the project's scene root — the `App`/`WindowGroup` entry point (typically a `struct ... : App` with a `var body: some Scene` containing `WindowGroup`). Use `Glob`/`Grep` to locate it if it isn't already obvious from context.
2. Apply `.dfThemePreset(.<preset>)` to the root view inside that `WindowGroup`, following the exact usage shown in `reference.md`'s Theming section (e.g. `ContentView().dfThemePreset(.slate)`).
3. Show the user the diff/edit you made. If multiple `WindowGroup`s or scenes exist, ask which one is the primary scene rather than guessing, or apply it to all of them if the project structure makes that clearly correct.
4. Mention that `.dfThemePreset` resolves light/dark automatically from `@Environment(\.colorScheme)`, and that an explicit single `DFTheme` (not a light/dark pair) would use `.dfTheme(_:)` instead, per `reference.md`.

## Case 3: `$ARGUMENTS` says "custom" (or similar: "custom theme", "build my own", "from scratch")

Walk through building a `DFTheme` from tokens, following `reference.md`'s "Build a theme from tokens" example under Theming:

```swift
var custom = DFTheme(spacing: DFSpacingTokens(md: 20), radius: DFRadiusTokens(md: 12))
custom.colors.primary = .indigo
ContentView().dfTheme(custom)
```

Ask the user which token namespaces they want to customize (`colors`, `spacing`, `radius`, `typography`, `shadows`, `animation`, `components`, `materials` — each has a `.default`), help them fill in just the fields they care about, and apply the result with `.dfTheme(_:)` at the scene root. If they instead want to start from a preset and tweak only a couple of values, point them to `DFThemePreset(light:dark:)` (building a preset from two full themes) as shown in `reference.md`, rather than constructing everything from `DFTheme.default` by hand.

## General rules

- Every token name, modifier, and preset name you use must come from `reference.md` — if you're unsure a token exists, open the file and check rather than guessing.
- Don't claim a preset has a "character" beyond what the file actually documents.
