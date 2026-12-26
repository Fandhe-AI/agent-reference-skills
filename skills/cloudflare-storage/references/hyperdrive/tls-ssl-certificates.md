---
source: https://developers.cloudflare.com/hyperdrive/configuration/tls-ssl-certificates-for-hyperdrive/
---

# SSL/TLS certificates

Configure server certificate verification (`verify-ca` / `verify-full`) and client certificates (mTLS) for Hyperdrive origin connections.

## Signature / Usage

Upload a certificate, enable it for Hyperdrive, then create a configuration. Step 1, upload a CA certificate:

```bash
cf ssl mtls-certificates create \
  --ca \
  --certificates="$(cat '<PATH_TO_CA_PEM_FILE>.pem')" \
  --name <CUSTOM_NAME_FOR_CA_CERT>
```

Wrangler:

```sh
# requires Wrangler 4.9.0 or greater
npx wrangler cert upload certificate-authority --ca-cert <PATH_TO_CA_PEM_FILE>.pem --name <CUSTOM_NAME_FOR_CA_CERT>
```

Step 2, enable the certificate for Hyperdrive. This applies to each CA certificate and client certificate, before you use it in a Hyperdrive configuration. Wrangler does not have a command for this step: if you use Wrangler and do not have `cf` installed, run the command with `npx cf` instead.

```sh
cf hyperdrive mtls bind \
  --mtls-certificate-id <CERTIFICATE_ID> \
  --enabled
```

Step 3, create a configuration with the CA certificate and SSL mode using `cf`:

```sh
cf hyperdrive create \
  --name <NAME_OF_HYPERDRIVE_CONFIG> \
  --origin-scheme postgres \
  --origin-host <HOSTNAME_OR_IP_ADDRESS> \
  --origin-port 5432 \
  --origin-database <DATABASE_NAME> \
  --origin-user <USERNAME> \
  --origin-password <PASSWORD> \
  --mtls-ca-certificate-id <YOUR_CA_CERT_ID> \
  --mtls-sslmode verify-full
```

Wrangler:

```bash
# PostgreSQL with verify-full
npx wrangler hyperdrive create <NAME_OF_HYPERDRIVE_CONFIG> --connection-string="postgres://user:password@HOSTNAME_OR_IP_ADDRESS:PORT/database_name" --ca-certificate-id <YOUR_CA_CERT_ID> --sslmode verify-full

# MySQL with VERIFY_IDENTITY
npx wrangler hyperdrive create <NAME_OF_HYPERDRIVE_CONFIG> --connection-string="mysql://user:password@HOSTNAME_OR_IP_ADDRESS:PORT/database_name" --ca-certificate-id <YOUR_CA_CERT_ID> --sslmode VERIFY_IDENTITY
```

Client certificates:

```bash
# requires Wrangler 4.9.0 or greater
npx wrangler cert upload mtls-certificate --cert client-cert.pem --key client-key.pem --name <CUSTOM_NAME_FOR_CLIENT_CERTIFICATE>
```

Then enable the client certificate with the same `cf hyperdrive mtls bind` command (step 2 above) before you create the configuration:

```bash
# PostgreSQL
npx wrangler hyperdrive create <NAME_OF_HYPERDRIVE_CONFIG> --connection-string="postgres://user:password@HOSTNAME_OR_IP_ADDRESS:PORT/database_name" --mtls-certificate-id <YOUR_CLIENT_CERT_PAIR_ID>

# MySQL
npx wrangler hyperdrive create <NAME_OF_HYPERDRIVE_CONFIG> --connection-string="mysql://user:password@HOSTNAME_OR_IP_ADDRESS:PORT/database_name" --mtls-certificate-id <YOUR_CLIENT_CERT_PAIR_ID>
```

### Delete a certificate

To delete a CA certificate or client certificate, first disable it for Hyperdrive. If you try to delete a certificate that is still enabled for Hyperdrive, the request fails with error `1476` (`Certificate cannot be deleted while in use`). Deleting the Hyperdrive configuration that used the certificate does not disable it.

1. Remove the certificate from every Hyperdrive configuration that references it, or delete those configurations.
2. Disable the certificate for Hyperdrive. Use `cf`:

   ```sh
   cf hyperdrive mtls bind \
     --mtls-certificate-id <CERTIFICATE_ID> \
     --enabled=false
   ```

   Or call the [Bind mTLS Certificate](https://developers.cloudflare.com/api/hyperdrive/mtls/methods/bind/) API endpoint with `enabled` set to `false`:

   ```sh
   curl "https://api.cloudflare.com/client/v4/accounts/<ACCOUNT_ID>/hyperdrive/mtls/bind" \
     --request POST \
     --header "Authorization: Bearer <API_TOKEN>" \
     --header "Content-Type: application/json" \
     --data '{"mtls_certificate_id": "<CERTIFICATE_ID>", "enabled": false}'
   ```

3. Delete the certificate with `cf ssl mtls-certificates delete <CERTIFICATE_ID>`, `npx wrangler cert delete --id <CERTIFICATE_ID>`, or the [Delete mTLS certificate endpoint](https://developers.cloudflare.com/api/resources/mtls_certificates/methods/delete/).

## Options / Props

| PostgreSQL | MySQL | Description |
| --- | --- | --- |
| `require` (default) | `REQUIRED` (default) | TLS is required for encrypted connectivity and server certificates are validated (based on WebPKI). |
| `verify-ca` | `VERIFY_CA` | Hyperdrive will verify that the database server is trustworthy by verifying that the certificates of the server have been signed by the expected root certificate authority or intermediate certificate authority. |
| `verify-full` | `VERIFY_IDENTITY` | In addition to `verify-ca`/`VERIFY_CA` checks, Hyperdrive requires the database hostname to match a Subject Alternative Name (SAN) or Common Name (CN) on the certificate. |

## Notes

- Source: https://developers.cloudflare.com/hyperdrive/configuration/tls-ssl-certificates-for-hyperdrive/ (cloudflare-docs production `f49b5fc508f04a2397764b2a5e27b3d723f01464`, retrieved 2026-12-26).
- Uploading a certificate does not make it available to Hyperdrive: enabling it starts deploying it to the Cloudflare network. The `mtls bind` response includes a `binding_status` of `pending_deployment` while the certificate deploys.
- With an API token, enabling a certificate requires the **Hyperdrive Write** and **Account SSL and Certificates Read** permissions. API: [Bind mTLS Certificate](https://developers.cloudflare.com/api/hyperdrive/mtls/methods/bind/).
- To disable a certificate, run the same command with `--enabled=false`. This fails while a Hyperdrive configuration references the certificate; remove it from those configurations first. You must disable a certificate before you can delete it, even after you delete the Hyperdrive configurations that used it (see Delete a certificate above).
- By default all configurations are encrypted (`require`/`REQUIRED`); the database must accept TLS.
- Provide the root or intermediate CA certificate that signed the database certificate. Use the CA bundle for your specific region; a bundle containing more than one CA certificate (for example a global bundle) cannot be used.
- Client certificates add an authentication factor beyond username/password; the database must be configured to verify client certificates. Files: `client-cert.pem` and its private key.
- Server and client certificates can be used separately or together. Dashboard: Hyperdrive > Create configuration > **Server certificates** (SSL mode Verify CA / Verify full) or **Client certificates**.
- Hyperdrive tests the connection when creating a configuration; errors are listed in [troubleshooting](./troubleshooting.md).
- Wrangler `cert` commands in general: see the cloudflare-wrangler skill.

## Related

- [Supported databases and features](./supported-databases-and-features.md)
- [Troubleshoot and debug](./troubleshooting.md)
- [CLI commands](./cli-commands.md)
