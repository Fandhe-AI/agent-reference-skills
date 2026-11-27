---
source: https://docs.cloud.google.com/dataflow/docs/guides/using-custom-containers
---

# Use custom containers in Dataflow

Supply a custom container image to customize the runtime environment of user code in Dataflow pipelines. Custom containers are supported for pipelines that use the Dataflow Portable Runner. When Dataflow starts worker VMs it uses Docker images to launch containerized SDK processes; by default a prebuilt Apache Beam image is used, and with a custom image the workers pull the specified image.

## Signature / Usage

The source page is an overview without code. The block below, from the Flex Template build page, runs a Flex Template job whose workers use a custom SDK container image (`sdk_container_image`) with the `use_runner_v2` experiment:

Adapted (not in the official docs): the variables are quoted (`"${VAR}"`) so that a value with spaces or glob characters stays one argument (see Notes).

```bash
gcloud dataflow flex-template run "${JOB_NAME}" \
   --region="${REGION}" \
   --template-file-gcs-location="${TEMPLATE_PATH}" \
   --parameters=sdk_container_image="${CUSTOM_CONTAINER_IMAGE}" \
   --additional-experiments=use_runner_v2
```

## Notes

- Reasons to use a custom container:
  - Preinstall pipeline dependencies to reduce worker start time
  - Preinstall dependencies that are not available in public repositories
  - Preinstall dependencies when access to public repositories is turned off (for example for security reasons)
  - Prestage large files to reduce worker start time
  - Launch third-party software in the background
  - Customize the execution environment
- Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/templates/configuring-flex-templates (retrieved 2026-11-28). That page adds: "For Beam SDK versions 2.74 and later, use `--additional-experiments=enable_portable_runner`."
- See the Apache Beam custom container guide (https://beam.apache.org/documentation/runtime/environments/) and the Python samples (https://github.com/GoogleCloudPlatform/python-docs-samples/tree/main/dataflow/custom-containers).
- Next steps in the docs: build custom container images, build multi-architecture container images, run a Dataflow job in a custom container, troubleshoot custom containers.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/using-custom-containers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `gcloud dataflow flex-template run $JOB_NAME --region=$REGION --template-file-gcs-location=$TEMPLATE_PATH --parameters=sdk_container_image=$CUSTOM_CONTAINER_IMAGE` without quotes; the variables are quoted as `"${VAR}"` (in a Dockerfile `RUN` line the shell expands them the same way).

## Related

- [configure-worker-vm.md](./configure-worker-vm.md)
- Build custom container images: https://docs.cloud.google.com/dataflow/docs/guides/build-container-image
- Run a job in a custom container: https://docs.cloud.google.com/dataflow/docs/guides/run-custom-container
