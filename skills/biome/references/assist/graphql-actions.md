# GraphQL Actions + Sources

## Signature / Usage

Enable a GraphQL action under `assist.actions.source` in `biome.json`.

```json
{
  "assist": {
    "actions": {
      "source": {
        "useSortedEnumMembers": "on"
      }
    }
  }
}
```

## Options / Props

### Actions

| Action | Recommended | Fix | Description |
|--------|-------------|-----|-------------|
| useGraphqlSortedArguments | — | safe | Sort the arguments of GraphQL fields and directives in natural order. |
| useGraphqlSortedDefinitions | — | safe | Sort the named definitions in a GraphQL document. |
| useGraphqlSortedVariables | — | safe | Sort the variable definitions of GraphQL operations in natural order. |
| useSortedEnumMembers | — | safe | Sort GraphQL enum values in natural order. |
| useSortedSelectionSet | — | unsafe | Sort selections inside GraphQL operations and fragments. |
| useSortedTypeFields | — | safe | Sort fields in GraphQL type definitions by name. |

### Documentation paths

```text
/assist/actions/use-graphql-sorted-arguments/graphql
/assist/actions/use-graphql-sorted-definitions/graphql
/assist/actions/use-graphql-sorted-variables/graphql
/assist/actions/use-sorted-enum-members/graphql
/assist/actions/use-sorted-selection-set/graphql
/assist/actions/use-sorted-type-fields/graphql
```

### Editor code action names

| Action | Code action |
|--------|-------------|
| useGraphqlSortedArguments | `source.action.useGraphqlSortedArguments.biome` |
| useGraphqlSortedDefinitions | `source.action.useGraphqlSortedDefinitions.biome` |
| useGraphqlSortedVariables | `source.action.useGraphqlSortedVariables.biome` |
| useSortedEnumMembers | `source.action.useSortedEnumMembers.biome` |
| useSortedSelectionSet | `source.action.useSortedSelectionSet.biome` |
| useSortedTypeFields | `source.action.useSortedTypeFields.biome` |

### Sources

The "Action sources" table of the official actions page lists only `alphabetize` → `useGraphqlSortedArguments`. Every GraphQL action page lists `@graphql-eslint/alphabetize` as its source ("Inspired from").

#### GraphQL-ESLint

| GraphQL-ESLint action | Biome action |
|-----------------------|--------------|
| alphabetize | useGraphqlSortedArguments (inspired) |
| alphabetize | useGraphqlSortedDefinitions (inspired) |
| alphabetize | useGraphqlSortedVariables (inspired) |
| alphabetize | useSortedEnumMembers (inspired) |
| alphabetize | useSortedSelectionSet (inspired) |
| alphabetize | useSortedTypeFields (inspired) |

## Notes

- Some Biome rules might not have options, compared to the original rule.
- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, retrieved 2026-12-10; sources at `#action-sources`). The old URLs (`/assist/graphql/actions/`, `/assist/graphql/sources/`) are replaced by this single page on the new site.
- 2.6.10 adds `useGraphqlSortedArguments`, `useGraphqlSortedDefinitions` and `useGraphqlSortedVariables` (action pages: "available since" `v2.6.0`). `useSortedEnumMembers`, `useSortedSelectionSet` and `useSortedTypeFields` were already in the 2.5.15 page ("available since" `v2.5.0`).
- The Fix column and default severity (information for all six) were checked with `biome explain <action>` on the 2.6.10 binary; none of the actions is recommended.
- `useSortedSelectionSet` is the only GraphQL action with an unsafe fix.
- `useGraphqlSortedDefinitions` sorts named definitions (scalar / type / interface / union / enum / input and their `extend`, directive, fragment, and named operations) by name; unnamed definitions go after the named ones and definitions with the same name are not sorted. `useGraphqlSortedVariables` does not offer a fix when a moved comment would end up on the same line as other code.

## Related

- [Assist introduction](./introduction.md)
- [JavaScript Actions](./javascript-actions.md)
- [CSS Actions](./css-actions.md)
