---
source: https://docs.grok.com/build/agents-window/guides/designers
---

# Grok Build for designers

Designers build functional prototypes, ship small UI fixes, and create internal tools; Figma and design-system rules connect designs to code.

## Signature / Usage

Encode the design system in `.cursor/rules/design-system.mdc`:

```text
# Design System Rules

## Components
- Use components from @/components/ui for all UI elements
- Never create custom buttons, inputs, or modals - use the design system
- Import icons from @/components/icons

## Tokens
- Use CSS variables for colors: var(--color-primary), var(--color-surface)
- Use spacing scale: var(--space-1) through var(--space-8)
- Typography: use text-body, text-heading, text-caption classes

## Patterns
- Cards use 16px padding and 8px border radius
- Forms use 24px vertical spacing between fields
- Modals are max 480px wide on desktop

## Files to reference
- src/components/ui/Button.tsx (canonical button implementation)
- src/styles/tokens.css (all design tokens)
```

## Notes

- Prototypes: describe what to build, view it in the integrated browser, iterate with follow-up prompts. Plan Mode (`Shift+Tab`) helps structure complex prototypes.
- The Figma plugin (linked to cursor.com/marketplace/figma in the source) lets Grok Build reference frames, extract design tokens, and generate code. It can also create and write Figma files and, using the `/figma-generate-library` skill, create new components from an existing codebase.
- Small fixes (spacing, color, copy) are shipped as PRs that engineers review.
- Getting started without a local environment: Cloud Agents plus the Slack integration; for more control use the full Agents Window with the integrated browser.
- Community MCP servers: the source points to cursor.directory.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; the `/figma-generate-library` skill and rules are Grok Build features.
- Source: https://docs.grok.com/build/agents-window/guides/designers (retrieved 2026-12-07)

## Related

- [Product managers](./product-managers.md)
- [Rapid prototyping](./prototyping.md)
- [Slack integration](../integrations/slack.md)
