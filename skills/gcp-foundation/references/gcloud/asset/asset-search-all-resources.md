---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/search-all-resources
---

# gcloud asset search-all-resources

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset search-all-resources

```text
NAME
    gcloud asset search-all-resources - searches all Cloud resources within the
        specified accessible scope, such as a project, folder or organization

SYNOPSIS
    gcloud asset search-all-resources [--asset-types=[ASSET_TYPES,...]]
        [--order-by=ORDER_BY] [--query=QUERY] [--read-mask=READ_MASK]
        [--scope=SCOPE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Searches all Cloud resources within the specified scope, such as a project,
    folder or organization. The caller must be granted the
    cloudasset.assets.searchAllResources permission on the desired scope.

EXAMPLES
    To search all Cloud resources whose full resource name contains xyz as a
    prefix of any word, within organizations/123456, ensure the caller has been
    granted the cloudasset.assets.searchAllResources permission on the
    organization and run:

        $ gcloud asset search-all-resources --scope='organizations/123456' \
            --query='name:xyz*'

FLAGS
     --asset-types=[ASSET_TYPES,...]
        A list of asset types that this request searches for. If empty, it will
        search all the searchable asset types
        (https://cloud.google.com/asset-inventory/docs/supported-asset-types).

        Regular expressions are also supported. For example:

        * compute.googleapis.com.* snapshots resources whose asset type
          starts with compute.googleapis.com.
        * .*Instance snapshots resources whose asset type ends with Instance.
        * .*Instance.* snapshots resources whose asset type contains
          Instance.

        See RE2 (https://github.com/google/re2/wiki/Syntax) for all supported
        regular expression syntax. If the regular expression does not match any
        supported asset type, an INVALID_ARGUMENT error will be returned.

     --order-by=ORDER_BY
        A comma-separated list of fields specifying the sorting order of the
        results. The default order is ascending. Add DESC after the field name
        to indicate descending order. Redundant space characters are ignored.
        Example: location DESC, name. Only singular primitive fields in the
        response are sortable:

        * name
        * assetType
        * project
        * displayName
        * description
        * location
        * createTime
        * updateTime
        * state
        * parentFullResourceName
        * parentAssetType

        All the other fields such as repeated fields (e.g., networkTags,
        kmsKeys), map fields (e.g., labels) and struct fields (e.g.,
        additionalAttributes) are not supported.

        Both --order-by and --sort-by flags can be used to sort the output,
        with the following differences:

        * The --order-by flag performs server-side sorting (better
          performance), while the --sort-by flag performs client-side sorting.
        * The --sort-by flag supports all the fields in the output, while the
          --order-by flag only supports limited fields as shown above.

     --query=QUERY
        The query statement. See how to construct a query
        (https://cloud.google.com/asset-inventory/docs/searching-resources#how_to_construct_a_query)
        for more details. If not specified or empty, it will search all the
        resources within the specified scope.

        Examples:

        * name:Important to find Cloud resources whose name contains
          Important as a word.
        * name=Important to find the Cloud resource whose name is exactly
          Important.
        * displayName:Impor* to find Cloud resources whose display name
          contains Impor as a prefix of any word.
        * location:us-west* to find Cloud resources whose location contains
          both us and west as prefixes.
        * labels:prod to find Cloud resources whose labels contain prod as a
          key or value.
        * labels.env:prod to find Cloud resources that have a label env and
          its value is prod.
        * labels.env:* to find Cloud resources that have a label env.
        * tagKeys:env to find Cloud resources that are directly attached to
          tags where the `TagKey.namespacedName`
          (https://cloud.google.com/resource-manager/reference/rest/v3/tagKeys#resource:-tagkey)
          contains env.
        * tagValues:prod* to find Cloud resources that are directly attached
          to tags where the `TagValue.namespacedName`
          (https://cloud.google.com/resource-manager/reference/rest/v3/tagValues#resource:-tagvalue)
          contains a word prefixed by prod.
        * tagValueIds=tagValues/123 to find Cloud resources that are directly
          attached to tags where the `TagValue.name`
          (https://cloud.google.com/resource-manager/reference/rest/v3/tagValues#resource:-tagvalue)
          is exactly tagValues/123.
        * effectiveTagKeys:env to find Cloud resources that are directly
          attached to or inherited tags where the `TagKey.namespacedName`
          (https://cloud.google.com/resource-manager/reference/rest/v3/tagKeys#resource:-tagkey)
          contains env.
        * effectiveTagValues:prod* to find Cloud resources that are directly
          attached to or inherited tags where the `TagValue.namespacedName`
          (https://cloud.google.com/resource-manager/reference/rest/v3/tagValues#resource:-tagvalue)
          contains a word prefixed by prod.
        * effectiveTagValueIds=tagValues/123 to find Cloud resources that are
          directly attached to or inherited tags where the `TagValue.name`
          (https://cloud.google.com/resource-manager/reference/rest/v3/tagValues#resource:-tagvalue)
          is exactly tagValues/123.
        * kmsKey:key to find Cloud resources encrypted with a
          customer-managed encryption key whose name contains key as a word.
          This field is deprecated. Please use the kmsKeys field to retrieve
          KMS key information.
        * kmsKeys:key to find Cloud resources encrypted with customer-managed
          encryption keys whose name contains the word key.
        * relationships:instance-group-1 to find Cloud resources that have
          relationships with instance-group-1 in the related resource name.
        * relationships:INSTANCE_TO_INSTANCEGROUP to find Compute instances
          that have relationships of type INSTANCE_TO_INSTANCEGROUP.
        * relationships.INSTANCE_TO_INSTANCEGROUP:instance-group-1 to find
          Compute instances that have relationships with instance-group-1 in
          the Compute instance group resource name, for relationship type
          INSTANCE_TO_INSTANCEGROUP.
        * sccSecurityMarks.key=value to find Cloud resources that are
          attached with security marks whose key is key and value is value.
        * sccSecurityMarks.key:* to find Cloud resources that are attached
          with security marks whose key is key.
        * state:ACTIVE to find Cloud resources whose state contains ACTIVE as
          a word.
        * NOT state:ACTIVE to find Cloud resources whose state doesn't
          contain ACTIVE as a word.
        * createTime<1609459200 or createTime<2021-01-01 or
          createTime<"2021-01-01T00:00:00" to find Cloud resources that were
          created before 2021-01-01 00:00:00 UTC. 1609459200 is the epoch
          timestamp of 2021-01-01 00:00:00 UTC in seconds.
        * updateTime>1609459200 or updateTime>2021-01-01 or
          updateTime>"2021-01-01T00:00:00" to find Cloud resources that were
          updated after 2021-01-01 00:00:00 UTC. 1609459200 is the epoch
          timestamp of 2021-01-01 00:00:00 UTC in seconds.
        * Important to find Cloud resources that contain Important as a word
          in any of the searchable fields.
        * Impor* to find Cloud resources that contain Impor as a prefix of
          any word in any of the searchable fields.
        * Important location:(us-west1 OR global) to find Cloud resources
          that contain Important as a word in any of the searchable fields and
          are also located in the us-west1 region or the global location.

     --read-mask=READ_MASK
        A comma-separated list of fields specifying which fields to be returned
        in the results. Only "*" or combination of top level fields can be
        specified. Examples: "*", "name,location", "name,versionedResources".

        The read_mask paths must be valid field paths listed but not limited to
        the following (both snake_case and camelCase are supported):
        * name
        * asset_type or assetType
        * project
        * display_name or displayName
        * description
        * location
        * labels
        * tags
        * effective_tags or effectiveTags
        * network_tags or networkTags
        * kms_keys or kmsKeys
        * create_time or createTime
        * update_time or updateTime
        * state
        * additional_attributes or additionalAttributes
        * versioned_resources or versionedResources

        If read_mask is not specified, all fields except versionedResources
        will be returned.

        If only "*" is specified, all fields including versionedResources will
        be returned.

     --scope=SCOPE
        A scope can be a project, a folder, or an organization. The search is
        limited to the Cloud resources within this scope. The caller must be
        granted the cloudasset.assets.searchAllResources permission on the
        desired scope. If not specified, the configured project property
        (https://cloud.google.com//sdk/docs/configurations#setting_configuration_properties)
        will be used. To find the configured project, run: gcloud config get
        project. To change the setting, run: gcloud config set project
        PROJECT_ID.

        The allowed values are:

        * projects/{PROJECT_ID} (e.g., projects/foo-bar)
        * projects/{PROJECT_NUMBER} (e.g., projects/12345678)
        * folders/{FOLDER_NUMBER} (e.g., folders/1234567)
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

        $ gcloud beta asset search-all-resources
```

### gcloud beta asset search-all-resources

```text
NAME
    gcloud beta asset search-all-resources - searches all Cloud resources
        within the specified accessible scope, such as a project, folder or
        organization

SYNOPSIS
    gcloud beta asset search-all-resources [--asset-types=[ASSET_TYPES,...]]
        [--order-by=ORDER_BY] [--query=QUERY] [--scope=SCOPE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset search-all-resources` | `--asset-types=[ASSET_TYPES,...]` | FLAGS | A list of asset types that this request searches for. |
| `gcloud asset search-all-resources` | `--order-by=ORDER_BY` | FLAGS | A comma-separated list of fields specifying the sorting order of the results. |
| `gcloud asset search-all-resources` | `--query=QUERY` | FLAGS | The query statement. |
| `gcloud asset search-all-resources` | `--read-mask=READ_MASK` | FLAGS | A comma-separated list of fields specifying which fields to be returned in the results. |
| `gcloud asset search-all-resources` | `--scope=SCOPE` | FLAGS | A scope can be a project, a folder, or an organization. |
| `gcloud asset search-all-resources` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud asset search-all-resources` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud asset search-all-resources` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud asset search-all-resources` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/search-all-resources (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
