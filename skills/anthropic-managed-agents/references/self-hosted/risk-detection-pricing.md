<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/pricing / last verified: 2026-12-10 -->

# Risk detection pricing

How risk detection is billed, which sessions a check reviews, and what limits its spend.

## Signature / Usage

Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/troubleshooting (to see check calls and failures in the server log):

```bash
docker compose logs migrate cma-server
```

On Kubernetes, the same page uses:

```bash
kubectl -n cma-server logs -l anthropic.com/role=server --tail=-1 --prefix
```

## Rates

Each review calls Claude Haiku 5.5 through your server's [inference provider](./inference-provider.md), which bills you for the calls. For the model's rates on the Claude API, see Model pricing (https://platform.claude.com/docs/en/about-claude/pricing#model-pricing).

## How usage is counted

- The first check reviews sessions from the last 28 days. Then the daily check reviews new and changed sessions since the last check.
- Administrators see the last completed check's cost on the **Risk detection** page.

## Controlling spend

- **Agents:** an administrator can select fewer agents to review.
- **Daily limit:** checks stop at a daily spend limit of $2,000 USD at list prices.

## Notes

- Snippet taken from the troubleshooting page (fetched 2026-12-10): its server-log commands are where a check's spend-limit stop and failed calls show (the same page describes the daily spend limit reset); the pricing page itself has no code.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/pricing.md (fetched 2026-12-10).

## Related

- [Risk detection](./risk-detection.md)
- [Settings, results, and limits](./risk-detection-settings-and-limits.md)
- [Setup](./risk-detection-setup.md)
