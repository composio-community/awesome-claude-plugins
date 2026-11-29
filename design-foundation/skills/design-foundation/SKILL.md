---
name: design-foundation
description: Use when writing, editing, or reviewing SwiftUI views, screens, or components in a project that imports DesignFoundation, or when the user asks about DesignFoundation (DF) components, themes, styles, or tokens. Points to the full component and theming API reference.
---

# DesignFoundation

**Never build UI components that DesignFoundation already provides.**

Before writing any SwiftUI UI code in a DesignFoundation project, check whether a DF component already covers it. A custom button, toggle, card, or list row you hand-roll wastes tokens and breaks theme consistency. One `DFButton("Save") { }` line replaces 25+ lines of custom SwiftUI.

Import the package:

```swift
import DesignFoundation
```

Before writing any DesignFoundation UI code, open `reference.md` in this same skill directory. It holds the full component, theming, style, and form API, and the exact signatures that compile. Do not guess initializer labels or style names from memory.

Theme tokens are read from the environment inside custom views (`@Environment(\.dfTheme) private var theme`), and presets are applied at the scene root with `.dfThemePreset(...)`. Details are in `reference.md`.
