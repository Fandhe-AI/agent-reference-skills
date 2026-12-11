---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/search-all-iam-policies
---

# gcloud asset search-all-iam-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset search-all-iam-policies

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset search-all-iam-policies - searches all IAM policies within the
        specified accessible scope, such as a project, folder or organization

SYNOPSIS
    gcloud asset search-all-iam-policies [--asset-types=[ASSET_TYPES,...]]
        [--order-by=ORDER_BY] [--query=QUERY] [--scope=SCOPE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Searches all IAM policies within the specified scope, such as a project,
    folder or organization. The caller must be granted the
    cloudasset.assets.searchAllIamPolicies permission on the desired scope.

    Note: The query is compared against each IAM policy binding, including its
    principals, roles and conditions. The returned IAM policies, will only
    contain the bindings that match your query. To learn more about the IAM
    policy structure, see the IAM policy documentation
    (https://cloud.google.com/iam/help/allow-policies/structure).

EXAMPLES
    To search all the IAM policies that specify amy@example.com within
    organizations/123456, ensure the caller has been granted the
    cloudasset.assets.searchAllIamPolicies permission on the organization and
    run:

        $ gcloud asset search-all-iam-policies \
            --scope='organizations/123456' \
            --query='policy:amy@example.com'

FLAGS
     --asset-types=[ASSET_TYPES,...]
        List of asset types that the IAM policies are attached to. If empty, it
        will search the IAM policies that are attached to all the searchable
        asset types
        (https://cloud.google.com/asset-inventory/docs/supported-asset-types).

        Regular expressions are also supported. For example:

        * compute.googleapis.com.* snapshots IAM policies attached to asset
          type starts with compute.googleapis.com.
        * .*Instance snapshots IAM policies attached to asset type ends with
          Instance.
        * .*Instance.* snapshots IAM policies attached to asset type contains
          Instance.

        See RE2 (https://github.com/google/re2/wiki/Syntax) for all supported
        regular expression syntax. If the regular expression does not match any
        supported asset type, an INVALID_ARGUMENT error will be returned.

     --order-by=ORDER_BY
        Comma-separated list of fields specifying the sorting order of the
        results. The default order is ascending. Add DESC after the field name
        to indicate descending order. Redundant space characters are ignored.
        Example: assetType DESC, resource. Only singular primitive fields in
        the response are sortable:

        * resource
        * assetType
        * project

        All the other fields such as repeated fields (e.g., folders) and
        non-primitive fields (e.g., policy) are not supported.

        Both --order-by and --sort-by flags can be used to sort the output,
        with the following differences:

        * The --order-by flag performs server-side sorting (better
          performance), while the --sort-by flag performs client-side sorting.
        * The --sort-by flag supports all the fields in the output, while the
          --order-by flag only supports limited fields as shown above.

     --query=QUERY
        Query statement. See how to construct a query
        (https://cloud.google.com/asset-inventory/docs/searching-iam-policies#how_to_construct_a_query)
        for more information. If not specified or empty, it will search all the
        IAM policies within the specified scope. Note that the query string is
        compared against each Cloud IAM policy binding, including its
        principals, roles, and Cloud IAM conditions. The returned Cloud IAM
        policies will only contain the bindings that match your query. To learn
        more about the IAM policy structure, see the IAM policy documentation
        (https://cloud.google.com/iam/help/allow-policies/structure).

        Examples:

        * policy:amy@example.com to find IAM policy bindings that specify user
          amy@example.com.
        * policy:roles/compute.admin to find IAM policy bindings that specify
          the Compute Admin role.
        * policy:comp* to find IAM policy bindings that contain comp as a
          prefix of any word in the binding.
        * policy.role.permissions:storage.buckets.update to find IAM policy
          bindings that specify a role containing the storage.buckets.update
          permission. Note that if callers haven't been granted the
          iam.roles.get permission for a role's included permissions, policy
          bindings that specify this role will be dropped from the search
          results.
        * policy.role.permissions:upd* to find IAM policy bindings that
          specify a role containing upd as a prefix of any word in the role
          permission. Note that if callers haven't been granted the
          iam.roles.get permission for a role's included permissions, policy
          bindings that specify this role will be dropped from the search
          results.
        * resource:organizations/123456 to find IAM policy bindings that are
          set on organizations/123456.
        * resource=//cloudresourcemanager.googleapis.com/projects/myproject
          to find IAM policy bindings that are set on the project named
          myproject.
        * Important to find IAM policy bindings that contain Important as a
          word in any of the searchable fields (except for the included
          permissions).
        * resource:(instance1 OR instance2) policy:amy to find IAM policy
          bindings that are set on resources instance1 or instance2 and also
          specify user amy.
        * roles:roles/compute.admin to find IAM policy bindings that specify
          the Compute Admin role.
        * memberTypes:user to find IAM policy bindings that contain the user
          principal type.

     --scope=SCOPE
        Scope can be a project, a folder, or an organization. The search is
        limited to the IAM policies within this scope. The caller must be
        granted the cloudasset.assets.searchAllIamPolicies permission on the
        desired scope. If not specified, the configured project property
        (https://cloud.google.com//sdk/docs/configurations#setting_configuration_properties)
        will be used. To find the configured project, run: gcloud config get
        project. To change the setting, run: gcloud config set project
        PROJECT_ID.

        The allowed values are:

        * projects/{PROJECT_ID} (e.g. projects/foo-bar)
        * projects/{PROJECT_NUMBER} (e.g. projects/12345678)
        * folders/{FOLDER_NUMBER} (e.g. folders/1234567)
        * organizations/{ORGANIZATION_NUMBER} (e.g. organizations/123456)

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta asset search-all-iam-policies
```

### gcloud beta asset search-all-iam-policies

```text
NAME
    gcloud beta asset search-all-iam-policies - searches all IAM policies
        within the specified accessible scope, such as a project, folder or
        organization

SYNOPSIS
    gcloud beta asset search-all-iam-policies [--query=QUERY] [--scope=SCOPE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset search-all-iam-policies` | `--asset-types=[ASSET_TYPES,...]` | FLAGS | List of asset types that the IAM policies are attached to. |
| `gcloud asset search-all-iam-policies` | `--order-by=ORDER_BY` | FLAGS | Comma-separated list of fields specifying the sorting order of the results. |
| `gcloud asset search-all-iam-policies` | `--query=QUERY` | FLAGS | Query statement. |
| `gcloud asset search-all-iam-policies` | `--scope=SCOPE` | FLAGS | Scope can be a project, a folder, or an organization. |
| `gcloud asset search-all-iam-policies` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud asset search-all-iam-policies` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud asset search-all-iam-policies` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud asset search-all-iam-policies` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `amy@mycompany.com`, `amy@gmail.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `amy@example.com` for `amy@mycompany.com`, `amy@example.com` for `amy@gmail.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/search-all-iam-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
