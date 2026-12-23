---
source: https://developers.cloudflare.com/cf/known-issues/
---

# Known issues

## Signature / Usage

### Commands that used `@file` to read local files

During the beta, some Cloudflare CLI arguments accepted `@filename` as shorthand for reading a local file. A leading `@` can also occur in literal values, including Workers AI model names. Cloudflare removed the shorthand to avoid interpreting those values as file paths.

### Text and JSON arguments

In Bash, use `"$(< ./filename)"` to pass the contents of a file as one argument. In this example, `--certificates` receives the PEM contents.

```bash
cf ssl mtls-certificates create --ca true --certificates="$(< ./cert.pem)"
```

The same syntax works for JSON flags such as `--body` and `--filters`.

```bash
cf observability tail --worker my-worker --filters "$(< ./filters.json)"
```

On `cf workflows instances create`, `--params` sends a string, even when the value is valid JSON. To send a JSON object, pass it under `params` in `--body`.

```sh
cf workflows instances create my-workflow --body '{"params":{"key":"value"}}'
```

### Binary file uploads

Pass plain paths to binary multipart fields. To upload multiple files, pass their paths to `--files`.

```sh
cf ai to-markdown --files ./first.html ./second.pdf
```

## Notes

- Source: https://developers.cloudflare.com/cf/known-issues/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- In a POSIX shell, use `"$(cat ./filename)"` to read the file. Both forms remove trailing newlines. Expanded values become command-line arguments and can be visible to other processes with permission to inspect them.
- A leading `@` in a path is part of the filename. If a command exposes `--file`, use it to send the primary payload directly from disk.

## Related

- [resources.md](./resources.md)
- [overview.md](./overview.md)
