# vercel domains

List, inspect, verify, add, remove, purchase, renew, move, transfer in, search, price, check availability of, and manage automatic renewal for domains under the current scope.

## Signature / Usage

```bash
vercel domains list
vercel domains inspect [domain]
vercel domains verify [domain]
vercel domains add [domain] [project]
vercel domains remove [domain]
vercel domains remove example.com --confirm-name example.com
vercel domains move example.com acme --confirm-name example.com
vercel domains add my-domain.com my-project --force --confirm-name my-domain.com
vercel domains add [domain] [project] --redirect [target-domain] --redirect-status-code 301
vercel domains buy [domain]
vercel domains renew [domain]
vercel domains auto-renew [enable|disable] [domain]
vercel domains search [query]
vercel domains price [domain] [...domain]
vercel domains check [domain] [...domain]
vercel domains move [domain] [scope-name]
vercel domains transfer-in [domain]
```

## Options / Props

| Name | Description |
|------|-------------|
| `--confirm-name <DOMAIN>` | Approve `remove`, `move`, or `add --force` without a prompt by naming the domain |
| `--yes` | Deprecated for `add --force`, `remove`, and `move`; agents cannot approve with it |
| `-n, --limit` | Max domains returned by `list` (default: 20, max: 100); with `search`, candidates per page (default: 20, max: 200) |
| `--next` | Pagination cursor: for `list`, the cursor from the output when more domains remain; for `search`, the cursor from the previous response or continuation command |
| `--force` | Force-add a domain to a project, removing it from an existing project |
| `--available` | `search`: only candidates available to register |
| `--order` | `search`: order by `relevance` (default), `alphabetical`, or `length` |
| `--tld` | `search`: filter by exact TLD; repeatable (e.g. `--tld com --tld dev`) |
| `--json` | Structured JSON output (`list`, `inspect`, `add`, `check`, `price`, `remove`, `search`, `verify`, `auto-renew`, and `buy` / `renew` without prompts) |
| `--redirect <domain>` | `add`: redirect the new domain to another domain |
| `--redirect-status-code` | `add`: `301`, `302`, `307` (default), or `308` |
| `--no-wait` | `buy` / `renew`: return the order ID once the order is accepted (it may still be in progress) |
| `--timeout <DURATION>` | `buy` / `renew`: wait duration with unit (e.g. `30s`, `2m`; default 1 minute); on expiry returns the order ID and exits `1`. Neither option cancels the order |
| `--project` | `verify`: check DNS against the records expected by a specific project |
| `--strict` | `verify`: check DNS for the exact domain only, no fallback to the parent zone |
| `--amount <USD>` | `buy` / `renew`: the price a person approved; must match the current price (not a spending limit). Omit to get the price without charging |
| `--use-billing-details` | `buy`: use available team billing email and address fields for the registrant |
| `--first-name` / `--last-name` / `--phone` | `buy`: registrant details (required without prompts; phone starts with `+`, 10-15 digits incl. country code) |
| `--email` / `--address` / `--city` / `--state` / `--zip` / `--country` | `buy`: registrant contact fields (required unless supplied by approved billing details; `--state` and `--zip` required for every country; `--country` is a two-letter code) |
| `--company` | `buy`: optional registrant company name |
| `--auto-renew` / `--no-auto-renew` | `buy`: pass exactly one (no values such as `false`) |

## Notes

- `search` can be used without authentication (changelog, published 2026-09-28: discover names and check availability and pricing without signing in or an access token); authentication is still required to buy or manage domains
- Buy or renew without prompts (Vercel CLI 63.1.0+): `domains buy` and `domains renew` work in non-interactive terminals and also skip prompts in CI, or when you pass `--json` (either one is enough). Pass `--scope <team>` or set `VERCEL_ORG_ID` to the paying team's ID; a saved team selection or `vercel.json` scope alone is not sufficient, and a mismatching `VERCEL_ORG_ID` refuses the charge
- Without `--amount`, non-interactive `buy` / `renew` charge nothing and exit non-zero, returning a structured response (`status: action_required`, price, term, paying team, `missing`, and `next` commands; for a purchase also renewal terms and missing registrant details). Parse stdout for JSON; human guidance may appear on stderr. Confirmation stays with a person: approve price, paying team and (for purchases) automatic renewal, then run the returned command with `--amount <approved-price>`; if the price changed, nothing is charged and approval is requested again
- Check a pending order before retrying, to avoid a second charge: `vercel api /v1/registrar/orders/<order-id> --scope my-team`; both the order and its domain must be `completed`
- Domain registrations are non-refundable (limited exceptions); renewals are never refundable. The CLI does not retry automatically; if a charge is unconfirmed, run `vercel domains inspect <domain> --scope <team> --json` before retrying, since an immediate retry can charge twice
- Contact flags override billing details; replacing one existing billing address field with a flag discards the remaining billing address fields, so supply the complete address. `renew` needs no registrant details and does not change auto-renew
- `vercel domains auto-renew [enable|disable] [domain]` requires both the subcommand and the domain; the `enable` and `disable` subcommands need Vercel CLI 65.1.0 or later. To stop auto-renewal after purchase use `vercel domains auto-renew disable <domain>`
- `renew` shows the renewal price and term, then asks you to confirm the charge
- Project dashboard provides more options and control than CLI
- Not confirmed in the current official page: the aliases `ls` and `rm`, the earlier `auto-renew [domain] [on|off]` argument form, and `--format json` (the page documents `--json`)
- Removing a domain also removes its aliases and certificates
- Release notes (vercel@69.0.0): `vercel domains move` takes `--confirm-name <DOMAIN>` in place of `--yes`; agents without it get `confirmation_required` (exit `2`) with a preview in `data.effects` (destination, move request, number of aliases removed). People and scripts keep the previous behavior, and `--yes` still works for them with a deprecation warning until the next major.
- Adapted (not in the official docs): the `--redirect` signature line is composed from the option descriptions.
- Source: https://vercel.com/docs/cli/domains (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [dns.md](./dns.md)
- [certs.md](./certs.md)
- [alias.md](./alias.md)
