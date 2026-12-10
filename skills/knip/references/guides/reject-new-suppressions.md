# Reject New Suppressions in CI

Source: https://knip.dev/guides/reject-new-suppressions

## Overview

`knip --check-suppressions` fails on issues that the suppressions file does not list and on entries that no longer apply. It does not check how an entry got into the file, because `--suppress-all` accepts all current errors in scope, including new ones. A pull request that adds an issue and reruns `--suppress-all` therefore passes the check. To reject such a pull request, run the base branch's copy of the file in CI.

## Signature / Usage

```sh
set -e
knip --check-suppressions
test -f .knip-suppressions.json || exit 0
git restore --source=origin/main -- .knip-suppressions.json
test -f .knip-suppressions.json || exit 0
knip
```

The second `knip` run uses the base branch's copy of the file, so an issue that the pull request added to the file fails the run. Entries that the pull request pruned are reported as out of date, which does not fail the run. When the base branch has no suppressions file yet, as in the pull request that adds it, `git restore` removes the file and the second `test -f` skips the last run. Fetch the base branch before this step (and use its name in place of `main`).

## Notes

- The step overwrites the checked-out suppressions file, and Knip runs twice.
- Entries are keyed by file path, so the issues of a renamed or moved file show up as new.
- Production mode and strict mode use their own files. Give each file its own CI step: the same commands with that file's name, and the mode flag on both `knip` runs.
- Source: https://knip.dev/guides/reject-new-suppressions (knip@6.55.0 docs, retrieved 2026-12-10)

## Related

- [Bulk Suppressions](../features/bulk-suppressions.md)
- [Using Knip in CI](./using-knip-in-ci.md)
