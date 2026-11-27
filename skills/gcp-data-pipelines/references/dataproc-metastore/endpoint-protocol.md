---
source: https://docs.cloud.google.com/dataproc-metastore/docs/endpoint-protocol
---

# Choose the endpoint protocol

Choose Thrift or gRPC as the endpoint protocol when you create a Dataproc Metastore service. The choice affects the features you can integrate, and changing it later is restricted: you can only update an existing endpoint protocol from Thrift to gRPC.

## Signature / Usage

### New service

Adapted (not in the official docs): removed the trailing `; default="thrift"` (a fragment of the gcloud help synopsis, which a shell runs as a separate statement) and added `--location=LOCATION`.

```bash
gcloud metastore services create SERVICE \
   --location=LOCATION \
   --endpoint-protocol=ENDPOINT_PROTOCOL
```

`ENDPOINT_PROTOCOL` is `thrift` or `grpc`; Thrift is the default preselected endpoint protocol.

### Existing service (Thrift to gRPC only)

Adapted (not in the official docs): added `--location=LOCATION`, which the source omits.

```bash
gcloud metastore services update SERVICE \
   --location=LOCATION \
   --endpoint-protocol=ENDPOINT_PROTOCOL
```

For `update`, `ENDPOINT_PROTOCOL` can only be `grpc`.

### Find the endpoint URI

Thrift endpoint URIs start with `thrift://` and gRPC endpoint URIs start with `https://`.

Adapted (not in the official docs): added `--location=LOCATION`, which the source omits.

```bash
gcloud metastore services describe SERVICE --location=LOCATION --format="get(endpointUri)"
```

## Notes

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/endpoint-protocol (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/create (gcloud 593.0.0 help)
- Corrected from the official docs: the create command was written as `--endpoint-protocol=ENDPOINT_PROTOCOL ; default="thrift"`, and the `create`, `update` and `describe` examples had no `--location` (gcloud 593.0.0 takes the location from `--location` or the `metastore/location` property). The source's explanation of the create command names the placeholder `SERVICE_ID` although the command uses `SERVICE`.
- To move from gRPC to Thrift you must create a new service.
- Required roles on the project, based on the principle of least privilege: `roles/metastore.editor` (full control of Dataproc Metastore resources) or `roles/metastore.admin` (full access including IAM policy administration); they contain `metastore.services.create`.
- The source recommends gRPC: it provides additional security through IAM and supports federation integrations with other Google Cloud products.
- With a gRPC endpoint you must grant additional IAM permissions (https://docs.cloud.google.com/dataproc-metastore/docs/grpc-endpoints). Details of the protocols: https://docs.cloud.google.com/dataproc-metastore/docs/about-endpoint-protocols.
- Updating the protocol changes how clients connect; try it in a disposable project first.
- The source also shows Console steps.

## Related

- [create-service.md](./create-service.md)
- [attach-dataproc.md](./attach-dataproc.md)
- [hms-federation.md](./hms-federation.md)
