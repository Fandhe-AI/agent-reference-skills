---
source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/active-directories
---

# gcloud netapp active-directories

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud netapp active-directories create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp active-directories create - create a Cloud NetApp Active
        Directory

SYNOPSIS
    gcloud netapp active-directories create
        (ACTIVE_DIRECTORY : --location=LOCATION) --dns=DNS --domain=DOMAIN
        --net-bios-prefix=NET_BIOS_PREFIX --password=PASSWORD
        --username=USERNAME [--administrators=[ADMINISTRATOR,...]] [--async]
        [--backup-operators=[BACKUP_OPERATOR,...]] [--description=DESCRIPTION]
        [--enable-aes=ENABLE_AES] [--enable-ldap-signing=ENABLE_LDAP_SIGNING]
        [--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS]
        [--kdc-hostname=KDC_HOSTNAME] [--kdc-ip=KDC_IP]
        [--labels=[KEY=VALUE,...]] [--nfs-users-with-ldap=NFS_USERS_WITH_LDAP]
        [--organizational-unit=ORGANIZATIONAL_UNIT]
        [--security-operators=[SECURITY_OPERATOR,...]] [--site=SITE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates an AD (Active Directory) config for Cloud NetApp Volumes.

EXAMPLES
    The following command creates an AD named AD_NAME with the required
    arguments:

        $ gcloud netapp active-directories create AD_NAME \
          --location=us-central1 --domain=example-domain.com \
          --dns=0.0.0.0 --net-bios-prefix=prefix-1 --enable-aes=true \
          --username=user1 --password="secure1" \
          --backup-operators=backup_op1,backup_op2 \
          --security-operators=sec_op1,sec_op2 --enable-ldap-signing=false \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Active directory resource - The Active Directory to create. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument active_directory on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACTIVE_DIRECTORY
          ID of the active_directory or fully qualified identifier for the
          active_directory.

          To set the active_directory attribute:
          + provide the argument active_directory on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the active_directory.

          To set the location attribute:
          + provide the argument active_directory on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

REQUIRED FLAGS
     --dns=DNS
        A comma separated list of DNS server IP addresses for the Active
        Directory domain.

     --domain=DOMAIN
        The Active Directory domain.

     --net-bios-prefix=NET_BIOS_PREFIX
        NetBIOS prefix name of the server.

     --password=PASSWORD
        Password of the Active Directory domain administrator.

     --username=USERNAME
        Username of the Active Directory domain administrator.

OPTIONAL FLAGS
     --administrators=[ADMINISTRATOR,...]
        Members of the Active Directory built-in Administrators group.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --backup-operators=[BACKUP_OPERATOR,...]
        Users to be added to the Built-in Backup Operator Active Directory
        group.

     --description=DESCRIPTION
        A description of the Cloud NetApp Active Directory

     --enable-aes=ENABLE_AES
        The Boolean value indiciating whether AES encryption will be enabled
        for SMB communication.

     --enable-ldap-signing=ENABLE_LDAP_SIGNING
        Boolean flag that specifies whether or not LDAP traffic needs to be
        signed.

     --encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS
        Boolean flag that specifies whether traffic between SMB server to
        Domain Controller (DC) will be encrypted.

     --kdc-hostname=KDC_HOSTNAME
        Name of the Active Directory machine.

     --kdc-ip=KDC_IP
        KDC server IP address for the Active Directory machine.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --nfs-users-with-ldap=NFS_USERS_WITH_LDAP
        Boolean flag that allows access to local users and LDAP users. If
        access is needed only for LDAP users, it has to be disabled.

     --organizational-unit=ORGANIZATIONAL_UNIT
        The Organizational Unit (OU) within the Windows Active Directory the
        user belongs to.

     --security-operators=[SECURITY_OPERATOR,...]
        Domain users to be given the Security privilege.

     --site=SITE
        The Active Directory site the service will limit Domain Controller
        discovery to.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp active-directories create

        $ gcloud beta netapp active-directories create
```

### gcloud netapp active-directories delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp active-directories delete - delete a Cloud NetApp Active
        Directory

SYNOPSIS
    gcloud netapp active-directories delete
        (ACTIVE_DIRECTORY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes an AD (Active Directory) config for Cloud NetApp Volumes.

EXAMPLES
    The following command deletes an AD named AD_NAME with the required
    arguments:

        $ gcloud netapp active-directories delete AD_NAME \
          --location=us-central1 \
          --project=PROJECT_ID

    To delete a AD Config asynchronously, run the following command:

        $ gcloud netapp active-directories delete AD_NAME \
          --location=us-central1 --async \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Active directory resource - The Active Directory to delete. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument active_directory on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACTIVE_DIRECTORY
          ID of the active_directory or fully qualified identifier for the
          active_directory.

          To set the active_directory attribute:
          + provide the argument active_directory on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the active_directory.

          To set the location attribute:
          + provide the argument active_directory on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp active-directories delete

        $ gcloud beta netapp active-directories delete
```

### gcloud netapp active-directories describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp active-directories describe - show metadata for a Cloud
        NetApp Active Directory

SYNOPSIS
    gcloud netapp active-directories describe
        (ACTIVE_DIRECTORY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes an AD (Active Directory) config for Cloud NetApp Volumes.

EXAMPLES
    The following command describes an AD named AD_NAME with the required
    arguments:

        $ gcloud netapp active-directories describe AD_NAME \
          --location=us-central1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Active directory resource - The Active Directory to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument active_directory on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACTIVE_DIRECTORY
          ID of the active_directory or fully qualified identifier for the
          active_directory.

          To set the active_directory attribute:
          + provide the argument active_directory on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the active_directory.

          To set the location attribute:
          + provide the argument active_directory on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp active-directories describe

        $ gcloud beta netapp active-directories describe
```

### gcloud netapp active-directories list

```text
NAME
    gcloud netapp active-directories list - list Cloud NetApp Active
        Directories

SYNOPSIS
    gcloud netapp active-directories list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists AD (Active Directory) configs for Cloud NetApp Volumes.

EXAMPLES
    The following command lists AD configs in the given project and location:

        $ gcloud netapp active-directories list --location=us-central1

FLAGS
     Location resource - The location in which to list Active Directories. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * uses all locations by default. with a fully specified name;
      * set the property netapp/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * uses all locations by default.;
        * set the property netapp/location.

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

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp active-directories list

        $ gcloud beta netapp active-directories list
```

### gcloud netapp active-directories update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud netapp active-directories update - update a Cloud NetApp Active
        Directory

SYNOPSIS
    gcloud netapp active-directories update
        (ACTIVE_DIRECTORY : --location=LOCATION) --dns=DNS --domain=DOMAIN
        --net-bios-prefix=NET_BIOS_PREFIX --password=PASSWORD
        --username=USERNAME [--administrators=[ADMINISTRATOR,...]] [--async]
        [--backup-operators=[BACKUP_OPERATOR,...]] [--description=DESCRIPTION]
        [--enable-aes=ENABLE_AES] [--enable-ldap-signing=ENABLE_LDAP_SIGNING]
        [--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS]
        [--kdc-hostname=KDC_HOSTNAME] [--kdc-ip=KDC_IP]
        [--nfs-users-with-ldap=NFS_USERS_WITH_LDAP]
        [--organizational-unit=ORGANIZATIONAL_UNIT]
        [--security-operators=[SECURITY_OPERATOR,...]] [--site=SITE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Updates AD (Active Directory) configs for Cloud NetApp Volumes.

EXAMPLES
    The following command updates an AD config in the given project and
    location with specified arguments:

        $ gcloud netapp active-directories update AD_NAME \
          --location=us-central1 --domain=new-domain.com --dns=1.1.1.1 \
          --site=new_site --net-bios-prefix=new_prefix \
          --organizational-unit=ou2 --enable-aes=true --username=user2 \
          --password="secure2" --backup-operators=backup_op1,backup_op2 \
          --security-operators=secure_op1,secure_op2 \
          --administrators=admin_op1,admin_op2 \
          --enable-ldap-signing=true --encrypt-dc-connections=yes \
          --kdc-hostname=kdc-host1 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Active directory resource - The Active Directory to update. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument active_directory on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ACTIVE_DIRECTORY
          ID of the active_directory or fully qualified identifier for the
          active_directory.

          To set the active_directory attribute:
          + provide the argument active_directory on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the active_directory.

          To set the location attribute:
          + provide the argument active_directory on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property netapp/location.

REQUIRED FLAGS
     --dns=DNS
        A comma separated list of DNS server IP addresses for the Active
        Directory domain.

     --domain=DOMAIN
        The Active Directory domain.

     --net-bios-prefix=NET_BIOS_PREFIX
        NetBIOS prefix name of the server.

     --password=PASSWORD
        Password of the Active Directory domain administrator.

     --username=USERNAME
        Username of the Active Directory domain administrator.

OPTIONAL FLAGS
     --administrators=[ADMINISTRATOR,...]
        Members of the Active Directory built-in Administrators group.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --backup-operators=[BACKUP_OPERATOR,...]
        Users to be added to the Built-in Backup Operator Active Directory
        group.

     --description=DESCRIPTION
        A description of the Cloud NetApp Active Directory

     --enable-aes=ENABLE_AES
        The Boolean value indiciating whether AES encryption will be enabled
        for SMB communication.

     --enable-ldap-signing=ENABLE_LDAP_SIGNING
        Boolean flag that specifies whether or not LDAP traffic needs to be
        signed.

     --encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS
        Boolean flag that specifies whether traffic between SMB server to
        Domain Controller (DC) will be encrypted.

     --kdc-hostname=KDC_HOSTNAME
        Name of the Active Directory machine.

     --kdc-ip=KDC_IP
        KDC server IP address for the Active Directory machine.

     --nfs-users-with-ldap=NFS_USERS_WITH_LDAP
        Boolean flag that allows access to local users and LDAP users. If
        access is needed only for LDAP users, it has to be disabled.

     --organizational-unit=ORGANIZATIONAL_UNIT
        The Organizational Unit (OU) within the Windows Active Directory the
        user belongs to.

     --security-operators=[SECURITY_OPERATOR,...]
        Domain users to be given the Security privilege.

     --site=SITE
        The Active Directory site the service will limit Domain Controller
        discovery to.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud netapp active-directories update --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud netapp active-directories update --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha netapp active-directories update

        $ gcloud beta netapp active-directories update
```

### gcloud beta netapp active-directories create

```text
NAME
    gcloud beta netapp active-directories create - create a Cloud NetApp Active
        Directory

SYNOPSIS
    gcloud beta netapp active-directories create
        (ACTIVE_DIRECTORY : --location=LOCATION) --dns=DNS --domain=DOMAIN
        --net-bios-prefix=NET_BIOS_PREFIX --password=PASSWORD
        --username=USERNAME [--administrators=[ADMINISTRATOR,...]] [--async]
        [--backup-operators=[BACKUP_OPERATOR,...]] [--description=DESCRIPTION]
        [--enable-aes=ENABLE_AES] [--enable-ldap-signing=ENABLE_LDAP_SIGNING]
        [--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS]
        [--kdc-hostname=KDC_HOSTNAME] [--kdc-ip=KDC_IP]
        [--labels=[KEY=VALUE,...]] [--nfs-users-with-ldap=NFS_USERS_WITH_LDAP]
        [--organizational-unit=ORGANIZATIONAL_UNIT]
        [--security-operators=[SECURITY_OPERATOR,...]] [--site=SITE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp active-directories delete

```text
NAME
    gcloud beta netapp active-directories delete - delete a Cloud NetApp Active
        Directory

SYNOPSIS
    gcloud beta netapp active-directories delete
        (ACTIVE_DIRECTORY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp active-directories describe

```text
NAME
    gcloud beta netapp active-directories describe - show metadata for a Cloud
        NetApp Active Directory

SYNOPSIS
    gcloud beta netapp active-directories describe
        (ACTIVE_DIRECTORY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp active-directories list

```text
NAME
    gcloud beta netapp active-directories list - list Cloud NetApp Active
        Directories

SYNOPSIS
    gcloud beta netapp active-directories list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta netapp active-directories update

```text
NAME
    gcloud beta netapp active-directories update - update a Cloud NetApp Active
        Directory

SYNOPSIS
    gcloud beta netapp active-directories update
        (ACTIVE_DIRECTORY : --location=LOCATION) --dns=DNS --domain=DOMAIN
        --net-bios-prefix=NET_BIOS_PREFIX --password=PASSWORD
        --username=USERNAME [--administrators=[ADMINISTRATOR,...]] [--async]
        [--backup-operators=[BACKUP_OPERATOR,...]] [--description=DESCRIPTION]
        [--enable-aes=ENABLE_AES] [--enable-ldap-signing=ENABLE_LDAP_SIGNING]
        [--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS]
        [--kdc-hostname=KDC_HOSTNAME] [--kdc-ip=KDC_IP]
        [--nfs-users-with-ldap=NFS_USERS_WITH_LDAP]
        [--organizational-unit=ORGANIZATIONAL_UNIT]
        [--security-operators=[SECURITY_OPERATOR,...]] [--site=SITE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp active-directories create

```text
NAME
    gcloud alpha netapp active-directories create - create a Cloud NetApp
        Active Directory

SYNOPSIS
    gcloud alpha netapp active-directories create
        (ACTIVE_DIRECTORY : --location=LOCATION) --dns=DNS --domain=DOMAIN
        --net-bios-prefix=NET_BIOS_PREFIX --password=PASSWORD
        --username=USERNAME [--administrators=[ADMINISTRATOR,...]] [--async]
        [--backup-operators=[BACKUP_OPERATOR,...]] [--description=DESCRIPTION]
        [--enable-aes=ENABLE_AES] [--enable-ldap-signing=ENABLE_LDAP_SIGNING]
        [--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS]
        [--kdc-hostname=KDC_HOSTNAME] [--kdc-ip=KDC_IP]
        [--labels=[KEY=VALUE,...]] [--nfs-users-with-ldap=NFS_USERS_WITH_LDAP]
        [--organizational-unit=ORGANIZATIONAL_UNIT]
        [--security-operators=[SECURITY_OPERATOR,...]] [--site=SITE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp active-directories delete

```text
NAME
    gcloud alpha netapp active-directories delete - delete a Cloud NetApp
        Active Directory

SYNOPSIS
    gcloud alpha netapp active-directories delete
        (ACTIVE_DIRECTORY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp active-directories describe

```text
NAME
    gcloud alpha netapp active-directories describe - show metadata for a Cloud
        NetApp Active Directory

SYNOPSIS
    gcloud alpha netapp active-directories describe
        (ACTIVE_DIRECTORY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp active-directories list

```text
NAME
    gcloud alpha netapp active-directories list - list Cloud NetApp Active
        Directories

SYNOPSIS
    gcloud alpha netapp active-directories list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha netapp active-directories update

```text
NAME
    gcloud alpha netapp active-directories update - update a Cloud NetApp
        Active Directory

SYNOPSIS
    gcloud alpha netapp active-directories update
        (ACTIVE_DIRECTORY : --location=LOCATION) --dns=DNS --domain=DOMAIN
        --net-bios-prefix=NET_BIOS_PREFIX --password=PASSWORD
        --username=USERNAME [--administrators=[ADMINISTRATOR,...]] [--async]
        [--backup-operators=[BACKUP_OPERATOR,...]] [--description=DESCRIPTION]
        [--enable-aes=ENABLE_AES] [--enable-ldap-signing=ENABLE_LDAP_SIGNING]
        [--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS]
        [--kdc-hostname=KDC_HOSTNAME] [--kdc-ip=KDC_IP]
        [--nfs-users-with-ldap=NFS_USERS_WITH_LDAP]
        [--organizational-unit=ORGANIZATIONAL_UNIT]
        [--security-operators=[SECURITY_OPERATOR,...]] [--site=SITE]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud netapp active-directories create` | `ACTIVE_DIRECTORY` | POSITIONAL ARGUMENTS | ID of the active\_directory or fully qualified identifier for the active\_directory. |
| `gcloud netapp active-directories create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the active\_directory. |
| `gcloud netapp active-directories create` | `--dns=DNS` | REQUIRED FLAGS | A comma separated list of DNS server IP addresses for the Active Directory domain. |
| `gcloud netapp active-directories create` | `--domain=DOMAIN` | REQUIRED FLAGS | The Active Directory domain. |
| `gcloud netapp active-directories create` | `--net-bios-prefix=NET_BIOS_PREFIX` | REQUIRED FLAGS | NetBIOS prefix name of the server. |
| `gcloud netapp active-directories create` | `--password=PASSWORD` | REQUIRED FLAGS | Password of the Active Directory domain administrator. |
| `gcloud netapp active-directories create` | `--username=USERNAME` | REQUIRED FLAGS | Username of the Active Directory domain administrator. |
| `gcloud netapp active-directories create` | `--administrators=[ADMINISTRATOR,...]` | OPTIONAL FLAGS | Members of the Active Directory built-in Administrators group. |
| `gcloud netapp active-directories create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp active-directories create` | `--backup-operators=[BACKUP_OPERATOR,...]` | OPTIONAL FLAGS | Users to be added to the Built-in Backup Operator Active Directory group. |
| `gcloud netapp active-directories create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the Cloud NetApp Active Directory |
| `gcloud netapp active-directories create` | `--enable-aes=ENABLE_AES` | OPTIONAL FLAGS | The Boolean value indiciating whether AES encryption will be enabled for SMB communication. |
| `gcloud netapp active-directories create` | `--enable-ldap-signing=ENABLE_LDAP_SIGNING` | OPTIONAL FLAGS | Boolean flag that specifies whether or not LDAP traffic needs to be signed. |
| `gcloud netapp active-directories create` | `--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS` | OPTIONAL FLAGS | Boolean flag that specifies whether traffic between SMB server to Domain Controller (DC) will be encrypted. |
| `gcloud netapp active-directories create` | `--kdc-hostname=KDC_HOSTNAME` | OPTIONAL FLAGS | Name of the Active Directory machine. |
| `gcloud netapp active-directories create` | `--kdc-ip=KDC_IP` | OPTIONAL FLAGS | KDC server IP address for the Active Directory machine. |
| `gcloud netapp active-directories create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud netapp active-directories create` | `--nfs-users-with-ldap=NFS_USERS_WITH_LDAP` | OPTIONAL FLAGS | Boolean flag that allows access to local users and LDAP users. |
| `gcloud netapp active-directories create` | `--organizational-unit=ORGANIZATIONAL_UNIT` | OPTIONAL FLAGS | The Organizational Unit (OU) within the Windows Active Directory the user belongs to. |
| `gcloud netapp active-directories create` | `--security-operators=[SECURITY_OPERATOR,...]` | OPTIONAL FLAGS | Domain users to be given the Security privilege. |
| `gcloud netapp active-directories create` | `--site=SITE` | OPTIONAL FLAGS | The Active Directory site the service will limit Domain Controller discovery to. |
| `gcloud netapp active-directories delete` | `ACTIVE_DIRECTORY` | POSITIONAL ARGUMENTS | ID of the active\_directory or fully qualified identifier for the active\_directory. |
| `gcloud netapp active-directories delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the active\_directory. |
| `gcloud netapp active-directories delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp active-directories describe` | `ACTIVE_DIRECTORY` | POSITIONAL ARGUMENTS | ID of the active\_directory or fully qualified identifier for the active\_directory. |
| `gcloud netapp active-directories describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the active\_directory. |
| `gcloud netapp active-directories list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud netapp active-directories list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud netapp active-directories list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud netapp active-directories list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud netapp active-directories list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud netapp active-directories list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud netapp active-directories update` | `ACTIVE_DIRECTORY` | POSITIONAL ARGUMENTS | ID of the active\_directory or fully qualified identifier for the active\_directory. |
| `gcloud netapp active-directories update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the active\_directory. |
| `gcloud netapp active-directories update` | `--dns=DNS` | REQUIRED FLAGS | A comma separated list of DNS server IP addresses for the Active Directory domain. |
| `gcloud netapp active-directories update` | `--domain=DOMAIN` | REQUIRED FLAGS | The Active Directory domain. |
| `gcloud netapp active-directories update` | `--net-bios-prefix=NET_BIOS_PREFIX` | REQUIRED FLAGS | NetBIOS prefix name of the server. |
| `gcloud netapp active-directories update` | `--password=PASSWORD` | REQUIRED FLAGS | Password of the Active Directory domain administrator. |
| `gcloud netapp active-directories update` | `--username=USERNAME` | REQUIRED FLAGS | Username of the Active Directory domain administrator. |
| `gcloud netapp active-directories update` | `--administrators=[ADMINISTRATOR,...]` | OPTIONAL FLAGS | Members of the Active Directory built-in Administrators group. |
| `gcloud netapp active-directories update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud netapp active-directories update` | `--backup-operators=[BACKUP_OPERATOR,...]` | OPTIONAL FLAGS | Users to be added to the Built-in Backup Operator Active Directory group. |
| `gcloud netapp active-directories update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the Cloud NetApp Active Directory |
| `gcloud netapp active-directories update` | `--enable-aes=ENABLE_AES` | OPTIONAL FLAGS | The Boolean value indiciating whether AES encryption will be enabled for SMB communication. |
| `gcloud netapp active-directories update` | `--enable-ldap-signing=ENABLE_LDAP_SIGNING` | OPTIONAL FLAGS | Boolean flag that specifies whether or not LDAP traffic needs to be signed. |
| `gcloud netapp active-directories update` | `--encrypt-dc-connections=ENCRYPT_DC_CONNECTIONS` | OPTIONAL FLAGS | Boolean flag that specifies whether traffic between SMB server to Domain Controller (DC) will be encrypted. |
| `gcloud netapp active-directories update` | `--kdc-hostname=KDC_HOSTNAME` | OPTIONAL FLAGS | Name of the Active Directory machine. |
| `gcloud netapp active-directories update` | `--kdc-ip=KDC_IP` | OPTIONAL FLAGS | KDC server IP address for the Active Directory machine. |
| `gcloud netapp active-directories update` | `--nfs-users-with-ldap=NFS_USERS_WITH_LDAP` | OPTIONAL FLAGS | Boolean flag that allows access to local users and LDAP users. |
| `gcloud netapp active-directories update` | `--organizational-unit=ORGANIZATIONAL_UNIT` | OPTIONAL FLAGS | The Organizational Unit (OU) within the Windows Active Directory the user belongs to. |
| `gcloud netapp active-directories update` | `--security-operators=[SECURITY_OPERATOR,...]` | OPTIONAL FLAGS | Domain users to be given the Security privilege. |
| `gcloud netapp active-directories update` | `--site=SITE` | OPTIONAL FLAGS | The Active Directory site the service will limit Domain Controller discovery to. |
| `gcloud netapp active-directories update` | `--update-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud netapp active-directories update` | `--clear-labels` | OPTIONAL FLAGS | Remove all labels. |
| `gcloud netapp active-directories update` | `--remove-labels=[KEY,...]` | OPTIONAL FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/netapp/active-directories (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
