---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-https-proxies/update
---

# gcloud compute target-https-proxies update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-https-proxies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-https-proxies update - update a target HTTPS proxy

SYNOPSIS
    gcloud compute target-https-proxies update NAME
        [--quic-override=QUIC_OVERRIDE] [--tls-early-data=TLS_EARLY_DATA]
        [--url-map=URL_MAP]
        [--certificate-manager-certificates=[CERTIFICATE_MANAGER_CERTIFICATES,
          ...] | --clear-ssl-certificates
          | --ssl-certificates=SSL_CERTIFICATE,[...] --global-ssl-certificates
          | --ssl-certificates-region=SSL_CERTIFICATES_REGION
          | --certificate-map=CERTIFICATE_MAP | --clear-certificate-map]
        [--clear-http-keep-alive-timeout-sec
          | --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--clear-server-tls-policy | --server-tls-policy=SERVER_TLS_POLICY]
        [--clear-ssl-policy | --ssl-policy=SSL_POLICY --global-ssl-policy
          | --ssl-policy-region=SSL_POLICY_REGION] [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute target-https-proxies update is used to change the SSL
    certificate and/or URL map of existing target HTTPS proxies. A target HTTPS
    proxy is referenced by one or more forwarding rules which specify the
    network traffic that the proxy is responsible for routing. The target HTTPS
    proxy in turn points to a URL map that defines the rules for routing the
    requests. The URL map's job is to map URLs to backend services which handle
    the actual requests. The target HTTPS proxy also points to at most 15 SSL
    certificates used for server-side authentication. The target HTTPS proxy
    can be associated with at most one SSL policy.

EXAMPLES
    Update the URL map of a global target HTTPS proxy by running:

        $ gcloud compute target-https-proxies update PROXY_NAME \
            --url-map=URL_MAP \
            --project=PROJECT_ID

    Update the SSL certificate of a global target HTTPS proxy by running:

        $ gcloud compute target-https-proxies update PROXY_NAME \
            --ssl-certificates=SSL_CERTIFIFCATE \
            --project=PROJECT_ID

    Update the URL map of a global target HTTPS proxy by running:

        $ gcloud compute target-https-proxies update PROXY_NAME \
            --url-map=URL_MAP --region=REGION_NAME \
            --project=PROJECT_ID

    Update the SSL certificate of a global target HTTPS proxy by running:

        $ gcloud compute target-https-proxies update PROXY_NAME \
            --ssl-certificates=SSL_CERTIFIFCATE --region=REGION_NAME \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the target HTTPS proxy to update.

FLAGS
     --quic-override=QUIC_OVERRIDE
        Controls whether load balancer may negotiate QUIC with clients. QUIC is
        a new transport which reduces latency compared to that of TCP. See
        https://www.chromium.org/quic for more details. QUIC_OVERRIDE must be
        one of:

         DISABLE
            Disallows load balancer to negotiate QUIC with clients.
         ENABLE
            Allows load balancer to negotiate QUIC with clients.
         NONE
            Allows Google to control when QUIC is rolled out.

     --tls-early-data=TLS_EARLY_DATA
        TLS 1.3 Early Data ("0-RTT" or "zero round trip") allows clients to
        include HTTP request data alongside a TLS handshake. This can improve
        application performance, especially on networks where connection
        interruptions may be common, such as on mobile. This applies to both
        HTTP over TCP (ie: HTTP/1.1 and HTTP/2) and HTTP/3 over QUIC.
        TLS_EARLY_DATA must be one of:

         DISABLED
            TLS 1.3 Early Data is not advertised, and any (invalid) attempts to
            send Early Data will be rejected.
         PERMISSIVE
            Enables TLS 1.3 Early Data for requests with safe HTTP methods
            (GET, HEAD, OPTIONS, TRACE). This mode does not enforce any other
            limitations for requests with Early Data. The application owner
            should validate that Early Data is acceptable for a given request
            path.
         STRICT
            Enables TLS 1.3 Early Data for requests with safe HTTP methods, and
            HTTP requests that do not have query parameters. Requests that send
            Early Data containing non-idempotent HTTP methods or with query
            parameters will be rejected with a HTTP 425.

     --url-map=URL_MAP
        Existing name or URI of a URL map resource (for example, my-url-map)
        defining the mapping of URLs to backend services. Before you can refer
        to a URL map, you must create the URL map. To delete a URL map that a
        target proxy is referring to, you must first delete or update the
        target HTTPS proxy.

     At most one of these can be specified:

       At most one of these can be specified:

           Certificate resource - certificate-manager-certificates to attach.
           This represents a Cloud resource. (NOTE) Some attributes are not
           given arguments in this group but can be set in other ways.

           To set the project attribute:
           - provide the argument --certificate-manager-certificates on the
             command line with a fully specified name;
           - provide the argument --project on the command line;
           - set the property core/project.

         To set the location attribute:
          - provide the argument --certificate-manager-certificates on the
            command line with a fully specified name;
          - default value of location is [global].

           --certificate-manager-certificates=[CERTIFICATE_MANAGER_CERTIFICATES,...]
              IDs of the certificates or fully qualified identifiers for the
              certificates.

              To set the certificate attribute:
           - provide the argument --certificate-manager-certificates on the
             command line.

         --clear-ssl-certificates
            Remove any attached SSL certificates from the HTTPS proxy.

         --ssl-certificates=SSL_CERTIFICATE,[...]
            References to at most 15 SSL certificate resources that are used
            for server-side authentication. The first SSL certificate in this
            list is considered the primary SSL certificate associated with the
            load balancer. The SSL certificates must exist and cannot be
            deleted while referenced by a target HTTPS proxy.

       At most one of these can be specified:

         --global-ssl-certificates
            If set, the SSL certificates specified by --ssl-certificates are
            global resources rather than regional ones.

         --ssl-certificates-region=SSL_CERTIFICATES_REGION
            Region of the ssl certificates to operate on. If not specified, you
            might be prompted to select a region (interactive mode only).

            To avoid prompting when this flag is omitted, you can set the
            compute/region property:

                $ gcloud config set compute/region REGION

            A list of regions can be fetched by running:

                $ gcloud compute regions list

            To unset the property, run:

                $ gcloud config unset compute/region

            Alternatively, the region can be stored in the environment variable
            CLOUDSDK_COMPUTE_REGION.

       At most one of these can be specified:

           Certificate map resource - Certificate Manager certificate map to
           attach to the target HTTPS proxy, specified as a short ID (for
           example, my-cert-map) or a fully qualified resource identifier (for
           example,
           projects/my-project/locations/global/certificateMaps/my-cert-map).
           This represents a Cloud resource. (NOTE) Some attributes are not
           given arguments in this group but can be set in other ways.

           To set the project attribute:
         + provide the argument --certificate-map on the command line with a
           fully specified name;
         + provide the argument --project on the command line;
         + set the property core/project.

       To set the location attribute:
        + provide the argument --certificate-map on the command line with a
          fully specified name;
        + default value of location is [global].

             --certificate-map=CERTIFICATE_MAP
                ID of the certificate map or fully qualified identifier for the
                certificate map.

                To set the map attribute:
         + provide the argument --certificate-map on the command line.

         --clear-certificate-map
            If set, removes any attached Certificate Manager certificate map
            from the target HTTPS proxy.

     At most one of these can be specified:

       --clear-http-keep-alive-timeout-sec
          If set, clears the previously configured HTTP keepalive timeout on
          the target proxy and reverts to the default timeout behavior. Cannot
          be specified together with --http-keep-alive-timeout-sec.

       --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC
          Represents the maximum amount of time that a TCP connection can be
          idle between the (downstream) client and the target HTTP proxy. If an
          HTTP keepalive timeout is not specified, the default value is 610
          seconds. For global external Application Load Balancers, the minimum
          allowed value is 5 seconds and the maximum allowed value is 1200
          seconds.

     At most one of these can be specified:

       --clear-server-tls-policy
          If set, removes any currently attached Server TLS policy from the
          target HTTPS proxy and reverts the proxy to its default TLS behavior
          without deleting the underlying Server TLS policy resource.

       Or at least one of these can be specified:

         Server tls policy resource - Server TLS policy to attach to the target
         HTTPS proxy, specified as a short ID (for example, my-tls-policy) or a
         fully qualified resource identifier (for example,
         projects/my-project/locations/global/serverTlsPolicies/my-tls-policy).
         Configures client authentication and TLS parameters for incoming
         connections. This represents a Cloud resource. (NOTE) Some attributes
         are not given arguments in this group but can be set in other ways.

         To set the project attribute:
         + provide the argument --server-tls-policy on the command line with
           a fully specified name;
         + provide the argument --project on the command line;
         + set the property core/project.

       To set the location attribute:
        + provide the argument --server-tls-policy on the command line with a
          fully specified name;
        + provide the argument --region on the command line;
        + default value of location is [global].

         --server-tls-policy=SERVER_TLS_POLICY
            ID of the server_tls_policy or fully qualified identifier for the
            server_tls_policy.

            To set the server_tls_policy attribute:
         + provide the argument --server-tls-policy on the command line.

     At most one of these can be specified:

       --clear-ssl-policy
          If set, removes any attached SSL policy from the target HTTPS proxy
          and reverts the proxy to the default Google Cloud SSL policy
          settings.

       Or at least one of these can be specified:

         --ssl-policy=SSL_POLICY
            Name or URI of an existing SSL policy resource (for example,
            my-ssl-policy) that defines the server-side support for SSL
            features and affects the connections between clients and load
            balancers that are using the HTTPS proxy. The SSL policy must
            already exist and cannot be deleted while referenced by a target
            HTTPS proxy.

         At most one of these can be specified:

           --global-ssl-policy
              If set, the SSL policy specified by --ssl-policy is a global
              resource rather than a regional one.

           --ssl-policy-region=SSL_POLICY_REGION
              Google Cloud region of the regional SSL policy to operate on (for
              example, us-central1). Overrides the default compute/region
              property value for this command invocation.

     At most one of these can be specified:

       --global
          If set, the target HTTPS proxy is global.

       --region=REGION
          Region of the target HTTPS proxy to update. If not specified, you
          might be prompted to select a region (interactive mode only).

          To avoid prompting when this flag is omitted, you can set the
          compute/region property:

              $ gcloud config set compute/region REGION

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          To unset the property, run:

              $ gcloud config unset compute/region

          Alternatively, the region can be stored in the environment variable
          CLOUDSDK_COMPUTE_REGION.

     At most one of these can be specified:

       --global-url-map
          If set, the URL map specified by --url-map is a global resource
          rather than a regional one.

       --url-map-region=URL_MAP_REGION
          Google Cloud region of the regional URL map to operate on (for
          example, us-central1). Overrides the default compute/region property
          value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute target-https-proxies update

        $ gcloud beta compute target-https-proxies update
```

### gcloud beta compute target-https-proxies update

```text
NAME
    gcloud beta compute target-https-proxies update - update a target HTTPS
        proxy

SYNOPSIS
    gcloud beta compute target-https-proxies update NAME
        [--quic-override=QUIC_OVERRIDE] [--tls-early-data=TLS_EARLY_DATA]
        [--url-map=URL_MAP]
        [--certificate-manager-certificates=[CERTIFICATE_MANAGER_CERTIFICATES,
          ...] | --clear-ssl-certificates
          | --ssl-certificates=SSL_CERTIFICATE,[...] --global-ssl-certificates
          | --ssl-certificates-region=SSL_CERTIFICATES_REGION
          | --certificate-map=CERTIFICATE_MAP | --clear-certificate-map]
        [--clear-http-keep-alive-timeout-sec
          | --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--clear-server-tls-policy | --server-tls-policy=SERVER_TLS_POLICY]
        [--clear-ssl-policy | --ssl-policy=SSL_POLICY --global-ssl-policy
          | --ssl-policy-region=SSL_POLICY_REGION] [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-https-proxies update

```text
NAME
    gcloud alpha compute target-https-proxies update - update a target HTTPS
        proxy

SYNOPSIS
    gcloud alpha compute target-https-proxies update NAME
        [--quic-override=QUIC_OVERRIDE] [--tls-early-data=TLS_EARLY_DATA]
        [--url-map=URL_MAP]
        [--certificate-manager-certificates=[CERTIFICATE_MANAGER_CERTIFICATES,
          ...] | --clear-ssl-certificates
          | --ssl-certificates=SSL_CERTIFICATE,[...] --global-ssl-certificates
          | --ssl-certificates-region=SSL_CERTIFICATES_REGION
          | --certificate-map=CERTIFICATE_MAP | --clear-certificate-map]
        [--clear-http-filters | --http-filters=[HTTP_FILTERS,...]]
        [--clear-http-keep-alive-timeout-sec
          | --http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC]
        [--clear-server-tls-policy | --server-tls-policy=SERVER_TLS_POLICY]
        [--clear-ssl-policy | --ssl-policy=SSL_POLICY --global-ssl-policy
          | --ssl-policy-region=SSL_POLICY_REGION] [--global | --region=REGION]
        [--global-url-map | --url-map-region=URL_MAP_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-https-proxies update` | `NAME` | POSITIONAL ARGUMENTS | Name of the target HTTPS proxy to update. |
| `gcloud compute target-https-proxies update` | `--quic-override=QUIC_OVERRIDE` | FLAGS | Controls whether load balancer may negotiate QUIC with clients. |
| `gcloud compute target-https-proxies update` | `--tls-early-data=TLS_EARLY_DATA` | FLAGS | TLS 1.3 Early Data ("0-RTT" or "zero round trip") allows clients to include HTTP request data alongside a TLS handshake. |
| `gcloud compute target-https-proxies update` | `--url-map=URL_MAP` | FLAGS | Existing name or URI of a URL map resource (for example, my-url-map) defining the mapping of URLs to backend services. |
| `gcloud compute target-https-proxies update` | `--certificate-manager-certificates=[CERTIFICATE_MANAGER_CERTIFICATES,...]` | FLAGS | IDs of the certificates or fully qualified identifiers for the certificates. |
| `gcloud compute target-https-proxies update` | `--clear-ssl-certificates` | FLAGS | Remove any attached SSL certificates from the HTTPS proxy. |
| `gcloud compute target-https-proxies update` | `--ssl-certificates=SSL_CERTIFICATE,[...]` | FLAGS | References to at most 15 SSL certificate resources that are used for server-side authentication. |
| `gcloud compute target-https-proxies update` | `--global-ssl-certificates` | FLAGS | If set, the SSL certificates specified by --ssl-certificates are global resources rather than regional ones. |
| `gcloud compute target-https-proxies update` | `--ssl-certificates-region=SSL_CERTIFICATES_REGION` | FLAGS | Region of the ssl certificates to operate on. |
| `gcloud compute target-https-proxies update` | `--certificate-map=CERTIFICATE_MAP` | FLAGS | ID of the certificate map or fully qualified identifier for the certificate map. |
| `gcloud compute target-https-proxies update` | `--clear-certificate-map` | FLAGS | If set, removes any attached Certificate Manager certificate map from the target HTTPS proxy. |
| `gcloud compute target-https-proxies update` | `--clear-http-keep-alive-timeout-sec` | FLAGS | If set, clears the previously configured HTTP keepalive timeout on the target proxy and reverts to the default timeout behavior. |
| `gcloud compute target-https-proxies update` | `--http-keep-alive-timeout-sec=HTTP_KEEP_ALIVE_TIMEOUT_SEC` | FLAGS | Represents the maximum amount of time that a TCP connection can be idle between the (downstream) client and the target HTTP proxy. |
| `gcloud compute target-https-proxies update` | `--clear-server-tls-policy` | FLAGS | If set, removes any currently attached Server TLS policy from the target HTTPS proxy and reverts the proxy to its default TLS behavior without deleting the underlying Server TLS policy resource. |
| `gcloud compute target-https-proxies update` | `--server-tls-policy=SERVER_TLS_POLICY` | FLAGS | ID of the server\_tls\_policy or fully qualified identifier for the server\_tls\_policy. |
| `gcloud compute target-https-proxies update` | `--clear-ssl-policy` | FLAGS | If set, removes any attached SSL policy from the target HTTPS proxy and reverts the proxy to the default Google Cloud SSL policy settings. |
| `gcloud compute target-https-proxies update` | `--ssl-policy=SSL_POLICY` | FLAGS | Name or URI of an existing SSL policy resource (for example, my-ssl-policy) that defines the server-side support for SSL features and affects the connections between clients and load balancers that are using the HTTPS proxy. |
| `gcloud compute target-https-proxies update` | `--global-ssl-policy` | FLAGS | If set, the SSL policy specified by --ssl-policy is a global resource rather than a regional one. |
| `gcloud compute target-https-proxies update` | `--ssl-policy-region=SSL_POLICY_REGION` | FLAGS | Google Cloud region of the regional SSL policy to operate on (for example, us-central1). |
| `gcloud compute target-https-proxies update` | `--global` | FLAGS | If set, the target HTTPS proxy is global. |
| `gcloud compute target-https-proxies update` | `--region=REGION` | FLAGS | Region of the target HTTPS proxy to update. |
| `gcloud compute target-https-proxies update` | `--global-url-map` | FLAGS | If set, the URL map specified by --url-map is a global resource rather than a regional one. |
| `gcloud compute target-https-proxies update` | `--url-map-region=URL_MAP_REGION` | FLAGS | Google Cloud region of the regional URL map to operate on (for example, us-central1). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Note on `--ssl-certificates` (not in the help text): the list you pass becomes the whole list of the proxy. "Make sure to include any other existing SSL certificates that you want to retain." (https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/self-managed-certs).
- Note on the examples: the third and fourth descriptions say "global", but the commands pass `--region=REGION_NAME`, which selects a regional proxy.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-https-proxies/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
