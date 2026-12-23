# vercel dns

Manage DNS records for domains: list, inspect, add, update, remove, and import zone files.

## Signature / Usage

```bash
vercel dns list
vercel dns list [domain]
vercel dns list example.com --limit 100
vercel dns list example.com --next 1584722256178
vercel dns add [domain] [subdomain] [A || AAAA || ALIAS || CNAME || TXT] [value]
vercel dns add [domain] '@' MX [record-value] [priority]
vercel dns add [domain] [name] SRV [priority] [weight] [port] [target]
vercel dns add [domain] [name] CAA '[flags] [tag] "[value]"'
vercel dns inspect [record-id]
vercel dns inspect rec_1a2b3c4d5e6f --json
vercel dns update [record-id] --name [name] --type [type] --value [value] --ttl [seconds]
vercel dns remove [record-id]
vercel dns remove rec_1a2b3c4d5e6f --confirm-name rec_1a2b3c4d5e6f
vercel dns import [domain] [path-to-zonefile]
```

## Options / Props

| Name | Description |
|------|-------------|
| `--limit` | Max DNS records returned by `list` with a domain argument (default: 20, max: 100) |
| `--next` | `list`: show the next page of results; the command prints the cursor to pass when more results exist |
| `--name` | `update`: new record name (`'@'` refers to the domain itself) |
| `--type` | `update`: new type: `A`, `AAAA`, `ALIAS`, `CAA`, `CNAME`, `MX`, `SRV`, `TXT` |
| `--value` | `update`: new record value |
| `--ttl` | `update`: new Time to Live in seconds |
| `--mx-priority` | `update`: new priority for an MX record |
| `--srv-priority` / `--srv-weight` / `--srv-port` / `--srv-target` | `update`: SRV fields; all four must be provided together |
| `--comment` | `update`: note describing what the record is for |
| `--confirm-name` | `remove`: approve without a prompt by passing the record ID again |
| `--yes` | Deprecated for `remove`; agents cannot use it |
| `--json` | `list` / `inspect`: output the result as JSON |

## Notes

- New DNS records may take up to 24 hours to propagate
- Subcommands: `list [domain]`, `add`, `inspect [record-id]` (show one record in full), `update [record-id]` (edit fields in place), `remove [record-id]`, `import [domain] [zonefile]`
- `update` asks for confirmation and has no option to skip the prompt; run it in an interactive terminal
- Not confirmed in the current official page: the aliases `ls` and `rm`, and `--format json` for `inspect` (the page documents `--json`)
- Release notes (vercel@69.8.0): `vercel dns enable <domain>` switches a domain to Vercel DNS. It creates the DNS zone if needed, lists its records in Vercel, and asks you to confirm that every record the domain uses is there (`--records-copied` without a terminal; `--yes` does not count) before changing nameservers. For a domain registered with Vercel it sets Vercel's nameservers at the registrar; if its zone was off, it asks for an approval before turning it on (`--confirm-name <domain>` without a terminal), since that may remove DNSSEC (DS records) there. For any other domain it prints the nameservers to set at the registrar, with a DNSSEC warning.
- Release notes (vercel@69.8.0): `--wait` waits until DNS shows the nameservers (it checks delegation only), `vercel dns enable wait <domain>` waits for a switch that already started, and `--dry-run` sends only GET requests. With `--json`, results carry `status`, `outcome`, `userActionRequired`, and `next`. `vercel domains add` points an external apex domain to this command.
- Source: https://vercel.com/docs/cli/dns (fetched 2026-11-14; `remove` approval sections re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [domains.md](./domains.md)
- [certs.md](./certs.md)
