# vercel billing contract

Removed command: `vercel billing contract` (and its `vercel contract` alias) no longer exists as of `vercel@66.6.0`. This page records the former behavior for reference only.

## Signature / Usage

```bash
vercel billing contract
vercel billing contract --json
```

## Options / Props

| Name | Description |
|------|-------------|
| `--json` | Print the contract data as a single JSON object on stdout instead of a table. Includes `context` (account or team name), `commitments` (array), and `totalCommitments` |

## Notes

- Release notes (vercel@66.6.0): `vercel billing contract` and its deprecated `vercel contract` alias are removed. The `/v1/billing/contract-commitments` API endpoint it read is being removed, and there is no replacement command
- The official docs no longer list this command: https://vercel.com/docs/cli/contract now serves the `vercel billing` page (fetched 2026-12-10), whose subcommand table has no `contract` row. The sections below describe the removed command as documented on 2026-11-14
- Output is a table grouped by contract ID with: Contract ID, Contract Period, Type (the plan the commitment belongs to: `Enterprise`), Category (`Usage`), Period, Commitment, Description
- Contract commitments are part of an Enterprise contract; teams on other plans have no commitments to show
- The previous page used `vercel contract`, `--format` / `-F`, a `totalCount` field, and a "Spend" category; the current docs show `vercel billing contract`, `--json`, `totalCommitments`, and `Usage` only. Whether the old command name or `--format` still works is not confirmed in official docs.
- Source: https://vercel.com/docs/cli/contract (fetched 2026-11-14)

## Related

- [billing.md](./billing.md)
- [usage.md](./usage.md)
