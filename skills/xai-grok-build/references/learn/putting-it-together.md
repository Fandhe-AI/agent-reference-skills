---
source: https://docs.grok.com/build/agents-window/learn/putting-it-together
---

# Putting it all together

End-to-end example: adding discount codes to an unfamiliar ecommerce codebase by exploring, planning, debugging, reviewing, and capturing a rule.

## Signature / Usage

The plan (Plan Mode, `Shift+Tab`):

```markdown
# Discount codes

## Overview
Add discount code support to checkout. Users enter a code, the system validates it, and the discount is applied to the order total before tax.

## Approach
- Add DiscountService with validation logic (expiry, usage limits)
- Modify PricingService.calculateTotal() to accept optional discount
- Add discount code input to OrderSummary component
- Add /api/discount/validate endpoint

## Tasks
- [ ] Create discount_codes table migration
- [ ] Create DiscountService with applyDiscount()
- [ ] Add discount step to PricingService.calculateTotal()
- [ ] Add code input UI to OrderSummary component
- [ ] Add /api/discount/validate route
- [ ] Write tests for all discount types and edge cases
```

The rule captured at the end:

```text
# Pricing rules

- Apply percentage discounts before fixed-amount discounts
- Order total must never go below $0
- See src/services/PricingService.ts for the canonical calculation pattern
```

## Notes

- Steps: (1) understand the codebase, (2) plan the feature and click Build, (3) debug a failing edge case (stacking percentage and fixed discounts), (4) review and test with self-review and optional cloud agents for edge cases, (5) write a rule.
- Remove steps that are too ambitious for a first iteration and focus on the core flow.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this is a Grok Build course chapter.
- Source: https://docs.grok.com/build/agents-window/learn/putting-it-together (retrieved 2026-12-07)

## Related

- [Customizing agents](./customizing-agents.md)
- [Learn overview](./overview.md)
