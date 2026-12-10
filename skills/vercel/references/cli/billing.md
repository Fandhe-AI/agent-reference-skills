# vercel billing

Group of commands for your team's billing: plan and balance due, usage, Spend Management budgets, and invoices.

## Signature / Usage

```bash
vercel billing --json budgets alerts
```

```bash
vercel billing invoices list --limit 3
vercel billing invoices inspect <INVOICE_ID>
vercel billing invoices upcoming
vercel billing invoices download <INVOICE_ID> --output invoice.pdf
vercel billing overview
```

## Options / Props

### Subcommands

| Command | Description |
|---------|-------------|
| `vercel billing budgets` | View and manage Spend Management budgets |
| `vercel billing invoices` | List, inspect, and download invoices |
| `vercel billing overview` | Show the plan, billing cycle, balance due, and overdue invoices |
| `vercel billing usage` | Show billing usage and costs |

### invoices list

| Option | Description |
|--------|-------------|
| `--status` | Repeatable: `draft`, `open`, `paid`, `uncollectible`, `void`. Defaults to `open`, `paid`, `uncollectible` |
| `--all`, `-a` | Also show void invoices (such as voided duplicate charges) along with the default statuses; cannot be combined with `--status` or `--next` |
| `--limit`, `-n` | Number of invoices to show. Defaults to 20, up to 100 |
| `--next` | Next page, using the cursor from the previous page. Keeps the first page's statuses, so it can't be combined with `--status` or `--all` |
| `--json` | Print a summary of each invoice and the next-page cursor as JSON. The summary leaves out line items; use `vercel billing invoices inspect <INVOICE_ID> --json` for line items, discounts, and groups |

### invoices upcoming

| Option | Description |
|--------|-------------|
| `--json` | Print the estimates as JSON. An empty `invoices` array means no upcoming invoice |

### invoices download

| Option | Description |
|--------|-------------|
| `--output`, `-o` | File to write. `-` writes the PDF to stdout. Default: `<INVOICE_NUMBER>.pdf` in the current directory |

### overview

| Option | Description |
|--------|-------------|
| `--json` | Print the overview as JSON. `billing` holds `plan`, `status`, `period`, `trial`, `balance`; dates are millisecond timestamps, amounts are strings. `billing` also holds the invoice details `email`, `name`, `address` (object with up to six fields: `line1`, `line2`, `city`, `state`, `postalCode`, `country`), `tax` (object with `type` and `id`), `purchaseOrder`, and `language`; an empty detail is `null` or left out. Without invoice access, `billing.balance` is `null` and a top-level `warnings` array explains why |

## Notes

- Options can be placed before or after subcommands. Running `vercel billing` with no subcommand lists the commands.
- `invoices` supports `--json` on every subcommand. `vercel billing invoices` with no subcommand runs `list` (newest first).
- `invoices upcoming` is available in `vercel@65.10.0` and later. It shows up to five line items (use `--json` for all). It needs a team with an active paid subscription and invoice access. Upcoming invoices have no invoice ID or PDF, so they can't be passed to `inspect` or `download`.
- `invoices download` never overwrites an existing file.
- `overview` is available in `vercel@65.15.0` and later. Rows: `Plan`, `Status`, `Billing Cycle` (UTC), `Balance Due` (unpaid open and uncollectible invoices), `Overdue`. `Balance Due` and `Overdue` count the same invoices as `invoices list` (including v0 invoices) and need invoice access; without it the command warns and still exits `0`.
- Accepted global options: `--cwd`, `--debug`, `--global-config`, `--help`, `--local-config`, `--no-color`, `--non-interactive`, `--scope`, `--token`, `--version`.
- `invoices list --all` and the summary `--json` output are available in `vercel@68.0.0` and later. `overview` shows invoice details in `vercel@65.17.0` and later
- `overview` rows beyond the basic ones: `Invoice Email` (without one, invoices go to the email of the team's creator, or your account email on a personal account), `Company Name`, `Billing Address` (one line), `Tax ID` (followed by its type, e.g. `12-3456789 (us_ein)`), `Purchase Order`, `Invoice Language` (e.g. `en`). They appear in a second block after `Overdue`, one row per detail that is set; details your role can't read are left out (Owner, Billing, and Member roles can read all six, other roles none)
- Release notes (vercel@66.6.0): `vercel billing contract` and the deprecated `vercel contract` alias are removed; the `/v1/billing/contract-commitments` endpoint it read is being removed and there is no replacement command. The 2026-12-10 official page no longer lists it
- Release notes (vercel@68.0.0) [MAJOR]: `vercel billing invoices list --json` now returns one summary per invoice. For the full invoice, including line items, discounts, and groups, use `vercel billing invoices inspect <INVOICE_ID> --json`. Add `--all` to include void invoices
- Release notes (vercel@65.17.0): `vercel billing overview` shows the invoice email, company name, billing address, tax ID, purchase order, and invoice language
- Release notes (vercel@68.1.0): `vercel billing usage` now shows Hobby teams their usage against the included amounts, instead of failing
- Release notes (vercel@67.0.0): `vercel billing usage` shows an organization team's own share of the organization's billed usage, and adds `--organization <slug|id>` for the whole organization from any of its teams, with `--group-by team` for a per-team breakdown (see usage.md)
- Release notes (vercel@68.1.0): `vercel billing budgets remove` takes `--confirm-name <NAME>` in place of `--yes` (see budgets.md)
- Source: https://vercel.com/docs/cli/billing (fetched 2026-12-10)

## Related

- [budgets.md](./budgets.md)
- [contract.md](./contract.md) (removed command, kept for reference)
- [usage.md](./usage.md)
- [buy.md](./buy.md)
- [global-options.md](./global-options.md)
