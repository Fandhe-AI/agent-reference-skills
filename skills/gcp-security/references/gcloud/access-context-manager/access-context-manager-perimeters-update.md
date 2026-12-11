---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/update
---

# gcloud access-context-manager perimeters update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-context-manager perimeters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PERIMETER_ID`), and adds `--policy=POLICY`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-context-manager perimeters update - update the enforced
        configuration for an existing Service Perimeter

SYNOPSIS
    gcloud access-context-manager perimeters update
        (PERIMETER : --policy=POLICY) [--description=DESCRIPTION] [--etag=etag]
        [--title=TITLE] [--type=TYPE]
        [--add-access-levels=[LEVEL,...] | --clear-access-levels
          | --remove-access-levels=[LEVEL,...]
          | --set-access-levels=[LEVEL,...]]
        [--add-resources=[RESOURCES,...] | --clear-resources
          | --remove-resources=[RESOURCES,...]
          | --set-resources=[RESOURCES,...]]
        [--add-restricted-services=[SERVICE,...] | --clear-restricted-services
          | --remove-restricted-services=[SERVICE,...]
          | --set-restricted-services=[SERVICE,...]]
        [--clear-egress-policies | --set-egress-policies=YAML_FILE]
        [--clear-ingress-policies | --set-ingress-policies=YAML_FILE]
        [--clear-vpc-accessible-services
          | --set-vpc-accessible-services=YAML_FILE
          | --enable-vpc-accessible-services
          --add-vpc-allowed-services=[VPC_SERVICE,...]
          | --clear-vpc-allowed-services
          | --remove-vpc-allowed-services=[VPC_SERVICE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates the enforced configuration (status) of a Service
    Perimeter.

EXAMPLES
    To update the enforced configuration for a Service Perimeter:

        $ gcloud access-context-manager perimeters update PERIMETER_ID \
            --add-resources="projects/123,projects/456" \
            --remove-restricted-services="storage.googleapis.com" \
            --add-access-levels="accessPolicies/123/accessLevels/a_level" \
            --enable-vpc-accessible-services --clear-vpc-allowed-services \
            --project=PROJECT_ID \
            --policy=POLICY

POSITIONAL ARGUMENTS
     Perimeter resource - The service perimeter to update. The arguments in
     this group can be used to specify the attributes of this resource.

     This must be specified.

       PERIMETER
          ID of the perimeter or fully qualified identifier for the perimeter.

          To set the perimeter attribute:
          + provide the argument perimeter on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --policy=POLICY
          The ID of the access policy.

          To set the policy attribute:
          + provide the argument perimeter on the command line with a fully
            specified name;
          + provide the argument --policy on the command line;
          + set the property access_context_manager/policy.

FLAGS
     --description=DESCRIPTION
        Long-form description of service perimeter.

     --etag=etag
        The etag for the version of the Access Policy that this operation is to
        be performed on. If, at the time of the operation, the etag for the
        Access Policy stored in Access Context Manager is different from the
        specified etag, then the commit operation will not be performed and the
        call will fail. If etag is not provided, the operation will be
        performed as if a valid etag is provided.

     --title=TITLE
        Short human-readable title of the service perimeter.

     --type=TYPE
        Type of the perimeter.

        A regular perimeter allows resources within this service perimeter to
        import and export data amongst themselves. A project may belong to at
        most one regular service perimeter.

        A bridge perimeter allows resources in different regular service
        perimeters to import and export data between each other. A project may
        belong to multiple bridge service perimeters (only if it also belongs
        to a regular service perimeter). Both restricted and unrestricted
        service lists, as well as access level lists, must be empty.

        TYPE must be one of: bridge, regular.

     These flags modify the member access levels of this perimeter. An
     intra-perimeter request must satisfy these access levels (for example,
     MY_LEVEL; must be in the same access policy as this perimeter) to be
     allowed.

     At most one of these can be specified:

       --add-access-levels=[LEVEL,...]
          Append the given values to the current access levels.

       --clear-access-levels
          Empty the current access levels.

       --remove-access-levels=[LEVEL,...]
          Remove the given values from the current access levels.

       --set-access-levels=[LEVEL,...]
          Completely replace the current access levels with the given values.

     These flags modify the member resources of this perimeter. Resources must
     be projects, in the form projects/<projectnumber>.

     At most one of these can be specified:

       --add-resources=[RESOURCES,...]
          Append the given values to the current resources.

       --clear-resources
          Empty the current resources.

       --remove-resources=[RESOURCES,...]
          Remove the given values from the current resources.

       --set-resources=[RESOURCES,...]
          Completely replace the current resources with the given values.

     These flags modify the member restricted services of this perimeter. The
     perimeter boundary DOES apply to these services (for example,
     storage.googleapis.com).

     At most one of these can be specified:

       --add-restricted-services=[SERVICE,...]
          Append the given values to the current restricted services.

       --clear-restricted-services
          Empty the current restricted services.

       --remove-restricted-services=[SERVICE,...]
          Remove the given values from the current restricted services.

       --set-restricted-services=[SERVICE,...]
          Completely replace the current restricted services with the given
          values.

     These flags modify the enforced EgressPolicies of this ServicePerimeter.

     At most one of these can be specified:

       --clear-egress-policies
          Empties existing enforced Egress Policies.

       --set-egress-policies=YAML_FILE
          Path to a file containing a list of Egress Policies.

          This file contains a list of YAML-compliant objects representing
          Egress Policies described in the API reference.

          For more information about the alpha version, see:
          https://cloud.google.com/access-context-manager/docs/reference/rest/v1alpha/accessPolicies.servicePerimeters
          For more information about non-alpha versions, see:
          https://cloud.google.com/access-context-manager/docs/reference/rest/v1/accessPolicies.servicePerimeters

     These flags modify the enforced IngressPolicies of this ServicePerimeter.

     At most one of these can be specified:

       --clear-ingress-policies
          Empties existing enforced Ingress Policies.

       --set-ingress-policies=YAML_FILE
          Path to a file containing a list of Ingress Policies.

          This file contains a list of YAML-compliant objects representing
          Ingress Policies described in the API reference.

          For more information about the alpha version, see:
          https://cloud.google.com/access-context-manager/docs/reference/rest/v1alpha/accessPolicies.servicePerimeters
          For more information about non-alpha versions, see:
          https://cloud.google.com/access-context-manager/docs/reference/rest/v1/accessPolicies.servicePerimeters

     These flags modify the VpcAccessibleServices of this ServicePerimeter
     config.

     At most one of these can be specified:

       --clear-vpc-accessible-services
          Empties existing enforced VpcAccessibleServices.

       --set-vpc-accessible-services=YAML_FILE
          Path to a file containing a VpcAccessibleServices object.

          This file contains a YAML-compliant object representing
          VpcAccessibleServices described in the API reference.

          For more information about the alpha version, see:
          https://cloud.google.com/access-context-manager/docs/reference/rest/v1alpha/accessPolicies.servicePerimeters
          For more information about non-alpha versions, see:
          https://cloud.google.com/access-context-manager/docs/reference/rest/v1/accessPolicies.servicePerimeters

       Or at least one of these can be specified:

         --enable-vpc-accessible-services
            When specified restrict API calls within the Service Perimeter to
            the set of vpc allowed services. To disable use
            '--no-enable-vpc-accessible-services'.

         These flags modify the member vpc allowed services of this perimeter.
         Services allowed to be called within the Perimeter when VPC Accessible
         Services is enabled

         At most one of these can be specified:

           --add-vpc-allowed-services=[VPC_SERVICE,...]
              Append the given values to the current vpc allowed services.

           --clear-vpc-allowed-services
              Empty the current vpc allowed services.

           --remove-vpc-allowed-services=[VPC_SERVICE,...]
              Remove the given values from the current vpc allowed services.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-context-manager perimeters update

        $ gcloud beta access-context-manager perimeters update
```

### gcloud beta access-context-manager perimeters update

```text
NAME
    gcloud beta access-context-manager perimeters update - update the enforced
        configuration for an existing Service Perimeter

SYNOPSIS
    gcloud beta access-context-manager perimeters update
        (PERIMETER : --policy=POLICY) [--description=DESCRIPTION] [--etag=etag]
        [--title=TITLE] [--type=TYPE]
        [--add-access-levels=[LEVEL,...] | --clear-access-levels
          | --remove-access-levels=[LEVEL,...]
          | --set-access-levels=[LEVEL,...]]
        [--add-resources=[RESOURCES,...] | --clear-resources
          | --remove-resources=[RESOURCES,...]
          | --set-resources=[RESOURCES,...]]
        [--add-restricted-services=[SERVICE,...] | --clear-restricted-services
          | --remove-restricted-services=[SERVICE,...]
          | --set-restricted-services=[SERVICE,...]]
        [--clear-egress-policies | --set-egress-policies=YAML_FILE]
        [--clear-ingress-policies | --set-ingress-policies=YAML_FILE]
        [--clear-vpc-accessible-services
          | --set-vpc-accessible-services=YAML_FILE
          | --enable-vpc-accessible-services
          --add-vpc-allowed-services=[VPC_SERVICE,...]
          | --clear-vpc-allowed-services
          | --remove-vpc-allowed-services=[VPC_SERVICE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-context-manager perimeters update

```text
NAME
    gcloud alpha access-context-manager perimeters update - update the enforced
        configuration for an existing Service Perimeter

SYNOPSIS
    gcloud alpha access-context-manager perimeters update
        (PERIMETER : --policy=POLICY) [--description=DESCRIPTION] [--etag=etag]
        [--title=TITLE] [--type=TYPE]
        [--add-access-levels=[LEVEL,...] | --clear-access-levels
          | --remove-access-levels=[LEVEL,...]
          | --set-access-levels=[LEVEL,...]]
        [--add-resources=[RESOURCES,...] | --clear-resources
          | --remove-resources=[RESOURCES,...]
          | --set-resources=[RESOURCES,...]]
        [--add-restricted-services=[SERVICE,...] | --clear-restricted-services
          | --remove-restricted-services=[SERVICE,...]
          | --set-restricted-services=[SERVICE,...]]
        [--clear-egress-policies | --set-egress-policies=YAML_FILE]
        [--clear-ingress-policies | --set-ingress-policies=YAML_FILE]
        [--clear-vpc-accessible-services
          | --set-vpc-accessible-services=YAML_FILE
          | --enable-vpc-accessible-services
          --add-vpc-allowed-services=[VPC_SERVICE,...]
          | --clear-vpc-allowed-services
          | --remove-vpc-allowed-services=[VPC_SERVICE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-context-manager perimeters update` | `PERIMETER` | POSITIONAL ARGUMENTS | ID of the perimeter or fully qualified identifier for the perimeter. |
| `gcloud access-context-manager perimeters update` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud access-context-manager perimeters update` | `--description=DESCRIPTION` | FLAGS | Long-form description of service perimeter. |
| `gcloud access-context-manager perimeters update` | `--etag=etag` | FLAGS | The etag for the version of the Access Policy that this operation is to be performed on. |
| `gcloud access-context-manager perimeters update` | `--title=TITLE` | FLAGS | Short human-readable title of the service perimeter. |
| `gcloud access-context-manager perimeters update` | `--type=TYPE` | FLAGS | Type of the perimeter. |
| `gcloud access-context-manager perimeters update` | `--add-access-levels=[LEVEL,...]` | FLAGS | Append the given values to the current access levels. |
| `gcloud access-context-manager perimeters update` | `--clear-access-levels` | FLAGS | Empty the current access levels. |
| `gcloud access-context-manager perimeters update` | `--remove-access-levels=[LEVEL,...]` | FLAGS | Remove the given values from the current access levels. |
| `gcloud access-context-manager perimeters update` | `--set-access-levels=[LEVEL,...]` | FLAGS | Completely replace the current access levels with the given values. |
| `gcloud access-context-manager perimeters update` | `--add-resources=[RESOURCES,...]` | FLAGS | Append the given values to the current resources. |
| `gcloud access-context-manager perimeters update` | `--clear-resources` | FLAGS | Empty the current resources. |
| `gcloud access-context-manager perimeters update` | `--remove-resources=[RESOURCES,...]` | FLAGS | Remove the given values from the current resources. |
| `gcloud access-context-manager perimeters update` | `--set-resources=[RESOURCES,...]` | FLAGS | Completely replace the current resources with the given values. |
| `gcloud access-context-manager perimeters update` | `--add-restricted-services=[SERVICE,...]` | FLAGS | Append the given values to the current restricted services. |
| `gcloud access-context-manager perimeters update` | `--clear-restricted-services` | FLAGS | Empty the current restricted services. |
| `gcloud access-context-manager perimeters update` | `--remove-restricted-services=[SERVICE,...]` | FLAGS | Remove the given values from the current restricted services. |
| `gcloud access-context-manager perimeters update` | `--set-restricted-services=[SERVICE,...]` | FLAGS | Completely replace the current restricted services with the given values. |
| `gcloud access-context-manager perimeters update` | `--clear-egress-policies` | FLAGS | Empties existing enforced Egress Policies. |
| `gcloud access-context-manager perimeters update` | `--set-egress-policies=YAML_FILE` | FLAGS | Path to a file containing a list of Egress Policies. |
| `gcloud access-context-manager perimeters update` | `--clear-ingress-policies` | FLAGS | Empties existing enforced Ingress Policies. |
| `gcloud access-context-manager perimeters update` | `--set-ingress-policies=YAML_FILE` | FLAGS | Path to a file containing a list of Ingress Policies. |
| `gcloud access-context-manager perimeters update` | `--clear-vpc-accessible-services` | FLAGS | Empties existing enforced VpcAccessibleServices. |
| `gcloud access-context-manager perimeters update` | `--set-vpc-accessible-services=YAML_FILE` | FLAGS | Path to a file containing a VpcAccessibleServices object. |
| `gcloud access-context-manager perimeters update` | `--enable-vpc-accessible-services` | FLAGS | When specified restrict API calls within the Service Perimeter to the set of vpc allowed services. |
| `gcloud access-context-manager perimeters update` | `--add-vpc-allowed-services=[VPC_SERVICE,...]` | FLAGS | Append the given values to the current vpc allowed services. |
| `gcloud access-context-manager perimeters update` | `--clear-vpc-allowed-services` | FLAGS | Empty the current vpc allowed services. |
| `gcloud access-context-manager perimeters update` | `--remove-vpc-allowed-services=[VPC_SERVICE,...]` | FLAGS | Remove the given values from the current vpc allowed services. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PERIMETER_ID`), also in their descriptions. Examples that omit the `--policy` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--policy=POLICY`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
