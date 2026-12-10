# vercel help

Display help information for Vercel CLI commands.

## Signature / Usage

```bash
vercel help
vercel help [command]
vercel help env add
vercel --help
vercel [command] --help
```

## Notes

- Equivalent to the `--help` / `-h` global option on any command
- A subcommand can follow the command (e.g. `vercel help env add`)
- Shows available subcommands and options for the specified command
- Release notes (vercel@66.0.0): `vercel help search <query>` finds commands by task. It reads the command metadata that help uses, so it works offline and without a login, and it prints up to 10 commands with their summaries, best match first (a beta command has `[beta]` after its summary). `--json` returns `{ "commands": [{ "path", "summary" }] }`. `--with-help` also prints the help page of the first command, so that an agent does not make a second call for it; with `--json`, the page is the text field `help` of the first command. The query is never recorded. The search also finds the endpoints of the Vercel API: the result for an endpoint is the `vercel api` command that calls it, with a placeholder for each required input, such as `vercel api /v1/access-groups --method POST --raw-field name=<NAME>`; up to 5 endpoints are added after the commands, and the list of endpoints is part of the CLI, so the search makes no request. `vercel help search` used to show the help of a `vercel-search` extension, or deploy help for a directory named `search`; it is now this command, and `vercel search --help` still shows the extension's help
- Release notes (vercel@68.5.0): every command's help page ships as `vercel/help.json`
- Source: https://vercel.com/docs/cli/help (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [global-options.md](./global-options.md)
- [overview.md](./overview.md)
