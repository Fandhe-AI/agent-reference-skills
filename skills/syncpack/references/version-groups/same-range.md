# Same Range

Source: https://syncpack.dev/version-groups/same-range/

Ensures all instances of a dependency across the monorepo use semver ranges that **intersect** (overlap) with each other. Ranges don't need to be identical — they just need to share at least one version in common. This is the most permissive version group policy in syncpack.

## Usage

Set `policy: "sameRange"` in a version group entry.

```json
{
  "versionGroups": [
    {
      "dependencies": ["eslint"],
      "policy": "sameRange"
    }
  ]
}
```

## Options

| Property | Required | Description |
|----------|----------|-------------|
| `policy` | Yes | Must be `"sameRange"` to activate this behavior. |
| `dependencies` | No | Array of dependency names (exact or glob patterns). Omitting matches every dependency except scoped overrides. |
| `dependencyTypes` | No | Restricts to specific `package.json` locations. Supports negation. Omitting matches all locations. |
| `specifierTypes` | No | Filters by version specifier format. Supports negation. Omitting matches all. |
| `label` | No | Display name in syncpack output. Defaults to `"Version Group N"`. |
| `packages` | No | Array matching `package.json` `name` properties (exact or glob). Supports negation but not mixing specific and negated patterns. |
| `severity` | No | Overrides the default severity of status codes this group can produce. Permitted key: `SemverRangeMismatch`. |

```json
{
  "versionGroups": [
    {
      "dependencies": ["eslint"],
      "policy": "sameRange",
      "severity": {
        "SemverRangeMismatch": "warn"
      }
    }
  ]
}
```

`SameRangeMismatch` is unfixable on this page. It is always reported as an error and cannot be tuned via `severity`.

> **Caution:** `sameRange` only works with semver ranges like `^1.2.3`, `>=1.0.0` or `~2.0.0`. Exact pinned versions such as `1.0.0` and `1.0.1` are non-overlapping ranges and are flagged as mismatches. To enforce that exact versions share the same minor number, use `sameMinor` instead.

## Intersection Examples

**Overlapping ranges (valid):**

| Range A | Range B | Reason |
|---------|---------|--------|
| `>=1.0.0` | `<=2.0.0` | Versions 1.0.0–2.0.0 satisfy both |
| `>=1.0.0` | `^1.2.3` | Versions 1.2.3–1.x.x satisfy both |
| `^1.0.0` | `~1.4.2` | Versions 1.4.2–1.4.x satisfy both |

**Non-overlapping ranges (invalid):**

| Range A | Range B | Reason |
|---------|---------|--------|
| `>=1.0.0` | `<1.0.0` | No version satisfies both |
| `~1.0.0` | `1.4.2` | Exact version 1.4.2 is outside ~1.0.0 |

## Status Codes

| Code | Category | Description |
|------|----------|-------------|
| `SatisfiesSameRangeGroup` | Valid | All ranges intersect |
| `IsScopedOverride` | Valid | Override or resolution which applies only to some dependents (15.6.0) |
| `IsOverrideRemoval` | Valid | pnpm override whose value is `"-"` (15.6.0) |
| `IsOverrideReference` | Valid | Override whose value is `$name` (15.6.0) |
| `SemverRangeMismatch` | Fixable | Range format issue that can be auto-corrected |
| `SameRangeMismatch` | Unfixable | Ranges do not intersect; requires manual resolution |

## Notes

- `sameRange` only works with semver **ranges** (e.g., `^1.2.3`, `>=1.0.0`, `~2.0.0`). Exact pinned versions like `1.0.0` and `1.0.1` are treated as non-overlapping ranges.
- Mismatches (`SameRangeMismatch`) are **not auto-fixable** because syncpack cannot determine which range should change.
- Common use cases:
  - Peer dependencies where packages legitimately need varying ranges
  - Type packages (e.g., `foo` and `@types/foo`) on different release schedules
- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) such as `qar@1>zoo` is only selected by a `dependencies` pattern that matches its key, such as `"qar@1>zoo"` or `"**>zoo"`; omitting `dependencies`, or naming only `zoo`, leaves it out (15.6.0)
- Source: https://syncpack.dev/version-groups/same-range/ (tag `15.6.0`, retrieved 2026-12-23)
