# Ban Dependency

Flag disallowed packages so they are reported as issues and must be removed.

```json
{
  "versionGroups": [
    {
      "label": "Ban legacy or disallowed packages",
      "dependencies": ["moment", "lodash"],
      "isBanned": true
    }
  ]
}
```

```bash
# Report banned dependencies
syncpack lint

# Verify the specific packages are flagged
syncpack lint --dependencies moment
```

## Notes

- `IsBanned` is a fixable issue: `syncpack fix` deletes the banned dependency
- A scoped override such as `qar@1>moment` is banned only when `dependencies` matches its key, such as `"**>moment"`, so `"moment"` alone leaves it in place (syncpack 15.6.0)
- Local (workspace) packages cannot be banned; `RefuseToBanLocal` is reported instead
- Glob patterns are supported in `dependencies` (e.g., `["@deprecated/**"]`)
- Useful for enforcing policies against security violations, conflicting libraries, or migration targets
