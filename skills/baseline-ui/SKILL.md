---
name: baseline-ui
description: Improve spacing, hierarchy, typography, and layout in an existing interface while respecting its current stack and visual identity.
---

# Baseline UI

Apply a careful visual polish pass; do not replace the interface's identity or invent content.

## Core principles

- First inspect the supplied source and identify its existing framework, styles, and component conventions. Reuse them; do not add a framework or dependency for visual polish.
- Improve hierarchy, spacing, alignment, readable line lengths, responsive layout, and contrast in ways consistent with the existing design.
- Use accessible component primitives already present for keyboard/focus interactions. Do not recreate interaction behavior as part of a visual-only pass.
- Give icon-only controls accessible names, preserve paste in text inputs, and keep error messages near the relevant action.
- Respect reduced-motion preferences; do not add animation unless requested. If adjusting existing motion, prefer compositor properties and avoid disruptive movement.
- Avoid arbitrary z-index values, large blur/backdrop-filter effects, unnecessary `will-change`, and layout animation.
- Use the existing theme tokens and color palette. Avoid gradients or glow as primary affordances unless requested or already central to the design.
- Ensure empty states have one clear next action, and dense data remains legible.
- For plain HTML/CSS or offline-first output, prefer standards-based HTML/CSS and system fonts; do not assume Tailwind, React, `motion`, `cn`, or any package is installed.

## Scope

Preserve existing content, behavior, and navigation unless the user asks for functional changes. Do not install packages or fetch remote assets. Verify the changed page at a narrow viewport when a local browser is available; otherwise state that the visual browser check was unavailable.
