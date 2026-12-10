# Git Hooks

Run Biome automatically on commit using Lefthook, Husky + lint-staged, or a plain `.git/hooks/pre-commit` script.

## Lefthook

`lefthook.yml`:

```yaml
pre-commit:
  commands:
    check:
      run: npx @biomejs/biome check --write --no-errors-on-unmatched --files-ignore-unknown=true {staged_files}
      stage_fixed: true
```

```bash
lefthook install
```

## Husky + lint-staged

```bash
npm install -D husky lint-staged
npx husky init
```

`.husky/pre-commit`:

```sh
lint-staged
```

`package.json`:

```json
{
  "lint-staged": {
    "*": [
      "biome check --write --files-ignore-unknown=true --no-errors-on-unmatched"
    ]
  }
}
```

## Notes

- `--no-errors-on-unmatched` suppresses errors when no files match the glob
- `--files-ignore-unknown=true` silently skips file types Biome does not support
- Lefthook passes only staged files via `{staged_files}`; `stage_fixed: true` re-stages the files that `--write` fixed
- With a Lefthook `glob` (or a narrower lint-staged pattern) `--files-ignore-unknown=true` is not needed; on Lefthook older than v2.1.6, raw ANSI escapes may appear in the output (pass `--colors=off` to Biome or set `NO_COLOR`)
- For staged-only checks without lint-staged, use `biome check --staged` directly in the hook script
