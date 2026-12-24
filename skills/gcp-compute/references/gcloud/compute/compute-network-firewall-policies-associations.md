---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/associations
---

# gcloud compute network-firewall-policies associations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-firewall-policies associations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies associations create - create a new
        association between a firewall policy and a network

SYNOPSIS
    gcloud compute network-firewall-policies associations create
        --firewall-policy=FIREWALL_POLICY --network=NETWORK [--name=NAME]
        [--priority=PRIORITY]
        [--associated-policy-to-be-replaced=ASSOCIATED_POLICY_TO_BE_REPLACED
          | --replace-association-on-target]
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies associations create is used to
    create network firewall policy associations. A network firewall policy is a
    set of rules that controls access to various resources.

EXAMPLES
    To associate a global network firewall policy with name FIREWALL_POLICY_ID to
    network my-network with an association named my-association, run:

        $ gcloud compute network-firewall-policies associations create \
            --firewall-policy=FIREWALL_POLICY_ID --network=my-network \
            --name=my-association --global-firewall-policy \
            --project=PROJECT_ID

    To associate a network firewall policy with name FIREWALL_POLICY_ID in region
    region-a to network my-network with an association named my-association,
    run:

        $ gcloud compute network-firewall-policies associations create \
            --firewall-policy=FIREWALL_POLICY_ID --network=my-network \
            --name=my-association --firewall-policy-region=region-a \
            --project=PROJECT_ID

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Name of the network firewall policy to associate with a target
        resource, such as a VPC network. This value must be provided as a
        string representing the short name of the policy (for example,
        my-policy).

     --network=NETWORK
        Name of the network with which the association is created.

OPTIONAL FLAGS
     --name=NAME
        Name of the association.

     --priority=PRIORITY
        Priority of the association.

     At most one of these can be specified:

       --associated-policy-to-be-replaced=ASSOCIATED_POLICY_TO_BE_REPLACED
          Name of an already associated firewall policy to replace.

       --replace-association-on-target
          By default, if you attempt to insert an association to a network that
          is already associated with a firewall policy the method will fail. If
          this is set, the existing association will be deleted at the same
          time that the new association is created.

     At most one of these can be specified:

       --firewall-policy-region=FIREWALL_POLICY_REGION
          Region of the network firewall policy for which to create the
          association, specified as a string identifier (for example,
          us-central1). Providing this value overrides the default
          compute/region property value for this command invocation.

       --global-firewall-policy
          Indicate that the associated network firewall policy is a global
          resource. When specified, the command locates the policy provided via
          the --firewall-policy flag within the global scope instead of a
          regional scope. This flag is mutually exclusive with
          --firewall-policy-region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies associations create

        $ gcloud beta compute network-firewall-policies associations create
```

### gcloud compute network-firewall-policies associations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies associations delete - delete a new
        association between a firewall policy and an network or folder resource

SYNOPSIS
    gcloud compute network-firewall-policies associations delete
        --firewall-policy=FIREWALL_POLICY --name=NAME
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies associations delete is used to
    delete network firewall policy associations. An network firewall policy is
    a set of rules that controls access to various resources.

EXAMPLES
    To delete an association from a global network firewall policy with NAME
    FIREWALL_POLICY_ID and association name my-association, run:

        $ gcloud compute network-firewall-policies associations delete \
            --firewall-policy=FIREWALL_POLICY_ID --name=my-association \
            --global-firewall-policy \
            --project=PROJECT_ID

    To delete an association from a regional network firewall policy with NAME
    FIREWALL_POLICY_ID in region region-a and association name my-association, run:

        $ gcloud compute network-firewall-policies associations delete \
            --firewall-policy=FIREWALL_POLICY_ID --name=my-association \
            --firewall-policy-region=region-a \
            --project=PROJECT_ID

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Name of the network firewall policy from which to delete the
        association. This value explicitly identifies the target network
        firewall policy whose link to a resource, such as a VPC network, is
        being removed (for example, my-policy).

     --name=NAME
        Name of the association to delete.

OPTIONAL FLAGS
     At most one of these can be specified:

       --firewall-policy-region=FIREWALL_POLICY_REGION
          Google Cloud region string (for example, us-central1) of the network
          firewall policy whose association is being deleted. This value
          explicitly identifies the geographic location of the firewall policy
          and overrides any default compute/region property value configured
          for this command invocation.

       --global-firewall-policy
          Indicate that the referenced network firewall policy is global in
          scope. When specified, the command targets and deletes the
          association from a global network firewall policy rather than a
          regional one. This flag is mutually exclusive with
          --firewall-policy-region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies associations delete

        $ gcloud beta compute network-firewall-policies associations delete
```

### gcloud compute network-firewall-policies associations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-firewall-policies associations update - update
        association between a firewall policy and a network

SYNOPSIS
    gcloud compute network-firewall-policies associations update
        --firewall-policy=FIREWALL_POLICY --name=NAME --priority=PRIORITY
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-firewall-policies associations update is used to
    update network firewall policy associations. A network firewall policy is a
    set of rules that controls access to various resources.

EXAMPLES
    To update priority of association named my-association on network firewall
    policy with name FIREWALL_POLICY_ID in region region-a, run:

        $ gcloud compute network-firewall-policies associations update \
            --firewall-policy=FIREWALL_POLICY_ID --name=my-association \
            --firewall-policy-region=region-a --priority=new-priority \
            --project=PROJECT_ID

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Firewall policy ID with which to update association.

     --name=NAME
        Name of the association.

     --priority=PRIORITY
        Priority of the association.

OPTIONAL FLAGS
     At most one of these can be specified:

       --firewall-policy-region=FIREWALL_POLICY_REGION
          Region of the firewall policy to update. Overrides the default
          compute/region property value for this command invocation.

       --global-firewall-policy
          If set, the firewall policy is global.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-firewall-policies associations update

        $ gcloud beta compute network-firewall-policies associations update
```

### gcloud beta compute network-firewall-policies associations create

```text
NAME
    gcloud beta compute network-firewall-policies associations create - create
        a new association between a firewall policy and a network

SYNOPSIS
    gcloud beta compute network-firewall-policies associations create
        --firewall-policy=FIREWALL_POLICY --network=NETWORK [--name=NAME]
        [--priority=PRIORITY]
        [--associated-policy-to-be-replaced=ASSOCIATED_POLICY_TO_BE_REPLACED
          | --replace-association-on-target]
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-firewall-policies associations delete

```text
NAME
    gcloud beta compute network-firewall-policies associations delete - delete
        a new association between a firewall policy and an network or folder
        resource

SYNOPSIS
    gcloud beta compute network-firewall-policies associations delete
        --firewall-policy=FIREWALL_POLICY --name=NAME
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-firewall-policies associations update

```text
NAME
    gcloud beta compute network-firewall-policies associations update - update
        association between a firewall policy and a network

SYNOPSIS
    gcloud beta compute network-firewall-policies associations update
        --firewall-policy=FIREWALL_POLICY --name=NAME --priority=PRIORITY
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies associations create

```text
NAME
    gcloud alpha compute network-firewall-policies associations create - create
        a new association between a firewall policy and a network

SYNOPSIS
    gcloud alpha compute network-firewall-policies associations create
        --firewall-policy=FIREWALL_POLICY --network=NETWORK [--name=NAME]
        [--priority=PRIORITY]
        [--associated-policy-to-be-replaced=ASSOCIATED_POLICY_TO_BE_REPLACED
          | --replace-association-on-target]
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies associations delete

```text
NAME
    gcloud alpha compute network-firewall-policies associations delete - delete
        a new association between a firewall policy and an network or folder
        resource

SYNOPSIS
    gcloud alpha compute network-firewall-policies associations delete
        --firewall-policy=FIREWALL_POLICY --name=NAME
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-firewall-policies associations update

```text
NAME
    gcloud alpha compute network-firewall-policies associations update - update
        association between a firewall policy and a network

SYNOPSIS
    gcloud alpha compute network-firewall-policies associations update
        --firewall-policy=FIREWALL_POLICY --name=NAME --priority=PRIORITY
        [--firewall-policy-region=FIREWALL_POLICY_REGION
          | --global-firewall-policy] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-firewall-policies associations create` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Name of the network firewall policy to associate with a target resource, such as a VPC network. |
| `gcloud compute network-firewall-policies associations create` | `--network=NETWORK` | REQUIRED FLAGS | Name of the network with which the association is created. |
| `gcloud compute network-firewall-policies associations create` | `--name=NAME` | OPTIONAL FLAGS | Name of the association. |
| `gcloud compute network-firewall-policies associations create` | `--priority=PRIORITY` | OPTIONAL FLAGS | Priority of the association. |
| `gcloud compute network-firewall-policies associations create` | `--associated-policy-to-be-replaced=ASSOCIATED_POLICY_TO_BE_REPLACED` | OPTIONAL FLAGS | Name of an already associated firewall policy to replace. |
| `gcloud compute network-firewall-policies associations create` | `--replace-association-on-target` | OPTIONAL FLAGS | By default, if you attempt to insert an association to a network that is already associated with a firewall policy the method will fail. |
| `gcloud compute network-firewall-policies associations create` | `--firewall-policy-region=FIREWALL_POLICY_REGION` | OPTIONAL FLAGS | Region of the network firewall policy for which to create the association, specified as a string identifier (for example, us-central1). |
| `gcloud compute network-firewall-policies associations create` | `--global-firewall-policy` | OPTIONAL FLAGS | Indicate that the associated network firewall policy is a global resource. |
| `gcloud compute network-firewall-policies associations delete` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Name of the network firewall policy from which to delete the association. |
| `gcloud compute network-firewall-policies associations delete` | `--name=NAME` | REQUIRED FLAGS | Name of the association to delete. |
| `gcloud compute network-firewall-policies associations delete` | `--firewall-policy-region=FIREWALL_POLICY_REGION` | OPTIONAL FLAGS | Google Cloud region string (for example, us-central1) of the network firewall policy whose association is being deleted. |
| `gcloud compute network-firewall-policies associations delete` | `--global-firewall-policy` | OPTIONAL FLAGS | Indicate that the referenced network firewall policy is global in scope. |
| `gcloud compute network-firewall-policies associations update` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Firewall policy ID with which to update association. |
| `gcloud compute network-firewall-policies associations update` | `--name=NAME` | REQUIRED FLAGS | Name of the association. |
| `gcloud compute network-firewall-policies associations update` | `--priority=PRIORITY` | REQUIRED FLAGS | Priority of the association. |
| `gcloud compute network-firewall-policies associations update` | `--firewall-policy-region=FIREWALL_POLICY_REGION` | OPTIONAL FLAGS | Region of the firewall policy to update. |
| `gcloud compute network-firewall-policies associations update` | `--global-firewall-policy` | OPTIONAL FLAGS | If set, the firewall policy is global. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FIREWALL_POLICY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-firewall-policies/associations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
