---
source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/register
---

# gcloud domains registrations register

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud domains registrations register

Adapted (not in the official docs): in this help text, the `register` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud domains registrations register - register a new domain

SYNOPSIS
    gcloud domains registrations register REGISTRATION
        [--contact-data-from-file=CONTACT_DATA_FILE_NAME]
        [--contact-privacy=CONTACT_PRIVACY] [--validate-only]
        [--cloud-dns-zone=CLOUD_DNS_ZONE | --name-servers=NAME_SERVER,...,[...]
          | --use-google-domains-dns] [--async] [--disable-dnssec]
        [--labels=[KEY=VALUE,...]] [--notices=[NOTICE,...]]
        [--yearly-price=YEARLY_PRICE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Cloud Domains registration resource by registering a new
    domain. The new resource's ID will be equal to the domain name.

    After this command executes, the resource will be in state
    REGISTRATION_PENDING. The registration process should complete in less than
    5 minutes. After that the resource will be in state ACTIVE. In rare cases
    this process can take much longer due, for example, to a downtime of the
    domain registry.

    Also in rare cases, the domain may end up in state REGISTRATION_FAILED. In
    that case, delete the registration resource and try again.

    When using Cloud DNS Zone DNSSEC will be enabled by default whenever the
    Zone is DNSSEC signed. You can choose to not enable DNSSEC by using the
    --disable-dnssec flag.

EXAMPLES
    To register example.com interactively, run:

        $ gcloud domains registrations register example.com \
            --project=PROJECT_ID

    To register example.com using contact data from a YAML file contacts.yaml,
    run:

        $ gcloud domains registrations register example.com \
            --contact-data-from-file=contacts.yaml \
            --project=PROJECT_ID

    To register example.com with interactive prompts disabled, provide
    --contact-data-from-file, --contact-privacy, --yearly-price flags and one
    of the flags for setting authoritative name servers. Sometimes also
    --notices flag is required. For example, run:

        $ gcloud domains registrations register example.com \
            --contact-data-from-file=contacts.yaml \
            --contact-privacy=private-contact-data \
            --yearly-price="12.00 USD" --cloud-dns-zone=example-com --quiet \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Registration resource - The domain name to register. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument registration on the command line with a fully
        specified name;
      * location is always global.

     This must be specified.

       REGISTRATION
          ID of the registration or fully qualified identifier for the
          registration.

          To set the registration attribute:
          + provide the argument registration on the command line.

COMMONLY USED FLAGS
     --contact-data-from-file=CONTACT_DATA_FILE_NAME
        A YAML file containing the contact data for the domain's three
        contacts: registrant, admin, and technical.

        The file can either specify a single set of contact data with label
        'allContacts', or three separate sets of contact data with labels
        'adminContact' and 'technicalContact'.

        Each contact data must contain values for all required fields: email,
        phoneNumber and postalAddress in google.type.PostalAddress format.

        For more guidance on how to specify postalAddress, please see:
        https://support.google.com/business/answer/6397478

        Examples of file contents:

            allContacts:
              email: 'example@example.com'
              phoneNumber: '+1.8005550123'
              postalAddress:
                regionCode: 'US'
                postalCode: '94043'
                administrativeArea: 'CA'
                locality: 'Mountain View'
                addressLines: ['1600 Amphitheatre Pkwy']
                recipients: ['Jane Doe']

            registrantContact:
              email: 'registrant@example.com'
              phoneNumber: '+1.8005550123'
              postalAddress:
                regionCode: 'US'
                postalCode: '94043'
                administrativeArea: 'CA'
                locality: 'Mountain View'
                addressLines: ['1600 Amphitheatre Pkwy']
                recipients: ['Registrant Jane Doe']
            adminContact:
              email: 'admin@example.com'
              phoneNumber: '+1.8005550123'
              postalAddress:
                regionCode: 'US'
                postalCode: '94043'
                administrativeArea: 'CA'
                locality: 'Mountain View'
                addressLines: ['1600 Amphitheatre Pkwy']
                recipients: ['Admin Jane Doe']
            technicalContact:
              email: 'technical@example.com'
              phoneNumber: '+1.8005550123'
              postalAddress:
                regionCode: 'US'
                postalCode: '94043'
                administrativeArea: 'CA'
                locality: 'Mountain View'
                addressLines: ['1600 Amphitheatre Pkwy']
                recipients: ['Technic Jane Doe']

     --contact-privacy=CONTACT_PRIVACY
        The contact privacy mode to use. Supported privacy modes depend on the
        domain. CONTACT_PRIVACY must be one of:

         private-contact-data
            (DEPRECATED) Your contact info won't be available to the public. To
            help protect your info and prevent spam, a third party provides
            alternate (proxy) contact info for your domain in the public
            directory at no extra cost. They will forward received messages to
            you. The private-contact-data option is deprecated; See
            https://cloud.google.com/domains/docs/deprecations/feature-deprecations.
         public-contact-data
            All the data from contact config is publicly available. To set this
            value, you must also pass the --notices flag with value
            public-contact-data-acknowledgement or agree to the notice
            interactively.
         redacted-contact-data
            Limited personal information will be available to the public. The
            actual information redacted depends on the domain. For more
            information see https://support.google.com/domains/answer/3251242.

     --validate-only
        Don't actually create registration. Only validate arguments.

     Set the authoritative name servers for the given domain.

     At most one of these can be specified:

       --cloud-dns-zone=CLOUD_DNS_ZONE
          The name of the Cloud DNS managed-zone to set as the name server for
          the domain. If it's in the same project, you can use short name. If
          not, use the full resource name, e.g.:
          --cloud-dns-zone=projects/example-project/managedZones/example-zone.
          If the zone is signed, DNSSEC will be enabled by default unless you
          pass --disable-dnssec.

       --name-servers=NAME_SERVER,...,[...]
          List of DNS name servers for the domain.

       --use-google-domains-dns
          (REMOVED) Use free name servers provided by Google Domains. If the
          zone is signed, DNSSEC will be enabled by default unless you pass
          --disable-dnssec.

          Flag --use-google-domains-dns has been removed.

OTHER FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --disable-dnssec
        Use this flag to disable DNSSEC, or to skip enabling it when switching
        to a Cloud DNS Zone or Google Domains nameservers.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --notices=[NOTICE,...]
        Notices about special properties of certain domains or contacts. NOTICE
        must be one of:

         public-contact-data-acknowledgement
            By sending this notice you acknowledge that using
            public-contact-data contact privacy makes all the data from contact
            config publicly available.
         hsts-preloaded
            By sending this notice you acknowledge that the domain is preloaded
            on the HTTP Strict Transport Security list in browsers. Serving a
            website on such domain will require an SSL certificate. See
            https://support.google.com/domains/answer/7638036 for details.

     --yearly-price=YEARLY_PRICE
        Accept the domain's yearly price in the interactive flow or by using
        this flag. Use a number followed by a currency code, for example,
        "12.00 USD". Get the price using the get-register-parameters command.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha domains registrations register

        $ gcloud beta domains registrations register
```

### gcloud beta domains registrations register

```text
NAME
    gcloud beta domains registrations register - register a new domain

SYNOPSIS
    gcloud beta domains registrations register REGISTRATION
        [--contact-data-from-file=CONTACT_DATA_FILE_NAME]
        [--contact-privacy=CONTACT_PRIVACY] [--validate-only]
        [--cloud-dns-zone=CLOUD_DNS_ZONE | --name-servers=NAME_SERVER,...,[...]
          | --use-google-domains-dns] [--async] [--disable-dnssec]
        [--labels=[KEY=VALUE,...]] [--notices=[NOTICE,...]]
        [--yearly-price=YEARLY_PRICE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha domains registrations register

```text
NAME
    gcloud alpha domains registrations register - register a new domain

SYNOPSIS
    gcloud alpha domains registrations register REGISTRATION
        [--contact-data-from-file=CONTACT_DATA_FILE_NAME]
        [--contact-privacy=CONTACT_PRIVACY] [--validate-only]
        [--cloud-dns-zone=CLOUD_DNS_ZONE | --name-servers=NAME_SERVER,...,[...]
          | --use-google-domains-dns] [--async] [--disable-dnssec]
        [--labels=[KEY=VALUE,...]] [--notices=[NOTICE,...]]
        [--yearly-price=YEARLY_PRICE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud domains registrations register` | `REGISTRATION` | POSITIONAL ARGUMENTS | ID of the registration or fully qualified identifier for the registration. |
| `gcloud domains registrations register` | `--contact-data-from-file=CONTACT_DATA_FILE_NAME` | COMMONLY USED FLAGS | A YAML file containing the contact data for the domain's three contacts: registrant, admin, and technical. |
| `gcloud domains registrations register` | `--contact-privacy=CONTACT_PRIVACY` | COMMONLY USED FLAGS | The contact privacy mode to use. |
| `gcloud domains registrations register` | `--validate-only` | COMMONLY USED FLAGS | Don't actually create registration. |
| `gcloud domains registrations register` | `--cloud-dns-zone=CLOUD_DNS_ZONE` | COMMONLY USED FLAGS | The name of the Cloud DNS managed-zone to set as the name server for the domain. |
| `gcloud domains registrations register` | `--name-servers=NAME_SERVER,...,[...]` | COMMONLY USED FLAGS | List of DNS name servers for the domain. |
| `gcloud domains registrations register` | `--use-google-domains-dns` | COMMONLY USED FLAGS | (REMOVED) Use free name servers provided by Google Domains. |
| `gcloud domains registrations register` | `--async` | OTHER FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud domains registrations register` | `--disable-dnssec` | OTHER FLAGS | Use this flag to disable DNSSEC, or to skip enabling it when switching to a Cloud DNS Zone or Google Domains nameservers. |
| `gcloud domains registrations register` | `--labels=[KEY=VALUE,...]` | OTHER FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud domains registrations register` | `--notices=[NOTICE,...]` | OTHER FLAGS | Notices about special properties of certain domains or contacts. |
| `gcloud domains registrations register` | `--yearly-price=YEARLY_PRICE` | OTHER FLAGS | Accept the domain's yearly price in the interactive flow or by using this flag. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `register` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud domains registrations register --use-google-domains-dns`: "Flag --use-google-domains-dns has been removed."; `gcloud domains registrations register --contact-privacy private-contact-data`: "(DEPRECATED) Your contact info won't be available to the public. To help protect your info and prevent spam, a third party provides alternate (proxy) contact info for your domain in the public directory at no extra cost. They will forward received messages to you. The private-contact-data option is deprecated; See https://cloud.google.com/domains/docs/deprecations/feature-deprecations.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/domains/registrations/register (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
