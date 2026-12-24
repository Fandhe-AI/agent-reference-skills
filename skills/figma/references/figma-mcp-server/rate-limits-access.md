# Rate Limits & Access

Who can use the Figma MCP server and how often, by plan and seat.

## Signature / Usage

```
# Check which account, plans, and seats the agent is using
whoami
```

## Options / Props

| Seat | Starter | Professional | Organization | Enterprise |
|------|---------|--------------|--------------|------------|
| View, Collab | Up to 20 per month | Up to 20 per month | Up to 20 per month | Up to 20 per month |
| Full | — | Up to 5,000 per day | Up to 7,500 per day | Up to 10,000 per day |
| Dev | — | Up to 200 per day | Up to 200 per day | Up to 600 per day |

Education plans have the same limits as the Professional plan: up to 5,000 tool calls per day for Full seats and 200 per day for Dev seats.

## Notes

- Rate limits apply to tools that read data from Figma. Exempt tools include those that write to Figma files: `add_code_connect_map`, `create_new_file`, `generate_figma_design`, `send_feedback`, `whoami`.
- Actions that use Figma AI credits (generating images, sending prompts to Figma Make) don't count toward MCP rate limits.
- Figma may change rate limits at any time.
- To get higher limits: Starter (20 per month) upgrade to Professional / Organization / Enterprise with a Full or Dev seat; View or Collab seat upgrade to Full or Dev; Dev seat (200 or 600 per day) upgrade to Full. A Full seat goes from Professional or Education (5,000 per day) to Organization (7,500) or Enterprise (10,000), and from Organization to Enterprise.
- Figma AI credits: most tools use none. `generate_image` uses credits per image (cost depends on image model); `generate_vector_illustration` uses credits per vector graphic from the destination file's plan; `send_prompt` uses credits when the Figma Make agent creates or changes code. Importing a project with `send_code_to_figma` is free for the first upload; prompting and later changes use credits.
- Figma Weave tools use Weave credits instead of Figma AI credits.
- Enterprise-managed authorization is supported for Claude through Okta Cross App Access (XAA): members sign in once through Okta and Claude can use the Figma MCP server without a separate Figma sign-in.
- `create_branch` is supported only for Figma Design files on Organization and Enterprise plans.
- Permission errors: the MCP server only works with Figma files the account already has access to. Check the link is a Figma Design, FigJam, or Figma Make file; run `whoami` to see the signed-in email, plans, and seats; make sure the account belongs to the plan that owns the file.
- Source: https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/ (fetched 2026-12-24)

## Related

- [Remote Server Installation](./remote-server-installation.md)
- [Tools and Prompts](./tools-and-prompts.md)
- [Weave Tools](./weave-tools.md)
