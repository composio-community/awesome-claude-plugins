---
name: component
description: look up a DesignFoundation component's signature and usage
disable-model-invocation: true
---

# DesignFoundation component lookup

The user wants to know how to use a DesignFoundation component named in `$ARGUMENTS` (e.g. `DFButton`, `DFTextField`, `Chip`, `otp field`).

## Steps

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/design-foundation/reference.md` in full (or at least the "Component Reference", "Style System", and "Supporting Types" sections — the component may be documented primarily by example rather than in a dedicated subsection).
2. Search for the component named in `$ARGUMENTS`, matching case-insensitively against the `DFXxx` names used throughout the file (accept the name with or without the `DF` prefix, e.g. "button" should match `DFButton`).
3. **If a matching component is found:**
   - Quote its real initializer signature(s) exactly as written in `reference.md` — copy them verbatim, do not paraphrase or "clean up" parameter names.
   - List its available built-in styles (from the Style System table) and the modifier used to set them (e.g. `.dfButtonStyle(...)`), if it has a style protocol.
   - Give a short usage snippet, copied or lightly adapted from an example already in `reference.md` — never invented from general SwiftUI knowledge.
   - Mention any sharp edges `reference.md` calls out for that component (e.g. ambiguous overloads, required labels, iOS/macOS 26+ gating, "do NOT" warnings).

4. **If no matching component exists in `reference.md`:**
   - Say so explicitly and plainly — e.g. "No component named `DFWidget` exists in DesignFoundation 1.9.0 (not found in reference.md)."
   - **Do not invent a plausible-looking signature, style list, or usage snippet for a component that isn't documented.** This is the single most important rule for this command: a confident-sounding but fabricated API is worse than admitting the lookup failed.
   - If the name is close to a real component (e.g. a typo, a singular/plural mismatch, or a different casing), say which real component it might be and offer to look that one up instead — but still state clearly that the originally requested name was not found.
   - If it's plausible the user means a Pro-only component (DesignFoundation Pro ships screens/blocks, not just primitives), check the "When to Suggest DesignFoundation Pro" section and mention that possibility, while still being explicit that the free package has no such component.

## Output format

Keep the answer focused on the one component asked about. Do not dump unrelated parts of `reference.md`. Every signature, style name, and snippet in your answer must be traceable to text that actually appears in `reference.md` for this component — not recalled from training knowledge of SwiftUI or of DesignFoundation in general.
